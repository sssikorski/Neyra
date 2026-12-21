// usage: node render.mjs                 -> out/video_silent.mp4 (1080x1920, 30 fps)
//        node render.mjs --stills 1,5,9   -> stills/t_<sec>.png
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT_PATH || '/opt/node-tools/node_modules/playwright');
import { spawn } from 'child_process';
import fs from 'fs';
import path from 'path';
import url from 'url';
const dir = path.dirname(url.fileURLToPath(import.meta.url));
const FPS = 30;
const args = process.argv.slice(2);
const stills = args.includes('--stills') ? args[args.indexOf('--stills') + 1] : null;

const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
p.on('pageerror', e => { console.error('PAGE ERROR', e); process.exit(1); });
await p.goto(url.pathToFileURL(path.join(dir, 'scene.html')).href);
await p.addStyleTag({ content: 'canvas{width:1080px!important;height:1920px!important}' });
await p.evaluate(() => window.ready);
const dur = await p.evaluate(() => window.DUR);
const grab = async t => {
  const d = await p.evaluate(t => { window.draw(t); return document.getElementById('c').toDataURL('image/png'); }, t);
  return Buffer.from(d.split(',')[1], 'base64');
};
if (stills) {
  fs.mkdirSync(path.join(dir, 'stills'), { recursive: true });
  for (const t of stills.split(',').map(Number)) fs.writeFileSync(path.join(dir, 'stills', `t_${t}.png`), await grab(t));
} else {
  fs.mkdirSync(path.join(dir, 'out'), { recursive: true });
  const out = path.join(dir, 'out', 'video_silent.mp4');
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-r', String(FPS), out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const n = Math.round(dur * FPS), t0 = Date.now();
  for (let i = 0; i < n; i++) {
    const buf = await grab(i / FPS);
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 90 === 0) console.log(`frame ${i}/${n}`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
  console.log(`done: ${n} frames in ${((Date.now() - t0) / 1000).toFixed(0)}s`);
}
await b.close();
