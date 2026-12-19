// Full-page screenshots + horizontal-overflow check.
// Usage: node scripts/screenshots.mjs <outDir> [paths...]  (needs the preview server on :4321)
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright'); // pre-installed globally
const [out = 'screenshots', ...paths] = process.argv.slice(2);
const pages = paths.length ? paths : ['/'];
const widths = (process.env.WIDTHS || '390,1280').split(',').map(Number);
const browser = await chromium.launch();
for (const w of widths) {
  const ctx = await browser.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: Number(process.env.DSF || 1), reducedMotion: 'reduce' });
  const page = await ctx.newPage();
  for (const p of pages) {
    await page.goto(`http://localhost:4321${p}`, { waitUntil: 'networkidle' });
    for (let y = 0; y < 20000; y += 600) { await page.evaluate((y) => window.scrollTo(0, y), y); await page.waitForTimeout(40); }
    await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(300);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    const name = (p === '/' ? 'home' : p.slice(1).replace(/\//g, '-')) + `-${w}.png`;
    await page.screenshot({ path: `${out}/${name}`, fullPage: true });
    console.log(`${p} @${w}: overflow=${overflow}px -> ${name}`);
  }
  await ctx.close();
}
await browser.close();
