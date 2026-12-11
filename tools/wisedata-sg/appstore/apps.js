/* App Store page: the nested bundles are the filter, one order dialog per bundle.
   The filter lives in the URL hash (#l1, #l2, #l3) so Back and shared links work. */
(function () {
  var list = document.getElementById('aps-list');
  if (!list) return;
  var sections = [].slice.call(list.querySelectorAll('.aps-b'));
  var frames = [].slice.call(document.querySelectorAll('.aps-fr'));
  var allBtn = document.querySelector('.aps-all');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var current = 'all';

  function apply(f, scroll) {
    current = /^l[123]$/.test(f) ? f : 'all';
    list.setAttribute('data-f', current);
    sections.forEach(function (s) { s.hidden = current !== 'all' && s.dataset.b !== current; });
    frames.forEach(function (fr) {
      var on = fr.dataset.fr === current;
      fr.classList.toggle('on', on);
      fr.querySelector('.aps-frb').setAttribute('aria-pressed', String(on));
    });
    allBtn.setAttribute('aria-pressed', String(current === 'all'));
    if (scroll && current !== 'all') {
      var s = list.querySelector('[data-b="' + current + '"]');
      s && s.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
    }
  }

  function setHash() {
    var h = current === 'all' ? '' : '#' + current;
    if (location.hash !== h) history.pushState(null, '', h || location.pathname);
  }

  /* order dialog */
  var modal = document.getElementById('aps-m'), form = document.getElementById('aps-form');
  var note = document.getElementById('aps-note'), title = document.getElementById('aps-mt');
  var bundle = null, lastFocus = null;
  var LIVE = location.protocol.indexOf('http') === 0 && !/claude\.ai|claudeusercontent|anthropic|localhost|127\.0\.0\.1/.test(location.hostname);

  function openOrder(id, btn) {
    bundle = id; lastFocus = btn;
    title.textContent = btn.textContent;
    [].forEach.call(form.querySelectorAll('.aps-fs'), function (fs) { fs.hidden = fs.dataset.for !== id; });
    note.textContent = ''; note.className = 'aps-note';
    modal.hidden = false; document.body.classList.add('aps-lock');
    if (!reduce) { modal.classList.add('aps-enter'); requestAnimationFrame(function () { requestAnimationFrame(function () { modal.classList.remove('aps-enter'); }); }); }
    setTimeout(function () { form.elements.name.focus(); }, 60);
  }

  function closeOrder() {
    modal.hidden = true; document.body.classList.remove('aps-lock');
    lastFocus && lastFocus.focus();
  }

  document.addEventListener('click', function (ev) {
    var t = ev.target.closest('[data-filter],[data-buy],[data-close]');
    if (!t) return;
    if (t.hasAttribute('data-buy')) { openOrder(t.getAttribute('data-buy'), t); return; }
    if (t.hasAttribute('data-close')) { closeOrder(); return; }
    var f = t.getAttribute('data-filter');
    apply(f === current && t.classList.contains('aps-frb') ? 'all' : f, true);
    setHash();
  });

  document.addEventListener('keydown', function (ev) {
    if (modal.hidden) return;
    if (ev.key === 'Escape') { closeOrder(); return; }
    if (ev.key === 'Tab') {
      var f = [].slice.call(modal.querySelectorAll('button,input:not(.aps-hp)')).filter(function (x) { return !x.disabled && x.offsetParent; });
      if (!f.length) return;
      var a = f[0], z = f[f.length - 1];
      if (ev.shiftKey && document.activeElement === a) { ev.preventDefault(); z.focus(); }
      else if (!ev.shiftKey && document.activeElement === z) { ev.preventDefault(); a.focus(); }
    }
  });

  function say(t, ok) { note.textContent = t; note.className = 'aps-note' + (ok ? ' ok' : ''); }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var n = form.elements.name, m = form.elements.email, bad = null;
    [n, m].forEach(function (i) {
      var b = !i.value.trim() || (i.type === 'email' && !/^\S+@\S+\.\S+$/.test(i.value.trim()));
      i.style.borderColor = b ? '#E5484D' : '';
      if (b && !bad) bad = i;
    });
    if (bad) { bad.focus(); say('Please add your name and a valid work email.'); return; }
    var plan = form.querySelector('.aps-fs[data-for="' + bundle + '"] input:checked');
    var label = title.textContent + (plan ? ', ' + plan.value : '');
    var data = {
      access_key: modal.getAttribute('data-key'), subject: 'App Store order: ' + label, from_name: 'Wise Data App Store',
      name: n.value.trim(), email: m.value.trim(), replyto: m.value.trim(), Order: label,
      Company: form.elements.company.value.trim(), People: form.elements.people.value.trim(), page: location.href
    };
    if (form.elements.botcheck.checked) data.botcheck = true;
    if (!LIVE) { say('Preview: on wisedata.sg this order goes to be@wisedata.sg.'); return; }
    var btn = form.querySelector('button[type="submit"]'), txt = btn.textContent;
    btn.disabled = true; btn.textContent = 'Sending…';
    fetch('https://api.web3forms.com/submit', {
      method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data)
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok || j.success === false) throw new Error('send failed'); });
    }).then(function () {
      form.reset(); say('Thanks. We will reply from be@wisedata.sg with the order form.', true);
    }).catch(function () {
      say('We could not send this just now. Please write to be@wisedata.sg.');
    }).then(function () { btn.disabled = false; btn.textContent = txt; });
  });

  window.addEventListener('popstate', function () { apply(location.hash.slice(1), false); });
  apply(location.hash.slice(1), false);
})();
