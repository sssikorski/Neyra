"""Wise Store page of wisedata.sg (/apps/): Wise Office as one product with its plans,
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
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import usecases  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.environ.get('WD_OUT', os.path.join(ROOT, '..', '..', 'wisedata-sg'))
SRC = open(os.path.join(OUT, 'index.html'), encoding='utf8').read()
DATA = json.load(open(os.path.join(HERE, 'apps.json'), encoding='utf8'))
DIAG = os.path.join(ROOT, 'diagnose')


def _read(*parts: str) -> str:
    with open(os.path.join(*parts), encoding='utf8') as f:
        return f.read()


CSS = '\n'.join([_read(HERE, 'apps.css'), _read(DIAG, 'diag.css'), _read(HERE, 'usecases.css')])
JS = '\n'.join([_read(HERE, 'apps.js'), _read(HERE, 'usecases.js'), _read(DIAG, 'diag.js')])


def diag_block() -> str:
    """The home-page diagnosis, reworded for one use case and placed inside the store wrapper."""
    h = _read(DIAG, 'diag.html')
    swaps = [
        ('class="band bt dg" id="h-diag"', 'class="dg" id="describe"'),
        ('<div class="wrap dg-grid">', '<div class="dg-grid">'),
        ('<h2 id="dgTitle">', '<h2 id="dgTitle" class="dg-h2s">'),
        ('<span class="hm-k">Free diagnosis</span>', '<span class="hm-k">Your use case</span>'),
        ('Where is your team <span class="dg-h2b">losing time?</span>', 'Describe <span class="dg-h2b">your use case.</span>'),
        ('Describe your company the way you would brief a consultant: your team, the work, where the hours go and what you want to change. '
         'In two minutes you see which processes AI can take over, which of our products cover them today, and what we would build around your workflow.',
         'Tell us the process, who does it today and where the time goes. We pick the plan that fits and show what AI can take over.'),
        ('\n      <p class="dg-how2">Type it, dictate it, or let your own AI draft it with our prompt.</p>', ''),
        ('Tell us your team size and what you do, where time is lost, and what you want to achieve.',
         'For example: three people in finance key 400 supplier invoices a month by hand and match them to orders. We want them to handle only the exceptions.'),
    ]
    for a, b in swaps:
        assert a in h, a[:40]
        h = h.replace(a, b)
    return h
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
# The store footer has no brand block: no logo, tagline or company address.
FOOTER = re.sub(r'\s*<div class="ft-brand">.*?</address>\s*</div>', '', FOOTER, count=1, flags=re.S)
SEED = (open(os.path.join(ROOT, 'seed', 'seed.html'), encoding='utf8').read().strip() + '\n<script>\n'
        + open(os.path.join(ROOT, 'seed', 'seed.js'), encoding='utf8').read().strip() + '\n</script>')
MENU_JS = """(function(){const b=document.getElementById('burger'),m=document.getElementById('menu');if(!b||!m)return;
function o(x){b.setAttribute('aria-expanded',String(x));m.hidden=!x;b.closest('.nav').classList.toggle('open',x);if(x){const f=m.querySelector('a');f&&f.focus({preventScroll:true})}}
b.addEventListener('click',()=>o(m.hidden));m.addEventListener('click',ev=>{if(ev.target.closest('a'))o(false)});
document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&!m.hidden){o(false);b.focus()}});
document.addEventListener('click',ev=>{if(!m.hidden&&!ev.target.closest('.nav'))o(false)})})();"""

FORM_KEY = re.search(r"KEY='([0-9a-f-]+)'", open(os.path.join(ROOT, 'seed', 'seed.js'), encoding='utf8').read()).group(1)

ICONS = {
    # Enterprise and CRM apps
    'crm': '<circle cx="9" cy="8" r="3"/><path d="M3.5 19c.8-3 3-4.5 5.5-4.5s4.7 1.5 5.5 4.5"/><path d="M14.5 12.5l2.5-2.5 2 2 3-3"/>',
    'room': '<rect x="3.5" y="4" width="17" height="5" rx="1.2"/><path d="M5 9v9.5A1.5 1.5 0 0 0 6.5 20h11a1.5 1.5 0 0 0 1.5-1.5V9"/><path d="M10 13h4"/>',
    'search': '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.2-4.2M8.5 11h5"/>',
    'compute': '<rect x="6" y="6" width="12" height="12" rx="2"/><rect x="9.5" y="9.5" width="5" height="5" rx="1"/><path d="M9 3v3M15 3v3M9 18v3M15 18v3M3 9h3M3 15h3M18 9h3M18 15h3"/>',
    'notes': '<rect x="5" y="3.5" width="14" height="17" rx="2.5"/><path d="M9 3.5v17M12.5 8.5h3.5M12.5 12h3.5"/>',
    'mail': '<rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><path d="M4 7.5l8 6 8-6"/>',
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
    'code': '<path d="M8.5 7L3.5 12l5 5M15.5 7l5 5-5 5M13.5 5l-3 14"/>',
    'transfer': '<path d="M4 12h13M13 7l5 5-5 5"/><path d="M4 6.5v11"/>',
    'network': '<circle cx="12" cy="5.5" r="2.3"/><circle cx="5.5" cy="17.5" r="2.3"/><circle cx="18.5" cy="17.5" r="2.3"/><path d="M10.8 7.5L6.7 15.4M13.2 7.5l4.1 7.9M7.8 17.5h8.4"/>',
    'office': '<rect x="4" y="4" width="7" height="7" rx="1.6"/><rect x="13" y="4" width="7" height="7" rx="1.6"/><rect x="4" y="13" width="7" height="7" rx="1.6"/><rect x="13" y="13" width="7" height="7" rx="1.6"/>',
    # OnWise
    'chat': '<path d="M4.5 6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H11l-4.5 3.5v-3.5a2 2 0 0 1-2-2z"/>',
    'call': '<path d="M6.5 4h3l1.5 4-2 1.5a10 10 0 0 0 5.5 5.5L16 13l4 1.5v3a2 2 0 0 1-2.2 2A15.5 15.5 0 0 1 4.5 6.2 2 2 0 0 1 6.5 4z"/>',
    'agentchat': '<path d="M4.5 6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H11l-4.5 3.5v-3.5a2 2 0 0 1-2-2z"/><circle cx="12" cy="9.5" r="1.8"/><path d="M9 14c.6-1.3 1.7-2 3-2s2.4.7 3 2"/>',
    'delegate': '<path d="M4 12h12M12 7l5 5-5 5"/><path d="M20 5v14"/>',
    'person': '<circle cx="12" cy="8" r="3.5"/><path d="M5 20c1-3.8 3.7-5.5 7-5.5s6 1.7 7 5.5"/>',
    'market': '<path d="M4 9l1.5-4.5h13L20 9"/><path d="M4 9h16v2a2.7 2.7 0 0 1-5.3 0 2.7 2.7 0 0 1-5.4 0A2.7 2.7 0 0 1 4 11z"/><path d="M5.5 13v6.5h13V13"/>',
}


def glyph(key: str) -> str:
    """Line drawing with a soft glass fill on closed shapes (the gradients live in GRADS)."""
    body = re.sub(r'<(rect|circle)\b', r'<\1 class="f"', ICONS[key])
    body = re.sub(r'<path d="([^"]*[zZ])"', r'<path class="f" d="\1"', body)
    return ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true">%s</svg>') % body


GRADS = ('<svg class="aps-defs" width="0" height="0" aria-hidden="true" focusable="false"><defs>'
         '<linearGradient id="aps-gs" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="24">'
         '<stop offset="0" stop-color="#F1F5FF"/><stop offset="1" stop-color="#8CA2DC"/></linearGradient>'
         '<linearGradient id="aps-gf" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="24">'
         '<stop offset="0" stop-color="#C9D6FF" stop-opacity=".5"/><stop offset="1" stop-color="#5F78C0" stop-opacity=".22"/></linearGradient>'
         '</defs></svg>')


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
    return '<span class="aps-ico aps-ico-%s">%s</span>' % (size, glyph(app['icon']))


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
      <p class="aps-dl">{e(lay['name'])}{tag}</p>
    </div>
  </div>
  <div class="aps-dg">{get_button(app, lay)}<span class="aps-di">{included(app, lay)}</span></div>
  <p class="aps-dle">{e(d['lede'])}</p>
  <span class="aps-k">Highlights</span>
  <ul class="aps-hl">{points}</ul>
</article>"""


