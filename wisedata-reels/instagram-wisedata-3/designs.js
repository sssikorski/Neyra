const COVER = {
  1() { ground(1, 540, 1200); x.save(); x.translate(CX, 1330); x.rotate(-.07); x.shadowColor = 'rgba(4,10,60,.85)'; x.shadowBlur = 130; rr(-330, -500, 660, 1080, 104); x.fillStyle = '#070B1C'; x.fill(); x.shadowBlur = 0; rr(-300, -470, 600, 1020, 80); x.fillStyle = grad(-300, -470, 300, 500, [[0, '#1C2C78'], [1, '#0A1130']]); x.fill();
    for (let i = 3; i > 0; i--) { x.beginPath(); x.arc(0, -210, 120 + i * 42, 0, 7); x.lineWidth = 3; x.strokeStyle = `rgba(190,205,255,${.5 - i * .13})`; x.stroke(); }
    x.beginPath(); x.arc(0, -210, 120, 0, 7); x.fillStyle = '#fff'; x.fill(); x.fillStyle = BL; x.beginPath(); x.arc(0, -244, 40, 0, 7); x.fill(); x.save(); x.beginPath(); x.arc(0, -210, 118, 0, 7); x.clip(); x.beginPath(); x.ellipse(0, -112, 80, 74, 0, 0, 7); x.fill(); x.restore();
    T('Chairman', 0, 62, 112, { a: 'c', w: 700, c: '#fff', ls: -4 }); T('is calling', 0, 150, 52, { a: 'c', w: 500, c: '#C3D0FF', ls: -1 });
    [[-130, 'x'], [130, 'phone']].forEach(([X, k]) => { x.beginPath(); x.arc(X, 340, 78, 0, 7); x.fillStyle = k === 'x' ? 'rgba(200,214,255,.2)' : '#fff'; x.fill(); if (k === 'x') { x.lineWidth = 9; x.lineCap = 'round'; x.strokeStyle = '#fff'; x.beginPath(); x.moveTo(X - 26, 314); x.lineTo(X + 26, 366); x.moveTo(X + 26, 314); x.lineTo(X - 26, 366); x.stroke(); } else ico('phone', X, 340, 76, BL, 2.4); }); x.restore(); head(['One call.', '*US$36.3M sent.'], 370, 130); },
};
window.draw = n => { CLAIMS = []; x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = 1; COVER[Math.max(1, Math.round(n))](); };
