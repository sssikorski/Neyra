/* Wise Store page: layer tabs (#l2, #l3 in the URL hash), the Wise Office plan picker, the app sheet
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
  var defTitle = title.textContent, lastFocus = null, suggested = '';
  var LIVE = location.protocol.indexOf('http') === 0 && !/claude\.ai|claudeusercontent|anthropic|localhost|127\.0\.0\.1/.test(location.hostname);

  function openOrder(btn, opts) {
    opts = opts || {};
    lastFocus = sheet.hidden ? btn : sheetFrom;
    closeSheet(true);
    title.textContent = opts.title || defTitle;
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
    if (t.hasAttribute('data-buy')) { openOrder(t, { plan: t.getAttribute('data-plan') || plan }); return; }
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
    var label = 'Wise Office' + (p ? ' ' + p.value : '');
    var data = {
      access_key: modal.getAttribute('data-key'), subject: 'Wise Store order: ' + label, from_name: 'Wise Store',
      name: n.value.trim(), email: m.value.trim(), replyto: m.value.trim(), Order: label,
      Company: form.elements.company.value.trim(), People: form.elements.people.value.trim(),
      'About the office': form.elements.usecase.value.trim(), 'Suggested setup': suggested, page: location.href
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

  window.apsOrder = openOrder;
  window.apsPlan = pickPlan;
  window.addEventListener('popstate', function () { apply(location.hash.slice(1), false); });
  apply(location.hash.slice(1), false);
})();

/* Use-case advisor: reads the description, matches it against the rules in #aps-adv and suggests a Wise Office
   plan and the apps to start with. Runs in the browser; nothing is sent until the visitor asks for the offer. */
(function () {
  var cfgEl = document.getElementById('aps-adv'), ta = document.getElementById('aps-uc');
  if (!cfgEl || !ta) return;
  var cfg = JSON.parse(cfgEl.textContent);
  var res = document.getElementById('aps-res'), hint = document.getElementById('aps-hint');
  var note = document.getElementById('aps-advn'), ppl = document.getElementById('aps-ppl');

  document.addEventListener('click', function (ev) {
    var c = ev.target.closest('[data-prompt]');
    if (!c) return;
    var add = c.getAttribute('data-prompt'), v = ta.value;
    ta.value = v + (v && !/\n$/.test(v) ? '\n' : '') + add;
    ta.focus(); ta.setSelectionRange(ta.value.length, ta.value.length);
  });

  function people(text) {
    var n = parseInt((ppl.value || '').replace(/\D/g, ''), 10);
    if (n) return n;
    var m = /(\d{1,6})\s*(?:\+\s*)?(?:people|persons?|employees|staff|users|seats|lawyers|doctors|accountants|человек|сотрудник|людей|чел)/i.exec(text);
    return m ? parseInt(m[1], 10) : 0;
  }

  function el(tag, cls, text) { var x = document.createElement(tag); if (cls) x.className = cls; if (text != null) x.textContent = text; return x; }

  function appIcon(name) {
    var id = cfg.apps[name], src = id && document.querySelector('.aps-grid .aps-app[data-app="' + id + '"]');
    if (!src) return null;
    var li = el('li'); li.appendChild(src.cloneNode(true)); return li;
  }

  function priceOf(p) {
    var x = document.querySelector('.aps-pr[data-plan="' + p + '"] .aps-pp');
    return x ? x.cloneNode(true) : null;
  }

  function suggest() {
    var text = ta.value.trim();
    if (text.length < 30) {
      hint.textContent = 'Add a little more: what your office does, the routine work, what costs the most and what hurts.';
      hint.classList.add('warn'); ta.focus(); return;
    }
    hint.classList.remove('warn');
    var low = text.toLowerCase(), hits = [];
    cfg.rules.forEach(function (r) {
      var m = low.match(new RegExp(r.re, 'g'));
      if (m) hits.push({ r: r, n: m.length });
    });
    hits.sort(function (a, b) { return b.n - a.n; });
    var n = people(text), sov = new RegExp(cfg.sovereign).test(low);
    var infra = hits.some(function (h) { return h.r.plan === 'Enterprise'; });
    var plan = sov || n > 500 ? 'Sovereign' : infra || n > 100 ? 'Enterprise' : !n || n <= 25 ? 'Team' : 'Business';

    var apps = [];
    hits.forEach(function (h) { h.r.products.forEach(function (p) { if (apps.indexOf(p) < 0) apps.push(p); }); });
    if (!apps.length) apps = ['Wise Agents', 'Wise Drive', 'Wise Docs'];
    apps = apps.slice(0, 6);

    var label = 'Wise Office ' + plan;
    res.textContent = '';
    var head = el('div', 'aps-rh'), left = el('div');
    left.appendChild(el('span', 'aps-k', 'Suggested setup'));
    left.appendChild(el('h3', null, label));
    var why = n ? n + ' people' : 'team size not given';
    left.appendChild(el('p', 'aps-rwhy', 'Based on your description (' + why + (sov ? ', a regulated or public-sector setting' : '') + ').'));
    head.appendChild(left);
    var pr = priceOf(plan); if (pr) head.appendChild(pr);
    res.appendChild(head);

    if (hits.length) {
      var heard = el('div', 'aps-heard');
      heard.appendChild(el('span', 'aps-k', 'What we heard'));
      var row = el('div', 'aps-tags');
      hits.slice(0, 6).forEach(function (h) { row.appendChild(el('span', 'aps-tag', h.r.label)); });
      heard.appendChild(row); res.appendChild(heard);
    }

    res.appendChild(el('span', 'aps-k aps-rk', 'Apps for you'));
    var ul = el('ul', 'aps-rapps');
    apps.forEach(function (p) { var c = appIcon(p); if (c) ul.appendChild(c); });
    res.appendChild(ul);

    var starts = hits.slice(0, 3).map(function (h) { return h.r.start; });
    if (starts.length) {
      res.appendChild(el('span', 'aps-k aps-rk', 'Where to start'));
      var ol = el('ol', 'aps-start');
      starts.forEach(function (s) { ol.appendChild(el('li', null, s)); });
      res.appendChild(ol);
    }

    var act = el('div', 'aps-ract');
    var get = el('button', 'btn btn-primary', 'Get this offer'); get.type = 'button';
    var summary = label + '. Apps: ' + apps.join(', ') + '.';
    get.addEventListener('click', function () {
      window.apsPlan && window.apsPlan(plan);
      window.apsOrder && window.apsOrder(get, { plan: plan, title: 'Your Wise Office offer', usecase: text, people: n ? String(n) : '', summary: summary });
    });
    act.appendChild(get);
    res.appendChild(act);

    res.hidden = false; note.hidden = false;
    res.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  document.getElementById('aps-go').addEventListener('click', suggest);
  ta.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' && (ev.metaKey || ev.ctrlKey)) { ev.preventDefault(); suggest(); } });
})();
