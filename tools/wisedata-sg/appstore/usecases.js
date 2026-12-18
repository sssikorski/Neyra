/* Wise Store use cases: one panel at a time, arrow keys move between tabs. */
(function () {
  var tabs = [].slice.call(document.querySelectorAll('.auc-t'));
  var panels = [].slice.call(document.querySelectorAll('.auc-p'));
  if (!tabs.length) return;
  function show(i, focus) {
    tabs.forEach(function (t, n) { t.setAttribute('aria-selected', String(n === i)); t.tabIndex = n === i ? 0 : -1; });
    panels.forEach(function (p, n) { p.hidden = n !== i; });
    if (focus) tabs[i].focus();
  }
  tabs.forEach(function (t, n) {
    t.addEventListener('click', function () { show(n); });
    t.addEventListener('keydown', function (ev) {
      var d = ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowLeft' ? -1 : 0;
      if (!d) return;
      ev.preventDefault();
      show((n + d + tabs.length) % tabs.length, true);
    });
  });
})();
