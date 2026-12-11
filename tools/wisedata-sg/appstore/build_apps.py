"""Wise Store page of wisedata.sg (/apps/): a use-case advisor, then Wise Office as one product with its plans,
and its apps as a phone home screen in two layers: L2 Wise Office and L3 OnWise on top of it.

Tapping an icon opens an App Store style sheet. One Buy button opens an order dialog (sent to be@wisedata.sg
through the site's Web3Forms key). Content lives in apps.json (office apps borrow their copy from
office/content.json), layout in apps.css and apps.js next to this file. The header, menu, footer and
site.css are the site's own.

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

FORM_KEY = re.search(r"KEY='([0-9a-f-]+)'", open(os.path.join(ROOT, 'seed', 'seed.js'), encoding='utf8').read()).group(1)

ICONS = {
    # Enterprise and Data Room apps
    'node': '<rect x="4" y="4" width="16" height="6" rx="1.5"/><rect x="4" y="14" width="16" height="6" rx="1.5"/><path d="M8 7h.01M8 17h.01M12 10v4"/>',
    'room': '<rect x="3.5" y="4" width="17" height="5" rx="1.2"/><path d="M5 9v9.5A1.5 1.5 0 0 0 6.5 20h11a1.5 1.5 0 0 0 1.5-1.5V9"/><path d="M10 13h4"/>',
    'search': '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.2-4.2M8.5 11h5"/>',
    'compute': '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
    'notes': '<path d="M6 3.5h9l3 3V20.5H6z"/><path d="M9 10h6M9 13.5h6M9 17h4"/>',
    'desktop': '<rect x="3" y="4.5" width="18" height="12" rx="2"/><path d="M9 20.5h6M12 16.5v4"/>',
    'ledger': '<rect x="3.5" y="9" width="5" height="6" rx="1"/><rect x="9.5" y="9" width="5" height="6" rx="1"/><rect x="15.5" y="9" width="5" height="6" rx="1"/><path d="M8.5 12h1M14.5 12h1"/>',
    'deploy': '<path d="M12 3l7 4v5c0 4.4-3 7.6-7 9-4-1.4-7-4.6-7-9V7z"/><path d="M9 12l2 2 4-4"/>',
    # Wise Office (same drawings as the Wise Office pages)
    'agents': '<circle cx="12" cy="8" r="3.2"/><path d="M5.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5"/><path d="M18 4.5l1.5 1.5L22 3.5"/>',
    'terminal': '<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M7 10l3 2.5L7 15M12.5 15H17"/>',
    'drive': '<path d="M3.5 7.5a2 2 0 0 1 2-2h4l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2z"/><rect x="9.5" y="12" width="5" height="4" rx="1"/><path d="M10.5 12v-1a1.5 1.5 0 0 1 3 0v1"/>',
    'docs': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 15h5M10 18h3"/>',
    'sign': '<path d="M4 17c2.5 0 3.5-6 5.5-6S11 16 13 16s2.2-3 3.5-3 1.5 2 3.5 2"/><path d="M4 21h16"/>',
    'meet': '<rect x="3" y="6" width="13" height="12" rx="2.5"/><path d="M16 10.5l5-3v9l-5-3"/>',
    'vault': '<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 7l2.5 2.5M14 9l2 2"/>',
    'radar': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><path d="M12 12l6-5"/>',
    'city': '<path d="M12 3l7.8 4.5v9L12 21l-7.8-4.5v-9z"/><path d="M12 12l7.8-4.5M12 12v9M12 12L4.2 7.5"/>',
    # OnWise
    'chat': '<path d="M4.5 6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H11l-4.5 3.5v-3.5a2 2 0 0 1-2-2z"/>',
    'call': '<path d="M6.5 4h3l1.5 4-2 1.5a10 10 0 0 0 5.5 5.5L16 13l4 1.5v3a2 2 0 0 1-2.2 2A15.5 15.5 0 0 1 4.5 6.2 2 2 0 0 1 6.5 4z"/>',
    'agentchat': '<path d="M4.5 6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H11l-4.5 3.5v-3.5a2 2 0 0 1-2-2z"/><circle cx="12" cy="9.5" r="1.8"/><path d="M9 14c.6-1.3 1.7-2 3-2s2.4.7 3 2"/>',
    'delegate': '<path d="M4 12h12M12 7l5 5-5 5"/><path d="M20 5v14"/>',
    'person': '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c1-3.8 3.7-5.5 7-5.5s6 1.7 7 5.5"/>',
    'market': '<path d="M4 9l1.5-4.5h13L20 9"/><path d="M4 9h16v2a2.7 2.7 0 0 1-5.3 0 2.7 2.7 0 0 1-5.4 0A2.7 2.7 0 0 1 4 11z"/><path d="M5.5 13v6.5h13V13"/>',
}


def glyph(key: str) -> str:
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>') % ICONS[key]




OFFICE = DATA['office']
LAYERS = DATA['layers']
CONTENT = json.load(open(os.path.join(ROOT, 'office', 'content.json'), encoding='utf8'))['products']
APP_COUNT = sum(len(lay['apps']) for lay in LAYERS)
CLOSE_SVG = ('<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" '
             'stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>')


def details(app: dict) -> dict:
    """Subtitle, lede and highlights of an app: office apps take theirs from office/content.json."""
    if app.get('from'):
        c = CONTENT[app['from']]
        return {'short': c['h1'], 'lede': c['lede'], 'points': [(p['t'], p['d']) for p in c['points']]}
    return {'short': app['short'], 'lede': app['lede'], 'points': [tuple(p) for p in app['points']]}


def tile(app: dict, size: str) -> str:
    return '<span class="aps-ico aps-ico-%s" style="--c:%s">%s</span>' % (size, e(app['color']), glyph(app['icon']))


def app_icon(app: dict, lay: dict) -> str:
    badge = '<span class="aps-bd">%s</span>' % e(app['tag']) if app.get('tag') else ''
    label = app['name'] + (', ' + app['tag'] if app.get('tag') else '')
    return ('<li><button type="button" class="aps-app" data-app="{id}" aria-label="{al}" aria-haspopup="dialog">'
            '{tile}{badge}<span class="aps-lb">{n}</span></button></li>').format(
        id=e(app['id']), al=e(label), tile=tile(app, 'm'), badge=badge, n=e(app['name']))


def get_button(app: dict, lay: dict) -> str:
    if lay['id'] == 'l3':
        return '<button type="button" class="aps-get" data-waitlist="onwise">Get</button>'
    plan = ' data-plan="Enterprise"' if app.get('tag') == 'Enterprise' else ''
    return '<button type="button" class="aps-get" data-buy="office"%s>Get</button>' % plan


def included(app: dict, lay: dict) -> str:
    if lay['id'] == 'l3':
        if app.get('tag') == 'Pro':
            return 'Comes with OnWise Pro, <span class="px" data-nocur>US$9.99</span> a month billed by Apple.'
        return 'Included free in OnWise with every Wise Office plan.'
    if app.get('tag') == 'Enterprise':
        return 'Included in the Wise Office Enterprise and Sovereign plans.'
    return 'Included in every Wise Office plan, from Team to Sovereign.'


def app_detail(app: dict, lay: dict) -> str:
    d = details(app)
    tag = '<span class="aps-dt">%s</span>' % e(app['tag']) if app.get('tag') else ''
    points = ''.join('<li><b>%s</b><span>%s</span></li>' % (e(t), e(x)) for t, x in d['points'])
    return f"""<article class="aps-det" data-app="{e(app['id'])}">
  <div class="aps-dh">
    {tile(app, 'l')}
    <div class="aps-dn">
      <h2 class="aps-st">{e(app['name'])}</h2>
      <p class="aps-ds">{e(d['short'])}</p>
      <p class="aps-dl"><span class="aps-l">{e(lay['layer'])}</span>{e(lay['name'])}{tag}</p>
    </div>
  </div>
  <div class="aps-dg">{get_button(app, lay)}<span class="aps-di">{included(app, lay)}</span></div>
  <p class="aps-dle">{e(d['lede'])}</p>
  <span class="aps-k">Highlights</span>
  <ul class="aps-hl">{points}</ul>
