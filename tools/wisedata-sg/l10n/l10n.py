"""Full-site translation for wisedata.sg.

Every translated page is the English page, byte for byte, with only its words replaced: same markup, same CSS,
same scripts and the same motion design. Run as the last build step (after split_views.py):

    python3 l10n/l10n.py build            # write /<lang>/<path> for every translated page
    python3 l10n/l10n.py todo de [part]   # list English strings that have no German translation yet

What is translated, per English page:
  - text nodes (outside <script>/<style>), including SVG <text>;
  - the attributes aria-label, alt, title, placeholder, and meta description / Open Graph / Twitter text;
  - text inside <script>: prose string literals (chat lines, labels of the animations) and the text between tags of
    HTML template literals;
  - whole-markup overrides (key 'HTML:<english markup>') where the words are split across animated spans (hero titles).

Translations live in l10n/dict/<lang>/<part>.json as {id: text}; the id is the first 7 hex digits of the SHA-1 of the
English string, so ids survive reordering. An English string with no translation stays English and is listed by `todo`.

Legal pages (legal notice, privacy, terms, cookies, refunds, DPA) are not translated: a translated contract term can
change its meaning, so the translated pages link to the English legal pages."""
import glob
import hashlib
import html as htmlmod
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import i18n_pages as ip  # noqa: E402  (language metadata: native name, html lang, hreflang)

OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', '..', 'wisedata-sg'))
BASE = 'https://wisedata.sg'
LANG_CODES = ip.ORDER
LEGAL = {'/legal/', '/privacy/', '/terms/', '/terms-of-service/', '/cookies/', '/refunds/', '/dpa/'}
SKIP_PAGES = LEGAL | {'/datacentre/', '/wee/', '/apps/'}  # redirects need no copy

TOK = re.compile(r'<!--.*?-->|<(script|style)\b[^>]*>.*?</\1\s*>|<[^>]+>|[^<]+', re.S | re.I)
ATTR = re.compile(r'\b(aria-label|alt|title|placeholder|content)="([^"]*)"')
META_TEXT = re.compile(r'name="(description|twitter:title|twitter:description)"|property="og:(title|description|image:alt)"')
SCRIPT = re.compile(r'(<script\b(?![^>]*ld\+json)[^>]*>)(.*?)(</script>)', re.S | re.I)
LIT = re.compile(r"'((?:[^'\\\n]|\\.)*)'|\"((?:[^\"\\\n]|\\.)*)\"|`((?:[^`\\]|\\.)*)`", re.S)
# string literals that are code, not words, even though they look like words
CODE_WORDS = {'Escape', 'Enter', 'Tab', 'ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'Organization', 'Home',
              'Copied', 'WebSite', 'WebPage', 'BreadcrumbList', 'ListItem'}


def sid(s):
    return hashlib.sha1(s.encode('utf8')).hexdigest()[:7]


def has_words(s):
    return re.search(r'[A-Za-z]{2}', s) is not None


def norm(s):
    return ' '.join(s.split())


# ---------------------------------------------------------------- pages

def english_pages():
    for f in sorted(glob.glob(os.path.join(OUT, '**', 'index.html'), recursive=True)) + [os.path.join(OUT, '404.html')]:
        rel = '/' + os.path.relpath(f, OUT).replace(os.sep, '/')
        rel = rel[:-len('index.html')] if rel.endswith('index.html') else rel
        if rel.strip('/').split('/')[0] in LANG_CODES or rel in SKIP_PAGES:
            continue
        yield rel, f


def part_of(rel):
    if rel == '/':
        return 'home'
    if rel.startswith('/office/'):
        return 'office' if rel == '/office/' else 'office-pages'
    return {'/ghostdrive/': 'ghostdrive', '/onwise/': 'onwise'}.get(rel, 'company')


# ---------------------------------------------------------------- string discovery

