/* Wise Store page: tabs (#l2, #l3 in the URL hash), the Wise Office plan picker, the app sheet
   (an App Store style card opened from a home-screen icon) and the order dialog. */
(function () {
  var list = document.getElementById('aps-list');
  if (!list) return;
  var layers = [].slice.call(list.querySelectorAll('.aps-lay'));
  var tabs = [].slice.call(document.querySelectorAll('.aps-tab'));
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var current = 'all', plan = 'Business';

  function apply(f, scroll) {
    current = /^l[23]$/.test(f) ? f : 'all';
    list.setAttribute('data-f', current);
    layers.forEach(function (s) { s.hidden = current !== 'all' && s.dataset.layer !== current; });
    tabs.forEach(function (t) { t.setAttribute('aria-pressed', String(t.dataset.filter === current)); });
    if (scroll) document.querySelector('.aps-tabs').scrollIntoView({ behavior: reduce ? 'auto' : 'smooth', block: 'start' });
  }

  function setHash() {
    var h = current === 'all' ? '' : '#' + current;
    if (location.hash !== h) history.pushState(null, '', h || location.pathname);
  }

  function pickPlan(p) {
    plan = p;
    [].forEach.call(document.querySelectorAll('.aps-seg-b'), function (b) { b.setAttribute('aria-pressed', String(b.dataset.plan === p)); });
    [].forEach.call(document.querySelectorAll('.aps-pr'), function (x) { x.hidden = x.dataset.plan !== p; });
  }

  function lock(on) { document.body.classList.toggle('aps-lock', on); }
  function enter(m, box) {
    if (reduce) return;
    m.classList.add('aps-enter');
    requestAnimationFrame(function () { requestAnimationFrame(function () { m.classList.remove('aps-enter'); }); });
  }

  /* app sheet */
  var sheet = document.getElementById('aps-s'), sbody = document.getElementById('aps-sb'), sheetFrom = null;
  function openSheet(id, btn) {
    var src = document.querySelector('#aps-dets .aps-det[data-app="' + id + '"]');
    if (!src) return;
    sheetFrom = btn;
    sbody.textContent = '';
    var c = src.cloneNode(true), h = c.querySelector('.aps-st');
    if (h) h.id = 'aps-st';
    sbody.appendChild(c);
    sheet.hidden = false; lock(true); enter(sheet);
    sheet.querySelector('.aps-sheet').scrollTop = 0;
    setTimeout(function () { var g = sheet.querySelector('.aps-get'); g && g.focus(); }, 60);
  }
  function closeSheet(keepLock) {
    if (sheet.hidden) return;
    sheet.hidden = true;
    if (!keepLock) { lock(false); sheetFrom && sheetFrom.focus(); }
  }

  /* order dialog */
  var modal = document.getElementById('aps-m'), form = document.getElementById('aps-form');
  var note = document.getElementById('aps-note'), title = document.getElementById('aps-mt');
  var defTitle = title.textContent, lastFocus = null, suggested = '', notify = '';
  var mark = document.getElementById('aps-mk'), send = document.getElementById('aps-send'), plans = form.querySelector('.aps-fs');
  var LIVE = location.protocol.indexOf('http') === 0 && !/claude\.ai|claudeusercontent|anthropic|localhost|127\.0\.0\.1/.test(location.hostname);

  function openOrder(btn, opts) {
    opts = opts || {};
    lastFocus = sheet.hidden ? btn : sheetFrom;
    closeSheet(true);
    notify = opts.notify || '';
    title.textContent = notify ? notify + ': tell me when it opens' : (opts.title || defTitle);
    mark.textContent = notify ? 'Waitlist' : 'Order';
    send.textContent = notify ? 'Notify me' : 'Send order';
    plans.hidden = !!notify;
    var r = form.querySelector('input[name="plan"][value="' + (opts.plan || plan) + '"]');
    if (r) r.checked = true;
    if (opts.usecase) form.elements.usecase.value = opts.usecase;
    if (opts.people) form.elements.people.value = opts.people;
    suggested = opts.summary || '';
    note.textContent = ''; note.className = 'aps-note';
    modal.hidden = false; lock(true); enter(modal);
    setTimeout(function () { form.elements.name.focus(); }, 60);
  }
  function closeOrder() {
    modal.hidden = true; lock(false);
    lastFocus && lastFocus.focus();
  }

  document.addEventListener('click', function (ev) {
    var t = ev.target.closest('[data-filter],[data-buy],[data-close],[data-sclose],.aps-app,.aps-seg-b,[data-waitlist]');
    if (!t) return;
    if (t.hasAttribute('data-waitlist')) { closeSheet(true); lock(false); return; }
    if (t.classList.contains('aps-seg-b')) { pickPlan(t.dataset.plan); return; }
    if (t.hasAttribute('data-buy')) { openOrder(t, { plan: t.getAttribute('data-plan') || plan, notify: t.getAttribute('data-notify') }); return; }
    if (t.hasAttribute('data-close')) { closeOrder(); return; }
    if (t.hasAttribute('data-sclose')) { closeSheet(); return; }
    if (t.classList.contains('aps-app')) { openSheet(t.getAttribute('data-app'), t); return; }
    apply(t.getAttribute('data-filter'), false);
    setHash();
  });

  function trap(ev, box) {
    var f = [].slice.call(box.querySelectorAll('button,input:not(.aps-hp),textarea,a[href]')).filter(function (x) { return !x.disabled && x.offsetParent; });
    if (!f.length) return;
    var a = f[0], z = f[f.length - 1];
    if (ev.shiftKey && document.activeElement === a) { ev.preventDefault(); z.focus(); }
    else if (!ev.shiftKey && document.activeElement === z) { ev.preventDefault(); a.focus(); }
  }
  document.addEventListener('keydown', function (ev) {
    var box = !modal.hidden ? modal : !sheet.hidden ? sheet : null;
    if (!box) return;
    if (ev.key === 'Escape') { box === modal ? closeOrder() : closeSheet(); return; }
    if (ev.key === 'Tab') trap(ev, box);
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
    var p = form.querySelector('input[name="plan"]:checked');
    var label = notify ? notify + ' waitlist' : 'Wise Office' + (p ? ' ' + p.value : '');
    var data = {
      access_key: modal.getAttribute('data-key'), subject: (notify ? 'Wise Store: ' : 'Wise Store order: ') + label, from_name: 'Wise Store',
      name: n.value.trim(), email: m.value.trim(), replyto: m.value.trim(), Order: label,
      Company: form.elements.company.value.trim(), People: form.elements.people.value.trim(),
      'About the office': form.elements.usecase.value.trim(), 'Suggested setup': suggested, page: location.href
    };
    if (form.elements.botcheck.checked) data.botcheck = true;
    if (!LIVE) { say('Preview: on wisedata.sg this order goes to be@wisedata.sg.'); return; }
    var btn = send, txt = btn.textContent;
    btn.disabled = true; btn.textContent = 'Sending…';
    fetch('https://api.web3forms.com/submit', {
      method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data)
    }).then(function (r) {
      return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok || j.success === false) throw new Error('send failed'); });
    }).then(function () {
      form.reset(); say(notify ? 'Thanks. We will write once, when it opens.' : 'Thanks. We will reply from be@wisedata.sg with the order form.', true);
    }).catch(function () {
      say('We could not send this just now. Please write to be@wisedata.sg.');
    }).then(function () { btn.disabled = false; btn.textContent = txt; });
  });

  window.apsOrder = openOrder;
  window.addEventListener('popstate', function () { apply(location.hash.slice(1), false); });
  apply(location.hash.slice(1), false);
})();
