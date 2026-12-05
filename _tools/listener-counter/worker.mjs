import { DurableObject } from "cloudflare:workers";

const allowedOrigins = new Set(["https://upversebible.com", "https://www.upversebible.com"]);
const idPattern = /^[a-f0-9]{32}$/;
const playbackLifetime = 75_000;
const sequenceLifetime = 180_000;

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin");
    if (!allowedOrigins.has(origin)) return new Response(null, { status: 403 });
    if (new URL(request.url).pathname !== "/presence") return new Response(null, { status: 404 });
    const headers = {
      "Access-Control-Allow-Origin": origin,
      "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type",
      "Cache-Control": "no-store",
      "Vary": "Origin",
    };
    if (request.method === "OPTIONS") return new Response(null, { status: 204, headers });
    if (!["GET", "POST"].includes(request.method)) return new Response(null, { status: 405, headers });
    const object = env.LISTENERS.get(env.LISTENERS.idFromName("kjv-live"));
    try {
      const response = await object.fetch(request);
      return new Response(response.body, { status: response.status, headers: { ...headers, "Content-Type": "application/json" } });
    } catch {
      return new Response(null, { status: 503, headers });
    }
  },
};

export class Listeners extends DurableObject {
  constructor(ctx, env) {
    super(ctx, env);
    this.sql = ctx.storage.sql;
    this.sql.exec(`CREATE TABLE IF NOT EXISTS playback (
      tab TEXT PRIMARY KEY, browser TEXT NOT NULL, sequence INTEGER NOT NULL,
      playing_until INTEGER NOT NULL, retain_until INTEGER NOT NULL
    )`);
    this.sql.exec("CREATE INDEX IF NOT EXISTS playback_expiry ON playback(retain_until)");
  }

  async fetch(request) {
    let event;
    if (request.method === "POST") {
      try {
        const text = await request.text();
        if (text.length > 400) return new Response(null, { status: 413 });
        event = JSON.parse(text);
        if (!event || !idPattern.test(event.browser) || !idPattern.test(event.tab)
          || typeof event.playing !== "boolean" || !Number.isSafeInteger(event.sequence)
          || event.sequence < 1) return new Response(null, { status: 400 });
      } catch {
        return new Response(null, { status: 400 });
      }
    }
    const now = Date.now();
    this.sql.exec("DELETE FROM playback WHERE retain_until <= ?", now);
    if (event) {
      this.sql.exec(`INSERT INTO playback VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(tab) DO UPDATE SET browser=excluded.browser, sequence=excluded.sequence,
        playing_until=excluded.playing_until, retain_until=excluded.retain_until
        WHERE excluded.sequence > playback.sequence`,
        event.tab, event.browser, event.sequence, event.playing ? now + playbackLifetime : 0,
        now + sequenceLifetime);
      if (await this.ctx.storage.getAlarm() === null) {
        await this.ctx.storage.setAlarm(now + sequenceLifetime);
      }
    }
    const { count } = this.sql.exec(
      "SELECT COUNT(DISTINCT browser) AS count FROM playback WHERE playing_until > ?", now,
    ).one();
    return Response.json({ count });
  }

  async alarm() {
    this.sql.exec("DELETE FROM playback WHERE retain_until <= ?", Date.now());
    const { next } = this.sql.exec("SELECT MIN(retain_until) AS next FROM playback").one();
    if (next !== null) await this.ctx.storage.setAlarm(next);
  }
}

