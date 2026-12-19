// Renders public/og.png (1200x630) from HTML. Run: node scripts/make-og.mjs
import { createRequire } from 'node:module';
import fs from 'node:fs';
const { chromium } = createRequire(import.meta.url)('playwright');
const font = fs.readFileSync(new URL('../node_modules/@fontsource-variable/inter-tight/files/inter-tight-latin-wght-normal.woff2', import.meta.url)).toString('base64');
const mark = fs.readFileSync(new URL('../public/brand/mark-dark.png', import.meta.url)).toString('base64');
const html = `<!doctype html><html><head><style>
@font-face{font-family:Inter;letter-spacing:0;src:url(data:font/woff2;base64,${font}) format('woff2');font-weight:100 900}
body{margin:0;width:1200px;height:630px;font-family:Inter;letter-spacing:0;background:linear-gradient(180deg,#E9ECF4,#F4F5F7);color:#0A0B0F;display:flex;flex-direction:column;justify-content:center;padding:0 96px;box-sizing:border-box}
.logo{display:flex;align-items:center;gap:14px;font-weight:600;font-size:34px;letter-spacing:-0.03em}
h1{font-size:92px;font-weight:600;letter-spacing:-0.045em;line-height:1.03;margin:40px 0 0}
h1 span{color:#8C919C}

</style></head><body>
<div class="logo"><img src="data:image/png;base64,${mark}" width="52" height="52">OnWise</div>
<h1>Your business, in one chat.<br><span>Agents do the work.<br>You make the call.</span></h1></body></html>`;
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
await p.setContent(html);
await p.screenshot({ path: 'public/og.png' });
await b.close();
console.log('public/og.png written');
