"""Put the Wise Office page (office/main.html, office.css, office.js) into wisedata-sg/index.html,
and align the shared header, menu, footer and home-page copy with the wiseoffice.ai positioning.
Safe to run again: each step either replaces a marked block or skips text already changed.
Run before build_views.py and build_office.py."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', '..', 'wisedata-sg'))
P = os.path.join(OUT, 'index.html')
s = open(P, encoding='utf8').read()
read = lambda n: open(os.path.join(HERE, n), encoding='utf8').read()

# 1. the office <main>
a = s.index('<main id="top" class="v-office">')
b = s.index('</main>', a) + len('</main>')
s = s[:a] + read('main.html').strip() + s[b:]

# 2. the office page script (first inline script after the footer)
JS_MARK = '/* ===== Wise Office page script ===== */'
js = '<script>\n' + JS_MARK + '\n' + read('office.js').strip() + '\n</script>'
if JS_MARK in s:
    a = s.rindex('<script>', 0, s.index(JS_MARK))
    b = s.index('</script>', a) + len('</script>')
else:
    a = s.index('<script>', s.index('</footer>'))
    b = s.index('</script>', a) + len('</script>')
    assert 'HERO STAGE: live call' in s[a:b], 'unexpected first script'
s = s[:a] + js + s[b:]

# 3. CSS, appended to the main stylesheet between markers
C0, C1 = '/* WO-CSS-START */', '/* WO-CSS-END */'
css = C0 + '\n' + read('office.css').strip() + '\n' + C1
if C0 in s:
    s = s[:s.index(C0)] + css + s[s.index(C1) + len(C1):]
else:
    best = None  # the main stylesheet is the longest one
    for m in re.finditer(r'<style[^>]*>', s):
        e = s.index('</style>', m.end())
        if best is None or e - m.end() > best[1] - best[0]:
            best = (m.end(), e)
    s = s[:best[1]] + '\n' + css + '\n' + s[best[1]:]


def rep(old, new, count=1):
    global s
    if new in s and old not in s:
        return
    assert old in s, old[:80]
    s = s.replace(old, new, count)


def rep_re(pattern, new):
    global s
    s2, n = re.subn(pattern, new, s, count=1, flags=re.S)
    assert n == 1 or new in s, pattern
    s = s2

NAV = '<a href="#how">How it works</a>\n      <a href="#apps">Apps</a>\n      <a href="#private">Security</a>\n      <a href="#plans">Plans</a>\n      <a href="#enterprise">Enterprise</a>'
# 4. header section links, menu, footer
rep_re(r'(<nav class="links v-office" aria-label="Sections">\s*).*?(\s*</nav>)', r'\g<1>' + NAV + r'\g<2>')
rep_re(r'<div class="menu-l v-office">.*?</div>',
       '<div class="menu-l v-office"><a href="#apps">Apps</a><a href="#how">How it works</a><a href="#for">Solutions</a><a href="#private">Security</a><a href="#plans">Plans</a><a href="#enterprise">Enterprise</a><a href="#start">Book a demo</a></div>')
rep('<b>Wise Office</b><span>AI agents for your departments. Call one. It gets done.</span>',
    '<b>Wise Office</b><span>The private AI office. Agents work on your encrypted files; a person approves.</span>')
rep_re(r'<nav class="v-office" aria-label="Footer">.*?</nav>',
       '<nav class="v-office" aria-label="Footer"><a href="#apps">Apps</a><a href="/office/pricing/">Pricing</a><a href="/office/security/">Security</a><a href="/office/enterprise/">Enterprise</a><a href="/office/data/">Data</a><a href="#start">Book a demo</a></nav>')
rep('<span class="v-office">Conversations shown are illustrative. Prices and calculator results are indicative, in US dollars unless shown otherwise, and confirmed in a proposal.</span>',
    '<span class="v-office">The task and approval shown are an example. Prices in Singapore dollars (SGD); taxes are added where the law requires them. Wise Office is in early access: plans start on request. Rivals’ facts are from their own pages, read on 22 November 2026.</span>')

# 5. home page copy
rep('<span class="hm-d">An AI workforce for your departments.</span>', '<span class="hm-d">The private AI office.</span>')
rep('<p class="hm-ct">An AI workforce for your departments.</p>\n        <p>Call your Wise CEO and say the task. Department agents do the work, use your tools and report back.</p>',
    '<p class="hm-ct">The private AI office.</p>\n        <p>Agents research and draft from your company’s files, encrypted on your own devices. A person approves what matters.</p>')
rep('<b>Wise Office splits the job.</b><span>The CEO agent plans. Finance and Legal take their parts.</span>',
    '<b>Wise Office plans the job.</b><span>Agents take the steps. A reviewer checks the result.</span>')
rep('<span><i></i>CEO agent · plan</span><span><i></i>Finance · Q3 numbers</span><span><i></i>Legal · contract status</span>',
    '<span><i></i>Plan · 5 steps</span><span><i></i>Researcher · Q3 numbers</span><span><i></i>Writer · board brief</span>')

open(P, 'w', encoding='utf8').write(s)
print('applied office page to', P)