</article>"""


def plan_picker() -> str:
    tabs = ''.join('<button type="button" class="aps-seg-b" data-plan="{n}" aria-pressed="{on}">{n}</button>'.format(
        n=e(p['name']), on='true' if i == 1 else 'false') for i, p in enumerate(OFFICE['plans']))
    prices = ''.join(('<div class="aps-pr" data-plan="{n}"{hid}><span class="aps-pp"><b>{pr}</b><i>{per}</i></span>'
                      '<span class="aps-pf">{fit}</span></div>').format(
        n=e(p['name']), pr=e(p['price']), per=e(p['per']), fit=e(p['fit']), hid='' if i == 1 else ' hidden')
        for i, p in enumerate(OFFICE['plans']))
    return f"""<div class="aps-plan">
      <div class="aps-seg" role="group" aria-label="Plan">{tabs}</div>
      {prices}
      <div class="aps-buyr">
        <button type="button" class="btn btn-primary aps-buyb" data-buy="office">{e(OFFICE['buy'])}</button>
        <div class="cur-tg" role="group" aria-label="Currency"><button type="button" data-cur="sgd" aria-pressed="true">S$ SGD</button><button type="button" data-cur="usd" aria-pressed="false">US$ USD</button></div>
      </div>
    </div>"""


def product_header() -> str:
    o = OFFICE
    return f"""<section class="aps-prod" aria-labelledby="aps-on">
    <div class="aps-pid">
      <span class="aps-logo" style="background-image:var({e(o['logo'])})" aria-hidden="true"></span>
      <div>
        <h2 id="aps-on">{e(o['name'])}</h2>
        <p class="aps-sub">{e(o['subtitle'])}</p>
        <p class="aps-ptx">{e(o['text'])}</p>
      </div>
    </div>
    <ul class="aps-facts">
      <li><b>2</b><span>layers</span></li>
      <li><b>{APP_COUNT}</b><span>apps</span></li>
      <li><b>4</b><span>plans</span></li>
      <li><b>Yours</b><span>keys</span></li>
    </ul>
    {plan_picker()}
  </section>"""


def layer(lay: dict) -> str:
    icons = ''.join(app_icon(a, lay) for a in lay['apps'])
    return f"""<section class="aps-lay" data-layer="{e(lay['id'])}" id="{e(lay['id'])}" aria-labelledby="apsl-{e(lay['id'])}">
    <div class="aps-lh">
      <span class="aps-lgo" style="background-image:var({e(lay['logo'])})" aria-hidden="true"></span>
      <div>
        <h2 id="apsl-{e(lay['id'])}"><span class="aps-l">{e(lay['layer'])}</span>{e(lay['name'])}<span class="aps-n">{len(lay['apps'])} apps</span></h2>
        <p class="aps-role">{e(lay['role'])}</p>
      </div>
    </div>
    <div class="aps-home"><ul class="aps-grid">{icons}</ul></div>
    <p class="aps-lnote">{e(lay['note'])}</p>
  </section>"""


def segments() -> str:
    btns = ['<button type="button" class="aps-tab" data-filter="all" aria-pressed="true">All apps</button>']
    btns += ['<button type="button" class="aps-tab" data-filter="{id}" aria-pressed="false">{l} {n}</button>'.format(
        id=e(x['id']), l=e(x['layer']), n=e(x['name'])) for x in LAYERS]
    return '<div class="aps-tabs" role="group" aria-label="Show apps">%s</div>' % ''.join(btns)


def sheet() -> str:
    dets = '\n'.join(app_detail(a, lay) for lay in LAYERS for a in lay['apps'])
    return f"""<div class="aps-m aps-sm" id="aps-s" hidden>
  <div class="aps-mb" data-sclose></div>
  <div class="aps-sheet" role="dialog" aria-modal="true" aria-labelledby="aps-st">
    <span class="aps-grab" aria-hidden="true"></span>
    <button type="button" class="aps-x" data-sclose aria-label="Close">{CLOSE_SVG}</button>
    <div id="aps-sb"></div>
  </div>
