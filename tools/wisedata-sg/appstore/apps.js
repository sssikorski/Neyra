/* App Store page: layer filter, search, detail view. State lives in the URL hash:
   #l2 (filter) or #app=office (open app), so Back and shared links work. */
(function () {
  var body = document.body, store = document.getElementById('aps-store'), grid = document.getElementById('aps-grid');
  if (!store || !grid) return;
  var cards = [].slice.call(grid.querySelectorAll('.aps-card'));
  var details = [].slice.call(document.querySelectorAll('.aps-d'));
  var filters = [].slice.call(document.querySelectorAll('.aps-f'));
  var steps = [].slice.call(document.querySelectorAll('.aps-sx'));
  var q = document.getElementById('aps-q'), empty = document.getElementById('aps-empty');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var state = { filter: 'all', query: '', app: null }, lastCard = null;

  function render() {
    var shown = 0, words = state.query.trim().toLowerCase().split(/\s+/).filter(Boolean);
    cards.forEach(function (c) {
      var okLayer = state.filter === 'all' || c.dataset.layer === state.filter;
      var okQuery = words.every(function (w) { return c.dataset.q.indexOf(w) >= 0; });
      c.hidden = !(okLayer && okQuery);
      if (!c.hidden) shown++;
    });
    empty.hidden = shown > 0;
    filters.forEach(function (f) { f.setAttribute('aria-pressed', String(f.dataset.filter === state.filter)); });
    steps.forEach(function (s) { s.classList.toggle('on', s.dataset.filter === state.filter); });
  }

  function animateIn(el) {
    if (reduce) return;
    el.classList.add('aps-enter');
    requestAnimationFrame(function () { requestAnimationFrame(function () { el.classList.remove('aps-enter'); }); });
  }

  function show(app, focus) {
    var target = app && details.filter(function (d) { return d.dataset.app === app; })[0];
    state.app = target ? app : null;
    details.forEach(function (d) { d.hidden = d !== target; });
    body.classList.toggle('aps-in', !!target);
    if (target) {
      animateIn(target);
      window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
      if (focus) target.querySelector('h2').setAttribute('tabindex', '-1'), target.querySelector('h2').focus({ preventScroll: true });
    } else {
      animateIn(store);
      if (focus && lastCard) lastCard.focus({ preventScroll: false });
    }
  }

  function writeHash() {
    var h = state.app ? '#app=' + state.app : (state.filter !== 'all' ? '#' + state.filter : '');
    if (location.hash !== h) history.pushState(null, '', h || location.pathname);
  }

  function readHash() {
    var h = location.hash.slice(1), m = /^app=([\w-]+)$/.exec(h);
    if (m) { show(m[1], false); return; }
    state.filter = /^l[123]$/.test(h) ? h : 'all';
    render();
    show(null, false);
  }

  document.addEventListener('click', function (ev) {
    var t = ev.target.closest('[data-open],[data-back],[data-filter]');
    if (!t) return;
    if (t.hasAttribute('data-open')) {
      if (t.classList.contains('aps-open')) lastCard = t;
      show(t.getAttribute('data-open'), true);
    } else if (t.hasAttribute('data-back')) {
      show(null, true);
    } else {
      state.filter = t.getAttribute('data-filter');
      if (state.filter === 'all' && q) { q.value = ''; state.query = ''; }
      render();
    }
    writeHash();
  });

  if (q) q.addEventListener('input', function () { state.query = q.value; render(); });

  document.addEventListener('keydown', function (ev) {
    if (ev.key === 'Escape' && state.app && !document.querySelector('.menu:not([hidden])')) { show(null, true); writeHash(); }
  });

  window.addEventListener('popstate', readHash);
  readHash();
})();
