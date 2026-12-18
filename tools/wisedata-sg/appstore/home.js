/* Home page: the configuration visual. Each example plays once when shown (CSS transitions keyed by --d);
   examples rotate while the visual is on screen, until a visitor picks one. Reduced motion shows the end state. */
(function () {
  var root = document.querySelector('[data-fit]');
  if (!root) return;
  var tabs = [].slice.call(root.querySelectorAll('.fit-t'));
  var panels = [].slice.call(root.querySelectorAll('.fit-ex'));
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var CYCLE_MS = 11500;
  var cur = 0, timer = null, auto = !reduce, visible = false, hover = false;

  function schedule() {
    clearTimeout(timer);
    if (auto && visible && !hover) timer = setTimeout(function () { show((cur + 1) % panels.length); }, CYCLE_MS);
  }

  function show(i) {
    cur = i;
    tabs.forEach(function (t, n) {
      t.setAttribute('aria-selected', String(n === i));
      t.tabIndex = n === i ? 0 : -1;
    });
    panels.forEach(function (p, n) { p.hidden = n !== i; p.classList.remove('play'); });
    var p = panels[i];
    void p.offsetWidth;
    requestAnimationFrame(function () { p.classList.add('play'); });
    schedule();
  }

  tabs.forEach(function (t, n) {
    t.addEventListener('click', function () { auto = false; show(n); });
    t.addEventListener('keydown', function (ev) {
      var d = ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      ev.preventDefault();
      var k = (n + d + tabs.length) % tabs.length;
      auto = false; show(k); tabs[k].focus();
    });
  });
  root.addEventListener('mouseenter', function () { hover = true; clearTimeout(timer); });
  root.addEventListener('mouseleave', function () { hover = false; schedule(); });

  if (reduce || !('IntersectionObserver' in window)) { visible = true; show(0); return; }
  var started = false;
  new IntersectionObserver(function (entries) {
    visible = entries[0].isIntersecting;
    if (visible && !started) { started = true; show(0); return; }
    if (visible) schedule(); else clearTimeout(timer);
  }, { threshold: 0.35 }).observe(root);
})();
