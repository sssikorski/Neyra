"""Shared design and motion layer. Run after split_views.py and before l10n/l10n.py, so translated pages inherit it.

Adds the hashed motion.css / motion.js to every English page, places the scenes, gives section headers their
two-column layout, turns company and legal pages into a wide layout with a sticky contents list, and fixes the
links and titles listed in FIXES. Safe to run again."""
import glob
import hashlib
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import scenes  # noqa: E402

sys.path.insert(0, os.path.join(HERE, '..'))
from split_views import externalize_logos  # noqa: E402

OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', '..', 'wisedata-sg'))
LANGS = {'de', 'de-at', 'id', 'zh', 'ja', 'ko', 'fr', 'es', 'pt-br', 'uk', 'ar'}
PROGRESS = '<i class="mo-prog" aria-hidden="true"></i>'
COMPANY_NAV = ('<nav class="mo-tn" aria-label="Main"><a href="/office/">Wise Office</a><a href="/onwise/">OnWise</a>'
               '<a href="/ghostdrive/">Ghostdrive</a><a href="/trust/">Trust Center</a></nav>')
COMPANY_CTA = '<a class="mo-go" href="/#h-contact">Discuss a workflow</a>'


def once(text: str, old: str, new: str) -> str:
    assert text.count(old) == 1, '%d matches for %r' % (text.count(old), old[:70])
    return text.replace(old, new)


def asset(name: str) -> str:
    """Write a content-hashed copy to /assets and return its URL."""
    data = open(os.path.join(HERE, name), encoding='utf8').read()
    stem, ext = os.path.splitext(name)
    for old in glob.glob(os.path.join(OUT, 'assets', stem + '.*' + ext)):
        os.remove(old)
    out = '%s.%s%s' % (stem, hashlib.sha256(data.encode()).hexdigest()[:10], ext)
    open(os.path.join(OUT, 'assets', out), 'w', encoding='utf8').write(data)
    return '/assets/' + out


def section_headers(t: str) -> str:
    """Heading left, explanation right, wherever a section opens with [kicker] h2 + lede."""
    return re.sub(r'(<section class="band[^>]*>\s*<div class="wrap)(">\s*(?:<span class="(?:hm-k|kc-h)"[^>]*>[^<]*</span>\s*)?<h2\b[^>]*>(?:(?!</h2>).)*</h2>\s*<p class="lede")',
                  r'\1 mo-hd\2', t, flags=re.S)


def home(t: str) -> str:
    minis = iter((scenes.agents, scenes.meet, scenes.drive, scenes.rack))
    t, n = re.subn(r'(<a class="hm-card dc-rv"[^>]*>)', lambda m: m.group(1) + '<div class="mo-mini">%s</div>' % next(minis)(), t)
    assert n == 4, 'platform cards: %d' % n
    a, b = t.index('id="h-built"'), t.index('id="h-stack"')
    glyphs = iter((scenes.g_context, scenes.g_controls, scenes.g_setup))
    part = re.sub(r'(<div class="hm-stat dc-rv">)', lambda m: m.group(1) + '<div class="mo-gl">%s</div>' % next(glyphs)(), t[a:b])
    t = t[:a] + part + t[b:]
    a, b = t.index('id="h-ctrl"'), t.index('id="h-pqc"')
    part = once(t[a:b], '<div class="hm-stats">', '<div class="mo-bd" data-s="0">%s</div><div class="hm-stats">' % scenes.boundary())
    t = t[:a] + part.replace('hm-stat dc-rv', 'hm-stat') + t[b:]
    a, b = t.index('id="h-pqc"'), t.index('id="h-gov"')
    t = t[:a] + once(t[a:b], '<div class="hm-stats">', '<div class="mo-weave" aria-hidden="true"><canvas></canvas></div><div class="hm-stats">') + t[b:]
    a = t.index('id="h-gov"')
    b = t.index('</section>', a)
    part = re.sub(r'</div>\s*<div class="hm-stats" style="margin-top:16px">', '', t[a:b])
    return t[:a] + part + t[b:]


def office_sub(t: str, rel: str) -> str:
    make = scenes.for_page(rel)
    if not make:
        return t
    m = re.search(r'(<section class="sub-hero">.*?<div class="wrap)(">)(.*?)(\s*</div>\s*</section>)', t, re.S)
    assert m, rel
    return t[:m.start()] + m.group(1) + ' mo-sh' + m.group(2) + '<div class="mo-tx">' + m.group(3) + '</div><div class="mo-scene">%s</div>' % make() + m.group(4) + t[m.end():]


def company(t: str) -> str:
    t = once(t, '<body>', '<body class="mo-co">')
    t = re.sub(r'(<a class="back" href="[^"]*">.*?</a>)', lambda m: COMPANY_NAV + m.group(1), t, count=1, flags=re.S)
    return re.sub(r'(<div class="lsw" id="lsw">.*?</div></div>|<a class="aps-nb")', lambda m: COMPANY_CTA + m.group(1), t, count=1, flags=re.S)


def fixes(t: str) -> str:
    """Contact links went through one or two redirects; the router overwrote the page title set for search engines."""
    t = t.replace('href="/office/#h-contact"', 'href="/#h-contact"')
    if 'id="h-contact"' not in t:
        t = t.replace('href="#h-contact"', 'href="/#h-contact"')
    return t.replace('document.title=TITLES[v];', '')


def page(t: str, rel: str, css: str, js: str) -> str:
    t = fixes(section_headers(t))
    if rel == '':
        t = home(t)
    elif 'class="sub-hero"' in t:
        t = office_sub(t, rel)
    if '<header class="top">' in t:
        t = company(t)
    t = re.sub(r'(<header class="(?:nav|top)"[^>]*>.*?)(</header>)', lambda m: m.group(1) + PROGRESS + m.group(2), t, count=1, flags=re.S)
    t = once(t, '</head>', '<link rel="stylesheet" href="%s">\n</head>' % css)
    i = t.rindex('</body>')
    return t[:i] + '<script src="%s" defer></script>\n' % js + t[i:]


def main() -> None:
    site = os.path.join(OUT, 'assets', 'site.css')
    raw = open(site, encoding='utf8').read()
    open(site, 'w', encoding='utf8').write(externalize_logos(raw))
    css, js, n = asset('motion.css'), asset('motion.js'), 0
    for f in sorted(glob.glob(os.path.join(OUT, '**', 'index.html'), recursive=True)):
        rel = os.path.relpath(os.path.dirname(f), OUT).replace(os.sep, '/')
        rel = '' if rel == '.' else rel
        t = open(f, encoding='utf8').read()
        if rel.split('/')[0] in LANGS or 'http-equiv="refresh"' in t[:3000]:
            continue
        assert '/assets/motion.' not in t, rel + ': already has the motion layer; run the full build'
        open(f, 'w', encoding='utf8').write(page(t, rel, css, js))
        n += 1
    print('motion layer on', n, 'pages')


if __name__ == '__main__':
    main()
