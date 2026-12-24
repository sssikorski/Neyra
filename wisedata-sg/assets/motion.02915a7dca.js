/* Shared motion for wisedata.sg. Source: tools/wisedata-sg/motion/motion.js. Without this script every page is complete and still. */
(function () {
  'use strict';
  var root = document.documentElement;
  var still = matchMedia('(prefers-reduced-motion:reduce)').matches || !('IntersectionObserver' in window);
  var all = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  // contents list on company pages: mark the section being read
  var toc = all('.mo-co .toc a[href^="#"]');
  if (toc.length && 'IntersectionObserver' in window) {
    var seen = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        toc.forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id); });
      });
    }, { rootMargin: '-18% 0px -70% 0px' });
    toc.forEach(function (a) {
      var t = document.getElementById(a.getAttribute('href').slice(1));
      if (t) seen.observe(t);
    });
    toc[0].classList.add('on');
  }

  // light on card borders, mouse only
  if (matchMedia('(hover:hover) and (pointer:fine)').matches) {
    var CARDS = '.hm-card,.hm-sec,.wo-ap,.wo-app,.uc,.edc,.we-card,.wz-card,.wo-card,.gs li,.gl2>*,.caps>div,.aps-card,.apps a';
    var lit = null;
    document.addEventListener('pointermove', function (e) {
      var c = e.target.closest && e.target.closest(CARDS);
      if (lit && lit !== c) { lit.classList.remove('mo-lit'); lit = null; }
      if (!c) return;
      if (!c.moSp) {
        if (getComputedStyle(c).position === 'static') c.style.position = 'relative';
        c.moSp = document.createElement('i');
        c.moSp.className = 'mo-sp';
        c.moSp.setAttribute('aria-hidden', 'true');
        c.appendChild(c.moSp);
      }
      var b = c.getBoundingClientRect();
      c.moSp.style.setProperty('--mx', e.clientX - b.left + 'px');
      c.moSp.style.setProperty('--my', e.clientY - b.top + 'px');
      if (lit !== c) { lit = c; c.classList.add('mo-lit'); }
    }, { passive: true });
  }

  weave(document.querySelector('.mo-weave canvas'));
  if (still) return;
  root.classList.add('mo');

  // scenes run only while on screen
  var live = new IntersectionObserver(function (es) {
    es.forEach(function (e) { e.target.classList.toggle('live', e.isIntersecting); });
  }, { rootMargin: '80px' });
  all('.ms').forEach(function (s) { live.observe(s); });

  // headings, text and grids rise in once; whatever is already on screen stays put
  var show = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      e.target.classList.add('mo-in');
      e.target.classList.remove('mo-line');
      show.unobserve(e.target);
    });
  }, { rootMargin: '99999px 0px -7% 0px' });
  var fold = innerHeight;
  function rise(el, delay) {
    if (el.getBoundingClientRect().top < fold || el.closest('.dc-rv') || el.classList.contains('dc-rv')) return;
    el.classList.add('mo-r');
    if (delay) el.style.setProperty('--dl', delay + 's');
    show.observe(el);
  }
  all('.band>.wrap').forEach(function (w) {
    Array.prototype.forEach.call(w.children, function (c, i) {
      if (c.matches('h2')) rise(c, 0);
      else if (c.matches('.lede')) rise(c, .12);
      else if (c.matches('.mo-bd')) return;
      else if (c.children.length && c.querySelector('.dc-rv')) return;
      else rise(c, Math.min(i, 4) * .05);
    });
  });
  all('.bt').forEach(function (b) {
    if (b.getBoundingClientRect().top < fold) return;
    b.classList.add('mo-line');
    show.observe(b);
  });
  all('.mo-co main section,.aps-main section,.wz>*').forEach(function (s) { if (!s.closest('.mo-r') && !s.matches('dialog')) rise(s, 0); });
  all('.wz-card').forEach(function (s, i) { if (!s.closest('.mo-r')) rise(s, i * .08); });

  // security section: the picture follows the paragraph
  var pic = document.querySelector('.mo-bd'), steps = all('#h-ctrl .hm-stat');
  if (pic && steps.length) {
    var wide = matchMedia('(min-width:1000px)'), k = 0;
    var set = function (i) {
      k = i;
      pic.dataset.s = i;
      steps.forEach(function (s, n) { s.classList.toggle('mo-cur', n === i); });
    };
    set(0);
    var mid = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting && wide.matches) set(steps.indexOf(e.target)); });
    }, { rootMargin: '-48% 0px -48% 0px' });
    steps.forEach(function (s) { mid.observe(s); });
    setInterval(function () { if (!wide.matches && pic.firstElementChild.classList.contains('live')) set((k + 1) % steps.length); }, 5200);
  }

  // two strands (classical and post-quantum) that join into one, over a lattice
  function weave(cv) {
    if (!cv) return;
    var ctx = cv.getContext('2d'), W = 0, H = 0, on = false, raf = 0;
    var LILAC = '184,201,255', BLUE = '74,109,255';
    function size() {
      var q = Math.min(devicePixelRatio || 1, 2);
      W = cv.clientWidth; H = cv.clientHeight;
      cv.width = W * q; cv.height = H * q;
      ctx.setTransform(q, 0, 0, q, 0, 0);
    }
    function strandY(x, t, side) {
      var u = x / W, join = 1 / (1 + Math.exp(-(u - .5) * 13));
      var apart = side * H * .27 + Math.sin(u * 7 + t * .7 + side) * H * .07;
      var twist = side * Math.sin(u * 30 - t * 1.6) * H * .13;
      return H / 2 + apart * (1 - join) + twist * join;
    }
    function draw(t) {
      ctx.clearRect(0, 0, W, H);
      var gap = 26, x, y, d, a, side, i;
      for (x = gap / 2; x < W; x += gap) {
        var y1 = strandY(x, t, -1), y2 = strandY(x, t, 1);
        for (y = gap / 2; y < H; y += gap) {
          d = Math.min(Math.abs(y - y1), Math.abs(y - y2));
          a = .1 + .75 * Math.exp(-d * d / 420);
          ctx.fillStyle = 'rgba(123,151,255,' + a.toFixed(3) + ')';
          ctx.beginPath(); ctx.arc(x, y, .9 + a * 1.3, 0, 6.3); ctx.fill();
        }
      }
      for (side = -1; side < 2; side += 2) {
        ctx.beginPath();
        for (x = 0; x <= W; x += 5) ctx.lineTo(x, strandY(x, t, side));
        ctx.strokeStyle = 'rgba(' + (side < 0 ? LILAC : BLUE) + ',.16)'; ctx.lineWidth = 9; ctx.stroke();
        ctx.strokeStyle = 'rgb(' + (side < 0 ? LILAC : BLUE) + ')'; ctx.lineWidth = 2; ctx.stroke();
        for (i = 0; i < 3; i++) {
          x = (t * 70 + i * W / 3 + (side > 0 ? 90 : 0)) % W;
          ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(x, strandY(x, t, side), 3, 0, 6.3); ctx.fill();
        }
      }
    }
    function tick(ms) { draw(ms / 1000); raf = on ? requestAnimationFrame(tick) : 0; }
    size(); draw(2);
    addEventListener('resize', function () { size(); draw(2); });
    if (still) return;
    new IntersectionObserver(function (es) {
      on = es[0].isIntersecting;
      if (on && !raf) raf = requestAnimationFrame(tick);
    }).observe(cv);
  }
})();
