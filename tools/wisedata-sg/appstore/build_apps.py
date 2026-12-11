"""App Store page of wisedata.sg (/apps/): the three layers of the stack as a catalogue of apps.

L1 Ghostdrive Enterprise, L2 Wise Office, L3 OnWise. Cards in a storefront, a detail view per app with
Back to Store and Prev / Next, filtering by layer and search. Content lives in apps.json, layout in
apps.css and apps.js next to this file. The header, menu, footer and site.css are the site's own.

Run after build_office.py (it needs assets/site.css and the full index.html)."""
import html
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.environ.get('WD_OUT', os.path.join(ROOT, '..', '..', 'wisedata-sg'))
SRC = open(os.path.join(OUT, 'index.html'), encoding='utf8').read()
DATA = json.load(open(os.path.join(HERE, 'apps.json'), encoding='utf8'))
CSS = open(os.path.join(HERE, 'apps.css'), encoding='utf8').read()
JS = open(os.path.join(HERE, 'apps.js'), encoding='utf8').read()
e = lambda t: html.escape(t, quote=True)  # noqa: E731

BASES = {'v-home': '/', 'v-office': '/office/', 'v-dc': '/datacentre/', 'v-gd': '/ghostdrive/', 'v-wee': '/onwise/'}


def grab(tag_open: str, tag_close: str) -> str:
    a = SRC.index(tag_open)
    return SRC[a:SRC.index(tag_close, a) + len(tag_close)]


def fix_hash_links(block: str) -> str:
    """'#x' links only work inside the single-page app: point them at the right product page."""
    def per_view(m):
        v = next((k for k in BASES if re.search(r'\b%s\b' % k, m.group(1))), None)
        return re.sub(r'href="#', 'href="%s#' % BASES.get(v, '/'), m.group(0))
    block = re.sub(r'<(?:nav|div)\s+class="([^"]*\bv-(?:home|office|dc|gd|wee)\b[^"]*)"[^>]*>.*?</(?:nav|div)>',
                   per_view, block, flags=re.S)
    block = re.sub(r'<a class="([^"]*\bv-(?:home|office|dc|gd|wee)\b[^"]*)" href="#[^"]*">', per_view, block)
    return block.replace('href="#', 'href="/#')


HEADER = fix_hash_links(grab('<header class="nav">', '</header>'))
# the home view's Explore links, shown on this page (data-view="apps" hides every v-* block)
FOOTER = fix_hash_links(grab('<footer>', '</footer>')).replace('<nav class="v-home" aria-label="Footer">', '<nav aria-label="Footer">', 1)
SEED = (open(os.path.join(ROOT, 'seed', 'seed.html'), encoding='utf8').read().strip() + '\n<script>\n'
        + open(os.path.join(ROOT, 'seed', 'seed.js'), encoding='utf8').read().strip() + '\n</script>')
MENU_JS = """(function(){const b=document.getElementById('burger'),m=document.getElementById('menu');if(!b||!m)return;
function o(x){b.setAttribute('aria-expanded',String(x));m.hidden=!x;b.closest('.nav').classList.toggle('open',x);if(x){const f=m.querySelector('a');f&&f.focus({preventScroll:true})}}
b.addEventListener('click',()=>o(m.hidden));m.addEventListener('click',ev=>{if(ev.target.closest('a'))o(false)});
document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&!m.hidden){o(false);b.focus()}});
document.addEventListener('click',ev=>{if(!m.hidden&&!ev.target.closest('.nav'))o(false)})})();"""

ICONS = {
    'l1': '<path d="M5 7.5c0-1.7 3.1-3 7-3s7 1.3 7 3-3.1 3-7 3-7-1.3-7-3z"/><path d="M5 7.5v4.5c0 1.7 3.1 3 7 3s7-1.3 7-3V7.5"/>'
          '<path d="M5 12v4.5c0 1.7 3.1 3 7 3s7-1.3 7-3V12"/>',
    'l2': '<rect x="4" y="4" width="7" height="7" rx="1.6"/><rect x="13" y="4" width="7" height="7" rx="1.6"/>'
          '<rect x="4" y="13" width="7" height="7" rx="1.6"/><path d="M16.5 13.5v6M13.5 16.5h6"/>',
    'l3': '<path d="M4.5 6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H11l-4.5 3.5v-3.5h0a2 2 0 0 1-2-2z"/>'
          '<circle cx="9" cy="10.5" r="1"/><circle cx="12" cy="10.5" r="1"/><circle cx="15" cy="10.5" r="1"/>',
}


def icon(key: str, size: str) -> str:
    return ('<span class="aps-ic aps-ic-%s" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg></span>') % (size, ICONS[key])


def layer_tag(app: dict) -> str:
    return '<span class="aps-l">%s</span>' % e(app['layer'])


def card(app: dict) -> str:
    return ('<li class="aps-card" data-app="{id}" data-layer="{lk}" data-q="{q}">'
            '<button type="button" class="aps-open" data-open="{id}" aria-label="Open {name}">'
            '{icon}<span class="aps-cbody">{tag}<b>{name}</b><span class="aps-tl">{tagline}</span></span>'
            '<span class="aps-get">Details</span></button></li>').format(
        id=e(app['id']), lk=e(app['layer'].lower()), name=e(app['name']), tagline=e(app['tagline']),
        q=e(' '.join([app['name'], app['layer'], app['role'], app['tagline']] + app.get('keywords', [])).lower()),
        icon=icon(app['layer'].lower(), 'm'), tag=layer_tag(app) + '<span class="aps-role">%s</span>' % e(app['role']))


