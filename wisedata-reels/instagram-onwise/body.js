//NAME OnWise Instagram: marketing covers for posts 4 to 9. draw(n) paints cover n.
const TEXT = [['brand', [['One line.', { hide: 1 }], ['onwise.ai.', { hide: 1 }]]]];
function keys() { K = { drop: 1e3 }; }
const stage = () => {}, heroKeys = () => ({ in: 1e3, keys: [[0, 0, 0, 1]], look: [[0, 0, 0]], seq: [[-9, 'happy']] }), sound = () => ({});
const TT = 2.2, G = '#6F7480';
// a line of the headline: as large as fits
const big = (s, Y, z, c0 = BLK, wd = 960) => { const q = Math.min(z, z * wd / UW(s, z, 700)); U(s, CX, Y, q, { a: 'c', w: 700, c: c0 }); return q; };
// a line with words in two colours: [[text, colour], ...]
const mixd = (L, Y, z, wd = 960) => { const gap = z * .24, w0 = L.reduce((a, [s]) => a + UW(s, z, 700), 0) + gap * (L.length - 1), q = Math.min(1, wd / w0); let X = CX - w0 * q / 2; for (const [s, c0] of L) { U(s, X, Y, z * q, { w: 700, c: c0 }); X += (UW(s, z, 700) + gap) * q; } };
const logo = () => { const s = 48, k = UW('OnWise', s, 600); x.drawImage(IMG.mark, CX - (k + 64) / 2, 1604, 50, 50); U('OnWise', CX - (k + 64) / 2 + 64, 1630, s, { w: 600 }); };
const web = (X, Y, r, dir) => { x.save(); x.translate(X, Y); x.scale(dir, 1); x.lineWidth = 3; x.strokeStyle = '#B9BDC8'; for (let i = 0; i < 5; i++) { const a = i / 4 * 1.571; x.beginPath(); x.moveTo(0, 0); x.lineTo(Math.cos(a) * r, Math.sin(a) * r); x.stroke(); } for (let j = 1; j < 5; j++) { x.beginPath(); for (let i = 0; i < 5; i++) { const a = i / 4 * 1.571, q = r * j / 4.6, X1 = Math.cos(a) * q, Y1 = Math.sin(a) * q; if (!i) x.moveTo(X1, Y1); else { const m = (i - .5) / 4 * 1.571; x.quadraticCurveTo(Math.cos(m) * q * .84, Math.sin(m) * q * .84, X1, Y1); } } x.stroke(); } x.restore(); };
const coin = (X, Y, r, a) => at(X, Y, () => { x.rotate(a); x.beginPath(); x.ellipse(0, r * .16, r, r * .72, 0, 0, 7); x.fillStyle = '#B97A12'; x.fill(); x.beginPath(); x.ellipse(0, 0, r, r * .72, 0, 0, 7); x.fillStyle = '#FFC94A'; x.fill(); x.beginPath(); x.ellipse(0, 0, r * .74, r * .5, 0, 0, 7); x.lineWidth = r * .08; x.strokeStyle = '#DFA022'; x.stroke(); U('$', 0, r * .03, r * .78, { a: 'c', w: 700, c: '#B97A12' }); });
const face = (who, X, Y, R, st, lk = [0, 0], o = {}) => person(who, X, Y, R, TT, { seed: 3, seq: [[-9, st]], look: lk, ...o });
const COVER = {
  4() { mixd([['1', RED], ['meeting.', BLK]], 360, 190); mixd([['6', RED], ['salaries.', BLK]], 555, 190); mixd([['0', RED], ['results.', BLK]], 750, 190);
    ['you', 'vet', 'hire', 'asha', 'boss', 'noor'].forEach((p, i) => face(p, 214 + (i % 3) * 326, 1205 + Math.floor(i / 3) * 340, 124, i === 4 ? 'surprised' : 'sleepy', [0, 0])); },
  5() { big('S$48,000', 390, 250, RED); big('lost waiting for', 600, 130); big('one signature.', 745, 130);
    at(650, 1170, () => { x.rotate(.05); shadow(() => box(-330, -330, 660, 690, 34, '#fff'), .16, 80, 30); U('Contract', -270, -238, 80, { w: 700 }); [1, .86, .94, .7].forEach((v, i) => box(-270, -150 + i * 56, 540 * v, 22, 11, '#DEDFDC')); web(330, -330, 210, -1); box(-60, 262, 330, 6, 3, BLK); U('Sign here', -60, 304, 44, { c: G }); at(110, 176, () => { x.rotate(-.1); label('Day 5', 78, RED); }); });
    x.save(); x.beginPath(); x.rect(0, 900, W, 640); x.clip(); face('vet', 215, 1540, 160, 'sleepy', [1, .3]); x.restore(); },
  6() { big('Hired.', 400, 262); mixd([['By', BLK], ['your', BLK]], 600, 150); big('competitor.', 755, 175, RED);
    at(CX, 1545, () => { x.scale(1.62, 1.62); box(-150, -400, 300, 320, [100, 100, 46, 46], '#D3D6DE'); box(-114, -364, 228, 246, [74, 74, 32, 32], '#BFC3CE'); box(-172, -112, 344, 66, 32, '#D3D6DE'); box(-14, -50, 28, 50, 0, '#A9AEBB'); box(-110, -14, 220, 16, 8, '#A9AEBB'); at(0, -236, () => { x.rotate(-.06); shadow(() => box(-128, -62, 256, 124, 16, '#fff'), .2, 26, 8); U('Reserved for your', 0, -22, 28, { a: 'c', c: G }); U('best candidate', 0, 20, 34, { a: 'c', w: 700 }); }); });
    at(826, 985, () => { x.rotate(.08); label('11 days later', 54, RED); }); },
  7() { big('Your money is', 340, 150); face('boss', CX, 850, 148, 'surprised', [0, .8]); big('66', 1070, 700, RED, 1000); big('days late.', 1430, 190);
    U('Average delay when a customer in Singapore pays late. Coface, 2026', CX, 1552, 31, { a: 'c', c: G }); },
  8() { big('Fire your most', 350, 150); big('expensive assistant.', 505, 150); box(CX - 26, 590, 52, 170, 0, BLUE);
    at(CX, 1130, () => { shadow(() => box(-300, -390, 600, 790, 60, '#fff'), .16, 80, 30); box(-70, -350, 140, 30, 15, '#D9DBE2'); x.save(); rr(-210, -280, 420, 400, 44); x.fillStyle = '#DDE6FF'; x.fill(); x.clip(); face('boss', 0, 110, 128, 'sleepy'); x.restore(); U('You, 24 hours a day', 0, 332, 50, { a: 'c', w: 600 });
      at(30, 156, () => { x.rotate(-.12); x.globalAlpha = .96; box(-330, -104, 660, 208, 30, '#F8F8F6'); x.lineWidth = 16; x.strokeStyle = RED; rr(-318, -92, 636, 184, 22); x.stroke(); U('FIRED', 0, 6, 178, { a: 'c', w: 700, c: RED }); }); }); },
  9() { big('S$104,000', 385, 230, RED); big('a year, lost in', 590, 140); big('unanswered chats.', 745, 140);
    [[215, 1300, 74, -.3], [330, 1450, 88, .2], [150, 1455, 62, .5], [760, 1450, 86, -.2], [880, 1310, 70, .4], [935, 1450, 64, -.5]].forEach(([X, Y, r, a]) => coin(X, Y, r, a));
    at(CX, 1180, () => { x.rotate(-.07); x.scale(.9, .9); shadow(() => box(-215, -300, 430, 640, 70, BLK), .2, 70, 26); box(-193, -278, 386, 596, 52, '#F4F5F9'); [['Hello?', 0], ['Can you help?', 1], ['Anyone there?', 2], ['Never mind.', 3]].forEach(([s, i]) => { const k = UW(s, 42, 600) + 56; shadow(() => box(-168, -240 + i * 126, k, 92, 30, i === 3 ? RED : '#fff'), .08, 20, 6); U(s, -140, -192 + i * 126, 42, { w: 600, c: i === 3 ? '#fff' : BLK }); }); at(205, -290, () => { x.beginPath(); x.arc(0, 0, 78, 0, 7); x.fillStyle = RED; x.fill(); U('52', 0, 4, 84, { a: 'c', w: 700, c: '#fff' }); }); });
    [[425, 1490, 66, -.2], [655, 1490, 70, .3], [540, 1505, 72, .1]].forEach(([X, Y, r, a]) => coin(X, Y, r, a)); },
};
frame = t => { CLAIMS = []; x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; x.fillStyle = '#F8F8F6'; x.fillRect(0, 0, W, H); COVER[Math.round(t)](); logo(); };
