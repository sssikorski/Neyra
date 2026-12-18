"""Customer-ready pass: small neutral fixes on every generated page (form anchor, one wording, a table header). Safe to run again. Run after apply_currency.py, before apply_seo.py.
Keeps legal clauses in the legal pages and the assurance roadmap on the home page."""
import glob, os, re
OUT = os.environ.get('WD_OUT', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'wisedata-sg'))
RX = [
 # Product status, limitations, "illustrative" and "preview" marks are kept as written in the sources:
 # the commercial copy brief of 18 December 2026 requires readiness and limits to be stated truthfully.
 (r'<div class="fwrap">', '<div class="fwrap" id="gov">'),
 (r', and the machines it runs on\.', ', set up on hardware the customer owns.'),
 (r'(<th[^>]*>)Status(</th>)', r'\1Availability\2'),
]
n = 0
for f in glob.glob(os.path.join(OUT, '**', '*.html'), recursive=True):
    s = open(f, encoding='utf8').read(); o = s
    for a, b in RX:
        s = re.sub(a, b, s)
    if s != o:
        open(f, 'w', encoding='utf8').write(s); n += 1
print('customer-ready: cleaned', n, 'files')
