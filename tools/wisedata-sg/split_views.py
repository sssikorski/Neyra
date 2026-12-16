"""Turn the four product URLs into separate pages. Run last, after apply_seo.py.

index.html is a single-page app with four views (home, office, gd, wee). Before this step every product URL
carried the markup of all four, hidden with CSS: about 700 KB each and the same text on four URLs.
This step:
  1. keeps the full page as the source for the next build (source/index.html; build_pages.py restores it);
  2. removes the markup of the other views from each page;
  3. moves the shared CSS to one cached file, /assets/app.<hash>.css;
  4. makes the router load another page when a link points to a view that is not on this one.
"""
import base64, glob, hashlib, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', 'wisedata-sg'))
SRC = os.path.join(HERE, 'source', 'index.html')
PAGES = {'': 'home', 'office': 'office', 'ghostdrive': 'gd', 'onwise': 'wee'}
VIEWS = ('home', 'office', 'gd', 'wee')
OPEN_TAG = re.compile(r'<(\w+)\b[^>]*\bclass="[^"]*\bv-(%s)\b[^"]*"[^>]*>' % '|'.join(VIEWS))


def drop_views(text, keep):
    """Remove every element whose class names a view other than `keep`, with its children."""
    pos = 0
    while True:
        m = OPEN_TAG.search(text, pos)
        if not m:
            return text
        if m.group(2) == keep:
            pos = m.end()
            continue
        tag, depth, i = m.group(1), 1, m.end()
        tok = re.compile(r'<(/?)%s\b[^>]*>' % tag)
        while depth:
            t = tok.search(text, i)
            assert t, 'unclosed <%s> at %d' % (tag, m.start())
            depth += -1 if t.group(1) else 1
            i = t.end()
        text = text[:m.start()] + text[i:]
        pos = m.start()


def fragment_rules(css):
    """Top-level rules that contain url(#...), found by walking braces (a regex backtracks badly on data: URIs)."""
    out, i = [], 0
    while True:
        j = css.find('url(#', i)
        if j < 0:
            return out
        start, end = css.rfind('}', 0, j) + 1, css.find('}', j) + 1
        assert css.rfind('{', 0, j) > start - 1, 'url(# outside a rule'
        out.append((start, end))
        i = end


LG_VAR = re.compile(r'(--lg-[\w]+):url\(data:image/(png|jpeg|webp);base64,([A-Za-z0-9+/=]+)\)')


def externalize_logos(css):
    """The --lg-* logo variables become files (/assets/img/lg-<name>.png): cached, and usable from SVG <image>."""
    def repl(m):
        name, ext = m.group(1)[2:], {'png': 'png', 'jpeg': 'jpg', 'webp': 'webp'}[m.group(2)]
        path = os.path.join(OUT, 'assets', 'img', '%s.%s' % (name, ext))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'wb').write(base64.b64decode(m.group(3)))
        return '%s:url(/assets/img/%s.%s)' % (m.group(1), name, ext)
    return LG_VAR.sub(repl, css)


def split_css(text):
    """Return (page without <style> blocks, shared css, rules that must stay inline).
    Rules with url(#id) stay in the page: in an external file the id would resolve against the stylesheet."""
    blocks = re.findall(r'<style[^>]*>(.*?)</style>', text, re.S)
    css = externalize_logos('\n'.join(blocks))
    spans = fragment_rules(css)
    inline = '\n'.join(css[a:b].strip() for a, b in spans)
    for a, b in reversed(spans):
        css = css[:a] + css[b:]
    first = True

    def repl(_):
        nonlocal first
        if first:
            first = False
            return '@@CSS@@'
        return ''
    return re.sub(r'<style[^>]*>.*?</style>\n?', repl, text, flags=re.S), css, inline


ROUTER_OLD_VIEWFOR = re.compile(r"function viewFor\(h\)\{.*?return'office'\}", re.S)
ROUTER_NEW_VIEWFOR = (
    "function viewFor(h){h=(h||'').replace('#','');if(h==='top')return cur||OWN;"
    "if(h===''||h==='home'||h.indexOf('h-')===0)return'home';"
    "if(h==='datacentre'||h.indexOf('dc-')===0)return'home';"
    "if(h==='ghostdrive'||h.indexOf('gd-')===0)return'gd';"
    "if(h==='wee'||h.indexOf('wee-')===0)return'wee';"
    "const el=document.getElementById(h);if(el){const w=el.closest('.v-home,.v-office,.v-gd,.v-wee');"
    "if(!w)return cur||OWN;for(const k of ['home','office','gd','wee'])if(w.classList.contains('v-'+k))return k}"
    "return'office'}")


