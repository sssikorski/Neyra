"""Write the Trust Center, Government, Security, Subprocessors and DPA pages, /.well-known/security.txt,
and add them to the sitemap. Content lives in trust_pages.py. Run after build_office.py."""
import os
import build_pages as bp
import trust_pages as tp

OUT = bp.OUT


def main():
    for slug, (title, intro, items, eyebrow) in tp.SPECS.items():
        toc, body = bp.sections(items)
        d = os.path.join(OUT, slug)
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf8') as f:
            f.write(bp.page(slug, title, intro, body, toc, eyebrow, tp.EFFECTIVE))
        print('wrote', slug)
    os.makedirs(os.path.join(OUT, '.well-known'), exist_ok=True)
    with open(os.path.join(OUT, '.well-known', 'security.txt'), 'w', encoding='utf8') as f:
        f.write(tp.SECURITY_TXT)
    sm_path = os.path.join(OUT, 'sitemap.xml')
    sm = open(sm_path, encoding='utf8').read()
    add = ''.join('  <url><loc>https://wisedata.sg/%s/</loc></url>\n' % s for s in tp.SPECS
                  if 'https://wisedata.sg/%s/<' % s not in sm)
    with open(sm_path, 'w', encoding='utf8') as f:
        f.write(sm.replace('</urlset>', add + '</urlset>'))


if __name__ == '__main__':
    main()
