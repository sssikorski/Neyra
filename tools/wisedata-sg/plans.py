"""The three Wise Office plan cards, shared by the store page, the Wise Office page and the pricing page.
Prices are written in US$; apply_currency.py turns them into S$ with a switch."""
from html import escape as e

PLANS = [
    {'name': 'Team', 'fit': '10 to 50 people', 'line': 'Your team’s work in one place, and hours back.',
     'price': 'US$39', 'unit': 'per person a month', 'bill': 'Billed yearly, minimum US$390 a month',
     'mprice': 'US$49', 'mbill': 'Billed monthly, minimum US$490 a month',
     'sum': '25 people: US$975 a month', 'msum': '25 people: US$1,225 a month',
     'points': ['All apps and agents', 'Encrypted on every device', 'Setup: US$1,500 once'],
     'hw': 'Hardware is not included.'},
    {'name': 'Business', 'fit': 'From 25 people', 'line': 'AI built around your processes.', 'main': True,
     'price': 'US$49', 'unit': 'per person a month', 'bill': 'Billed yearly, minimum US$1,225 a month',
     'sum': '25 people: US$1,225 a month',
     'points': ['Everything in Team, plus your own node', 'Your approval rules and processes', 'Setup: US$4,900 once, first process included'],
     'hw': 'Node hardware is separate: you buy and own it.'},
    {'name': 'Enterprise', 'fit': 'From 100 people', 'line': 'Full control of models and data.',
     'price': 'US$5,900', 'from': 'from', 'unit': 'a month per company', 'bill': 'Billed yearly',
     'sum': 'One price for the company',
     'points': ['Your own models', 'We work with your IT', 'A contract on your terms, setup quoted'],
     'hw': 'Node and model hardware is separate.'},
]

ANCHOR = ('Office-suite AI, team chat and a chat assistant, bought separately, cost about US$58 per person a month.',
          'Wise Office starts at US$39.', 'Published list prices for yearly billing, December 2026.')
GUARANTEE = ('We measure your first process before and after.',
             'If it misses the result we agreed in writing, we keep working on it at no extra charge.')
PUBLIC = ('Banks and government:', 'talk to us')

CSS = """
.wz{margin-top:28px;text-align:left}
.wz-anchor{max-width:62ch;font-size:16px;line-height:1.5;color:var(--muted)}
.wz-anchor b{color:var(--fg)}
.wz-anchor small{display:block;margin-top:4px;font-size:12px;color:var(--dim)}
.wz-bar{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;margin-top:20px}
.wz-bill{display:inline-flex;gap:4px;padding:4px;border-radius:999px;border:1px solid var(--line-strong);background:var(--panel)}
.wz-bill button{font:600 13px/1 var(--f-display);color:var(--muted);background:none;border:0;border-radius:999px;padding:9px 14px;cursor:pointer}
.wz-bill button[aria-pressed="true"]{background:var(--blue);color:#fff}
.wz-bar .cur-tg{margin:0}
.wz-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:16px;align-items:stretch}
.wz-card{display:flex;flex-direction:column;min-width:0;padding:24px 22px;border-radius:22px;border:1px solid var(--line-strong);background:linear-gradient(180deg,#0D1222,#090C16)}
.wz-card.wz-main{border-color:var(--blue);background:radial-gradient(120% 70% at 100% 0%,rgba(44,85,240,.26),transparent 62%),#0B1020;box-shadow:0 24px 60px -34px rgba(44,85,240,.8)}
.wz-card h3{display:flex;justify-content:space-between;gap:10px;align-items:baseline;margin:0;font:600 20px/1.2 var(--f-display)}
.wz-card h3 span{font:600 11px/1.3 var(--f-mono);letter-spacing:.1em;text-transform:uppercase;color:var(--blue-hi);text-align:right}
.wz-line{margin:10px 0 0;min-height:2.8em;font-size:15px;line-height:1.4;color:var(--muted)}
.wz-price{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 8px;margin-top:18px}
.wz-price i{font-style:normal;font-size:14px;color:var(--muted)}
.wz-price b{font:600 clamp(38px,3.6vw,50px)/1 var(--f-display);letter-spacing:-.03em;color:var(--fg)}
.wz-billed{margin:10px 0 0;font-size:13px;color:var(--dim)}
.wz-sum{margin:14px 0 0;padding:10px 12px;border-radius:12px;border:1px solid var(--line);background:#070A14;font:600 14px/1.3 var(--f-display);color:#dfe6ff}
.wz-card ul{list-style:none;margin:18px 0 0;padding:0;display:grid;gap:9px;font-size:14px;line-height:1.4}
.wz-card li{position:relative;padding-inline-start:18px}
.wz-card li::before{content:"";position:absolute;inset-inline-start:0;top:.45em;width:7px;height:7px;border-radius:2px;background:var(--blue-hi)}
.wz-hw{margin:14px 0 18px;font-size:12.5px;line-height:1.4;color:var(--dim)}
.wz-card .btn{margin-top:auto;justify-content:center;width:100%}
.wz [data-b="m"]{display:none}
.wz[data-bill="m"] [data-b="m"]{display:revert}
.wz[data-bill="m"] [data-b="y"]{display:none}
.wz-after{display:grid;gap:8px;margin-top:18px;font-size:14.5px;line-height:1.5;color:var(--muted)}
.wz-after b{color:var(--fg)}
.wz-after a{color:var(--blue-hi);text-decoration:underline}
.wz-card.wz-hit{outline:2px solid var(--blue-hi);outline-offset:3px}
@media (max-width:860px){.wz-grid{grid-template-columns:minmax(0,1fr)}.wz-line{min-height:0}}
"""

