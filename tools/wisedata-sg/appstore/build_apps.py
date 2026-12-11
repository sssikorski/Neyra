"""App Store page of wisedata.sg (/apps/): Wise Store: a use-case advisor and the stack as three nested bundles (a matryoshka).

L1 Ghostdrive Enterprise holds L2 Wise Office, which holds L3 OnWise. The nested layers are the filter;
each bundle lists its own products, the products it inherits, its plans and one Buy button that opens
an order dialog (sent to be@wisedata.sg through the site's Web3Forms key). Content lives in apps.json,
layout in apps.css and apps.js next to this file. The header, menu, footer and site.css are the site's own.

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
    # bundles
    'l1': '<path d="M5 7.5c0-1.7 3.1-3 7-3s7 1.3 7 3-3.1 3-7 3-7-1.3-7-3z"/><path d="M5 7.5v4.5c0 1.7 3.1 3 7 3s7-1.3 7-3V7.5"/>'
          '<path d="M5 12v4.5c0 1.7 3.1 3 7 3s7-1.3 7-3V12"/>',
    'l2': '<rect x="4" y="4" width="7" height="7" rx="1.6"/><rect x="13" y="4" width="7" height="7" rx="1.6"/>'
          '<rect x="4" y="13" width="7" height="7" rx="1.6"/><path d="M16.5 13.5v6M13.5 16.5h6"/>',
    'l3': '<path d="M4.5 6.5a2 2 0 0 1 2-2h11a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H11l-4.5 3.5v-3.5h0a2 2 0 0 1-2-2z"/>'
          '<circle cx="9" cy="10.5" r="1"/><circle cx="12" cy="10.5" r="1"/><circle cx="15" cy="10.5" r="1"/>',
    # Ghostdrive Enterprise
    'node': '<rect x="4" y="4" width="16" height="6" rx="1.5"/><rect x="4" y="14" width="16" height="6" rx="1.5"/><path d="M8 7h.01M8 17h.01M12 10v4"/>',
    'room': '<path d="M4 8l8-4 8 4v8l-8 4-8-4z"/><path d="M12 12v8M4 8l8 4 8-4"/>',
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


def icon(key: str, size: str) -> str:
    return ('<span class="aps-ic aps-ic-%s" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg></span>') % (size, ICONS[key])


BUNDLES = DATA['bundles']
BY_ID = {b['id']: b for b in BUNDLES}


def chain(b: dict) -> list:
    """The bundle followed by every bundle nested inside it."""
    out = [b]
    while out[-1].get('includes'):
        out.append(BY_ID[out[-1]['includes']])
    return out


def count(b: dict) -> int:
    return sum(len(x['products']) for x in chain(b))


def price_html(p: dict) -> str:
    return '<b%s>%s</b>' % (' data-nocur' if p.get('nocur') else '', e(p['price']))


def product(p: dict) -> str:
    tag = '<span class="aps-pt">%s</span>' % e(p['tag']) if p.get('tag') else ''
    return ('<li class="aps-p">{ic}<div><b>{n}</b>{tag}<p>{t}</p></div></li>').format(
        ic=icon(p['icon'], 's'), n=e(p['name']), t=e(p['text']), tag=tag)


def group(b: dict, inherited: bool) -> str:
    cls = 'aps-grp aps-inh' if inherited else 'aps-grp'
    title = ('<h3 class="aps-gh"><span class="aps-l">%s</span>From %s<span class="aps-n">%d</span></h3>'
             % (e(b['layer']), e(b['name']), len(b['products']))) if inherited else ''
    return '<div class="%s" data-from="%s">%s<ul class="aps-ps">%s</ul></div>' % (
        cls, e(b['id']), title, ''.join(product(p) for p in b['products']))


def plans(b: dict) -> str:
    rows = ''.join('<li><span class="aps-pn">{n}</span><span class="aps-pp">{pr}<i>{per}</i></span><span class="aps-pf">{fit}</span></li>'
                   .format(n=e(p['name']), pr=price_html(p), per=e(p['per']), fit=e(p['fit'])) for p in b['plans'])
    return '<ul class="aps-plans">%s</ul>' % rows


def buy_button(b: dict) -> str:
    if b.get('waitlist'):
        return '<button type="button" class="btn btn-primary aps-buyb" data-waitlist="onwise">%s</button>' % e(b['buy'])
    return '<button type="button" class="btn btn-primary aps-buyb" data-buy="%s">%s</button>' % (e(b['id']), e(b['buy']))


def includes(b: dict) -> str:
    inner = chain(b)[1:]
    if not inner:
        return '<p class="aps-inc">The smallest bundle. It comes free inside every Wise Office plan.</p>'
    names = ' and '.join(e(x['name']) for x in inner)
    return ('<p class="aps-inc">Includes everything in {names}. '
            '<button type="button" data-filter="{id}">See all {n} products</button></p>').format(names=names, id=e(b['id']), n=count(b))


def counts(b: dict) -> str:
    own, total = len(b['products']), count(b)
    if own == total:
        return '%d products' % total
    return ('<span class="aps-c-all">%d own products, %d in total with what is inside</span>'
            '<span class="aps-c-one">%d products</span>') % (own, total, total)


def section(b: dict) -> str:
    inherited = ''.join(group(x, True) for x in chain(b)[1:])
    return f"""<section class="aps-b" data-b="{e(b['id'])}" aria-labelledby="apsh-{e(b['id'])}">
  <div class="aps-bh">
    <div class="aps-bid">
      {icon(b['icon'], 'l')}
      <div>
        <div class="aps-meta"><span class="aps-l">{e(b['layer'])}</span><span class="aps-role">{e(b['role'])}</span></div>
        <h2 id="apsh-{e(b['id'])}">{e(b['name'])}</h2>
        <p class="aps-pos">{e(b['positioning'])}</p>
        {includes(b)}
      </div>
    </div>
    <div class="aps-buy">
      <span class="aps-k">Bundle price</span>
      {plans(b)}
      {buy_button(b)}
    </div>
  </div>
  <div class="aps-gk"><span class="aps-k">In this bundle</span><span class="aps-n">{counts(b)}</span></div>
  {group(b, False)}
  {inherited}
