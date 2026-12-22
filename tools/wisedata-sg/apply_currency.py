"""Show prices in Singapore dollars across wisedata.sg, with a S$ / US$ switch where prices are compared.
Run last, after build_office.py: it rewrites the generated HTML in place and is safe to run again.

- Wise Office pages: every US$ amount becomes <span class="px" data-sgd=".." data-usd="..">S$..</span>;
  a currency switch is placed above the plans and above each comparison table.
- Legal and company pages: amounts are written in S$ as plain text.
- Wording about the billing currency moves from US dollars to Singapore dollars.
Rate: US$1 = S$1.35, rounded to whole dollars for Wise Office plans.
An element with data-nocur keeps its US$ amount (OnWise Pro is billed by Apple in US dollars)."""
import glob, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', 'wisedata-sg'))
RATE = 1.35
FIXED = {'39': 'S$53', '49': 'S$66', '58': 'S$79', '390': 'S$530', '490': 'S$660', '975': 'S$1,325', '1,225': 'S$1,650',
         '1,500': 'S$2,025', '4,900': 'S$6,615', '5,900': 'S$7,965'}
NUM = re.compile(r'US\$(?!1 = )(\d+(?:,\d{3})*(?:\.\d+)?)')
LEGAL = {'terms-of-service', 'refunds', 'about', 'contact', 'privacy', 'terms', 'cookies', 'legal'}

WORDS = [
    ('Prices in US dollars;', 'Prices in Singapore dollars (SGD);'),
    ('By card through Stripe, in US dollars:', 'By card through Stripe, in Singapore dollars:'),
    ('shown in US dollars unless stated otherwise', 'shown in Singapore dollars unless stated otherwise'),
    ('billed yearly in US dollars', 'billed yearly in Singapore dollars'),
    ('<dd>Yearly, in US dollars</dd>', '<dd>Yearly, in Singapore dollars</dd>'),
    ('<td>Yearly in US dollars, under the order form</td>', '<td>Yearly in Singapore dollars, under the order form</td>'),
    ('their prices are US dollars per person a month, as listed for yearly billing',
     'their prices are per person a month, as listed in US dollars for yearly billing and shown here at US$1 = S$1.35'),
    ('<p>Prices are in US dollars. Taxes,', '<p>Prices are in Singapore dollars (SGD), at US$1 = S$1.35 where a US dollar amount is shown. Taxes,'),
]


def sgd(n):
    if n in FIXED:
        return FIXED[n]
    v = float(n.replace(',', '')) * RATE
    s = ('%.2f' % v)
    if s.endswith('.00'):
        s = s[:-3]
    whole, _, dec = s.partition('.')
    whole = '{:,}'.format(int(whole))
    return 'S$' + whole + ('.' + dec if dec else '')


def convert_text(t, spans):
    def one(m):
        n = m.group(1)
        if spans:
            return '<span class="px" data-sgd="%s" data-usd="US$%s">%s</span>' % (sgd(n), n, sgd(n))
        return sgd(n)
    return NUM.sub(one, t)


def convert(html, spans):
    head_end = html.find('<body')
    head, body = html[:head_end], html[head_end:]
    head = NUM.sub(lambda m: sgd(m.group(1)), head)           # titles and meta descriptions: plain text
    out, skip, nocur = [], None, False
    for tok in re.split(r'(<[^>]+>)', body):
        if tok.startswith('<'):
            nocur = 'data-nocur' in tok
            low = tok[:8].lower()
            if skip is None and (low.startswith('<script') or low.startswith('<style')):
                skip = '</script' if low.startswith('<script') else '</style'
            elif skip and tok.lower().startswith(skip):
                skip = None
            out.append(tok)
        elif skip or nocur:
            out.append(tok)
        else:
            out.append(convert_text(tok, spans))
    return head + ''.join(out)


TOGGLE = ('<div class="cur-tg" role="group" aria-label="Currency">'
          '<button type="button" data-cur="sgd" aria-pressed="true">S$ SGD</button>'
          '<button type="button" data-cur="usd" aria-pressed="false">US$ USD</button></div>')
CSS = """<style id="cur-css">
.cur-tg{display:inline-flex;gap:4px;padding:4px;margin-top:26px;border-radius:999px;border:1px solid var(--line-strong);background:var(--panel)}
.cur-tg button{font:600 13px/1 var(--f-display);color:var(--muted);background:none;border:0;border-radius:999px;padding:9px 14px;cursor:pointer}
.cur-tg button[aria-pressed="true"]{background:var(--blue);color:#fff}
.cur-tg+.wo-plans{margin-top:18px}
.cur-tg+.wo-tw{margin-top:14px}
.wo-plans .pp b .px,.px{font:inherit;color:inherit;letter-spacing:inherit}
</style>"""
JS = """<script id="cur-js">
(function(){var K='wdCurrency';
function set(c){document.querySelectorAll('.px').forEach(function(e){e.textContent=e.getAttribute(c==='usd'?'data-usd':'data-sgd')});
document.querySelectorAll('.cur-tg button').forEach(function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-cur')===c))});
try{localStorage.setItem(K,c)}catch(_){}}
document.addEventListener('click',function(e){var b=e.target.closest('.cur-tg button');if(b)set(b.getAttribute('data-cur'))});
var c='sgd';try{c=localStorage.getItem(K)||'sgd'}catch(_){}if(c!=='sgd')set(c);})();
</script>"""


def add_toggles(html):
    for anchor in ['<div class="wo-plans p4">', '<div class="wo-plans ow-plans3">', '<div class="wo-tw"><table class="wo-t wo-cmp">']:
        parts = html.split(anchor)
        for i in range(1, len(parts)):
            if not parts[i - 1].endswith(TOGGLE):
                parts[i - 1] = parts[i - 1] + TOGGLE
        html = anchor.join(parts)
    if 'class="px"' in html:
        if 'id="cur-css"' in html:
            a = html.index('<style id="cur-css">')
            html = html[:a] + CSS + html[html.index('</style>', a) + len('</style>'):]
        else:
            html = html.replace('</head>', CSS + '\n</head>', 1)
        if 'id="cur-js"' not in html:
            html = html.replace('</body>', JS + '\n</body>', 1)
    return html


n = 0
for f in glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True):
    rel = os.path.relpath(f, OUT).replace(os.sep, '/')
    top = rel.split('/')[0]
    s = open(f, encoding='utf8').read()
    o = s
    for a, b in WORDS:
        s = s.replace(a, b)
    legal = top in LEGAL
    s = convert(s, spans=not legal)
    if not legal:
        s = add_toggles(s)
    if s != o:
        open(f, 'w', encoding='utf8').write(s)
        n += 1
print('currency: SGD on', n, 'files')
