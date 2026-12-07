"""Write the localised overview pages (/ko/, /zh/, /ja/, /es/, /fr/, /pt-br/, /id/, /de/, /de-at/) from i18n_pages.py,
with a language switcher, and add them to the sitemap. hreflang links are set by apply_seo.py. Run after build_trust.py."""
import os
import build_pages as bp
import i18n_pages as ip

OUT = bp.OUT
SWITCH_LABEL = 'Language'


def switcher(current):
    items = [('/', 'English', 'en', current is None)] + [
        ('/%s/' % c, ip.LANGS[c]['native'], ip.LANGS[c]['html_lang'], c == current) for c in ip.ORDER]
    links = ''.join('<a href="%s" hreflang="%s" lang="%s"%s>%s</a>' % (h, hl, hl, ' aria-current="true"' if cur else '', n)
                    for h, n, hl, cur in items)
    return '<nav class="langs" aria-label="%s">%s</nav>' % (SWITCH_LABEL, links)


def render(code, L):
    toc, body = bp.sections(L['sections'])
    t = bp.page(code, L['title'], L['desc'], body, toc, L['eyebrow'])
    t = t.replace('<html lang="en">', '<html lang="%s"%s>' % (L['html_lang'], ' dir="rtl"' if code in ip.RTL else ''), 1)
    t = t.replace('<title>%s · Wise Data</title>' % L['title'], '<title>%s</title>' % L['seo_title'], 1)
    t = t.replace('<div class="toc"><b>Contents</b>', '<div class="toc"><b>%s</b>' % L['contents'], 1)
    start = t.index('<div class="meta">')
    end = t.index('</div>', start) + len('</div>')
    return t[:start] + '<div class="meta">%s</div>\n  %s' % (L['meta'], switcher(code)) + t[end:]


def main():
    for code in ip.ORDER:
        d = os.path.join(OUT, code)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf8') as f:
            f.write(render(code, ip.LANGS[code]))
        print('wrote', code)
    sm_path = os.path.join(OUT, 'sitemap.xml')
    sm = open(sm_path, encoding='utf8').read()
    add = ''.join('  <url><loc>https://wisedata.sg/%s/</loc></url>\n' % c for c in ip.ORDER
                  if 'https://wisedata.sg/%s/<' % c not in sm)
    with open(sm_path, 'w', encoding='utf8') as f:
        f.write(sm.replace('</urlset>', add + '</urlset>'))


if __name__ == '__main__':
    main()
