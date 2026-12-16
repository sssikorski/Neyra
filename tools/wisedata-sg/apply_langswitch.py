"""Language switcher in the header of every page: a globe button, the last (rightmost) control, that opens the list of
every language version. Added by build step, not by hand, so every page type gets the same control:

  - pages with the main header (<div class="nav-r">: home, product views, Wise Office sub-pages): last child of nav-r;
  - pages with the legal-page header (<header class="top">: legal, trust, government, language pages, 404): right end of the bar.

Safe to run again. Run after build_i18n.py and before split_views.py."""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n_pages as ip  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', 'wisedata-sg'))

SHORT = {'en': 'EN', 'de': 'DE', 'de-at': 'AT', 'id': 'ID', 'zh': 'ZH', 'ja': 'JA', 'ko': 'KO', 'fr': 'FR', 'es': 'ES',
         'pt-br': 'PT', 'uk': 'UA', 'ar': 'AR'}
GLOBE = ('<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.7" '
         'stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.8 3 2.8 15 0 18M12 3c-2.8 3-2.8 15 0 18"/></svg>')

CSS = """/* LSW-CSS */
.lsw{position:relative;display:inline-flex;margin-inline-start:8px;flex:none}
.lsw-b{display:inline-flex;align-items:center;justify-content:center;gap:6px;height:40px;min-width:40px;padding:0 10px;border-radius:999px;border:1px solid rgba(132,156,255,.32);background:rgba(10,14,25,.6);color:#EEF1FA;font:600 13px/1 "IBM Plex Sans",Arial,sans-serif;letter-spacing:.04em;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:background .2s,border-color .2s,transform .12s}
.lsw-b:hover{border-color:#7B97FF;color:#fff}
.lsw-b:focus-visible{outline:2px solid #7B97FF;outline-offset:2px}
.lsw-b:active{transform:scale(.96)}
.lsw-b[aria-expanded="true"]{background:#2C55F0;border-color:#2C55F0;color:#fff}
.lsw-b span{display:none}
@media(min-width:720px){.lsw-b span{display:inline}.lsw-b{padding:0 14px}}
.lsw-m{position:absolute;inset-inline-end:0;top:calc(100% + 10px);z-index:200;width:230px;max-height:min(70vh,480px);overflow:auto;background:#0A0E19;border:1px solid rgba(132,156,255,.32);border-radius:16px;padding:6px;box-shadow:0 18px 50px rgba(0,0,0,.55)}
.lsw-m[hidden]{display:none}
.lsw-m a{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 12px;border-radius:10px;color:#C9CFDF;font:500 15px/1.2 "IBM Plex Sans",Arial,sans-serif;text-decoration:none}
.lsw-m a:hover,.lsw-m a:focus-visible{background:rgba(44,85,240,.18);color:#fff;outline:none}
.lsw-m a[aria-current="true"]{color:#fff;background:rgba(44,85,240,.28)}
.lsw-m a[aria-current="true"]::after{content:"✓";color:#7B97FF}
.top .lsw{margin-inline-start:14px}
.top .wrap>.back{margin-inline-start:auto}
.top .wrap{justify-content:flex-start!important}
/* LSW-CSS-END */"""

JS = """<script id="lsw-js">(function(){var w=document.getElementById('lsw');if(!w)return;var b=w.querySelector('.lsw-b'),m=w.querySelector('.lsw-m');
function set(o){b.setAttribute('aria-expanded',String(o));m.hidden=!o;if(o){var c=m.querySelector('[aria-current]')||m.querySelector('a');c&&c.focus({preventScroll:true})}}
b.addEventListener('click',function(e){e.stopPropagation();set(m.hidden)});
document.addEventListener('click',function(e){if(!m.hidden&&!w.contains(e.target))set(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!m.hidden){set(false);b.focus()}});})();</script>"""


def current_code(path):
    """Language of a page, from its first path segment."""
    seg = path.strip('/').split('/')[0]
    return seg if seg in ip.LANGS else 'en'


def widget(code):
    items = [('/', 'English', 'en', 'en')] + [('/%s/' % c, ip.LANGS[c]['native'], ip.LANGS[c]['html_lang'], c) for c in ip.ORDER]
    links = ''.join('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (h, hl, hl, ' aria-current="true"' if c == code else '', n)
                    for h, n, hl, c in items)
    return ('<div class="lsw" id="lsw"><button type="button" class="lsw-b" aria-haspopup="true" aria-expanded="false" '
            'aria-controls="lswm" aria-label="Language: %s">%s<span>%s</span></button>'
            '<div class="lsw-m" id="lswm" hidden>%s</div></div>') % (
        dict((c, n) for _, n, _, c in items)[code], GLOBE, SHORT[code], links)


def footer(code):
    """The language list in the site footer, in the same order as the switcher."""
    items = [('/', 'English', 'en', 'en')] + [('/%s/' % c, ip.LANGS[c]['native'], ip.LANGS[c]['html_lang'], c) for c in ip.ORDER]
    return '<nav class="ft-lang" aria-label="Language">%s</nav>' % ''.join(
        '<a href="%s" lang="%s"%s>%s</a>' % (h, hl, ' aria-current="true"' if c == code else '', n) for h, n, hl, c in items)


def strip(t):
    t = re.sub(r'<div class="lsw" id="lsw">.*?</div></div>', '', t, flags=re.S)
    t = re.sub(r'<style id="lsw-css">.*?</style>\n?', '', t, flags=re.S)
    return re.sub(r'<script id="lsw-js">.*?</script>\n?', '', t, flags=re.S)


def apply(t, code):
    t = strip(t)
    t = re.sub(r'<nav class="ft-lang"[^>]*>.*?</nav>', lambda _: footer(code), t, flags=re.S)
    if '<div class="nav-r">' in t:
        # the main header: last child of nav-r
        i = t.index('<div class="nav-r">')
        depth, pos = 1, i + len('<div class="nav-r">')
        for m in re.finditer(r'<(/?)div\b[^>]*>', t[pos:]):
            depth += -1 if m.group(1) else 1
            if depth == 0:
                end = pos + m.start()
                t = t[:end] + widget(code) + t[end:]
                break
    elif '<header class="top">' in t:
        t = t.replace('</div></header>', widget(code) + '</div></header>', 1)
    else:
        return t
    t = t.replace('</head>', '<style id="lsw-css">\n%s\n</style>\n</head>' % CSS, 1)
    return t.replace('</body>', JS + '\n</body>', 1)


def main():
    n = 0
    files = glob.glob(os.path.join(OUT, '**', 'index.html'), recursive=True) + [os.path.join(OUT, '404.html')]
    for f in files:
        rel = '/' + os.path.relpath(f, OUT).replace(os.sep, '/').replace('index.html', '')
        t = open(f, encoding='utf8').read()
        new = apply(t, current_code(rel))
        if new != t:
            open(f, 'w', encoding='utf8').write(new)
            n += 1
    print('language switcher on', n, 'pages')


if __name__ == '__main__':
    main()
