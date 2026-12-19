// Renders public/og.png (1200x630) from HTML. Run: node scripts/make-og.mjs
import { createRequire } from 'node:module';
import fs from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const font = fs.readFileSync(new URL('../node_modules/@fontsource-variable/inter/files/inter-latin-wght-normal.woff2', import.meta.url)).toString('base64');
const html = `<!doctype html><html><head><style>
@font-face{font-family:Inter;src:url(data:font/woff2;base64,${font}) format('woff2');font-weight:100 900}
body{margin:0;width:1200px;height:630px;font-family:Inter;background:linear-gradient(180deg,#E9ECF4,#F4F5F7);color:#0A0B0F;display:flex;flex-direction:column;justify-content:center;padding:0 96px;box-sizing:border-box}
.logo{display:flex;align-items:center;gap:14px;font-weight:600;font-size:34px;letter-spacing:-0.03em}
h1{font-size:96px;font-weight:600;letter-spacing:-0.03em;line-height:1.02;margin:44px 0 20px}
p{font-size:38px;color:#5E6370;margin:0;letter-spacing:-0.02em;font-weight:500}
</style></head><body>
<div class="logo"><svg width="52" height="52" viewBox="0 0 28 28"><rect width="28" height="28" rx="9" fill="#2C55F0"/><path d="M8 10.5c0-1.4 1.1-2.5 2.5-2.5h7c1.4 0 2.5 1.1 2.5 2.5v5c0 1.4-1.1 2.5-2.5 2.5h-4.2L10 20.6V18c-1.1-.2-2-1.2-2-2.4v-5.1Z" fill="#fff"/></svg>OnWise</div>
<h1>Your business,<br>in one chat.</h1><p>Agents do the work. You make the call.</p></body></html>`;
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
await p.setContent(html);
await p.screenshot({ path: 'public/og.png' });
await b.close();
console.log('public/og.png written');
