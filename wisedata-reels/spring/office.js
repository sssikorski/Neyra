// ---------- the Wise Office account: its own logo (the original icon) and address on the last screen ----------
window.BRAND = 'wiseoffice.ai';
// the original Wise Office icon, sent by the user on 24 December 2026
const woReady = window.ready; window.ready = (async () => { const d = await woReady; IMG.wo = await img('../brand/logos/wiseoffice-icon.png'); return d; })();
const woMark = (X, Y, h) => { x.save(); x.imageSmoothingQuality = 'high'; x.drawImage(IMG.wo, X, Y, h * IMG.wo.width / IMG.wo.height, h); x.restore(); };
const woLogo = s => { RAW++; const a = UW('Wise Office', s, 700), h = s * 1.5, m = h * 1.037, gap = s * .32, X = -(m + gap + a) / 2; woMark(X, -h / 2, h); U('Wise Office', X + m + gap, 2, s, { w: 700, c: '#F5F4FF' }); RAW--; };
endcard = t => { if (t < K.brand) return; pop(t, K.brand + .1, 1e3, CX, 330, () => woLogo(92), { z: .75 }); pop(t, K.url - .1, 1e3, CX, 1270, () => { const k = 1 + .012 * Math.sin((t - K.url) * 3); x.scale(k, k); RAW++; box(-310, -72, 620, 144, 72, '#4F61EC'); U('wiseoffice.ai', 0, 2, 72, { a: 'c', c: '#fff', w: 600 }); RAW--; }); };