def text_units(h):
    """(kind, key) for every translatable unit of an English page, in document order."""
    out = []
    for m in TOK.finditer(h):
        t = m.group(0)
        if t.startswith('<!--'):
            continue
        if t.startswith('<'):
            if re.match(r'<script', t, re.I):
                sm = SCRIPT.match(t)
                if sm:
                    out += [('js', k) for k in js_units(sm.group(2))]
                continue
            if re.match(r'<style', t, re.I):
                continue
            for a in ATTR.finditer(t):
                if a.group(1) == 'content' and not META_TEXT.search(t):
                    continue
                if has_words(a.group(2)):
                    out.append(('attr', a.group(2)))
        elif has_words(t):
            out.append(('text', norm(t)))
    for m in re.finditer(r'<h1 class="hx-h" aria-label="([^"]*)">', h):
        out.append(('hero', 'HERO:' + m.group(1)))
    return out


def js_unescape(v):
    return re.sub(r"\\(['\"`\\])", r'\1', v)


def js_units(js):
    out = []
    for m in LIT.finditer(js):
        v = next(g for g in m.groups() if g is not None)
        if '<' in v:
            for tm in re.finditer(r'>([^<>]+)<', v):
                piece = tm.group(1)
                if '${' not in piece and has_words(piece) and not re.search(r'[(|{}]', piece):
                    out.append(norm(js_unescape(piece)))
        elif prose(v, js, m.start()):
            out.append(js_unescape(v))
    return out


def prose(v, js, pos):
    if not has_words(v) or v in CODE_WORDS or '${' in v or len(v.strip()) < 3:
        return False
    if re.search(r'rgba?\(|\dpx|[\[\]{};]|cubic-bezier|drop-shadow|Observer|^\(|Content-Type|\|\||^[.#]|^&\w+;$|[A-Za-z0-9+/]{40}', v):
        return False  # css, media queries, selectors, alphabets
    if re.fullmatch(r'\s+[a-z-]+', v):
        return False  # class names added at runtime, such as ' done'
    if re.fullmatch(r'[#.\[\]=\w:-]+(\s+[#.\[\]\w:-]+)*', v) and not re.search(r'[A-Z]', v) and ' ' in v:
        return False  # css selectors such as '#wpSeg span'
    if re.fullmatch(r'[\w.:/#-]+', v) and not re.match(r'[A-Z][a-z]', v):
        return False  # identifiers, paths, class names
    before = js[max(0, pos - 30):pos]
    if re.search(r'(===|!==|==|querySelector(All)?\(|getElementById\(|classList\.\w+\(|setAttribute\(|dataset\.\w+|\.key\s*===?)\s*$', before):
        return False
    return True


# ---------------------------------------------------------------- dictionaries

FALLBACK = {'de-at': 'de'}  # Austrian German starts from German and overrides only what differs


def load(code):
    d = load(FALLBACK[code]) if code in FALLBACK else {}
    for f in sorted(glob.glob(os.path.join(HERE, 'dict', code, '*.json'))):
        d.update(json.load(open(f, encoding='utf8')))
    return d


def esc_text(s):
    # translations are written as plain text with optional inline markup; escape stray ampersands only
    return re.sub(r'&(?!#?\w+;)', '&amp;', s)


