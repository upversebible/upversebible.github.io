(() => { const links = document.querySelectorAll('[data-edition-link]'); const sync = () => { const hash = /^#v[1-9][0-9]*$/.test(location.hash) ? location.hash : ''; links.forEach(link => { link.href = link.dataset.chapter + hash; }); }; sync(); window.addEventListener('hashchange',sync); })();
(() => {
  if (!document.querySelector('.edition-status')) return;
  const menu = document.querySelector('header .mbtn');
  const panel = menu && document.getElementById(menu.getAttribute('aria-controls'));
  if (menu && panel) {
    function toggle(open) {
      menu.setAttribute('aria-expanded', String(open));
      panel.classList.toggle('open', open);
      if (open) panel.querySelector('a')?.focus();
    }
    menu.addEventListener('click', () => toggle(menu.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
        toggle(false); menu.focus();
      }
    });
  }
  document.querySelectorAll('header .lang select, footer .foot-language select').forEach(select => {
    select.addEventListener('change', () => {
      if (/^\/[a-z]{2}\/$|^\/$/.test(select.value)) location.assign(select.value);
    });
  });
})();
