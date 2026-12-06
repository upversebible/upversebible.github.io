window.setupUpverseListeningNow = function (audio, badge) {
  const endpoint = badge?.dataset.presenceEndpoint;
  if (!endpoint || !audio || !window.crypto?.randomUUID) return;
  const id = () => crypto.randomUUID().replaceAll("-", "");
  const tab = id();
  let browser = id();
  let playing = false;
  let leaving = false;
  let sequence = 0;
  let latest = 0;
  try {
    const key = "upverse-listening-now";
    const day = Math.floor(Date.now() / 86_400_000);
    const saved = JSON.parse(localStorage.getItem(key));
    if (saved?.day === day && /^[a-f0-9]{32}$/.test(saved.browser)) browser = saved.browser;
    else localStorage.setItem(key, JSON.stringify({ day, browser }));
  } catch {
    // Playback and tab expiry still work when browser storage is unavailable.
  }

  function send(next, keepalive = false) {
    const current = ++latest;
    const update = typeof next === "boolean";
    const body = update ? JSON.stringify({ browser, tab, playing: next, sequence: ++sequence }) : undefined;
    fetch(endpoint, { method: update ? "POST" : "GET", body, keepalive, cache: "no-store" })
      .then(response => {
        if (!response.ok) throw new Error("Count unavailable");
        return response.json();
      })
      .then(({ count }) => {
        if (current !== latest || leaving) return;
        if (!Number.isSafeInteger(count) || count < 0) throw new Error("Invalid count");
        // Never show "0 listening now": if this tab is playing, it counts as at least one listener.
        const shown = playing ? Math.max(count, 1) : count;
        if (shown < 1) { badge.hidden = true; return; }
        badge.textContent = `${shown.toLocaleString()} listening now`;
        badge.hidden = false;
      })
      .catch(() => { if (current === latest) badge.hidden = true; });
  }

  function start() {
    if (playing || leaving) return;
    playing = true;
    send(true);
  }
  function stop(keepalive = false) {
    if (!playing) return;
    playing = false;
    send(false, keepalive);
  }

  audio.addEventListener("playing", start);
  for (const event of ["pause", "ended", "waiting", "error", "emptied"]) {
    audio.addEventListener(event, () => stop());
  }
  window.addEventListener("pagehide", () => {
    leaving = true;
    stop(true);
  });
  window.addEventListener("pageshow", () => {
    if (!leaving) return;
    leaving = false;
    if (!audio.paused && audio.readyState >= 3) start();
    else send();
  });
  setInterval(() => {
    if (!leaving) send(playing ? true : undefined);
  }, 30_000);
  if (!audio.paused && audio.readyState >= 3) start();
  else send();
};