class Tr:
    def __init__(self, code):
        self.code = code
        self.d = load(code)
        self.html = {k[5:]: v for k, v in self.d.items() if k.startswith('HTML:')}

    def get(self, key):
        return self.d.get(sid(key))

    # text nodes and attributes
    def text(self, raw):
        k = norm(raw)
        v = self.get(k)
        if v is None:
            return raw
        lead = raw[:len(raw) - len(raw.lstrip())]
        trail = raw[len(raw.rstrip()):]
        return lead + esc_text(v) + trail

    def attr(self, raw):
        v = self.get(raw)
        return raw if v is None else htmlmod.escape(htmlmod.unescape(v), quote=True)

    def js(self, js):
        def lit(m):
            q = m.group(0)[0]
            v = next(g for g in m.groups() if g is not None)
            if '<' in v:
                def piece(tm):
                    p = tm.group(1)
                    if '${' in p or not has_words(p):
                        return tm.group(0)
                    t = self.get(norm(js_unescape(p)))
                    if t is None:
                        return tm.group(0)
                    lead = p[:len(p) - len(p.lstrip())]
                    trail = p[len(p.rstrip()):]
                    return '>' + lead + js_escape(esc_text(t), q) + trail + '<'
                return q + re.sub(r'>([^<>]+)<', piece, v) + q
            if not prose(v, js, m.start()):
                return m.group(0)
            t = self.get(js_unescape(v))
            return m.group(0) if t is None else q + js_escape(t, q) + q
        return LIT.sub(lit, js)

    def hero(self, m):
        """Animated hero titles: one span per word, so the whole title is translated at once.
        Dictionary entry 'HERO:<English title>': lines separated by '|', words by spaces, '*' marks a highlighted word."""
        spec = self.get('HERO:' + m.group(2))
        if spec is None:
            return m.group(0)
        indent = '\n        '
        lines = []
        for line in spec.split('|'):
            words = ['<span class="w hx-done">%s</span>' % w[1:] if w.startswith('*') else '<span class="w">%s</span>' % w
                     for w in line.strip().split(' ')]
            lines.append('<span class="l" aria-hidden="true">%s</span>' % ' '.join(words))
        return m.group(1) + indent + indent.join(lines) + '\n      </h1>'

    def page(self, h):
        for en, tr in self.html.items():
            h = h.replace(en, tr)
        h = re.sub(r'(<h1 class="hx-h" aria-label="([^"]*)">).*?</h1>', self.hero, h, flags=re.S)
        out = []
        for m in TOK.finditer(h):
            t = m.group(0)
            if t.startswith('<!--'):
                out.append(t)
            elif t.startswith('<'):
                if re.match(r'<script', t, re.I):
                    sm = SCRIPT.match(t)
                    out.append(sm.group(1) + self.js(sm.group(2)) + sm.group(3) if sm else t)
                elif re.match(r'<style', t, re.I):
                    out.append(t)
                else:
                    def at(a):
                        if a.group(1) == 'content' and not META_TEXT.search(t):
                            return a.group(0)
                        return '%s="%s"' % (a.group(1), self.attr(a.group(2)))
                    out.append(ATTR.sub(at, t))
            elif has_words(t):
                out.append(self.text(t))
            else:
                out.append(t)
        return ''.join(out)


def js_escape(s, q):
    s = s.replace('\\', '\\\\')
    if q == '`':
        return s.replace('`', '\\`').replace('${', '\\${')
    return s.replace(q, '\\' + q).replace('\n', '\\n')


# ---------------------------------------------------------------- links, language metadata

def translated_paths():
    return {rel for rel, _ in english_pages()}


def localise_links(h, code, paths):
    """Internal links to translated pages stay inside the language: href="/office/" becomes href="/de/office/"."""
    pre = '/' + code
    h = re.sub(r'(href=)(["\'])(/(?!/)[^"\']*)\2', lambda m: rewrite_one(m, pre, paths), h)
    # router table inside the shared script
    return re.sub(r"const PATHS=\{([^}]*)\}", lambda m: 'const PATHS={%s}' % re.sub(
        r":'(/[^']*)'", lambda n: ":'%s%s'" % (pre, n.group(1)), m.group(1)), h)


def rewrite_one(m, pre, paths):
    attr, q, path = m.group(1), m.group(2), m.group(3)
    base = re.split(r'[#?]', path)[0]
    if base in paths:
        return '%s%s%s%s%s' % (attr, q, pre, path, q)
    return m.group(0)


def set_lang(h, code, rel):
    L = ip.LANGS[code]
    h = re.sub(r'<html lang="[^"]*"( dir="rtl")?', '<html lang="%s"%s' % (L['html_lang'], ' dir="rtl"' if code in ip.RTL else ''), h, count=1)
    url = '%s/%s%s' % (BASE, code, rel if rel != '/404.html' else '/404.html')
    h = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, h, count=1)
    h = re.sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="%s">' % url, h, count=1)
    h = re.sub(r'<meta property="og:locale" content="[^"]*">', '<meta property="og:locale" content="%s">' % L['hreflang'].replace('-', '_'), h, count=1)
    return h


def hreflang(h, rel):
    h = re.sub(r'\n?<link rel="alternate" hreflang="[^"]*" href="[^"]*">', '', h)
    alts = '\n<link rel="alternate" hreflang="en" href="%s%s">' % (BASE, rel)
    alts += ''.join('\n<link rel="alternate" hreflang="%s" href="%s/%s%s">' % (ip.LANGS[c]['hreflang'], BASE, c, rel) for c in LANG_CODES)
    alts += '\n<link rel="alternate" hreflang="x-default" href="%s%s">' % (BASE, rel)
    m = re.search(r'<link rel="canonical"[^>]*>', h)
    return h[:m.end()] + alts + h[m.end():] if m else h


