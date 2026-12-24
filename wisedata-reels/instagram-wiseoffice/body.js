//NAME Wise Office Instagram: feature covers for the nine posts, brand white, blue and night only. draw(n) paints cover n.
//BRAND office
const TEXT = [['brand', [['One line.', { hide: 1 }], ['wiseoffice.ai.', { hide: 1 }]]]];
function keys() { K = { drop: 1e3 }; }
const stage = () => {}, heroKeys = () => ({ in: 1e3, keys: [[0, 0, 0, 1]], look: [[0, 0, 0]], seq: [[-9, 'happy']] }), sound = () => ({});
const TT = 1.2, G = '#5E6670', INKW = '#11161C', IND = '#4F61EC', DEEP = '#414FD6', LILA = '#A9B4FF', NIGHT = '#080D2B', WH = '#fff', PALE = '#ECEEFE', LNW = '#E3E3DD';
let ON = 0; // 0 paper, 1 blue, 2 night
const logo = () => { const s = 64, h = 54, m = h * 302 / 222, a = UW('Wise Office', s, 700), X = CX - (m + 22 + a) / 2, [c0, c1, c2] = [['#8071F5', '#5B4CDB', INKW], [WH, '#CFD4FF', WH], ['#9283FF', '#5B4CDB', '#F5F4FF']][ON]; woMark(X, 1628 - h / 2, h, c0, c1); U('Wise Office', X + m + 22, 1630, s, { w: 700, c: c2 }); };
const bg = n => { ON = n; x.fillStyle = ['#F5F4EF', IND, NIGHT][n]; x.fillRect(0, 0, W, H); };
const headline = (L, Y, z, acc, lh = 1.04) => { const q = Math.min(...L.map(s => Math.min(z, z * 940 / UW(s, z, 700)))); L.forEach((s, i) => U(s, CX, Y + i * q * lh, q, { a: 'c', w: 700, c: acc.includes(i) ? [DEEP, WH, LILA][ON] : ON ? WH : INKW })); };
const sheet = (X, Y, w0, h0, r, f, rot = 0) => at(X, Y, () => { x.rotate(rot); shadow(() => box(-w0 / 2, -h0 / 2, w0, h0, r, WH), .16, 70, 26); f(-w0 / 2, -h0 / 2); });
const face = (who, X, Y, R, st, lk = [0, 0]) => person(who, X, Y, R, TT, { seed: 3, seq: [[-9, st]], look: lk });
const bot = (X, Y, R, st = 'happy', lk = [0, 0]) => { if (ON === 2) { x.save(); x.shadowColor = '#7F93FF'; x.shadowBlur = 40; rr(X - R * .93, Y - R * .93, R * 1.86, R * 1.86, R * .72); x.fillStyle = '#000'; x.fill(); x.restore(); } agent(X, Y, R, TT, { seed: 1, seq: [[-9, st]], lx: lk[0], ly: lk[1] }); };
const ok = (X, Y, r) => { x.beginPath(); x.arc(X, Y, r, 0, 7); x.fillStyle = IND; x.fill(); ico('check', X, Y, r * 1.15, WH, 3); };
const I = (s, X, Y, z, o = {}) => U(s, X, Y, z, { c: INKW, ...o }), lines = (l, Y, wd, V, gap = 56) => V.forEach((v, i) => box(l, Y + i * gap, wd * v, 20, 10, LNW));
const btn = (l, Y, wd, s, tick, c0 = IND) => { box(l, Y, wd, 124, 62, c0); const k = UW(s, 58, 600); if (tick) ico('check', l + wd / 2 - k / 2 - 10, Y + 62, 58, WH, 3); U(s, l + wd / 2 + (tick ? 36 : 0), Y + 64, 58, { a: 'c', w: 600, c: WH }); };
const COVER = {
  1() { bg(2); headline(['Your own AI.', 'In your office.'], 410, 180, [1]); bot(CX, 960, 190, 'happy');
    sheet(CX, 1330, 800, 380, 56, (l, t0) => { [0, 1].forEach(i => { box(l + 44, t0 + 44 + i * 104, 712, 84, 26, NIGHT); [0, 1, 2, 3].forEach(j => { x.beginPath(); x.arc(l + 90 + j * 34, t0 + 86 + i * 104, 10, 0, 7); x.fillStyle = (i + j) % 3 ? LILA : WH; x.fill(); }); box(l + 560, t0 + 78 + i * 104, 150, 16, 8, '#3A4AC0'); }); ico('lock', l + 96, t0 + 312, 62, DEEP, 2.4); I('Your files stay here', l + 150, t0 + 314, 60, { w: 700 }); }); },
  2() { bg(0); headline(['Letters drafted.', 'Doctors free.'], 400, 190, [1]);
    sheet(645, 1140, 650, 780, 44, (l, t0) => { I('Referral letter', l + 54, t0 + 96, 74, { w: 700 }); lines(l + 54, t0 + 178, 540, [1, .88, .95, .7, .92, .5]); btn(l + 54, t0 + 590, 542, 'Signed', 1); }, .03); bot(210, 900, 112, 'happy');
    face('asha', 215, 1540, 145, 'happy'); },
  3() { bg(1); headline(['It reads every', 'supplier invoice.'], 400, 170, []);
    sheet(CX, 1180, 840, 700, 56, (l, t0) => { I('Price you signed', l + 56, t0 + 96, 50, { c: G }); I('S$12.00', l + 784, t0 + 98, 80, { a: 'r', w: 700 }); box(l + 56, t0 + 166, 728, 3, 1, LNW); I('Price you pay', l + 56, t0 + 240, 50, { c: G }); I('S$12.60', l + 784, t0 + 242, 80, { a: 'r', w: 700 }); box(l + 56, t0 + 316, 728, 150, 40, PALE); I('Claim back', l + 100, t0 + 392, 58, { w: 600, c: DEEP }); I('S$7,200', l + 744, t0 + 394, 86, { a: 'r', w: 700, c: DEEP }); btn(l + 56, t0 + 520, 728, 'Letter is ready', 1, NIGHT); }); bot(CX, 780, 104); },
  4() { bg(0); headline(['AI that asks', 'before it pays.'], 400, 190, [1]); bot(CX, 850, 140, 'listening', [0, .8]);
    sheet(CX, 1270, 800, 560, 56, (l, t0) => { I('Transfer', l + 56, t0 + 96, 50, { c: G }); I('S$24,600', l + 56, t0 + 204, 146, { w: 700 }); I('To Lim Trading', l + 56, t0 + 316, 52, { c: G }); btn(l + 56, t0 + 388, 688, 'Approve?', 0); }); },
  5() { bg(2); headline(['Proposals', 'from your', 'best work.'], 370, 160, [2]);
    [[-.13, -190], [.13, 190], [0, 0]].forEach(([r, d], i) => sheet(CX + d, 1206 + (d ? 22 : 0), 560, 660, 40, (l, t0) => { if (i < 2) { I('Won', l + 46, t0 + 80, 58, { w: 700, c: DEEP }); lines(l + 46, t0 + 150, 460, [1, .8, .9, .6]); return; } I('Proposal', l + 50, t0 + 96, 86, { w: 700 }); lines(l + 50, t0 + 186, 460, [1, .86, .95, .68]); btn(l + 50, t0 + 476, 460, 'Ready', 1); }, r)); bot(865, 925, 100); },
  6() { bg(0); headline(['One AI writes.', 'Another checks.'], 400, 190, [1]); bot(300, 880, 140, 'working', [.4, .8]); bot(780, 880, 140, 'searching');
    sheet(CX, 1290, 860, 540, 56, (l, t0) => { I('Quote', l + 56, t0 + 100, 74, { w: 700 }); lines(l + 56, t0 + 180, 430, [1, .85, .6]); I('S$48,000', l + 56, t0 + 420, 94, { w: 700 }); at(l + 670, t0 + 260, () => { x.lineWidth = 26; x.lineCap = 'round'; x.strokeStyle = PALE; x.beginPath(); x.arc(0, 0, 130, 0, 7); x.stroke(); x.strokeStyle = IND; x.beginPath(); x.arc(0, 0, 130, -1.5708, -1.5708 + 6.2832 * .94); x.stroke(); I('94', 0, 4, 130, { a: 'c', w: 700 }); }); }); },
  7() { bg(1); headline(['400 invoices.', '50 to check.'], 400, 200, []);
    sheet(CX, 1170, 860, 720, 56, (l, t0) => { for (let r = 0; r < 8; r++) for (let c = 0; c < 10; c++) { const hit = [13, 26, 38, 41, 55, 67, 72, 4, 60, 79].includes(r * 10 + c); box(l + 50 + c * 77, t0 + 46 + r * 62, 65, 50, 12, hit ? IND : PALE); } box(l + 50, t0 + 566, 760, 110, 55, NIGHT); U('50 with a reason', 40, t0 + 623, 56, { a: 'c', w: 600, c: WH }); bot(l + 116, t0 + 621, 40); }); },
  8() { bg(0); headline(['4,000 documents.', 'One timeline.'], 400, 180, [1]);
    sheet(CX, 1180, 860, 720, 56, (l, t0) => { box(l + 100, t0 + 110, 8, 500, 4, PALE); [['14 Mar 2023', 'Contract signed'], ['4 Sep 2023', 'Seller warns of delay'], ['22 Jan 2024', 'Notice of breach'], ['18 Nov 2024', 'Arbitration']].forEach(([a, b], i) => { const Y = t0 + 104 + i * 170; ok(l + 104, Y, 32); I(a, l + 178, Y - 34, 42, { c: G }); I(b, l + 178, Y + 24, 60, { w: 700 }); }); }); bot(860, 800, 104, 'happy'); },
  9() { bg(2); headline(['Ask one question.', 'Get one page.'], 400, 170, [1]);
    { const s = 'Why did costs rise?', z = 56, k = UW(s, z, 600) + 96; at(970 - k / 2, 790, () => { box(-k / 2, -66, k, 132, 60, IND); U(s, 0, 2, z, { a: 'c', c: WH, w: 600 }); }); }
    sheet(CX, 1230, 860, 620, 56, (l, t0) => { I('The answer', l + 56, t0 + 92, 72, { w: 700 }); [['Freight', .9, '+S$3,400'], ['Overtime', .82, '+S$3,100'], ['Paid twice', .16, '+S$480']].forEach(([a, v, b], i) => { const Y = t0 + 216 + i * 122; I(a, l + 56, Y, 50, { c: G }); box(l + 316, Y - 32, 230 * v, 64, 18, IND); I(b, l + 804, Y, 56, { a: 'r', w: 700 }); }); I('Checked by a second agent', l + 126, t0 + 556, 48, { c: G }); ok(l + 86, t0 + 554, 28); }); bot(190, 850, 100); },
};
frame = t => { CLAIMS = []; x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; COVER[Math.round(t)](); logo(); };
