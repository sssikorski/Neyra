// Copy check over the built site (dist/client/**/*.html) and src/content.
// Fails on banned words, "Ghostdrive", and ROADMAP features (not built, so not on the site).
// Usage: npm run build && npm run check:copy
import fs from 'node:fs';
import path from 'node:path';

const BANNED = [
  'never', 'any', 'anyone', 'anything', 'anywhere', 'nothing', 'every', 'everyone', 'everything', 'everywhere',
  '100%', '99%', 'instant', 'instantly', 'one-click', 'self-learning', 'fully autonomous', 'autonomous',
  'seamless', 'seamlessly', 'revolutionary', 'leverage', 'unlock', 'unlocks', 'unlocked', 'synergy',
  'AI-powered', '10x', 'Ghostdrive', 'zero-knowledge', 'replaces your team', 'does everything',
  'trusted by', 'testimonial',
];
// ROADMAP items: not on the site.
const ROADMAP = ['WhatsApp', 'Telegram', 'push notification', 'billing', 'Bahasa', 'public company pages', 'delivered at the time'];

const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const re = (w) => new RegExp(`(?<![\\w-])${esc(w)}(?![\\w-])`, 'i');

const root = fs.existsSync('dist/client') ? 'dist/client' : 'dist';
const walk = (d) => fs.readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(path.join(d, e.name)) : [path.join(d, e.name)]));

function visibleText(html) {
  return html
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<(meta|img)\b[^>]*?(content|alt)="([^"]*)"[^>]*>/gi, ' $3 ') // keep meta descriptions and alt text
    .replace(/aria-label="([^"]*)"/gi, '> $1 <')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&#39;|&apos;/g, "'").replace(/&quot;/g, '"').replace(/&amp;/g, '&')
    .replace(/\s+/g, ' ');
}

const problems = [];
for (const file of walk(root).filter((f) => f.endsWith('.html'))) {
  let text = visibleText(fs.readFileSync(file, 'utf8'));
  const page = '/' + path.relative(root, file).replace(/(index)?\.html$/, '').replace(/\/$/, '');
  for (const w of BANNED) {
    const m = text.match(re(w));
    if (m) problems.push(`${page}: banned "${w}" ... ${text.slice(Math.max(0, m.index - 40), m.index + 40)}`);
  }
  if (page === '/product') {
  }
  // Competitor names are fine in the comparison section, not as integrations elsewhere.
  const unnamed = visibleText(fs.readFileSync(file, 'utf8').replace(/<section[^>]*data-named[\s\S]*?<\/section>/g, ' '));
  for (const w of ROADMAP) {
    const text = unnamed;
    const m = text.match(re(w));
    if (m) problems.push(`${page}: roadmap term "${w}" (not built) ... ${text.slice(Math.max(0, m.index - 40), m.index + 40)}`);
  }
}
// Source content too (catches copy not yet on a page).
for (const file of walk('src/content')) {
  const text = fs.readFileSync(file, 'utf8');
  for (const w of BANNED) if (re(w).test(text)) problems.push(`${file}: banned "${w}"`);
}

if (problems.length) {
  console.error(`Copy check: ${problems.length} problem(s)\n` + problems.map((p) => ' - ' + p).join('\n'));
  process.exit(1);
}
console.log('Copy check: clean (banned words, Ghostdrive, roadmap features).');
