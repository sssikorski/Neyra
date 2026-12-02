"""Put the OnWise landing (onwise/main.html, onwise.css, onwise.js) and the seed-round toast with its
waitlist form (seed/seed.html, seed.css, seed.js) into wisedata-sg/index.html.
Safe to run again. Run after office/apply_office.py and before build_views.py and build_office.py."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLS = os.path.dirname(HERE)
OUT = os.environ.get('WD_OUT', os.path.join(TOOLS, '..', '..', 'wisedata-sg'))
P = os.path.join(OUT, 'index.html')
s = open(P, encoding='utf8').read()
rd = lambda *p: open(os.path.join(TOOLS, *p), encoding='utf8').read().strip()


def block(text, start, end, new):
    """Replace text between two markers (markers included in new)."""
    a = text.index(start)
    b = text.index(end, a) + len(end)
    return text[:a] + new + text[b:]


# 1. the OnWise <main>
a = s.index('<main id="wee" class="v-wee">')
b = s.index('</main>', a) + len('</main>')
import sys
sys.path.insert(0, HERE)
import mocks
new_main = mocks.fill(rd('onwise', 'main.html'))


def section(html, sid):
    """One <section id="sid">...</section> from a page."""
    i = html.index('id="%s"' % sid)
    i = html.rindex('<section', 0, i)
    j = html.index('</section>', i) + len('</section>')
    return html[i:j]


# the motion-designed page (legacy_main.html) is the base; two app screens and the live waitlist come from main.html
legacy = rd('onwise', 'legacy_main.html')
cut = legacy.index('</section>', legacy.index('id="wee-plan"')) + len('</section>')
legacy = legacy[:cut] + '\n' + section(new_main, 'wee-office') + '\n' + section(new_main, 'wee-decide') + legacy[cut:]
legacy = legacy.replace(section(legacy, 'wee-beta'), section(new_main, 'wee-beta'))
s = s[:a] + legacy + s[b:]

# 2. the OnWise script, inside the shared script (between its own section and the home page section)
J0, J1 = '/* ===== OnWise page (v3: built from the app prototype) ===== */', '/* ===== OnWise page end ===== */'
js = J0 + '\n' + rd('onwise', 'legacy.js') + '\n' + J1 + '\n'
if J0 in s:
    s = block(s, J0, J1 + '\n', js)
else:
    a = s.index('/* ===== OnWise page (v2: agentic messenger) ===== */')
    b = s.index('/* ===== Home page ===== */', a)
    s = s[:a] + js + '\n' + s[b:]

# 3. CSS for both, appended to the main stylesheet
def put_css(text, c0, c1, css):
    new = c0 + '\n' + css + '\n' + c1
    if c0 in text:
        return block(text, c0, c1, new)
    best = None
    for m in re.finditer(r'<style[^>]*>', text):
        e = text.index('</style>', m.end())
        if best is None or e - m.end() > best[1] - best[0]:
            best = (m.end(), e)
    return text[:best[1]] + '\n' + new + '\n' + text[best[1]:]

s = put_css(s, '/* OW-CSS-START */', '/* OW-CSS-END */', rd('onwise', 'onwise.css'))
s = put_css(s, '/* SEED-CSS-START */', '/* SEED-CSS-END */', rd('seed', 'seed.css'))

# 4. the seed toast, waitlist dialog and script, before </body>
S0, S1 = '<!-- SEED-START -->', '<!-- SEED-END -->'
seed = S0 + '\n' + rd('seed', 'seed.html') + '\n<script>\n' + rd('seed', 'seed.js') + '\n</script>\n' + S1
if S0 in s:
    s = block(s, S0, S1, seed)
else:
    i = s.rindex('</body>')
    s = s[:i] + seed + '\n' + s[i:]


def rep_re(pattern, new):
    global s
    s2, n = re.subn(pattern, lambda m: new, s, count=1, flags=re.S)
    assert n == 1, pattern
    s = s2

# 5. header, menu and footer for the OnWise view
rep_re(r'(?<=<nav class="links v-wee" aria-label="Sections">).*?(?=</nav>)',
       '\n      <a href="#wee-ways">Five ways</a>\n      <a href="#wee-calls">Calls</a>\n      <a href="#wee-plan">Delegate</a>\n      <a href="#wee-office">Workforce</a>\n      <a href="#wee-o2o">Office to office</a>\n      <a href="#wee-trust">Trust</a>\n    ')
rep_re(r'<(?:a|button)[^>]*class="btn btn-primary v-wee"[^>]*>.*?</(?:a|button)>',
       '<button type="button" class="btn btn-primary v-wee" data-waitlist="onwise">Join the waitlist</button>')
rep_re(r'<div class="menu-l v-wee">.*?</div>',
       '<div class="menu-l v-wee"><a href="#wee-ways">Five ways to talk</a><a href="#wee-calls">Calls</a><a href="#wee-plan">Delegate</a><a href="#wee-office">Workforce</a><a href="#wee-decide">Decisions</a><a href="#wee-o2o">Office to office</a><a href="#wee-room">Rooms</a><a href="#wee-trust">Trust</a><a href="#wee-beta">Waitlist</a></div>')
rep_re(r'<nav class="v-wee" aria-label="Footer">.*?</nav>',
       '<nav class="v-wee" aria-label="Footer"><a href="#wee-ways">Five ways</a><a href="#wee-calls">Calls</a><a href="#wee-plan">Delegate</a><a href="#wee-o2o">Office to office</a><a href="#wee-trust">Trust</a><a href="#wee-beta">Waitlist</a></nav>')
rep_re(r'<span class="v-wee">.*?</span>',
       '<span class="v-wee">Conversations and screens shown are illustrative; names, companies and figures are examples. Features and plans may change before launch. OnWise stores files and memory on Ghostdrive; encryption details are as published by Ghostdrive.</span>')

open(P, 'w', encoding='utf8').write(s)
print('applied OnWise landing and seed toast to', P)