SHORT = {'en': 'EN', 'de': 'DE', 'de-at': 'AT', 'id': 'ID', 'zh': 'ZH', 'ja': 'JA', 'ko': 'KO', 'fr': 'FR', 'es': 'ES',
         'pt-br': 'PT', 'uk': 'UA', 'ar': 'AR'}


BY_LANG = {'en': 'en'}
BY_LANG.update({ip.LANGS[c]['html_lang']: c for c in LANG_CODES})


def switcher(h, code, rel, paths):
    """Point every language link at the same page in that language, and mark the current one."""
    target = rel if rel in paths else '/'

    def url(c):
        return target if c == 'en' else '/%s%s' % (c, target)

    def fix_links(block):
        def a(m):
            c = BY_LANG.get(m.group(3), 'en')
            return '<a href="%s"%s%s>' % (url(c), m.group(2), ' aria-current="true"' if c == code else '')
        return re.sub(r'<a href="([^"]*)"((?: hreflang="[^"]*")? lang="([^"]*)")(?: aria-current="true")?>', a, block)
    h = re.sub(r'<div class="lsw-m" id="lswm" hidden>.*?</div>', lambda m: fix_links(m.group(0)), h, flags=re.S)
    h = re.sub(r'<nav class="ft-lang"[^>]*>.*?</nav>', lambda m: fix_links(m.group(0)), h, flags=re.S)
    h = re.sub(r'(<button type="button" class="lsw-b"[^>]*aria-label=")[^"]*("[^>]*>.*?<span>)[^<]*(</span>)',
               lambda m: m.group(1) + 'Language: ' + ('English' if code == 'en' else ip.LANGS[code]['native']) + m.group(2) + SHORT[code] + m.group(3),
               h, count=1, flags=re.S)
    return h


# Translations run longer than English (German compounds especially): let long words wrap instead of widening the page
L10N_CSS = ('<style id="l10n-css">h1,h2,h3,h4,p,li,b,em,span,a,label,button{overflow-wrap:break-word}p,li{hyphens:auto}'
            '.hm-stat,.hm-stats>*{min-width:0}[class*="we-"]{min-width:0}.we-cc,.we-pass-h{max-width:100%}.we-pane-h{flex-wrap:wrap}.we-live{white-space:normal}.we-pane-h,.we-pane-h b{min-width:0;white-space:normal;overflow-wrap:anywhere}</style>')
LONG_WORD_CSS = '<style id="l10n-long">.hm-big{font-size:clamp(32px,3.6vw,60px);hyphens:auto;overflow-wrap:anywhere}</style>'
CJK = {'zh', 'ja', 'ko'}
# The logo must never be squeezed: it keeps its size, and the nav buttons give way on narrow screens instead.
NAV_CSS = ('<style id="l10n-nav">.brand{flex:0 0 auto}.logo{flex:0 0 auto;object-fit:contain}'
           '@media (max-width:520px){.logo{height:21px}.nav-r{gap:5px}.nav-r .burger{height:38px;padding:0 9px 0 11px;gap:5px;font-size:12.5px}'
           '.nav-r .btn{height:38px;padding:0 11px;font-size:12.5px;white-space:nowrap}.nav-r .lsw-b{height:38px;padding:0 9px}}'
           '@media (max-width:420px){.nav-r .burger{font-size:12px;padding:0 7px 0 9px}'
           '.nav-r .btn{font-size:12px;padding:0 8px}.nav-r .lsw-b{padding:0 7px}.nav-r{gap:3px}}'
           '@media (max-width:370px){.nav-r .btn-primary{display:none}}</style>')
KO_CSS = '<style id="l10n-ko">body{word-break:keep-all}</style>'

# Hero headlines are revealed line by line inside clipped, non-wrapping lines. A longer translation must not be cut:
# shrink the headline font until every line fits its column (same look as English, only smaller when needed).
FIT_JS = ('<script id="l10n-fit">(function(){function fit(){document.querySelectorAll(".hx-h").forEach(function(h){'
          'h.style.fontSize="";var ls=h.querySelectorAll(".l"),fs=parseFloat(getComputedStyle(h).fontSize),n=0;'
          'function over(){for(var i=0;i<ls.length;i++){if(ls[i].scrollWidth>ls[i].clientWidth+1)return true}return false}'
          'while(over()&&n++<40){fs*=.96;h.style.fontSize=fs+"px"}})}'
          'fit();if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);'
          'var t;addEventListener("resize",function(){clearTimeout(t);t=setTimeout(fit,100)})})();</script>')

