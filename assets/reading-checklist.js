/* One anonymous checklist per plan in this browser. Never transmit reading history. */
(function () {
  'use strict';
  const panel = document.querySelector('[data-tracker]');
  if (!panel) return;
  const rows = Array.from(document.querySelectorAll('main li')).filter(row => row.querySelector('a[data-plan]'));
  if (rows.length !== Number(panel.dataset.days)) return;
  const key = 'upv_read_v1_' + panel.dataset.tracker;
  let saved = true, state = {done: [], version:'bsb'};
  try {
    const old = JSON.parse(localStorage.getItem(key) || 'null');
    if (old && Array.isArray(old.done)) state = old;
    localStorage.setItem(key, JSON.stringify(state));
  } catch (_) { saved = false; }
  const done = new Set(state.done.filter(n => Number.isInteger(n) && n >= 0 && n < rows.length));
  const get = id => document.getElementById(id);
  const version = get('plan-version');
  const notice = get('uv-storage');
  const meter = get('uv-progress'), status = get('uv-count'), go = get('uv-next');
  const inputs = rows.map((row,i) => {
    const input = document.createElement('input');
    input.type = 'checkbox';
    input.checked = done.has(i);
    input.setAttribute('aria-label','Day ' + (i+1) + ' completed');
    row.id = 'reading-' + (i+1);
    row.classList.add('uv-reading');
    row.prepend(input);
    input.addEventListener('change', () => {
      if (input.checked) done.add(i); else done.delete(i);
      save();
      update();
    });
    return input;
  });
  function save() {
    try {
      localStorage.setItem(key, JSON.stringify({done:Array.from(done),version:version.value}));
      saved = true;
    } catch (_) { saved = false; }
  }
  function update() {
    const next = inputs.findIndex(input => !input.checked);
    meter.max = rows.length;
    meter.value = done.size;
    status.textContent = done.size + ' of ' + rows.length + ' days complete' + (next < 0 ? ' · Plan finished' : '');
    go.hidden = next < 0;
    if (next >= 0) go.textContent = 'Continue with day ' + (next+1);
    notice.textContent = saved ? 'Your checks and Bible choice stay in this browser. Uncheck any day to undo.' : 'Browser storage is unavailable. Your changes will only last on this page.';
  }
  function translate() {
    document.querySelectorAll('a[data-plan],a[data-start-chapter]').forEach(a => {
      a.pathname = a.pathname.replace(/^\/(bsb|bible)\//,'/' + version.value + '/');
    });
  }
  function reveal(i) {
    if (!rows[i]) return;
    const group = rows[i].closest('details');
    if (group) group.open = true;
    inputs[i].focus({preventScroll:true});
    rows[i].scrollIntoView({block:'center'});
  }
  go.addEventListener('click', () => reveal(inputs.findIndex(input => !input.checked)));
  version.value = state.version === 'bible' ? 'bible' : 'bsb';
  window.addEventListener('pageshow', () => {
    inputs.forEach((input,i) => { input.checked = done.has(i); });
    translate(); update();
  });
  version.addEventListener('change', () => { translate(); save(); update(); });
  translate();
  update();
  panel.hidden = false;
  const match = /^#reading-(\d+)$/.exec(location.hash);
  if (match) reveal(Number(match[1])-1);
})();