SPARK_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="#7B97FF" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true">'
             '<path d="M12 3l1.9 5.1L19 10l-5.1 1.9L12 17l-1.9-5.1L5 10l5.1-1.9z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/></svg>')


def plan_card(p: dict, i: int) -> str:
    stats = ''.join('<li><b>%s</b><span>%s</span></li>' % (e(v), e(t)) for v, t in p['stats'])
    return ('<div class="aps-pr" data-plan="{n}"{hid}>'
            '<span class="aps-pfor">{aud}</span>'
            '<div class="aps-pp"><b>{pr}</b><i>{mo}</i></div>'
            '<span class="aps-pbill">{bill}</span>'
            '<ul class="aps-pst">{stats}</ul>'
            '<div class="aps-pdw">{svg}<div><b>{dwt}</b><span>{dw}</span></div></div>'
            '</div>').format(n=e(p['name']), hid='' if i == 1 else ' hidden', aud=e(p['aud']), pr=e(p['price']),
                             mo=e(p['month']), bill=e(p['bill']), stats=stats, svg=SPARK_SVG,
                             dwt=e(OFFICE['dw_title']), dw=e(p['dw']))


def plan_picker() -> str:
    tabs = ''.join('<button type="button" class="aps-seg-b" data-plan="{n}" aria-pressed="{on}">{n}</button>'.format(
        n=e(p['name']), on='true' if i == 1 else 'false') for i, p in enumerate(OFFICE['plans']))
    prices = ''.join(plan_card(p, i) for i, p in enumerate(OFFICE['plans']))
    return f"""<div class="aps-plan" id="plans">
      <p class="aps-match" id="aps-match" hidden>Suggested for your use case</p>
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
    <div class="aps-pid aps-pid-t">
      <div>
        <h1 id="aps-on">{e(o['headline'])}</h1>
        <p class="aps-sub">{e(o['subtitle'])}</p>
        <p class="aps-ptx">{e(o['text'])}</p>
      </div>
    </div>
    <ul class="aps-ben">{''.join('<li><span class="aps-ico aps-ico-s">%s</span><div><b>%s</b><span>%s</span></div></li>' % (glyph(i), e(t), e(x)) for i, t, x in o['benefits'])}</ul>
    <div class="aps-fit">{diag_block()}</div>
    {plan_picker()}
  </section>"""


