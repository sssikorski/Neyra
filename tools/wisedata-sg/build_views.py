"""Generate per-product entry pages from index.html (same single-page app, view chosen by URL path),
the 404 page and the sitemap. Run after build_pages.py."""
import os, re, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
OUT = os.environ.get('WD_OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'wisedata-sg'))
src = open(os.path.join(OUT, 'index.html'), encoding='utf8').read()

VIEWS = {
    'office': ('office', 'Wise Office · Wise Data',
               'The private AI office: agents research and draft from your company’s files, encrypted on your own devices. A person approves what matters. Wise Office by Wise Data, Singapore.'),
    'ghostdrive': ('gd', 'Ghostdrive Enterprise · Wise Data',
                   'Encrypted company files and private AI on your own nodes. Ghostdrive Enterprise, deployed by Wise Data.'),
    'onwise': ('wee', 'OnWise · Wise Data',
            'OnWise: one messenger for your team, your AI workforce and the companies you work with. In development; join the waitlist. By Wise Data.'),
}

def sub1(pattern, repl, text):
    new, n = re.subn(pattern, repl, text, count=1, flags=re.S)
    assert n == 1, pattern
    return new

def make(slug, view, title, desc):
    t = re.sub(r'<link rel="canonical"[^>]*>\n?', '', src)
    t = sub1(r'<title>.*?</title>', '<title>%s</title>' % title, t)
    t = sub1(r'<meta name="description" content="[^"]*">', '<meta name="description" content="%s">' % html.escape(desc), t)
    t = sub1(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="%s">' % html.escape(title), t)
    t = sub1(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="%s">' % html.escape(desc), t)
    url = 'https://wisedata.sg/%s' % (slug + '/' if slug else '')
    t = sub1(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">\n<link rel="canonical" href="%s">' % (url, url), t)
    if view:
        t = sub1(r'<body>', '<body data-view="%s">' % view, t)
    return t

# home: add canonical only
home = make('', None, 'Wise Data', 'Wise Data builds the Wise Stack: private AI from the hardware up. Wise Office, Ghostdrive Enterprise, OnWise and Wise Data Centre. Singapore.')
# keep original home title/description untouched except canonical
home = src.replace('<meta property="og:url" content="https://wisedata.sg/">', '<meta property="og:url" content="https://wisedata.sg/">\n<link rel="canonical" href="https://wisedata.sg/">') if 'rel="canonical"' not in src else src
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf8').write(home)

for slug, (view, title, desc) in VIEWS.items():
    d = os.path.join(OUT, slug)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(make(slug, view, title, desc))
    print('wrote', slug)

# 404 page from the policy template
import importlib.util


import build_pages as bp
body = '<p>The page you are looking for does not exist or has moved.</p><p><a href="/">Go to the Wise Data home page</a></p>'
nf = bp.page('404', 'Page not found', 'Page not found', body, [])
nf = nf.replace('<link rel="canonical" href="https://wisedata.sg/404/">', '<meta name="robots" content="noindex">')
nf = re.sub(r'<div class="eyebrow">Legal</div>', '<div class="eyebrow">404</div>', nf)
nf = re.sub(r'<div class="meta">.*?</div>', '', nf, count=1)
open(os.path.join(OUT, '404.html'), 'w', encoding='utf8').write(nf)

urls = ['', 'office/', 'ghostdrive/', 'onwise/', 'about/', 'contact/', 'terms-of-service/', 'refunds/', 'privacy/', 'terms/', 'cookies/', 'legal/']
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    '  <url><loc>https://wisedata.sg/%s</loc></url>\n' % u for u in urls) + '</urlset>\n'
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(sm)
# /datacentre/ is off the site for now; its address goes to the home page
os.makedirs(os.path.join(OUT, 'datacentre'), exist_ok=True)
open(os.path.join(OUT, 'datacentre', 'index.html'), 'w', encoding='utf8').write('''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Wise Data</title>
<meta name="robots" content="noindex"><link rel="canonical" href="https://wisedata.sg/">
<meta http-equiv="refresh" content="0; url=/">
<script>location.replace('/')</script></head>
<body><p><a href="/">Wise Data</a></p></body></html>
''')
# old /wee/ address redirects to /onwise/
os.makedirs(os.path.join(OUT, 'wee'), exist_ok=True)
open(os.path.join(OUT, 'wee', 'index.html'), 'w', encoding='utf8').write('''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>OnWise · Wise Data</title>
<meta name="robots" content="noindex"><link rel="canonical" href="https://wisedata.sg/onwise/">
<meta http-equiv="refresh" content="0; url=/onwise/">
<script>location.replace('/onwise/'+location.hash)</script></head>
<body><p><a href="/onwise/">OnWise</a></p></body></html>
''')
print('wrote 404, sitemap')
