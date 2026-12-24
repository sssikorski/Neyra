//NAME OnWise Instagram: feature covers for the nine posts, white, black and blue only. draw(n) paints cover n.
const TEXT = [['brand', [['One line.', { hide: 1 }], ['onwise.ai.', { hide: 1 }]]]];
function keys() { K = { drop: 1e3 }; }
const stage = () => {}, heroKeys = () => ({ in: 1e3, keys: [[0, 0, 0, 1]], look: [[0, 0, 0]], seq: [[-9, 'happy']] }), sound = () => ({});
const TT = 2.2, G = '#6F7480';
// a line of the headline: as large as fits
const big = (s, Y, z, c0 = BLK, wd = 960) => { const q = Math.min(z, z * wd / UW(s, z, 700)); U(s, CX, Y, q, { a: 'c', w: 700, c: c0 }); return q; };
// a line with words in two colours: [[text, colour], ...]
const mixd = (L, Y, z, wd = 960) => { const gap = z * .24, w0 = L.reduce((a, [s]) => a + UW(s, z, 700), 0) + gap * (L.length - 1), q = Math.min(1, wd / w0); let X = CX - w0 * q / 2; for (const [s, c0] of L) { U(s, X, Y, z * q, { w: 700, c: c0 }); X += (UW(s, z, 700) + gap) * q; } };

