// usage: node render.mjs                 -> out/video_silent.mp4 (1080x1920, 30 fps)
//        node render.mjs --stills 1,5,9   -> stills/t_<sec>.png
//        node render.mjs --events         -> events.json (tap times, read by music.py)
//        node render.mjs --layout         -> checks every 0.1 s for cropped text/objects, text collisions, text straddling objects
// Serves ../ (wisedata-reels) over a local HTTP server so the page can load ../brand assets and timeline.json.
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT_PATH || '/opt/node-tools/node_modules/playwright');
import { spawn } from 'child_process';
import http from 'http';
import fs from 'fs';
import path from 'path';
import url from 'url';
const dir = process.cwd();                                // run from a reel's folder
const root = path.dirname(dir), FPS = +(process.env.FPS || 30);
const args = process.argv.slice(2);
const stills = args.includes('--stills') ? args[args.indexOf('--stills') + 1] : null;
const [pi, pn] = (args.includes('--part') ? args[args.indexOf('--part') + 1] : '0/1').split('/').map(Number);
const V = args.includes('--variant') ? args[args.indexOf('--variant') + 1] : 'a';            // opening: a, b or c
const range = args.includes('--range') ? args[args.indexOf('--range') + 1].split('-').map(Number) : null, name = args.includes('--out') ? args[args.indexOf('--out') + 1] : null;   // frames on the shared clock
const layout = args.includes('--layout');

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => {
  const f = path.join(root, decodeURIComponent(new URL(q.url, 'http://x').pathname));
  if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.writeHead(200, { 'Content-Type': MIME[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r);
}).listen(0, '127.0.0.1');
await new Promise(r => srv.once('listening', r));
const base = `http://127.0.0.1:${srv.address().port}/${path.basename(dir)}/scene.html?v=${V}`;

const [PW, PHT] = (process.env.SIZE || '1080x1920').split('x').map(Number), OUT = process.env.OUT || 'out', STILLS = process.env.STILLS || 'stills';   // other sizes: SIZE=1320x2868 OUT=out/m STILLS=stills/m
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: PW, height: PHT }, deviceScaleFactor: 1 });
p.on('pageerror', e => { console.error('PAGE ERROR', e); process.exit(1); });
await p.goto(base); await p.waitForFunction(() => window.ready);
await p.addStyleTag({ content: `canvas{width:${PW}px!important;height:${PHT}px!important}` });
const dur = await p.evaluate(() => window.ready), T0 = await p.evaluate(() => window.T0);
const grab = async t => {
  const d = await p.evaluate(async t => { await window.draw(t); return document.getElementById('c').toDataURL('image/png'); }, t);
  return Buffer.from(d.split(',')[1], 'base64');
};
if (args.includes('--events')) fs.writeFileSync(path.join(dir, `events_${V}.json`), JSON.stringify(await p.evaluate(() => window.K), null, 1));
else if (layout) {
  const seen = new Map();
  for (let t = Math.max(T0, dur * pi / pn); t < dur * (pi + 1) / pn; t += .2) for (const m of await p.evaluate(async t => await window.layoutIssues(t), t)) { if (!seen.has(m)) seen.set(m, []); seen.get(m).push(t.toFixed(1)); }
  for (const [m, ts] of seen) console.log(`${m}  @ ${ts[0]}–${ts[ts.length - 1]} s (${ts.length} samples)`);
  console.log(seen.size ? `${seen.size} layout issues` : 'layout clean');
} else if (stills) {
  fs.mkdirSync(path.join(dir, STILLS), { recursive: true });
  for (const t of stills.split(',').map(Number)) fs.writeFileSync(path.join(dir, STILLS, `t_${t}.png`), await grab(t));
} else {
  fs.mkdirSync(path.join(dir, OUT), { recursive: true });
  const out = path.join(dir, OUT, pn > 1 ? `part_${pi}.mp4` : name || 'video_silent.mp4');
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round(dur * FPS), t0 = Date.now();
  const [f0, f1] = range || [Math.floor(n * pi / pn), Math.floor(n * (pi + 1) / pn)];
  for (let i = f0; i < Math.min(n, f1); i++) {
    const buf = await grab(i / FPS);
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0) console.log(`frame ${i}/${n}`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  console.log(`done: ${n} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s`);
}
await b.close(); srv.close();
