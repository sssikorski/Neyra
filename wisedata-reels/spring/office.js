// ---------- the Wise Office account: its own logo (the violet W on wiseoffice.ai) and address on the last screen ----------
window.BRAND = 'wiseoffice.ai';
// the violet W from the site's card, h is its height
const woMark = (X, Y, h, a, b) => { x.save(); x.translate(X, Y); x.scale(h / 222, h / 222); x.lineWidth = 46; x.lineCap = x.lineJoin = 'round'; [[[23, 22], [86, 200], [150, 62], a], [[150, 62], [214, 200], [279, 22], b]].forEach(([p, q, r, c0]) => { x.beginPath(); x.moveTo(...p); x.lineTo(...q); x.lineTo(...r); x.strokeStyle = c0; x.stroke(); }); x.restore(); };
const woLogo = s => { RAW++; const a = UW('Wise Office', s, 700), h = s * .82, m = h * 302 / 222, gap = s * .34, X = -(m + gap + a) / 2; woMark(X, -h / 2, h, '#9283FF', '#5B4CDB'); U('Wise Office', X + m + gap, 0, s, { w: 700, c: '#F5F4FF' }); RAW--; };
endcard = t => { if (t < K.brand) return; pop(t, K.brand + .1, 1e3, CX, 330, () => woLogo(92), { z: .75 }); pop(t, K.url - .1, 1e3, CX, 1270, () => { const k = 1 + .012 * Math.sin((t - K.url) * 3); x.scale(k, k); RAW++; box(-310, -72, 620, 144, 72, '#4F61EC'); U('wiseoffice.ai', 0, 2, 72, { a: 'c', c: '#fff', w: 600 }); RAW--; }); };
