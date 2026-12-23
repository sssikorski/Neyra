// Local preview of the static build (dist/client), with clean URLs and a stub /api/lead.
// Usage: npm run build && npm run preview  ->  http://localhost:4321
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { validateLead } from '../src/lib/lead.ts';

const root = fs.existsSync('dist/client') ? path.resolve('dist/client') : path.resolve('dist');
const port = Number(process.env.PORT || 4321);
const types = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.webp': 'image/webp', '.mp4': 'video/mp4', '.vtt': 'text/vtt', '.woff2': 'font/woff2', '.xml': 'application/xml', '.txt': 'text/plain', '.json': 'application/json' };

function send(res, file, status = 200, range = '') {
  const ext = path.extname(file);
  const headers = { 'content-type': types[ext] || 'application/octet-stream' };
  if (file.includes(`${path.sep}_astro${path.sep}`)) headers['cache-control'] = 'public, max-age=31536000, immutable';
  // video seeking needs byte ranges
  const m = /^bytes=(\d+)-(\d*)$/.exec(range);
  if (m) {
    const size = fs.statSync(file).size;
    const start = Number(m[1]);
    const end = Math.min(m[2] ? Number(m[2]) : size - 1, size - 1);
    res.writeHead(206, { ...headers, 'accept-ranges': 'bytes', 'content-range': `bytes ${start}-${end}/${size}`, 'content-length': end - start + 1 });
    return fs.createReadStream(file, { start, end }).pipe(res);
  }
  res.writeHead(status, headers);
  fs.createReadStream(file).pipe(res);
}

http.createServer((req, res) => {
  const url = new URL(req.url, 'http://x');
  if (url.pathname === '/api/lead' && req.method === 'POST') {
    let body = '';
    req.on('data', (c) => (body += c));
    req.on('end', () => {
      let input = {};
      try { input = JSON.parse(body); } catch { input = Object.fromEntries(new URLSearchParams(body)); }
      const r = validateLead(input);
      if (r.ok && !r.spam) console.log('[lead]', JSON.stringify(r.lead));
      res.writeHead(r.ok ? 200 : 422, { 'content-type': 'application/json' });
      res.end(JSON.stringify(r.ok ? { ok: true } : r));
    });
    return;
  }
  const p = decodeURIComponent(url.pathname);
  const candidates = [path.join(root, p), path.join(root, `${p}.html`), path.join(root, p, 'index.html')];
  const file = candidates.find((f) => f.startsWith(root) && fs.existsSync(f) && fs.statSync(f).isFile());
  if (file) return send(res, file, 200, req.headers.range);
  send(res, path.join(root, '404.html'), 404);
}).listen(port, () => console.log(`Preview on http://localhost:${port}`));
