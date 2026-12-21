import { createRequire } from 'module'; const require = createRequire('/opt/node-tools/node_modules/');
const { chromium } = require('playwright'); import http from 'http'; import fs from 'fs'; import path from 'path';
const root = path.resolve('..'); const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); r.end(); return; } r.writeHead(200, { 'Content-Type': f.endsWith('.html') ? 'text/html' : f.endsWith('.woff2') ? 'font/woff2' : 'application/octet-stream' }); r.end(d); }); }).listen(8791);
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto('http://localhost:8791/style-b/board.html'); await p.waitForFunction('window.ok');
for (let i = 0; i < 4; i++) { await p.evaluate(i => window.F[i](), i); await p.locator('canvas').screenshot({ path: `f${i}.png` }); }
await b.close(); srv.close();
