"""Write /de/ and /id/ overview pages from i18n_pages.py and add them to the sitemap.
hreflang links between /, /de/ and /id/ are set by apply_seo.py. Run after build_trust.py."""
import os
import build_pages as bp
import i18n_pages as ip

OUT = bp.OUT


def render(code, L):
    toc, body = bp.sections(L['sections'])
    t = bp.page(code, L['title'], L['desc'], body, toc, L['eyebrow'])
    t = t.replace('<html lang="en">', '<html lang="%s">' % L['html_lang'], 1)
    t = t.replace('<title>%s · Wise Data</title>' % L['title'], '<title>%s</title>' % L['seo_title'], 1)
    t = t.replace('<div class="toc"><b>Contents</b>', '<div class="toc"><b>%s</b>' % L['contents'], 1)
    start = t.index('<div class="meta">')
    end = t.index('</div>', start) + len('</div>')
    return t[:start] + '<div class="meta">%s</div>' % L['meta'] + t[end:]


def main():
    for code, L in ip.LANGS.items():
        d = os.path.join(OUT, code)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf8') as f:
            f.write(render(code, L))
        print('wrote', code)
    sm_path = os.path.join(OUT, 'sitemap.xml')
    sm = open(sm_path, encoding='utf8').read()
    add = ''.join('  <url><loc>https://wisedata.sg/%s/</loc></url>\n' % c for c in ip.LANGS
                  if 'https://wisedata.sg/%s/<' % c not in sm)
    with open(sm_path, 'w', encoding='utf8') as f:
        f.write(sm.replace('</urlset>', add + '</urlset>'))


if __name__ == '__main__':
    main()
