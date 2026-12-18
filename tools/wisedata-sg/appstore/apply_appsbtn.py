"""Wise Store button in the header of every page, right before the language switcher (the globe).

Run after apply_langswitch.py (it places the switcher) and before split_views.py. Safe to run again."""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', '..', 'wisedata-sg'))
ANCHOR = '<div class="lsw" id="lsw">'
# The store is the home page now (logo link), so the header button is off; running this removes old copies.
ENABLED = False
GRID = ('<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="1.7" '
        'stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="6.5" height="6.5" rx="1.5"/>'
        '<rect x="13.5" y="4" width="6.5" height="6.5" rx="1.5"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.5"/>'
        '<rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.5"/></svg>')
CSS = """<style id="aps-nav-css">
.aps-nb{display:inline-flex;align-items:center;justify-content:center;gap:7px;height:40px;min-width:40px;padding:0 10px;margin-inline-start:8px;flex:none;border-radius:999px;border:1px solid rgba(132,156,255,.32);background:rgba(10,14,25,.6);color:#EEF1FA;font:600 13px/1 "IBM Plex Sans",Arial,sans-serif;letter-spacing:.02em;text-decoration:none;transition:background .2s,border-color .2s,transform .12s;-webkit-tap-highlight-color:transparent}
.aps-nb:hover{border-color:#7B97FF;color:#fff}
.aps-nb:focus-visible{outline:2px solid #7B97FF;outline-offset:2px}
.aps-nb:active{transform:scale(.96)}
.aps-nb[aria-current="page"]{background:#2C55F0;border-color:#2C55F0;color:#fff}
.aps-nb span{display:none}
@media(min-width:720px){.aps-nb span{display:inline}.aps-nb{padding:0 14px}}
.top .aps-nb{margin-inline-start:14px}
.top .aps-nb+.lsw{margin-inline-start:8px}
@media(max-width:400px){.nav-r .aps-nb,.nav-r .lsw-b{height:36px;min-width:36px;padding:0 8px}.nav-r .aps-nb,.nav-r .lsw{margin-inline-start:6px}}
@media(max-width:520px){.top .aps-nb{display:none}}
</style>"""


def button(current: bool) -> str:
    return '<a class="aps-nb" href="/apps/" aria-label="Wise Store"%s>%s<span>Wise Store</span></a>' % (
        ' aria-current="page"' if current else '', GRID)


def strip(t: str) -> str:
    t = re.sub(r'<a class="aps-nb"[^>]*>.*?</a>', '', t, flags=re.S)
    return re.sub(r'<style id="aps-nav-css">.*?</style>\n?', '', t, flags=re.S)


def apply(t: str, current: bool) -> str:
    t = strip(t)
    if not ENABLED or ANCHOR not in t:
        return t
    t = t.replace(ANCHOR, button(current) + ANCHOR, 1)
    return t.replace('</head>', CSS + '\n</head>', 1)


def main() -> None:
    n = 0
    for f in glob.glob(os.path.join(OUT, '**', 'index.html'), recursive=True) + [os.path.join(OUT, '404.html')]:
        rel = '/' + os.path.relpath(f, OUT).replace(os.sep, '/').replace('index.html', '')
        current = rel == '/apps/' or rel.endswith('/apps/') and rel.count('/') == 3
        t = open(f, encoding='utf8').read()
        new = apply(t, current)
        if new != t:
            open(f, 'w', encoding='utf8').write(new)
            n += 1
    print('Wise Store button on', n, 'pages')


if __name__ == '__main__':
    main()