</div>
<div id="aps-dets" hidden>
{dets}
</div>"""


def order_dialog() -> str:
    opts = ''.join('<label class="aps-opt"><input type="radio" name="plan" value="{n}"{chk}>'
                   '<span><b>{n}</b><b>{pr}</b><i>{per}</i><small>{fit}</small></span></label>'.format(
                       n=e(p['name']), pr=e(p['price']), per=e(p['per']), fit=e(p['fit']),
                       chk=' checked' if i == 1 else '') for i, p in enumerate(OFFICE['plans']))
    return f"""<div class="aps-m" id="aps-m" hidden data-key="{e(FORM_KEY)}">
  <div class="aps-mb" data-close></div>
  <div class="aps-dlg" role="dialog" aria-modal="true" aria-labelledby="aps-mt">
    <button type="button" class="aps-x" data-close aria-label="Close">{CLOSE_SVG}</button>
    <span class="aps-k">Order</span>
    <h2 id="aps-mt">{e(OFFICE['buy'])}</h2>
    <form id="aps-form" novalidate>
      <fieldset class="aps-fs"><legend>Plan</legend>{opts}</fieldset>
      <div class="aps-two">
        <label>Name<input name="name" autocomplete="name" required></label>
        <label>Work email<input name="email" type="email" autocomplete="email" required></label>
      </div>
      <div class="aps-two">
        <label>Company<input name="company" autocomplete="organization"></label>
        <label><span>People <span class="aps-o">(optional)</span></span><input name="people" inputmode="numeric"></label>
      </div>
      <label><span>About your office <span class="aps-o">(optional)</span></span><textarea name="usecase" rows="3"></textarea></label>
      <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true" class="aps-hp">
      <button class="btn btn-primary" type="submit">Send order</button>
      <p class="aps-note" id="aps-note" role="status"></p>
      <p class="aps-fine">{e(DATA['order_note'])} See our <a href="/privacy/">Privacy Policy</a>.</p>
    </form>
  </div>
