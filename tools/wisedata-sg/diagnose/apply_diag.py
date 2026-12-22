"""Insert the workflow check as the second screen of the home page. Run after apply_seo.py, before split_views.py.
Works on the built single-page index.html; the section carries the home view's markup, so split_views keeps it on / only."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', '..', 'wisedata-sg'))
PAGES = [os.path.join(OUT, d, 'index.html') for d in ('', 'office', 'ghostdrive', 'onwise')]
ANCHOR = '<!-- WORKFLOWS -->'
HERO_LINK = '<a class="btn btn-ghost" href="#h-flow">See how it works <span aria-hidden="true">↓</span></a>'
NEW_LINK = '<a class="btn btn-ghost" href="#h-diag">Get a free diagnosis <span aria-hidden="true">↓</span></a>'


def read(name):
    with open(os.path.join(HERE, name), encoding='utf8') as f:
        return f.read()


def apply(text):
    # The previous build's insert is kept in source/index.html: remove it so edits to the module take effect.
    text = re.sub(r'<!-- DG-START -->.*?<!-- DG-END -->\n', '', text, flags=re.S)
    text = re.sub(r'<style id="dg-css">.*?</style>\n', '', text, flags=re.S)
    text = re.sub(r'<script id="dg-js">.*?</script>\n', '', text, flags=re.S)
    text = re.sub(r'<a class="btn btn-ghost" href="#h-diag">[^<]*<span aria-hidden="true">↓</span></a>', HERO_LINK, text)
    assert ANCHOR in text, 'home workflows anchor missing'
    text = text.replace(ANCHOR, read('diag.html') + '\n' + ANCHOR, 1)
    text = text.replace(HERO_LINK, NEW_LINK, 1)
    text = text.replace('</head>', '<style id="dg-css">' + read('diag.css') + '</style>\n</head>', 1)
    prompt = 'window.DG_PROMPT=' + json.dumps(read('prompt_brief.txt').strip(), ensure_ascii=False).replace('</', '<\\/') + ';\n'
    return text.replace('</body>', '<script id="dg-js">' + prompt + read('keywords.js') + read('diag.js') + '</script>\n</body>', 1)


if __name__ == '__main__':
    # All four view pages get the same CSS (split_views requires it); the markup stays on / only.
    for page in PAGES:
        with open(page, encoding='utf8') as f:
            src = f.read()
        with open(page, 'w', encoding='utf8') as f:
            f.write(apply(src))
    print('workflow check: on the home page')