NAV_JS = ('<script id="l10n-navfit">(function(){function f(){var n=document.querySelector(".nav-r"),c=n&&n.querySelector(".btn-primary");'
          'if(!c)return;c.style.display="";if(innerWidth<=520&&n.getBoundingClientRect().right>document.documentElement.clientWidth-8)c.style.display="none"}'
          'f();addEventListener("resize",f);if(document.fonts&&document.fonts.ready)document.fonts.ready.then(f)})();</script>')

RTL_CSS = ('<style id="l10n-rtl">[dir=rtl] body{direction:rtl}[dir=rtl] svg,[dir=rtl] canvas,[dir=rtl] .iso,[dir=rtl] .flow'
           '{direction:ltr}</style>')


# ---------------------------------------------------------------- commands

def build():
    paths = translated_paths()
    sources = {rel: open(f, encoding='utf8').read() for rel, f in english_pages()}
    # English pages: language switcher points at the same page in each language; hreflang for every language
    for rel, h in sources.items():
        nh = switcher(hreflang(h, rel), 'en', rel, paths) if rel != '/404.html' else switcher(h, 'en', rel, paths)
        if 'id="l10n-nav"' not in nh:
            nh = nh.replace('</head>', NAV_CSS + '\n</head>', 1).replace('</body>', NAV_JS + '\n</body>', 1)
        if nh != h:
            open(os.path.join(OUT, rel.lstrip('/'), 'index.html') if rel.endswith('/') else os.path.join(OUT, rel.lstrip('/')), 'w', encoding='utf8').write(nh)
    total_missing = {}
    for code in LANG_CODES:
        tr = Tr(code)
        missing = 0
        for rel, h in sources.items():
            t = tr.page(h)
            t = localise_links(t, code, paths)
            t = set_lang(t, code, rel)
            if rel != '/404.html':
                t = hreflang(t, rel)
            t = switcher(t, code, rel, paths)
            css = NAV_CSS + L10N_CSS + ('' if code in CJK else LONG_WORD_CSS) + (RTL_CSS if code in ip.RTL else '') + (KO_CSS if code == 'ko' else '')
            t = t.replace('</head>', css + '\n</head>', 1)
            t = t.replace('</body>', NAV_JS + '\n</body>', 1)
            if 'class="hx-h"' in t:
                t = t.replace('</body>', FIT_JS + '\n</body>', 1)
            dest = os.path.join(OUT, code, rel.lstrip('/'))
            if rel.endswith('/'):
                dest = os.path.join(dest, 'index.html')
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            open(dest, 'w', encoding='utf8').write(t)
            missing += sum(1 for _, k in text_units(h) if tr.get(k) is None)
        total_missing[code] = missing
    sitemap(paths)
    print('translated pages:', len(sources), 'x', len(LANG_CODES), '| untranslated units per language:', total_missing)


def sitemap(paths):
    sm = os.path.join(OUT, 'sitemap.xml')
    t = open(sm, encoding='utf8').read()
    t = re.sub(r'  <url><loc>https://wisedata\.sg/(%s)/[^<]*</loc></url>\n' % '|'.join(map(re.escape, LANG_CODES)), '', t)
    add = ''.join('  <url><loc>%s/%s%s</loc></url>\n' % (BASE, c, p) for c in LANG_CODES for p in sorted(paths) if p.endswith('/'))
    open(sm, 'w', encoding='utf8').write(t.replace('</urlset>', add + '</urlset>'))


def todo(code, part=None):
    d = load(code)
    seen = set()
    for rel, f in english_pages():
        if part and part_of(rel) != part:
            continue
        for kind, k in text_units(open(f, encoding='utf8').read()):
            i = sid(k)
            if i in seen or i in d:
                continue
            seen.add(i)
            print('%s\t%s\t%s' % (i, kind, k))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'build'
    if cmd == 'build':
        build()
    elif cmd == 'todo':
        todo(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