</section>"""


def nest() -> str:
    """The filter: three nested frames, L1 around L2 around L3."""
    def frame(b: dict, inner: str) -> str:
        frm = b['plans'][0]
        return ('<div class="aps-fr" data-fr="{id}"><button type="button" class="aps-frb" data-filter="{id}" aria-pressed="false">'
                '<span class="aps-l">{l}</span><b>{n}</b><span class="aps-frm">{c} products, from {pr}</span></button>{inner}</div>').format(
            id=e(b['id']), l=e(b['layer']), n=e(b['name']), c=count(b), inner=inner,
            pr='<span%s>%s</span>' % (' data-nocur' if frm.get('nocur') else '', e(frm['price'])))
    inner = ''
    for b in reversed(BUNDLES):
        inner = frame(b, inner)
    return '<div class="aps-nest" role="group" aria-label="Bundles, nested">%s</div>' % inner


def order_dialog() -> str:
    fieldsets = ''.join(
        '<fieldset class="aps-fs" data-for="{id}" hidden><legend>Plan</legend>{opts}</fieldset>'.format(
            id=e(b['id']),
            opts=''.join('<label class="aps-opt"><input type="radio" name="plan-{id}" value="{n}"{chk}>'
                         '<span><b>{n}</b>{pr}<i>{per}</i><small>{fit}</small></span></label>'.format(
                             id=e(b['id']), n=e(p['name']), pr=price_html(p), per=e(p['per']), fit=e(p['fit']),
                             chk=' checked' if i == 0 else '') for i, p in enumerate(b['plans'])))
        for b in BUNDLES if not b.get('waitlist'))
    return f"""<div class="aps-m" id="aps-m" hidden data-key="{e(FORM_KEY)}">
  <div class="aps-mb" data-close></div>
  <div class="aps-dlg" role="dialog" aria-modal="true" aria-labelledby="aps-mt">
    <button type="button" class="aps-x" data-close aria-label="Close"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
    <span class="aps-k">Order</span>
    <h2 id="aps-mt">Buy</h2>
    <form id="aps-form" novalidate>
      {fieldsets}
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
           'bundles': {b['id']: {'name': b['name'], 'plans': [x['name'] for x in b['plans']]} for b in BUNDLES}}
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
    sections = '\n'.join(section(b) for b in BUNDLES)
    main = f"""<section class="aps-wrap">
  <div class="aps-head">
    <div class="crumb"><a href="/">Wise Data</a><i>/</i><span>{e(p['title'])}</span></div>
    <h1>{e(p['title'])}</h1>
  </div>
  {advisor()}
  <div class="aps-bundles-h">
    <h2>Bundles</h2>
    <p class="aps-lede">{e(p['lede'])}</p>
  </div>
  <div class="aps-ctl">
    <button type="button" class="aps-all" data-filter="all" aria-pressed="true">All bundles</button>
    <div class="cur-tg" role="group" aria-label="Currency"><button type="button" data-cur="sgd" aria-pressed="true">S$ SGD</button><button type="button" data-cur="usd" aria-pressed="false">US$ USD</button></div>
  </div>
  {nest()}
  <div class="aps-list" id="aps-list">
{sections}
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
    print('wrote /apps/ with', len(BUNDLES), 'bundles and', sum(len(b['products']) for b in BUNDLES), 'products')


if __name__ == '__main__':
    main()
