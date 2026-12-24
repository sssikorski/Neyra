
// ---------- scenes shared by the industry films 61-69 (body.js asks for them with //ACTS) ----------
const OFFER = ['offer', ['We agree|the result|*in writing.*', 'If we miss it,|*we keep working,*', ['at *no extra*|*charge.*', { size: 130 }]]], brandT = (s, z = 124) => ['brand', [[s, { y: 440, size: z }], ['Start with a free diagnosis|at wisedata.sg.', { hide: 1 }]]];
const offerK = () => ({ offer: S('offer') - .3, agr: w('offer', 'writing') - .3, kee: w('offer', 'keep') - .2, xtr: w('offer', 'extra') - .2 });
const PAD = 54, L1 = LX + PAD, R1 = RX - PAD, rise = (t, a, d = .5) => SOFT(seg(t, a, a + d));
// a panel that comes in and leaves; f(on) draws inside
const panel = (t, a, b, Y, h, f, o = {}) => { if (t < a - .1 || t > b + .1) return; const on = o.at === undefined ? o.on ?? .25 : lerp(o.on ?? .2, o.to ?? .85, rise(t, o.at)); show(t, a, b, () => { glass(o.X ?? LX, Y, o.w ?? FW, h, { on, solid: o.solid }); f(on); }); };
const cap = (s, Y, o = {}) => M(s, L1, Y, 28, { c: MUT, ...o }), capR = (s, Y, o = {}) => M(s, R1, Y, 28, { a: 'r', c: MUT, ...o }), val = (s, Y, z = 66, o = {}) => D(s, L1 - 2, Y, z, { max: FW - 2 * PAD, ...o });
// label on the left, value on the right, a line above
const pair = (t, a, b, Y, l, v, o = {}) => show(t, a, b, () => { hair(LX, Y - 62, FW, inn(t, a, 1)); M(l, LX, Y, 30, { c: MUT }); D(v, RX, Y, o.z || 62, { a: 'r', c: o.c || WHI }); });
// the figure of the film: a big number and its share as bars
function figure(t, a, b, o) { if (t < a || t > b + .1) return; show(t, a + .15, b, () => numeral(count(t, o.at, o.v) + (o.suf ?? '%'), LX - 8, 890, 290, { warn: o.warn })); if (o.lab) show(t, o.at, b, () => M(o.lab, LX, 1050, 29, { c: MUT })); A(life(t, a + .1, b), () => bars(t, o.at - .1, LX, 1130, FW, 330, 10, o.n, o.warn ? WARN : BL)); source(o.src, t, o.at, b); }
const big = (t, a, b, Y, l, s, z = 180, o = {}) => show(t, a, b, () => { const y = Y + 26 - z * .37 - 52; hair(LX, y - 54, FW); M(l, LX, y, 30); numeral(s, LX - 6, Y + 26, z, o); });
// the guarantee, signed
const SGN = [[0, 40], [30, -30], [52, 30], [70, -36], [92, 26], [118, -8], [140, 20], [165, -4], [196, 16], [240, 4], [330, -14]];
const signat = (X, Y, p, k = 1) => { if (p <= 0) return; x.save(); x.translate(X, Y); x.scale(k, k); x.beginPath(); x.moveTo(...SGN[0]); for (let i = 1; i < SGN.length - 1; i++) { const a = SGN[i], b = SGN[i + 1]; x.quadraticCurveTo(a[0], a[1], (a[0] + b[0]) / 2, (a[1] + b[1]) / 2); } x.setLineDash([900 * p, 2000]); x.lineWidth = 6 / k; x.lineCap = 'round'; x.strokeStyle = '#C3D0FF'; x.stroke(); x.restore(); };
function offer(t) { panel(t, K.offer + .1, K.brand, 760, 850, () => { cap('WRITTEN AGREEMENT', 838, { c: HI }); cap('RESULT', 930); D('Agreed', L1 - 2, 1002, 80); signat(LX + 440, 990, SOFT(seg(t, K.agr, K.agr + 1.2))); hair(L1, 1070, FW - 108); A(inn(t, K.kee, .8), () => { cap('IF WE MISS IT', 1132); D('We keep working', L1 - 2, 1204, 80); hair(L1, 1274, FW - 108); }); A(inn(t, K.xtr, .8), () => { cap('EXTRA CHARGE', 1336); numeral('S$0', L1 - 6, 1478, 210); }); }, { at: K.agr, on: .3, to: .8 }); }
// an incoming call; p = 1 when it is answered
function call(t, a, b, Y, who, st, o = {}) { panel(t, a, b, Y, 250, () => { const X = LX + 128, q = (t * .9) % 1; if (!o.live) for (let i = 0; i < 2; i++) { const k = (q + i / 2) % 1; x.save(); x.globalAlpha *= (1 - k) * .7; x.beginPath(); x.arc(X, Y + 125, 62 + 46 * k, 0, 7); x.lineWidth = 3; x.strokeStyle = HI; x.stroke(); x.restore(); } x.beginPath(); x.arc(X, Y + 125, 62, 0, 7); x.fillStyle = BL; x.fill(); ico('phone', X, Y + 125, 58, '#fff', 2); D(who, LX + 236, Y + 98, 64, { max: FW - 290 }); M(st, LX + 238, Y + 170, 28, { c: o.live ? WHI : '#C3D0FF' }); }, { on: .5, solid: 1, ...o }); }
// a message bubble, mine on the right
const bubble = (t, a, b, Y, s, mine, o = {}) => show(t, a, b, () => { const z = o.z || 54, k = Math.min(FW, wid(s, z, 500) + 84), X = mine ? RX - k : LX, h = o.h || 120; rr(X, Y, k, h, 40); x.fillStyle = mine ? BL : '#18224A'; x.fill(); if (!mine) { x.lineWidth = 1.6; x.strokeStyle = HL2; x.stroke(); } D(s, X + 42, Y + h / 2 + 2, z, { w: 500, max: FW - 84 }); if (o.from) M(o.from, mine ? RX - 8 : LX + 8, Y - 26, 25, { a: mine ? 'r' : 'l', c: MUT }); });
// a button pressed at time p
const button = (t, p, X, Y, k, h, s, s2) => { const q = rise(t, p, .35), pr = 1 - .035 * Math.sin(Math.PI * seg(t, p - .1, p + .25)); x.save(); x.translate(X + k / 2, Y + h / 2); x.scale(pr, pr); pill(-k / 2, -h / 2, k, h, q > .5 ? s2 : s, { z: 50, f: q > .5 ? BL : '#fff', c: q > .5 ? '#fff' : INK }); x.restore(); };
const tick = (t, a, X, Y, s = 46, col = HI) => A(inn(t, a, .4), () => ico('check', X, Y, s, col, 3));
const at = (u, v, f) => { const [X, Y] = P(u, v, 0); cam({ x: X, y: Y }, f); };
// a page with grey lines of text; marks = [[line, time]]
const page = (X, Y, a, h, n, t, marks = [], z = 13) => { rr(X, Y, a, h, 22); x.fillStyle = grad(X, Y, X + a, Y + h, [[0, '#F4F6FF'], [1, '#CBD6FA']]); x.fill(); const u = Math.min(1, a / 420), g = (h - 110 * u) / n; for (let i = 0; i < n; i++) { const m = marks.find(q => q[0] === i), p = m ? SOFT(seg(t, m[1], m[1] + .6)) : 0, k = (a - 110 * u) * [1, .92, .97, .7, 1, .88, .95, .6][i % 8]; if (p > 0) { rr(X + 38 * u, Y + 62 * u + i * g - g * .4, (a - 76 * u) * p, g * .8, 10); x.fillStyle = 'rgba(44,85,240,.3)'; x.fill(); } rr(X + 55 * u, Y + 62 * u + i * g - z / 2, k, z, z / 2); x.fillStyle = p > .5 ? '#1B3BC4' : '#A3B0DA'; x.fill(); } };
// eyebrows, light and the sound that goes with them
const lights = () => [[0, 960, 420, .55], [K.drop, 540, 1150, 1], [K.dream, 540, 1150, 1.1], [K.offer, 540, 1150, .9], [K.brand, 900, 300, 1]];
const score = (peak, extra) => ({ _drop: K.drop, _lift: K.work, _end: peak, _hold: [[K.cost, .4, .4, 1], [peak, .6, .1, 1.2]], _sfx: [[K.drop, 'swell', 1.2], [K.cost, 'boom', .26], [K.dream, 'swell', 1], [peak, 'glass', 3], [K.offer, 'swell', .7], [K.agr, 'glass', 0], [K.kee, 'glass', 1], [K.xtr, 'boom', .2], ...extra] });