def layer(lay: dict) -> str:
    icons = ''.join(app_icon(a, lay) for a in lay['apps'])
    return f"""<section class="aps-lay" data-layer="{e(lay['id'])}" id="{e(lay['id'])}" aria-labelledby="apsl-{e(lay['id'])}">
    <div class="aps-lh">
      <span class="aps-lgo" style="background-image:var({e(lay['logo'])})" aria-hidden="true"></span>
      <div>
        <h2 id="apsl-{e(lay['id'])}">{e(lay['name'])}<span class="aps-n">{len(lay['apps'])} apps</span></h2>
        <p class="aps-role">{e(lay['role'])}</p>
      </div>
    </div>
    <div class="aps-home"><ul class="aps-grid">{icons}</ul></div>
  </section>"""


def segments() -> str:
    btns = ['<button type="button" class="aps-tab" data-filter="all" aria-pressed="true">All apps</button>']
    btns += ['<button type="button" class="aps-tab" data-filter="{id}" aria-pressed="false">{n}</button>'.format(
        id=e(x['id']), n=e(x['name'])) for x in LAYERS]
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


def page() -> str:
    p = DATA['page']
    main = f"""<section class="aps-wrap">
  {product_header()}
  {segments()}
  <div class="aps-list" id="aps-list" data-f="all">
  {''.join(layer(x) for x in LAYERS)}
  </div>
  {usecases.render()}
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
{GRADS}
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
