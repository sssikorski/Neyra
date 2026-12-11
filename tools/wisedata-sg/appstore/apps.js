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
  var bundle = null, lastFocus = null, suggested = '';
  var LIVE = location.protocol.indexOf('http') === 0 && !/claude\.ai|claudeusercontent|anthropic|localhost|127\.0\.0\.1/.test(location.hostname);

  function openOrder(id, btn, opts) {
    opts = opts || {};
    bundle = id; lastFocus = btn;
    title.textContent = opts.title || btn.textContent;
    [].forEach.call(form.querySelectorAll('.aps-fs'), function (fs) { fs.hidden = fs.dataset.for !== id; });
    if (opts.plan) {
      var r = form.querySelector('.aps-fs[data-for="' + id + '"] input[value="' + opts.plan + '"]');
      if (r) r.checked = true;
    }
    form.elements.usecase.value = opts.usecase || form.elements.usecase.value;
    form.elements.people.value = opts.people || form.elements.people.value;
    suggested = opts.summary || '';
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
      var f = [].slice.call(modal.querySelectorAll('button,input:not(.aps-hp),textarea')).filter(function (x) { return !x.disabled && x.offsetParent; });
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
  window.apsFilter = function (f) { apply(f, true); setHash(); };
  window.addEventListener('popstate', function () { apply(location.hash.slice(1), false); });
  apply(location.hash.slice(1), false);
})();

/* Use-case advisor: reads the description, matches it against the rules in #aps-adv and suggests a bundle,
   a plan and the products to start with. Runs in the browser; nothing is sent until the visitor asks for the offer. */
(function () {
  var cfgEl = document.getElementById('aps-adv'), ta = document.getElementById('aps-uc');
  if (!cfgEl || !ta) return;
  var cfg = JSON.parse(cfgEl.textContent);
  var res = document.getElementById('aps-res'), hint = document.getElementById('aps-hint');
  var note = document.getElementById('aps-advn'), ppl = document.getElementById('aps-ppl');
  var RANK = { l3: 0, l2: 1, l1: 2 };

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

  function productCard(name) {
    var src = [].slice.call(document.querySelectorAll('.aps-grp:not(.aps-inh) .aps-p')).filter(function (p) { return p.querySelector('b').textContent === name; })[0];
    return src ? src.cloneNode(true) : null;
  }

  function priceOf(bundle, plan) {
    var li = [].slice.call(document.querySelectorAll('[data-b="' + bundle + '"] .aps-plans li')).filter(function (l) { return l.querySelector('.aps-pn').textContent === plan; })[0];
    return li ? li.querySelector('.aps-pp').cloneNode(true) : null;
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
    var bundle = 'l2';
    hits.forEach(function (h) { if (h.r.min && RANK[h.r.min] > RANK[bundle]) bundle = h.r.min; });
    if (n > 100 || sov) bundle = 'l1';
    var plan;
    if (bundle === 'l1') plan = (sov || n > 500) ? 'Sovereign' : 'Enterprise';
    else plan = n && n <= 25 ? 'Team' : 'Business';
    if (bundle === 'l2' && !n) plan = 'Team';

    var products = [];
    hits.forEach(function (h) { h.r.products.forEach(function (p) { if (products.indexOf(p) < 0) products.push(p); }); });
    if (!products.length) products = ['Wise Agents', 'Wise Drive', 'Wise Docs'];
    products = products.slice(0, 6);

    var B = cfg.bundles[bundle], label = B.name + ', ' + plan;
    res.textContent = '';
    var head = el('div', 'aps-rh');
    var left = el('div');
    left.appendChild(el('span', 'aps-k', 'Suggested setup'));
    left.appendChild(el('h3', null, label));
    var why = n ? n + ' people' : 'team size not given';
    left.appendChild(el('p', 'aps-rwhy', 'Based on your description (' + why + (sov ? ', a regulated or public-sector setting' : '') + ').'));
    head.appendChild(left);
    var pr = priceOf(bundle, plan); if (pr) head.appendChild(pr);
    res.appendChild(head);

    if (hits.length) {
      var heard = el('div', 'aps-heard');
      heard.appendChild(el('span', 'aps-k', 'What we heard'));
      var row = el('div', 'aps-tags');
      hits.slice(0, 6).forEach(function (h) { row.appendChild(el('span', 'aps-tag', h.r.label)); });
      heard.appendChild(row); res.appendChild(heard);
    }

    res.appendChild(el('span', 'aps-k aps-rk', 'Products for you'));
    var ul = el('ul', 'aps-ps');
    products.forEach(function (p) { var c = productCard(p); if (c) ul.appendChild(c); });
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
    var see = el('button', 'btn btn-ghost', 'See everything in ' + B.name); see.type = 'button';
    var summary = label + '. Products: ' + products.join(', ') + '.';
    get.addEventListener('click', function () {
      window.apsOrder && window.apsOrder(bundle, get, { plan: plan, title: 'Your ' + B.name + ' offer', usecase: text, people: n ? String(n) : '', summary: summary });
    });
    see.addEventListener('click', function () { window.apsFilter && window.apsFilter(bundle); });
    act.appendChild(get); act.appendChild(see);
    res.appendChild(act);

    res.hidden = false; note.hidden = false;
    res.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
  }

  document.getElementById('aps-go').addEventListener('click', suggest);
  ta.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' && (ev.metaKey || ev.ctrlKey)) { ev.preventDefault(); suggest(); } });
})();
