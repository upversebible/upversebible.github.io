/* Continue listening (UpVerse, Dec 8 2026).
   Chapter pages: remembers where you stopped the chapter audio (per chapter, both Bibles) and offers
   "Resume at 2:14 · verse 16" next time. Home / Bible / Audio Bible pages: a "Continue listening" card.
   Everything stays in this browser (localStorage); nothing is sent anywhere. */
(function () {
  'use strict';
  var POS = 'upv_pos', LAST = 'upv_listen', KEEP = 60, MIN = 8, END_GAP = 12;
  function get(k, d) { try { var v = JSON.parse(localStorage.getItem(k) || 'null'); return v == null ? d : v; } catch (e) { return d; } }
  function put(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  function fmt(t) { t = Math.max(0, Math.floor(t || 0)); var m = Math.floor(t / 60), s = t % 60; return m + ':' + (s < 10 ? '0' : '') + s; }
  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  var css = el('style');
  css.textContent =
    '.upv-resume{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:10px 0 0}' +
    '.upv-resume button{min-height:44px;padding:0 18px;border-radius:999px;font:600 15px Inter,system-ui,sans-serif;cursor:pointer;border:1px solid var(--line);background:var(--bg2);color:var(--text)}' +
    '.upv-resume .go{background:var(--btn);color:var(--btnText);border-color:transparent}' +
    '.upv-resume small{color:var(--muted);font:500 13px Inter,system-ui,sans-serif}' +
    '.upv-cl{display:flex;align-items:center;gap:14px;padding:14px 16px;margin:12px 0;border:1px solid var(--line);border-radius:16px;background:var(--card);color:var(--text);text-decoration:none}' +
    '.upv-cl:hover{border-color:var(--accent)}' +
    '.upv-cl .ic{flex:none;width:40px;height:40px;border-radius:50%;display:grid;place-items:center;background:var(--btn);color:var(--btnText)}' +
    '.upv-cl small{display:block;color:var(--muted);font:600 12px Inter,system-ui,sans-serif;letter-spacing:.04em;text-transform:uppercase}' +
    '.upv-cl strong{display:block;font:700 17px Inter,system-ui,sans-serif}' +
    '.upv-cl .bar{display:block;height:4px;border-radius:4px;background:var(--line);margin-top:6px;overflow:hidden;max-width:260px}' +
    '.upv-cl .bar i{display:block;height:100%;background:var(--accent)}';
  document.head.appendChild(css);

  // ---------- chapter pages ----------
  var a = document.getElementById('chap-audio'), box = document.querySelector('.vs');
  if (a && box) {
    var path = location.pathname, ed = /^\/bsb\//.test(path) ? 'BSB' : 'KJV';
    var ref = box.getAttribute('data-ref') || document.title.split(':')[0];
    var verses = [].slice.call(box.querySelectorAll('p[data-t]'));
    var verseAt = function (t) { var v = null; verses.forEach(function (p) { if (parseFloat(p.dataset.t) <= t + 0.05) v = p; }); return v ? v.id.replace('v', '') : ''; };
    var lastSave = 0;
    var save = function (force) {
      var t = a.currentTime || 0, d = a.duration || 0, now = Date.now();
      if (!force && now - lastSave < 4000) return;
      lastSave = now;
      var pos = get(POS, {});
      if (t < MIN || (d && t > d - END_GAP)) { delete pos[path]; }
      else { pos[path] = {t: Math.round(t), d: Math.round(d), at: now}; }
      var keys = Object.keys(pos).sort(function (x, y) { return pos[y].at - pos[x].at; });
      keys.slice(KEEP).forEach(function (k) { delete pos[k]; });
      put(POS, pos);
      if (pos[path]) put(LAST, {u: path, r: ref, ed: ed, t: Math.round(t), d: Math.round(d), v: verseAt(t), at: now});
      else { var L = get(LAST, null); if (L && L.u === path) { try { localStorage.removeItem(LAST); } catch (e) {} } }
    };
    a.addEventListener('timeupdate', function () { if (!a.paused) save(false); });
    a.addEventListener('pause', function () { save(true); });
    a.addEventListener('ended', function () { var pos = get(POS, {}); delete pos[path]; put(POS, pos); var L = get(LAST, null); if (L && L.u === path) { try { localStorage.removeItem(LAST); } catch (e) {} } });
    addEventListener('pagehide', function () { if (a.currentTime) save(true); });

    var saved = get(POS, {})[path];
    if (saved && saved.t >= MIN) {
      var bar = el('div', 'upv-resume'), v = verseAt(saved.t);
      var go = el('button', 'go', '▶ Resume at ' + fmt(saved.t) + (v ? ' · verse ' + v : ''));
      var over = el('button', '', 'Start from the beginning');
      go.type = over.type = 'button';
      var seekTo = function (t) {
        var doSeek = function () { try { a.currentTime = t; } catch (e) {} a.play().catch(function () {}); };
        if (a.readyState >= 1) doSeek(); else { a.preload = 'metadata'; a.addEventListener('loadedmetadata', doSeek, {once: true}); a.load(); }
        bar.remove();
      };
      go.addEventListener('click', function () { seekTo(saved.t); });
      over.addEventListener('click', function () { seekTo(0); });
      bar.appendChild(go); bar.appendChild(over);
      var player = a.closest('.player') || a.parentNode;
      player.appendChild(bar);
      a.addEventListener('play', function () { if (bar.parentNode && a.currentTime > 1) bar.remove(); });
      // Arrived from a "Continue listening" card: line the audio up at the saved spot (pressing play resumes there).
      if (/[?&]resume=1/.test(location.search)) {
        a.preload = 'metadata';
        a.addEventListener('loadedmetadata', function () { if (a.currentTime < 1) { try { a.currentTime = saved.t; } catch (e) {} } }, {once: true});
        a.load();
        history.replaceState(null, '', path + location.hash);
      }
    }
  }

  // ---------- "Continue listening" card (home, Bible, Audio Bible) ----------
  var slot = document.querySelector('[data-continue-listening]');
  if (slot) {
    var L = get(LAST, null);
    if (L && L.u && L.t >= MIN && Date.now() - L.at < 60 * 864e5) {
      var card = el('a', 'upv-cl'); card.href = L.u + '?resume=1';
      var ic = el('span', 'ic', '▶');
      var txt = el('span');
      txt.appendChild(el('small', '', 'Continue listening'));
      txt.appendChild(el('strong', '', L.r + (L.v ? ':' + L.v : '') + ' · ' + L.ed));
      txt.appendChild(el('span', 'muted', 'Pick up at ' + fmt(L.t) + (L.d ? ' of ' + fmt(L.d) : '')));
      if (L.d) { var b2 = el('span', 'bar'), fill = el('i'); fill.style.width = Math.min(100, Math.round(100 * L.t / L.d)) + '%'; b2.appendChild(fill); txt.appendChild(b2); }
      card.appendChild(ic); card.appendChild(txt);
      slot.appendChild(card); slot.hidden = false;
    }
  }
})();

/* UpVerse web referral helper */
/* Normalize explicit ChatGPT web referrals for the existing App Store link handler.
   Never infer direct app downloads, ad clicks, prompts or conversions from a page view. */
(function () {
  if (window.upvSourceReady) return;
  window.upvSourceReady = true;
  try {
    if (location.hash === '#no-analytics' || localStorage.getItem('upv_internal') === '1') return;
    var utm = new URLSearchParams(location.search);
    var src = (utm.get('utm_source') || '').toLowerCase();
    var ref = document.referrer ? new URL(document.referrer).hostname.toLowerCase() : '';
    var explicit = /^(?:www\.)?(?:chatgpt\.com|chat\.openai\.com|chatgpt)$/.test(src);
    var linked = !src && /^(?:www\.)?(?:chatgpt\.com|chat\.openai\.com)$/.test(ref);
    if (!explicit && !linked) return;
    var medium = (utm.get('utm_medium') || '').toLowerCase();
    var paid = /^(cpc|paid|cpm|paid_search|paid_social)$/.test(medium);
    sessionStorage.setItem('upv_utm', JSON.stringify({s:'chatgpt',c:paid?'paid-web':'web'}));
  } catch (_) { /* Storage is optional. */ }
})();