def blocks(app: dict) -> str:
    out = []
    for b in app['blocks']:
        items = ''.join('<li>%s</li>' % e(i) for i in b['items'])
        out.append('<section class="aps-blk"><h3>%s</h3><ul>%s</ul></section>' % (e(b['title']), items))
    return ''.join(out)


def links(app: dict) -> str:
    if not app.get('modules'):
        return ''
    chips = ''.join('<a href="%s">%s</a>' % (e(h), e(n)) for n, h in app['modules'])
    return '<div class="aps-mods"><span class="aps-k">%s</span><div>%s</div></div>' % (e(app['modules_title']), chips)


def cta(app: dict) -> str:
    c = app['cta']
    primary = ('<button type="button" class="btn btn-primary" data-waitlist="onwise">%s</button>' % e(c['label'])
               if c.get('waitlist') else '<a class="btn btn-primary" href="%s">%s</a>' % (e(c['href']), e(c['label'])))
    return primary + '<a class="btn btn-ghost" href="%s">%s</a>' % (e(app['page']), e('Open product page'))


def detail(app: dict, i: int, apps: list) -> str:
    prev_app, next_app = apps[i - 1], apps[(i + 1) % len(apps)]
    return f"""<article class="aps-d" id="app-{e(app['id'])}" data-app="{e(app['id'])}" hidden aria-labelledby="apsh-{e(app['id'])}">
  <div class="aps-dtop">
    <button type="button" class="aps-back" data-back>&larr; Back to Store</button>
    <nav class="aps-pn" aria-label="Other apps">
      <button type="button" data-open="{e(prev_app['id'])}" aria-label="Previous: {e(prev_app['name'])}">&larr; <span>{e(prev_app['layer'])}</span></button>
      <button type="button" data-open="{e(next_app['id'])}" aria-label="Next: {e(next_app['name'])}"><span>{e(next_app['layer'])}</span> &rarr;</button>
    </nav>
  </div>
  <header class="aps-dh">
    {icon(app['layer'].lower(), 'l')}
    <div>
      <div class="aps-dmeta">{layer_tag(app)}<span class="aps-role">{e(app['role'])}</span></div>
      <h2 id="apsh-{e(app['id'])}">{e(app['name'])}</h2>
      <p class="aps-pos">{e(app['positioning'])}</p>
      <div class="aps-cta">{cta(app)}</div>
    </div>
  </header>
  <div class="aps-blks">{blocks(app)}</div>
  {links(app)}
</article>"""


def stack(apps: list) -> str:
    steps = ''.join('<button type="button" class="aps-sx" data-filter="{lk}"><span class="aps-l">{l}</span><b>{n}</b><span>{r}</span></button>'
                    .format(lk=e(a['layer'].lower()), l=e(a['layer']), n=e(a['name']), r=e(a['role'])) for a in apps)
    return '<div class="aps-stack" aria-label="How the layers stack">%s</div>' % steps


def page() -> str:
    apps = DATA['apps']
    filters = '<button type="button" class="aps-f" data-filter="all" aria-pressed="true">All</button>' + ''.join(
        '<button type="button" class="aps-f" data-filter="{lk}" aria-pressed="false"><span class="aps-l">{l}</span>{n}</button>'
        .format(lk=e(a['layer'].lower()), l=e(a['layer']), n=e(a['short'])) for a in apps)
    grid = ''.join(card(a) for a in apps)
    details = '\n'.join(detail(a, i, apps) for i, a in enumerate(apps))
    p = DATA['page']
    main = f"""<section class="aps-wrap">
  <div class="aps-store" id="aps-store">
    <div class="aps-head">
      <div class="crumb"><a href="/">Wise Data</a><i>/</i><span>App Store</span></div>
      <h1>{e(p['title'])}</h1>
      <p class="aps-lede">{e(p['lede'])}</p>
    </div>
    <div class="aps-bar" role="toolbar" aria-label="Filter apps">
      <div class="aps-fs">{filters}</div>
      <label class="aps-s"><span class="sr">Search apps</span><svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4 4"/></svg><input type="search" id="aps-q" placeholder="Search apps" autocomplete="off"></label>
    </div>
    {stack(apps)}
    <ul class="aps-grid" id="aps-grid">{grid}</ul>
    <p class="aps-empty" id="aps-empty" hidden>No apps match. <button type="button" data-filter="all">Show all</button></p>
    <p class="aps-foot">{e(p['foot'])}</p>
  </div>
  <div class="aps-dv" id="aps-dv">
{details}
  </div>
</section>"""
    url = 'https://wisedata.sg/apps/'
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p['seo_title'])}</title>
<meta name="description" content="{e(p['seo_desc'])}">
<meta name="theme-color" content="#05070D">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Wise Data">
<meta property="og:title" content="{e(p['seo_title'])}">
<meta property="og:description" content="{e(p['seo_desc'])}">
<meta property="og:url" content="{url}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/favicon.png">
<link rel="preload" href="/fonts/inter-tight-1bf6b3.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="stylesheet" href="/assets/site.css">
<style id="aps-css">
{CSS}
</style>
</head>
<body data-view="apps" class="sub aps-page">
{HEADER}
<main class="sub aps-main">
{main}
</main>
{FOOTER}
<script>
{MENU_JS}
{JS}
</script>
{SEED}
</body>
</html>
"""


def main() -> None:
    d = os.path.join(OUT, 'apps')
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w', encoding='utf8') as f:
        f.write(page())
    print('wrote /apps/ with', len(DATA['apps']), 'apps')


if __name__ == '__main__':
    main()
