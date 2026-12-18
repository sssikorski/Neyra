"""Make the Wise Store page the home page of wisedata.sg.

Run after split_views.py and before apply_seo.py (second run) and l10n/l10n.py. Safe to run again in a full build.
  1. the long Wise Data overview (the split home view at /) moves to /platform/;
  2. the store page built at /apps/ becomes /, and /apps/ becomes a redirect to /;
  3. links on every English page follow: /#h-* to /platform/#h-*, /apps/ to /, and the router's home path;
  4. the sitemap lists /platform/ instead of /apps/."""
import glob
import os
import re

import i18n_pages as ip

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', 'wisedata-sg'))
LANGS = set(ip.ORDER)


def read(p: str) -> str:
    return open(p, encoding='utf8').read()


def write(p: str, s: str) -> None:
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf8').write(s)


def redirect(to: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Wise Data</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="https://wisedata.sg{to}">
<meta http-equiv="refresh" content="0; url={to}">
<script>location.replace('{to}'+location.hash)</script>
</head>
<body><p><a href="{to}">wisedata.sg</a></p></body>
</html>
"""


def relink(s: str) -> str:
    s = s.replace('href="/#h-', 'href="/platform/#h-')
    s = s.replace("PATHS={home:'/',", "PATHS={home:'/platform/',")
    s = re.sub(r'href="/apps/(#[^"]*)?"', lambda m: 'href="/%s"' % (m.group(1) or ''), s)
    return s


def main() -> None:
    home, store = os.path.join(OUT, 'index.html'), os.path.join(OUT, 'apps', 'index.html')
    old_home, store_page = read(home), read(store)
    assert 'class="v-home"' in old_home and 'data-view="apps"' in store_page, 'run after split_views.py in a full build'
    write(os.path.join(OUT, 'platform', 'index.html'), old_home)
    write(home, store_page)
    write(store, redirect('/'))
    for code in LANGS:
        if os.path.isdir(os.path.join(OUT, code)):
            write(os.path.join(OUT, code, 'apps', 'index.html'), redirect('/%s/' % code))

    n = 0
    for f in glob.glob(os.path.join(OUT, '**', 'index.html'), recursive=True) + [os.path.join(OUT, '404.html')]:
        rel = os.path.relpath(f, OUT).replace(os.sep, '/')
        if rel.split('/')[0] in LANGS or rel == 'apps/index.html':
            continue
        s = read(f)
        t = relink(s)
        if t != s:
            write(f, t)
            n += 1

    sm = os.path.join(OUT, 'sitemap.xml')
    s = read(sm).replace('<loc>https://wisedata.sg/apps/</loc>', '<loc>https://wisedata.sg/platform/</loc>')
    if 'https://wisedata.sg/platform/<' not in s:
        s = s.replace('</urlset>', '  <url><loc>https://wisedata.sg/platform/</loc></url>\n</urlset>')
    write(sm, s)
    print('store page is the home page; overview at /platform/; links updated on', n, 'pages')


if __name__ == '__main__':
    main()