JS = """document.addEventListener('click',function(ev){var b=ev.target.closest('.wz-bill button');if(!b)return;var w=b.closest('.wz');
w.setAttribute('data-bill',b.getAttribute('data-bill'));w.querySelectorAll('.wz-bill button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))})});"""

CURRENCY = ('<div class="cur-tg" role="group" aria-label="Currency"><button type="button" data-cur="sgd" aria-pressed="true">S$ SGD</button>'
            '<button type="button" data-cur="usd" aria-pressed="false">US$ USD</button></div>')


def _pair(tag: str, cls: str, yearly: str, monthly: str) -> str:
    """One element per billing period, or a single one when the price does not depend on it."""
    if not monthly:
        return '<%s class="%s">%s</%s>' % (tag, cls, e(yearly), tag)
    return ''.join('<%s class="%s" data-b="%s">%s</%s>' % (tag, cls, k, e(v), tag) for k, v in (('y', yearly), ('m', monthly)))


def _price(p: dict) -> str:
    first = '<i>%s</i>' % e(p['from']) if p.get('from') else ''
    def box(key, amount):
        attr = ' data-b="%s"' % key if key else ''
        return '<div class="wz-price"%s>%s<b>%s</b><i>%s</i></div>' % (attr, first, e(amount), e(p['unit']))
    return box('y', p['price']) + box('m', p['mprice']) if p.get('mprice') else box('', p['price'])


def _card(p: dict, button) -> str:
    # &#8288; (word joiner) keeps the plan name, a product name, out of the translation dictionaries.
    return ('<article class="wz-card{main}" data-plan="{n}"><h3>&#8288;{n}<span>{fit}</span></h3><p class="wz-line">{line}</p>{price}{bill}{sum}'
            '<ul>{points}</ul><p class="wz-hw">{hw}</p>{button}</article>').format(
        main=' wz-main' if p.get('main') else '', n=e(p['name']), fit=e(p['fit']), line=e(p['line']), price=_price(p),
        bill=_pair('p', 'wz-billed', p['bill'], p.get('mbill', '')), sum=_pair('p', 'wz-sum', p['sum'], p.get('msum', '')),
        points=''.join('<li>%s</li>' % e(x) for x in p['points']), hw=e(p['hw']), button=button(p))


def link_button(p: dict) -> str:
    return '<a class="btn %s" href="/office/#start">Discuss a workflow</a>' % ('btn-primary' if p.get('main') else 'btn-ghost')


def cards(button=link_button) -> str:
    return ('<div class="wz" data-bill="y"><p class="wz-anchor">{a} <b>{b}</b><small>{c}</small></p>'
            '<div class="wz-bar"><div class="wz-bill" role="group" aria-label="Billing period"><button type="button" data-bill="y" aria-pressed="true">Yearly</button>'
            '<button type="button" data-bill="m" aria-pressed="false">Monthly, Team</button></div>{cur}</div>'
            '<div class="wz-grid">{cards}</div>'
            '<div class="wz-after"><p><b>{g1}</b> {g2}</p><p>{p1} <a href="/office/#start">{p2}</a></p></div></div>').format(
        a=e(ANCHOR[0]), b=e(ANCHOR[1]), c=e(ANCHOR[2]), cur=CURRENCY, cards=''.join(_card(p, button) for p in PLANS),
        g1=e(GUARANTEE[0]), g2=e(GUARANTEE[1]), p1=e(PUBLIC[0]), p2=e(PUBLIC[1]))


def block(button=link_button) -> str:
    """Cards with their own style and script, for pages that have no bundle of their own."""
    return '<style>%s</style>%s<script>%s</script>' % (CSS, cards(button), JS)