</div>"""


def advisor() -> str:
    a = DATA['advisor']
    chips = ''.join('<button type="button" class="aps-chip" data-prompt="%s">%s</button>' % (e(t), e(l)) for l, t in a['prompts'])
    cfg = {'rules': a['rules'], 'sovereign': a['sovereign_re'],
           'apps': {x['name']: x['id'] for lay in LAYERS for x in lay['apps']}}
    cfg_json = json.dumps(cfg, ensure_ascii=False).replace('</', '<\\/')
    return f"""<section class="aps-adv" aria-labelledby="aps-advt">
    <h2 id="aps-advt">{e(a['title'])}</h2>
    <div class="aps-cmp">
      <label for="aps-uc" class="sr">Describe your office</label>
      <textarea id="aps-uc" rows="4" placeholder="{e(a['placeholder'])}"></textarea>
      <div class="aps-cmpf">
        <div class="aps-chips" aria-label="Add a section">{chips}</div>
        <div class="aps-cmpr">
          <label class="aps-ppl"><span>People</span><input id="aps-ppl" inputmode="numeric" placeholder="40" maxlength="6"></label>
          <button type="button" class="aps-go" id="aps-go" aria-label="Suggest my setup"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button>
        </div>
      </div>
    </div>
    <p class="aps-hint" id="aps-hint">Tell us about your office, your routine, what costs the most, what hurts, and what makes money.</p>
    <div class="aps-res" id="aps-res" hidden aria-live="polite"></div>
    <p class="aps-advn" id="aps-advn" hidden>{e(a['note'])}</p>
    <script type="application/json" id="aps-adv">{cfg_json}</script>
  </section>"""


def page() -> str:
    p = DATA['page']
    main = f"""<section class="aps-wrap">
  <div class="aps-head">
    <div class="crumb"><a href="/">Wise Data</a><i>/</i><span>{e(p['title'])}</span></div>
    <h1>{e(p['title'])}</h1>
  </div>
  {advisor()}
  {product_header()}
  {segments()}
  <div class="aps-list" id="aps-list" data-f="all">
  {''.join(layer(x) for x in LAYERS)}
  </div>
  <p class="aps-foot">{e(p['foot'])}</p>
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
{sheet()}
{order_dialog()}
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
    print('wrote /apps/ with', len(LAYERS), 'layers and', APP_COUNT, 'apps')


if __name__ == '__main__':
    main()