const SKY = '#8FB0FF', NAVY = '#0A0A0A', WH = '#fff';
let ON = 0; // 0 white, 1 blue, 2 black
const logo = () => { const s = 48, k = UW('OnWise', s, 600); x.save(); if (ON) x.filter = 'invert(1)'; x.drawImage(IMG.mark, CX - (k + 64) / 2, 1604, 50, 50); x.restore(); U('OnWise', CX - (k + 64) / 2 + 64, 1630, s, { w: 600, c: ON ? WH : BLK }); };
const bg = n => { ON = n; x.fillStyle = [ '#F8F8F6', BLUE, NAVY][n]; x.fillRect(0, 0, W, H); };
// headline: lines from y, the last one (or the marked one) in the accent colour
const headline = (L, Y, z, acc, lh = 1.04) => { const q = Math.min(...L.map(s => Math.min(z, z * 940 / UW(s, z, 700)))); L.forEach((s, i) => U(s, CX, Y + i * q * lh, q, { a: 'c', w: 700, c: acc.includes(i) ? [BLUE, NAVY, SKY][ON] : ON ? WH : BLK })); };
const sheet = (X, Y, w0, h0, r, f, rot = 0) => at(X, Y, () => { x.rotate(rot); shadow(() => box(-w0 / 2, -h0 / 2, w0, h0, r, WH), .16, 70, 26); f(-w0 / 2, -h0 / 2); });
const face = (who, X, Y, R, st, lk = [0, 0]) => person(who, X, Y, R, TT, { seed: 3, seq: [[-9, st]], look: lk });
const bot = (X, Y, R, st = 'happy', lk = [0, 0]) => agent(X, Y, R, TT, { seed: 1, seq: [[-9, st]], lx: lk[0], ly: lk[1] });
const ok = (X, Y, r) => { x.beginPath(); x.arc(X, Y, r, 0, 7); x.fillStyle = BLUE; x.fill(); ico('check', X, Y, r * 1.15, WH, 3); };
const row = (Y, s, w0 = 740, sub) => sheet(CX, Y, w0, 118, 38, (l, t0) => { U(s, l + 44, t0 + 61, 52, { w: 600 }); ok(l + w0 - 64, t0 + 59, 32); });
const shop = (X, Y, k, n, fc, ac, h) => at(X, Y, () => { x.scale(k, k); box(-92, -h, 184, h, [10, 10, 0, 0], fc); for (let r = 0; -h + 24 + r * 58 < -238; r++) for (let c = 0; c < 3; c++) box(-70 + c * 52, -h + 24 + r * 58, 36, 38, 6, WH); U(n, 0, -195, 25, { a: 'c', w: 600 }); box(-83, -152, 166, 142, 6, '#FBFBFD'); box(26, -112, 44, 102, 5, ac); for (let i = 0; i < 8; i++) { x.beginPath(); x.moveTo(-92 + i * 23, -176); x.lineTo(-69 + i * 23, -176); x.lineTo(-69 + i * 23, -154); x.arc(-80.5 + i * 23, -154, 11.5, 0, 3.1416); x.closePath(); x.fillStyle = i % 2 ? WH : ac; x.fill(); } });
const COVER = {
  1() { bg(0); headline(['47 chats.', '3 decisions.'], 400, 200, [1]); bot(CX, 860, 150); row(1130, 'Approve the price'); row(1270, 'Sign the contract'); row(1410, 'Call the client'); },
  2() { bg(2); headline(['Your whole', 'company', 'in one chat.'], 370, 180, [2]);
    sheet(CX, 1200, 700, 640, 80, () => { bot(0, -110, 128); [['Finance', -170, 106], ['Sales', 170, 106], ['Legal', -170, 222], ['Clients', 170, 222]].forEach(([s, X, Y]) => { box(X - 150, Y - 48, 300, 96, 48, s === 'Clients' ? BLUE : '#EEF2FF'); U(s, X, Y + 2, 50, { a: 'c', w: 600, c: s === 'Clients' ? WH : BLK }); }); }); },
  3() { bg(0); headline(['It remembers', 'every client.'], 400, 170, [1]);
    { const s = 'Which deals went quiet?', z = 54, k = UW(s, z, 600) + 84; at(996 - k / 2, 830, () => { bubble(-k / 2, -62, k, 124, 1); U(s, 0, 2, z, { a: 'c', c: WH, w: 600 }); }); }
    bot(200, 1090, 116, 'happy'); sheet(670, 1210, 680, 480, 50, (l, t0) => { U('Hana', l + 50, t0 + 84, 74, { w: 700 }); U('Quiet for 9 days', l + 50, t0 + 160, 46, { c: G }); box(l + 50, t0 + 212, 580, 3, 1, '#E3E5EA'); U('Follow-up is ready', l + 50, t0 + 278, 54, { w: 600 }); box(l + 50, t0 + 336, 580, 104, 52, BLUE); U('Send', 0, t0 + 390, 54, { a: 'c', w: 600, c: WH }); }); },
  4() { bg(1); headline(['Calls that write', 'their own notes.'], 400, 160, []);
    sheet(CX, 1110, 800, 860, 60, (l, t0) => { box(l + 50, t0 + 50, 700, 150, 75, NAVY); ico('phone', l + 126, t0 + 125, 62, WH, 2); for (let i = 0; i < 19; i++) { const h = 22 + 74 * Math.abs(Math.sin(i * 1.9) * Math.cos(i * .53)); box(l + 206 + i * 26, t0 + 125 - h / 2, 12, h, 6, SKY); } U('Notes', l + 54, t0 + 280, 48, { c: G }); [['Send the price', 'Asha, today'], ['Book the venue', 'Ben, Tuesday'], ['Sign the contract', 'You, Friday']].forEach(([a, b], i) => { const Y = t0 + 385 + i * 158; ok(l + 88, Y + 24, 34); U(a, l + 152, Y, 58, { w: 700 }); U(b, l + 152, Y + 58, 42, { c: G }); }); }); },
  5() { bg(0); headline(['Signed', 'in the chat.'], 400, 220, [1]);
    sheet(640, 1160, 660, 760, 44, (l, t0) => { U('Contract', l + 60, t0 + 100, 86, { w: 700 }); [1, .86, .94, .7].forEach((v, i) => box(l + 60, t0 + 190 + i * 58, 540 * v, 22, 11, '#DEE1E8')); box(l + 60, t0 + 540, 540, 150, 75, BLUE); ico('check', l + 180, t0 + 615, 74, WH, 3); U('Signed', l + 240, t0 + 617, 80, { w: 700, c: WH }); }, .035); face('vet', 215, 1545, 150, 'happy'); },
  6() { bg(1); headline(['Interview, offer,', 'signature.', 'One chat.'], 370, 160, []);
    sheet(CX, 1170, 800, 740, 60, (l, t0) => { x.save(); rr(l + 40, t0 + 40, 720, 420, 40); x.fillStyle = '#DDE6FF'; x.fill(); x.clip(); face('you', -185, t0 + 462, 122, 'happy'); face('hire', 185, t0 + 462, 122, 'happy'); box(-3, t0 + 40, 6, 420, 0, WH); x.restore(); U('Your offer', l + 50, t0 + 540, 66, { w: 700 }); U('Start: Monday', l + 50, t0 + 612, 46, { c: G }); box(l + 440, t0 + 520, 310, 120, 60, NAVY); ico('check', l + 510, t0 + 580, 52, WH, 3); U('Signed', l + 556, t0 + 582, 54, { w: 600, c: WH }); }); },
  7() { bg(0); headline(['Invoices that', 'chase', 'themselves.'], 370, 180, [1, 2]);
    sheet(CX, 1270, 760, 480, 54, (l, t0) => { U('Invoice', l + 56, t0 + 150, 48, { c: G }); U('S$12,000', l + 56, t0 + 250, 136, { w: 700 }); box(l + 56, t0 + 340, 648, 100, 50, '#EEF2FF'); U('Reminder sent', l + 100, t0 + 392, 50, { w: 600 }); ok(l + 650, t0 + 390, 30); }); bot(CX, 975, 128); },
  8() { bg(2); headline(['An AI team', 'that works', 'while you sleep.'], 370, 170, [2]);
    x.save(); x.beginPath(); x.arc(865, 850, 84, 0, 7); x.fillStyle = '#F4F1E4'; x.fill(); x.beginPath(); x.arc(826, 822, 78, 0, 7); x.fillStyle = NAVY; x.fill(); x.restore();
    [['Finance', 'Invoices checked'], ['Sales', 'Replies drafted'], ['Operations', 'Week planned']].forEach(([a, b], i) => sheet(CX, 1040 + i * 196, 820, 172, 50, (l, t0) => { bot(l + 100, t0 + 86, 56, 'happy'); U(a, l + 194, t0 + 58, 42, { c: G }); U(b, l + 194, t0 + 114, 56, { w: 700 }); ok(l + 742, t0 + 86, 34); })); },
  9() { bg(0); headline(['One messenger.', 'Any business.'], 400, 170, [1]); bot(CX, 870, 178);
    [['Property', '#DCE4FA', BLUE, 400], ['Restaurant', '#E6E9F1', NAVY, 330], ['Builder', '#DCE4FA', BLUE, 445], ['Exporter', '#E6E9F1', NAVY, 370], ['Studio', '#DCE4FA', BLUE, 415]].forEach(([n, f, a, h], i) => shop(CX + (i - 2) * 200, 1550, 1.03, n, f, a, h)); box(0, 1550, W, 8, 0, BLK); },
  10() { bg(1); headline(['Your call,', 'translated live.'], 400, 170, []);
    sheet(CX, 1160, 840, 740, 60, (l, t0) => { x.save(); rr(l + 40, t0 + 40, 760, 400, 40); x.fillStyle = '#DDE6FF'; x.fill(); x.clip(); face('you', -195, t0 + 442, 118, 'happy'); face('vet', 195, t0 + 442, 118, 'happy'); box(-3, t0 + 40, 6, 400, 0, WH); x.restore();
      at(-205, t0 + 540, () => { box(-175, -62, 350, 124, 40, '#EEF1F8'); for (let i = 0; i < 5; i++) at(-104 + i * 52, 0, () => { x.fillStyle = '#8D94A6'; x.beginPath(); if (i % 3 === 0) x.rect(-16, -16, 32, 32); else if (i % 3 === 1) x.arc(0, 0, 17, 0, 7); else { x.moveTo(0, -18); x.lineTo(19, 15); x.lineTo(-19, 15); } x.closePath(); x.fill(); }); }); at(205, t0 + 540, () => { box(-175, -62, 350, 124, 40, NAVY); U('Yes, 40 cm', 0, 2, 56, { a: 'c', w: 600, c: WH }); }); at(0, t0 + 540, () => { x.lineWidth = 9; x.lineCap = x.lineJoin = 'round'; x.strokeStyle = BLUE; x.beginPath(); x.moveTo(-9, -15); x.lineTo(9, 0); x.lineTo(-9, 15); x.stroke(); }); U('Both sides agreed', 0, t0 + 668, 48, { a: 'c', c: G }); }); },
};
frame = t => { CLAIMS = []; x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; COVER[Math.round(t)](); logo(); };
