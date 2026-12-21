// Records the real OnWise Light prototype (proto/Main.dc.html, served locally) as a frame sequence in virtual time.
// Actions are scheduled on the voiceover timeline (take.json). Output: take/f_00000.png (780x1688), take/events.json
// usage: node record.mjs [--until 53.5] [--every 1]   (--every N saves every Nth frame only, for quick previews)
import { createRequire } from 'module'; const { chromium } = createRequire(import.meta.url)('playwright');
import http from 'http'; import fs from 'fs'; import path from 'path';

const args = process.argv.slice(2), arg = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const FPS = 30, UNTIL = +arg('--until', 53.6), EVERY = +arg('--every', 1), FROM = +arg('--from', 0);   // --from S: step through from 0 but save frames only from S s on (resume)
const root = path.resolve('proto');
const srv = http.createServer((q, r) => {
  const p = path.join(root, decodeURIComponent(q.url.split('?')[0]));
  if (!fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.writeHead(404); r.end(); return; }
  r.writeHead(200, { 'content-type': p.endsWith('.js') ? 'text/javascript' : p.endsWith('.html') ? 'text/html' : 'image/png' });
  fs.createReadStream(p).pipe(r);
}).listen(8767);

const take = JSON.parse(fs.readFileSync('take.json', 'utf8')).sort((a, b) => a.at - b.at);
const b = await chromium.launch();
const pg = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
const cdp = await pg.context().newCDPSession(pg);
await pg.goto('http://localhost:8767/Main.dc.html'); await pg.waitForTimeout(2500);

// onboarding in real time: Apple sign-in, then the primary button until the chat list shows
await pg.getByText('Continue with Apple').click(); await pg.waitForTimeout(1200);
for (let k = 0; k < 14; k++) {
  const has = await pg.evaluate(() => document.body.innerText.includes('Search chats') || document.body.innerText.includes('Start recording'));
  if (has) break; await pg.mouse.click(195, 786); await pg.waitForTimeout(1300);
}
await pg.waitForTimeout(2500);
for (const tx of ['Not now']) { try { await pg.getByText(tx, { exact: true }).first().click({ timeout: 2500 }); } catch (e) {} }
await pg.waitForTimeout(3500);

await cdp.send('Emulation.setVirtualTimePolicy', { policy: 'pause' });
const adv = ms => new Promise(res => {   // virtual-time step; if the budget event never comes, run real time briefly and go on
  let done = false; const fin = () => { if (!done) { done = true; res(); } };
  cdp.once('Emulation.virtualTimeBudgetExpired', fin); cdp.send('Emulation.setVirtualTimePolicy', { policy: 'advance', budget: ms });
  setTimeout(async () => { if (done) return; console.log('adv stall'); await cdp.send('Emulation.setVirtualTimePolicy', { policy: 'pause' }); fin(); }, 2500);
});

function loc(s) {
  let L = s.l ? pg.getByLabel(s.l, { exact: !!s.x }) : s.css ? pg.locator(s.css) : pg.getByText(s.t, { exact: !!s.x });
  return L.nth(s.i || 0);
}
async function box(s) {
  try { const bb = await loc(s).boundingBox({ timeout: 800 }); return bb; } catch (e) { return null; }
}
const events = { taps: [], rects: {}, fails: [] };
let typing = null, scrolling = null;
if (!FROM) fs.rmSync('take', { recursive: true, force: true }); fs.mkdirSync('take', { recursive: true });

const N = Math.round(UNTIL * FPS); let ai = 0;
for (let f = 0; f <= N; f++) {
  const t = f / FPS;
  while (ai < take.length && take[ai].at <= t + 1e-6) {
    const a = take[ai++];
    if (a.tap) {
      let bb = a.tap.xy ? { x: a.tap.xy[0] - 1, y: a.tap.xy[1] - 1, width: 2, height: 2 } : await box(a.tap);
      if (!bb) { events.fails.push({ at: a.at, tap: a.tap }); console.log('FAIL tap', a.at, JSON.stringify(a.tap)); continue; }
      const x = bb.x + bb.width * (a.tap.fx ?? .5), y = bb.y + bb.height * (a.tap.fy ?? .5);
      events.taps.push({ t, x, y }); await pg.mouse.click(x, y);
    }
    if (a.rect) {
      const bb = await box(a.rect);
      if (!bb) { events.fails.push({ at: a.at, rect: a.rect }); console.log('FAIL rect', a.at, a.name); }
      else events.rects[a.name] = { t, ...bb };
    }
    if (a.type) typing = { text: a.type, i: 0, cps: a.cps || 24, acc: 0 };
    if (a.key) await pg.keyboard.press(a.key);
    if (a.scroll) { await pg.mouse.move(a.scroll.x || 195, a.scroll.y || 500); scrolling = { left: a.scroll.dy, per: a.scroll.dy / Math.max(1, Math.round((a.scroll.dur || .5) * FPS)) }; }
    if (a.js) await pg.evaluate(a.js);
  }
  if (typing) {
    typing.acc += typing.cps / FPS; const n = Math.floor(typing.acc); typing.acc -= n;
    for (let k = 0; k < n && typing.i < typing.text.length; k++) await pg.keyboard.type(typing.text[typing.i++]);
    if (typing.i >= typing.text.length) typing = null;
  }
  if (scrolling) {
    const d = Math.abs(scrolling.left) < Math.abs(scrolling.per) ? scrolling.left : scrolling.per;
    await Promise.race([pg.mouse.wheel(0, d), new Promise(r => setTimeout(r, 600))]); scrolling.left -= d; if (Math.abs(scrolling.left) < .5) scrolling = null;
  }
  await adv(1000 / FPS);
  if (f % EVERY === 0 && f / FPS >= FROM - 1e-6) {
    let ok = false;
    for (let k = 0; k < 12 && !ok; k++) {
      try {
        const r = await Promise.race([cdp.send('Page.captureScreenshot', { format: 'png', fromSurface: true, clip: { x: 0, y: 0, width: 390, height: 844, scale: 2 } }), new Promise((_, rej) => setTimeout(() => rej(new Error('to')), 700))]);
        fs.writeFileSync(`take/f_${String(f).padStart(5, '0')}.png`, Buffer.from(r.data, 'base64')); ok = true;
      } catch (e) { console.log('retry shot', f); if (k < 1) await adv(8); else { await cdp.send('Emulation.setVirtualTimePolicy', { policy: 'advance' }); await new Promise(r => setTimeout(r, 40)); await cdp.send('Emulation.setVirtualTimePolicy', { policy: 'pause' }); } }
    }
    if (!ok) throw new Error('screenshot failed at ' + f);
  }
  if (f % 150 === 0) console.log('frame', f, '/', N);
}
fs.writeFileSync('take/events.json', JSON.stringify(events, null, 1));
await b.close(); srv.close();