IMG_DATA = re.compile(r'src="data:image/(png|jpeg|webp|svg\+xml);base64,([A-Za-z0-9+/=]{2000,})"')
IMG_EXT = {'png': 'png', 'jpeg': 'jpg', 'webp': 'webp', 'svg+xml': 'svg'}


def externalize_images(text):
    """Large inline images (the logos) become cached files under /assets/img/."""
    def repl(m):
        raw = base64.b64decode(m.group(2))
        name = 'img/%s.%s' % (hashlib.sha256(raw).hexdigest()[:12], IMG_EXT[m.group(1)])
        path = os.path.join(OUT, 'assets', name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        if not os.path.exists(path):
            open(path, 'wb').write(raw)
        return 'src="/assets/%s"' % name
    return IMG_DATA.sub(repl, text)


def patch_router(text):
    text, n = ROUTER_OLD_VIEWFOR.subn(lambda _: ROUTER_NEW_VIEWFOR, text, count=1)
    assert n == 1, 'viewFor'
    rules = [
        ("let cur=null;", "let cur=null;const OWN=body.dataset.view||'home';"),
        # a URL for a view that is not on this page loads that page
        ("  if(!v){v=viewFor(h);if(v!=='home')",
         "  if(!v){v=viewFor(h);if(v!==OWN){const id=h.replace('#','');location.replace(PATHS[v]+(ROOT.includes(id)?'':h));return}if(v!=='home')"),
        ("  if(href.charAt(0)==='#'){const id=href.slice(1),v=viewFor(href);root=ROOT.includes(id);if(root)url=PATHS[v];else if(v!==cur)url=PATHS[v]+href}\n"
         "  else{for(const k in PATHS)if(href===PATHS[k]){url=href;root=true}}\n"
         "  if(url===null)return;\n",
         "  let tv=cur;\n"
         "  if(href.charAt(0)==='#'){const id=href.slice(1),v=viewFor(href);tv=v;root=ROOT.includes(id);if(root)url=PATHS[v];else if(v!==cur)url=PATHS[v]+href}\n"
         "  else{for(const k in PATHS)if(href===PATHS[k]){url=href;root=true;tv=k}}\n"
         "  if(url===null)return;\n"
         "  if(tv!==OWN){e.preventDefault();location.href=url;return}\n"),
    ]
    for old, new in rules:
        assert text.count(old) == 1, old[:60]
        text = text.replace(old, new)
    return text


def main():
    os.makedirs(os.path.dirname(SRC), exist_ok=True)
    home = open(os.path.join(OUT, 'index.html'), encoding='utf8').read()
    assert 'class="v-office"' in home, 'index.html is already split; run the build from build_pages.py'
    shutil.copyfile(os.path.join(OUT, 'index.html'), SRC)

    pages, css_seen = {}, None
    for slug, view in PAGES.items():
        path = os.path.join(OUT, slug, 'index.html')
        text = open(path, encoding='utf8').read()
        text = externalize_images(drop_views(text, view))
        text, css, inline = split_css(text)
        assert css_seen in (None, css), 'pages carry different CSS'
        css_seen = css
        pages[path] = (patch_router(text), inline)

    digest = hashlib.sha256(css_seen.encode()).hexdigest()[:10]
    for old in glob.glob(os.path.join(OUT, 'assets', 'app.*.css')):
        os.remove(old)
    open(os.path.join(OUT, 'assets', 'app.%s.css' % digest), 'w', encoding='utf8').write(css_seen)
    link = '<link rel="stylesheet" href="/assets/app.%s.css">' % digest
    for path, (text, inline) in pages.items():
        open(path, 'w', encoding='utf8').write(text.replace('@@CSS@@', link + '\n<style>\n' + inline + '\n</style>\n'))
        print('%-50s %6d KB' % (os.path.relpath(path, OUT), os.path.getsize(path) // 1024))
    print('assets/app.%s.css %d KB' % (digest, len(css_seen) // 1024))


if __name__ == '__main__':
    main()
