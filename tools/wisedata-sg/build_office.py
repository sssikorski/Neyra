"""Generate the Wise Office sub-pages of wisedata.sg (apps, solutions, pricing, enterprise, security, data)
in the site's own design: the header, menu, footer and stylesheet are taken from index.html.
Content: office/content.json (apps and solutions) plus the pages written below.
Run after office/apply_office.py and build_views.py."""
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', 'wisedata-sg'))
SRC = open(os.path.join(OUT, 'index.html'), encoding='utf8').read()
C = json.load(open(os.path.join(HERE, 'office', 'content.json'), encoding='utf8'))
e = lambda t: html.escape(t, quote=False)

# ---------- shared parts from index.html ----------
def largest_style(s):
    best = None
    for m in re.finditer(r'<style[^>]*>', s):
        end = s.index('</style>', m.end())
        if best is None or end - m.end() > best[1] - best[0]:
            best = (m.end(), end)
    return s[best[0]:best[1]]

css = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', SRC, re.S))
os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)
open(os.path.join(OUT, 'assets', 'site.css'), 'w', encoding='utf8').write(css + '\n' + """
/* sub-pages */
.sub-hero{padding-block:clamp(56px,8vw,110px) clamp(56px,7vw,96px);position:relative;overflow:hidden;isolation:isolate}
.sub-hero .hx-bg{opacity:.75}
.sub-hero h1{font-family:var(--f-display);font-size:clamp(44px,6.4vw,88px);line-height:1;font-weight:600;letter-spacing:-.018em;margin-top:18px;max-width:16ch}
.sub-hero .lede{max-width:60ch;color:var(--fg);opacity:.86}
.sub-hero h1.lg{font-size:clamp(36px,4.6vw,64px);line-height:1.04;max-width:22ch}
.wo-buyer{margin-top:14px}
@media (max-width:430px){body.sub .nav-r>.btn-primary{display:none}}
.crumb{display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-family:var(--f-mono);font-size:11.5px;letter-spacing:.12em;text-transform:uppercase;color:var(--dim)}
.crumb a{color:var(--muted);text-decoration:none}.crumb a:hover{color:var(--fg)}
.crumb i{font-style:normal;color:var(--dim)}
.sub-hero .chip{margin-left:6px}
.note{margin-top:30px;padding:18px 22px;border-radius:16px;border:1px solid var(--line);background:var(--panel);color:var(--muted);font-size:15px;max-width:80ch}
.note b{color:var(--fg);font-weight:600}
.wo-steps3{list-style:none;counter-reset:s;margin:30px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.wo-steps3 li{counter-increment:s;display:grid;gap:8px;align-content:start;padding:20px 4px 0;border-top:1px solid var(--line);font-family:var(--f-display);font-size:18px;font-weight:500}
.wo-steps3 li::before{content:"0" counter(s);font-family:var(--f-mono);font-size:12px;color:var(--blue-hi)}
@media (max-width:760px){.wo-steps3{grid-template-columns:1fr}}
.plan-line{display:flex;flex-wrap:wrap;gap:18px;align-items:center;justify-content:space-between;margin-top:0;padding:24px 26px;border-radius:20px;border:1px solid rgba(123,151,255,.45);background:linear-gradient(170deg,rgba(44,85,240,.14),var(--panel) 70%)}
.plan-line b{font-family:var(--f-display);font-size:22px;font-weight:600}
.plan-line p{color:var(--muted);margin-top:4px}
.tech-nav{display:flex;flex-wrap:wrap;gap:8px;margin-top:30px}
.tech-nav a{font-family:var(--f-mono);font-size:12px;padding:8px 12px;border-radius:999px;border:1px solid var(--line-strong);text-decoration:none;color:var(--muted)}
.tech-nav a:hover{color:var(--fg);border-color:var(--blue-hi)}
.tech{display:grid;grid-template-columns:minmax(0,1fr);gap:0;margin-top:20px}
.tech>section{padding:44px 0;border-top:1px solid var(--line);scroll-margin-top:80px}
.tech h2{font-size:clamp(28px,3.4vw,40px);max-width:none}
.tech .lede{margin-top:12px}
.tech ul{margin:20px 0 0;padding-left:20px;display:grid;gap:10px;max-width:84ch;color:var(--muted)}
.tech ul li::marker{color:var(--blue-hi)}
.tech ul b{color:var(--fg);font-weight:600}
.five{counter-reset:f;list-style:none;padding:0!important}
.five li{counter-increment:f;position:relative;padding-left:40px}
.five li::before{content:counter(f);position:absolute;left:0;top:0;font-family:var(--f-mono);font-size:12px;color:var(--blue-hi);border:1px solid var(--line-strong);border-radius:50%;width:24px;height:24px;display:grid;place-items:center}
.wo-ent2 td:nth-child(2){color:var(--fg)}
.sub .start-cta{text-align:left}
.wo-helps{grid-template-columns:repeat(2,1fr)}
@media (max-width:760px){.wo-helps{grid-template-columns:1fr}}
.wo-helps b a{color:var(--fg);text-decoration:none}
.wo-helps b a::after{content:" →";color:var(--blue-hi)}
.wo-helps b a:hover{color:var(--blue-hi)}
.sub .start-cta h2{max-width:16ch}
""")

def grab(tag_open, tag_close):
    a = SRC.index(tag_open)
    b = SRC.index(tag_close, a) + len(tag_close)
    return SRC[a:b]

BASES = {'v-home': '/', 'v-office': '/office/', 'v-dc': '/datacentre/', 'v-gd': '/ghostdrive/', 'v-wee': '/onwise/'}

def fix_hash_links(block):
    """'#x' links only work inside the single-page app: point them at the right product page."""
    def per_view(m):
        cls = m.group(0)
        v = next((k for k in BASES if re.search(r'\b%s\b' % k, m.group(1))), None)
        base = BASES.get(v, '/')
        return re.sub(r'href="#', 'href="%s#' % base, cls)
    block = re.sub(r'<(?:nav|div)\s+class="([^"]*\bv-(?:home|office|dc|gd|wee)\b[^"]*)"[^>]*>.*?</(?:nav|div)>', per_view, block, flags=re.S)
    block = re.sub(r'<a class="([^"]*\bv-(?:home|office|dc|gd|wee)\b[^"]*)" href="#[^"]*">', per_view, block)
    return block.replace('href="#', 'href="/office/#')

HEADER = fix_hash_links(grab('<header class="nav">', '</header>'))
FOOTER = fix_hash_links(grab('<footer>', '</footer>'))
SEED = (open(os.path.join(HERE, 'seed', 'seed.html'), encoding='utf8').read().strip() + '\n<script>\n'
        + open(os.path.join(HERE, 'seed', 'seed.js'), encoding='utf8').read().strip() + '\n</script>')
FAVICON = '<link rel="icon" type="image/png" href="/favicon.png">\n<link rel="apple-touch-icon" href="/favicon.png">'
SCRIPT = """<script>
(function(){const b=document.getElementById('burger'),m=document.getElementById('menu');if(!b||!m)return;
function o(x){b.setAttribute('aria-expanded',String(x));m.hidden=!x;b.closest('.nav').classList.toggle('open',x);if(x){const f=m.querySelector('a');f&&f.focus({preventScroll:true})}}
b.addEventListener('click',()=>o(m.hidden));m.addEventListener('click',ev=>{if(ev.target.closest('a'))o(false)});
document.addEventListener('keydown',ev=>{if(ev.key==='Escape'&&!m.hidden){o(false);b.focus()}});
document.addEventListener('click',ev=>{if(!m.hidden&&!ev.target.closest('.nav'))o(false)})})();
(function(){var b=document.getElementById('shareBtn');if(!b)return;b.addEventListener('click',async function(){var d={title:document.title,url:location.href};try{if(navigator.share){await navigator.share(d);return}await navigator.clipboard.writeText(location.href);b.textContent='Link copied';setTimeout(function(){b.textContent='Share this page'},1800)}catch(_){}})})();
</script>"""


def page(path, title, desc, main):
    url = 'https://wisedata.sg/' + path
    full = '%s | Wise Office | Wise Data' % title if title != 'Wise Office' else 'Wise Office | Wise Data'
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(full)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#05070D">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Wise Data">
<meta property="og:title" content="{html.escape(full)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<link rel="canonical" href="{url}">
{FAVICON}
<link rel="preload" href="/fonts/inter-tight-1bf6b3.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body data-view="office" class="sub">
{HEADER}
<main class="v-office sub">
{main}
</main>
{FOOTER}
{SCRIPT}
{SEED}
</body>
</html>
"""
    d = os.path.join(OUT, path)
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(doc)
    return path


# ---------- building blocks ----------
ICON = {
 'agents': '<circle cx="12" cy="8" r="3.2"/><path d="M5.5 20c.8-3.6 3.4-5.5 6.5-5.5s5.7 1.9 6.5 5.5"/><path d="M18 4.5l1.5 1.5L22 3.5"/>',
 'terminal': '<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M7 10l3 2.5L7 15M12.5 15H17"/>',
 'drive': '<path d="M3.5 7.5a2 2 0 0 1 2-2h4l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2z"/><rect x="9.5" y="12" width="5" height="4" rx="1"/><path d="M10.5 12v-1a1.5 1.5 0 0 1 3 0v1"/>',
 'docs': '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 15h5M10 18h3"/>',
 'sign': '<path d="M4 17c2.5 0 3.5-6 5.5-6S11 16 13 16s2.2-3 3.5-3 1.5 2 3.5 2"/><path d="M4 21h16"/>',
 'meet': '<rect x="3" y="6" width="13" height="12" rx="2.5"/><path d="M16 10.5l5-3v9l-5-3"/>',
 'vault': '<circle cx="8" cy="15" r="4"/><path d="M11 12l8-8M16 7l2.5 2.5M14 9l2 2"/>',
 'radar': '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><path d="M12 12l6-5"/>',
 'city': '<path d="M12 3l7.8 4.5v9L12 21l-7.8-4.5v-9z"/><path d="M12 12l7.8-4.5M12 12v9M12 12L4.2 7.5"/>',
}
APPS = [('agents', 'Wise Agents', 'Agents do the routine work. You approve what matters.'),
        ('terminal', 'Wise Terminal', 'One private line to the whole office: ask, command, hand over.'),
        ('drive', 'Wise Drive', 'Company files, encrypted before they leave the device.'),
        ('docs', 'Wise Docs', 'Word, Excel and PDF, edited without leaving the vault.'),
        ('sign', 'Wise Sign', 'E-signatures with a record no one can quietly change.'),
        ('meet', 'Wise Meet', 'Video meetings for up to 12, encrypted in the browser.'),
        ('vault', 'Wise Vault', 'Passwords and secrets, each sealed with its own key.'),
        ('radar', 'Wise Radar', 'Leaked passwords, new devices and opened links, noticed first.'),
        ('city', 'Wise City', 'Build your agent’s skills, block by block. Share them with your team.')]
APP_BY_NAME = {n: k for k, n, _ in APPS}
INDUSTRIES = [('law-firms', 'Law firms', 'AI on client matters. Privileged files stay with the firm.'),
              ('healthcare', 'Healthcare and clinics', 'Referral letters drafted on the clinic’s own computer.'),
              ('finance', 'Finance and family offices', 'Agents prepare the transfer. A person sends it.'),
              ('accounting', 'Accounting firms', 'AI works on client workbooks. No one else reads them.'),
              ('consulting', 'Consulting and agencies', 'AI works on client strategy. No vendor reads it.'),
              ('agriculture', 'Agriculture and agribusiness', 'Field data, harvest reports and buyer contracts, analysed privately.'),
              ('executives', 'Founders and executives', 'A chief of staff made of agents. Nothing leaves without you.')]


def app_grid(skip=None, title='The rest of the office.'):
    cards = ''.join('<a href="/office/%s/"><span class="ic"><svg viewBox="0 0 24 24" aria-hidden="true">%s</svg></span><b>%s%s</b><span>%s</span></a>'
                    % (k, ICON[k], e(n), ' <em>Preview</em>' if k == 'city' else '', e(d)) for k, n, d in APPS if k != skip)
    return '<section class="band bt"><div class="wrap"><span class="kc-h">Wise Office</span><h2>%s</h2><div class="wo-apps">%s</div></div></section>' % (e(title), cards)


def industry_grid(skip=None, title='Also built for'):
    cards = ''.join('<a href="/office/for/%s/"><b>%s</b><span>%s</span></a>' % (k, e(n), e(d)) for k, n, d in INDUSTRIES if k != skip)
    return '<section class="band bt"><div class="wrap"><span class="kc-h">Solutions</span><h2>%s</h2><div class="wo-for">%s</div></div></section>' % (e(title), cards)


def hero(crumbs, label, h1, lede, ctas, chip=None):
    cr = ' <i>/</i> '.join('<a href="%s">%s</a>' % (h, e(t)) if h else '<span>%s</span>' % e(t) for t, h in crumbs)
    ch = ' <span class="chip">%s</span>' % e(chip) if chip else ''
    btns = ''.join('<a class="btn %s" href="%s"%s>%s</a>' % (c, h, ' rel="noopener"' if h.startswith('http') else '', t) for t, h, c in ctas)
    lg = ' class="lg"' if len(h1) > 40 else ''
    return f"""<section class="sub-hero">
  <div class="hx-bg" aria-hidden="true"><div class="hx-aur a1"></div><div class="hx-aur a2"></div><div class="hx-vign"></div></div>
  <div class="wrap">
    <nav class="crumb" aria-label="Breadcrumb">{cr}</nav>
    <h1{lg}><span class="kc-h" style="margin-top:34px;font-weight:500">{e(label)}<span class="sr">: </span>{ch}</span>{e(h1)}</h1>
    <p class="lede">{e(lede)}</p>
    <div class="hx-cta">{btns}</div>
  </div>
</section>"""


def caps(items, title=None, kc=None):
    t = ('<span class="kc-h">%s</span>' % e(kc) if kc else '') + ('<h2>%s</h2>' % e(title) if title else '')
    body = ''.join('<div><span class="n">%02d</span><b>%s</b><span>%s</span></div>' % (i + 1, e(x['t'].rstrip('.') + '.'), e(x['d'])) for i, x in enumerate(items))
    return '<section class="band bt"><div class="wrap">%s<div class="caps" style="margin-top:34px">%s</div></div></section>' % (t, body)


def faq(items, title='Questions, answered.'):
    if not items:
        return ''
    qs = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (e(x['q']), e(x['a'])) for x in items)
    return '<section class="band bt"><div class="wrap"><span class="kc-h">FAQ</span><h2>%s</h2><div class="wo-faq">%s</div></div></section>' % (e(title), qs)


def cta(title='Think beyond smart.', lede='Tell us which recurring task should be easier. We start with one workflow and measure what changes.'):
    return f"""<section class="band bt start-cta"><div class="wrap"><span class="kc-h">Your office. Your keys.</span><h2>{e(title)}</h2><p class="lede">{e(lede)}</p>
<div class="wo-ctas"><a class="btn btn-primary" href="/office/#start">Discuss a workflow</a><a class="btn btn-ghost" href="/office/pricing/">See pricing</a></div></div></section>"""


def table(rows, cmp=False):
    head = rows[0]
    th = ''.join('<th scope="col"%s>%s</th>' % (' class="us"' if c == 'Wise Office' else '', e(c) if c else '<span class="sr">Question</span>') for c in head)
    body = ''
    for r in rows[1:]:
        cells = '<th scope="row">%s</th>' % e(r[0]) + ''.join('<td%s>%s</td>' % (' class="us"' if head[i + 1] == 'Wise Office' else '', e(c)) for i, c in enumerate(r[1:]))
        body += '<tr>%s</tr>' % cells
    return '<div class="wo-tw"><table class="wo-t%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (' wo-cmp' if cmp else '', th, body)


PLAN_LINE = """<section class="band bt"><div class="wrap"><div class="plan-line"><div><b>%s is in every plan.</b><p>One price per company, every app included: Team, Business, Enterprise or Sovereign.</p></div><a class="btn btn-ghost" href="/office/pricing/">See pricing <span aria-hidden="true">→</span></a></div></div></section>"""

written = []

# ---------- app pages ----------
for slug, p in C['products'].items():
    name = p['label']
    m = hero([('Wise Office', '/office/'), ('Apps', '/office/#apps'), (name, None)], name, p['h1'], p['lede'],
             [('Discuss a workflow', '/office/#start', 'btn-primary'), ('See pricing', '/office/pricing/', 'btn-ghost')],
             chip='Preview' if p.get('preview') else None)
    m += caps(p['points'], kc='What it does', title='What %s does.' % name)
    steps = ''.join('<li>%s</li>' % e(s) for s in p['steps'])
    m += '<section class="band bt"><div class="wrap"><span class="kc-h">How it works</span><h2>Start in a minute.</h2><ol class="wo-steps3">%s</ol>%s</div></section>' % (
        steps, '<p class="note"><b>Good to know.</b> %s</p>' % e(p['note']) if p.get('note') else '')
    if p.get('cmp'):
        src = ', '.join('<a href="%s" rel="noopener" target="_blank">%s</a>' % (html.escape(h), e(t)) for t, h in p.get('cmp_sources', []))
        note = p['cmp_note'].split(' Sources:')[0]
        m += '<section class="band bt"><div class="wrap"><span class="kc-h">Compared</span><h2>%s</h2><p class="lede">%s</p>%s<p class="fine wo-src">%s%s</p></div></section>' % (
            e(p['cmp_title']), e(p['cmp_sub']), table(p['cmp'], cmp=True), e(note), (' Sources: ' + src + '.') if src else '')
    m += PLAN_LINE % e(name)
    m += faq(p.get('faq', []))
    m += app_grid(skip=slug)
    m += cta()
    written.append(page('office/%s/' % slug, name, '%s: %s %s' % (name, p['h1'], p['lede']), m))

# ---------- solution pages ----------
for slug, s in C['solutions'].items():
    short = s['label'].replace('Wise Office for ', '')
    m = hero([('Wise Office', '/office/'), ('Solutions', '/office/#for'), (short[:1].upper() + short[1:], None)], s['label'], s['h1'], s['lede'],
             [('Discuss a workflow', '/office/#start', 'btn-primary'), ('See pricing', '/office/pricing/', 'btn-ghost')])
    if s.get('workflows'):
        m = m.replace('<div class="hx-cta">', '<p class="fine wo-buyer">%s</p><div class="hx-cta">' % e(s['buyer']), 1) if s.get('buyer') else m
        wf = ''.join('<div class="hm-sec"><span class="dw-n">%02d</span><b>%s</b><p>%s</p></div>' % (i + 1, e(w['t']), e(w['d'])) for i, w in enumerate(s['workflows']))
        ms = ''.join('<li>%s</li>' % e(x) for x in s['measures'])
        m += ('<section class="band bt"><div class="wrap"><span class="kc-h">Workflows</span><h2>Three workflows to start with.</h2><div class="hm-secs">%s</div>'
              '<div class="dw-grid"><div class="rm-col"><span class="rm-h">What a pilot measures</span><ul>%s</ul></div><div class="rm-col"><span class="rm-h">Who stays in control</span><ul><li>%s</li></ul>'
              '<a class="dw-more" href="/how-we-measure/">How we measure <span aria-hidden="true">→</span></a></div></div>'
              '<div class="wo-ctas" style="margin-top:28px"><a class="btn btn-primary" href="/office/#start">Scope a pilot</a></div></div></section>') % (wf, ms, e(s['control']))
    m += caps(s['points'], kc='The problem', title='What gets in the way.')
    helps = ''.join('<div><b><a href="/office/%s/">%s</a></b><span>%s</span></div>' % (APP_BY_NAME.get(h['app'], 'agents'), e(h['app']), e(h['d'])) for h in s['helps'])
    m += '<section class="band bt"><div class="wrap"><span class="kc-h">Wise Office</span><h2>How Wise Office helps.</h2><div class="intg wo-helps">%s</div></div></section>' % helps
    if s['rules']:
        rules = ''.join('<div><b>%s</b><span>%s</span>%s</div>' % (e(r['t']), e(r['d']), '<a href="%s" rel="noopener" target="_blank">Read the source ↗</a>' % html.escape(r['src']) if r.get('src') else '') for r in s['rules'])
        m += '<section class="band bt"><div class="wrap"><span class="kc-h">Governance</span><h2>The rules you work under.</h2><p class="lede">Wise Office helps you meet your own duties; it does not make you compliant on its own.</p><div class="intg wo-rules">%s</div></div></section>' % rules
    m += faq(s['faq'])
    m += industry_grid(skip=slug)
    m += cta()
    written.append(page('office/for/%s/' % slug, s['label'], '%s. %s %s' % (s['label'], s['h1'], s['lede']), m))

# ---------- pricing ----------
plans = SRC[SRC.index('<div class="wo-plans p4">'):]
plans = plans[:plans.index('<p class="wo-more">')]
m = hero([('Wise Office', '/office/'), ('Pricing', None)], 'Pricing', 'Simple plans. One price per company.',
         'One monthly price per company, not per person, for the Wise Office apps and agent workflows. Hardware, implementation and any outside AI provider are shown as separate cost lines.',
         [('Discuss a workflow', '/office/#start', 'btn-primary')])
m += '<section class="band bt"><div class="wrap"><span class="kc-h">Plans</span><h2>Four plans.<br>One price per company.</h2>%s<p class="fine wo-pnote">Plans start on request, by order form.</p></div></section>' % plans.strip()

COSTS = [('Wise Data subscription', 'The Wise Office plan: one yearly price per company, set by plan size, for the apps and agent workflows. What your plan covers is set out in the order form.'),
         ('Infrastructure', 'Hardware your company owns, such as a Mac mini to start or a DGX Spark for larger local models, plus installation, networking and operation. Wise Data does not host your data or rent you compute.'),
         ('External AI services', 'Optional. If you connect an outside model provider, you contract with that provider and it bills your own account directly. Wise Data does not bill you for that usage.'),
         ('Implementation and support', 'Integration with your systems, data migration, training and ongoing support where your scope needs them. Quoted in the proposal after scoping.')]
m += '<section class="band bt" id="cost"><div class="wrap"><span class="kc-h">Total cost</span><h2>Understand the full cost<br>before you deploy.</h2><p class="lede">A private AI deployment has more than one cost line. We show each of them in the proposal, so the decision is made on the full cost, not only the subscription.</p><div class="hm-secs wo-c4">%s</div></div></section>' % ''.join(
    '<div class="hm-sec"><span class="dw-n">%02d</span><b>%s</b><p>%s</p></div>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(COSTS))
m += """<section class="band bt" id="calc"><div class="wrap"><span class="kc-h">Baseline</span><h2>What does this workflow<br>cost today?</h2><p class="lede">Start with the cost of the work as it is done now. Enter your own figures; nothing is sent anywhere.</p>
<style>.wo-calc{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:16px;margin-top:40px}.wo-calc form,.wo-calc .wc-out{border:1px solid var(--line);border-radius:22px;padding:26px;background:linear-gradient(180deg,#0D1222,#090C16)}.wo-calc form{display:grid;gap:16px;min-width:0}.wo-calc .wc-out{display:block;min-width:0}.wo-calc .wc-out .dw-n{display:block;line-height:1.5}.wo-calc label{display:grid;gap:7px;font-size:14px;color:var(--muted)}.wo-calc input[type=number]{font:inherit;font-size:16px;color:var(--fg);background:#05070D;border:1px solid var(--line-strong);border-radius:12px;padding:11px 13px;width:100%}.wo-calc .wc-mode{display:flex;flex-wrap:wrap;gap:8px 18px;font-size:14px;color:var(--muted)}.wo-calc .wc-mode label{display:flex;align-items:center;gap:8px}.wo-calc .wc-out b.big{display:block;font:600 clamp(34px,4.4vw,52px)/1.05 var(--f-display);letter-spacing:-.02em;margin:10px 0 12px}.wo-calc .wc-out p{margin:0 0 14px;color:var(--muted);font-size:14.5px;line-height:1.55}.wo-calc .wc-out ul{margin:0;padding-left:18px;color:var(--muted);font-size:14.5px;line-height:1.7}.wo-calc .hid{display:none}@media (max-width:860px){.wo-calc{grid-template-columns:minmax(0,1fr)}}</style>
<div class="wo-calc"><form id="calcF" novalidate>
<div class="wc-mode" role="radiogroup" aria-label="How you count the tasks"><label><input type="radio" name="cm" value="pp" checked> Tasks per person</label><label><input type="radio" name="cm" value="tot"> Total tasks per month</label></div>
<label class="cpp">Number of people involved<input id="cP" type="number" min="0" step="1" value="5" inputmode="numeric"></label>
<label class="cpp">Tasks per person per month<input id="cT" type="number" min="0" step="1" value="20" inputmode="numeric"></label>
<label class="ctot hid">Total tasks per month<input id="cV" type="number" min="0" step="1" value="100" inputmode="numeric"></label>
<label>Average time per task, in hours<input id="cH" type="number" min="0" step="0.25" value="1.5" inputmode="decimal"></label>
<label>Fully loaded hourly labour cost, in your currency<input id="cR" type="number" min="0" step="1" value="60" inputmode="decimal"></label>
<p class="fine">Fully loaded: salary plus employer costs and relevant overhead, if available.</p>
</form>
<div class="wc-out" aria-live="polite"><span class="dw-n">Estimated current annual labour cost for this workflow</span><b class="big" id="cOut">0</b>
<p>This is the estimated cost of the workflow today. A scoped pilot measures how much time, review effort and operating cost the proposed workflow changes.</p>
<p>To compare it with an investment, include the annual platform subscription, implementation and integration, hardware or hosting (with amortisation where relevant), external model and API usage, and ongoing support and administration.</p>
<p class="fine">Time made available to your people is capacity, not automatically a cash saving. It becomes economic value when the business can redeploy that time, increase throughput, avoid hiring or reduce actual expense.</p></div></div>
<script>(function(){var f=document.getElementById('calcF');if(!f)return;function v(i){var x=parseFloat(document.getElementById(i).value);return isFinite(x)&&x>0?x:0}
function run(){var tot=f.querySelector('input[name=cm]:checked').value==='tot';f.querySelectorAll('.cpp').forEach(function(l){l.classList.toggle('hid',tot)});f.querySelector('.ctot').classList.toggle('hid',!tot);
var n=(tot?v('cV'):v('cP')*v('cT'))*v('cH')*v('cR')*12;var lang=document.documentElement.lang||'en';var t;try{t=Math.round(n).toLocaleString(lang)}catch(e){t=Math.round(n).toLocaleString()}document.getElementById('cOut').textContent=t}
f.addEventListener('input',run);f.addEventListener('change',run);f.addEventListener('submit',function(e){e.preventDefault()});run()})();</script>
</div></section>"""
PILOT = [('Assess', 'The task, its owner, frequency, current tools, data sources and known failure points.'),
         ('Baseline', 'Current time, volume, review effort, exception rate and operating cost, where measurable.'),
         ('Scope', 'Users, data access, integrations, model and deployment, human approvals and acceptance criteria.'),
         ('Configure', 'Only the agreed workflow. The scope does not grow without your agreement.'),
         ('Evaluate', 'Like-for-like tasks compared, with human review of quality and exceptions.'),
         ('Decide', 'What worked, what did not, remaining dependencies, recurring costs and the next suitable workflow.')]
GETS = ['A workflow map and agreed scope.', 'A baseline measurement sheet.', 'A working pilot in the agreed environment.', 'Assumptions, dependencies and known limitations.',
        'A security and data-flow summary for the selected deployment.', 'A results report comparing baseline and pilot.', 'A costed next-step recommendation.']
m += ('<section class="band bt" id="pilot"><div class="wrap"><span class="kc-h">Pilot</span><h2>Start with one workflow.<br>Measure what changes.</h2><p class="lede">We select one repeatable task, document how your team handles it today and agree on the measures that matter. Wise Data then configures a focused AI workflow using an agreed data set, access rules and review steps. At the end, you receive a clear comparison of the baseline and the pilot result before deciding whether to expand.</p>'
      '<ol class="dw-steps s6">%s</ol><div class="dw-grid"><div class="rm-col"><span class="rm-h">What you receive</span><ul>%s</ul></div><div class="rm-col"><span class="rm-h">Terms</span><ul><li>Typical pilot duration is confirmed after workflow and integration scoping.</li><li>Acceptance criteria are agreed in writing before work starts.</li><li>The pilot runs on the deployment proposed for your company.</li><li>Fee and terms are set out in the pilot proposal.</li></ul><a class="dw-more" href="/how-we-measure/">How we measure <span aria-hidden="true">→</span></a></div></div>'
      '<div class="wo-ctas" style="margin-top:28px"><a class="btn btn-primary" href="/office/#start">Scope a pilot</a></div></div></section>') % (
    ''.join('<li><span class="dw-n">%02d</span><b>%s</b><p>%s</p></li>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(PILOT)),
    ''.join('<li>%s</li>' % e(x) for x in GETS))
m += faq([
 {'q': 'What does a plan cover?', 'a': 'The Wise Office apps and agent workflows for the whole company, under human approval, for one price per company, not per person. No token bills from us. Hardware, implementation work and any outside AI provider you connect are separate cost lines, shown in the proposal. The exact inclusions are set out in your order form.'},
 {'q': 'Do you configure Wise Office around our work?', 'a': 'Yes. We start from one workflow: we map how your team handles it today, then configure assistants, access rules and review steps around it. Integrations with other systems depend on what your systems support and are agreed during scoping. Bespoke development, where needed, is quoted separately.'},
 {'q': 'Which plan fits us?', 'a': 'Team for up to 25 people, Business for up to 100, Enterprise for up to 500. Sovereign is an isolated deployment for banks, government and large groups, agreed in an order form.'},
 {'q': 'Can we try it first?', 'a': 'Yes. Start with one workflow in a scoped pilot, measured against criteria agreed before work starts. Then extend it team by team.'},
 {'q': 'Why does my company need its own node?', 'a': 'Because Wise Office works at the edge. The node, on hardware your company runs, keeps the workspace’s encrypted files and runs routines while everyone is away; your people’s devices reach it directly or through our relay, which cannot open your files. Your IT starts it; in early access our team helps.'},
 {'q': 'Which AI does the work?', 'a': 'The one you choose: a model on your devices, on your node, or a provider with your own API key. A provider you connect bills you directly.'},
 {'q': 'How do we pay?', 'a': 'By card through Stripe or by invoice, in US dollars, billed yearly. Card billing opens to early customers first; until then, plans start on request.'},
 {'q': 'Can we cancel?', 'a': 'Yes. The plan stays active until the end of the year you paid for and does not renew after that. Within 14 days of your first payment, you can ask for a full refund.'},
 {'q': 'More than 500 people?', 'a': 'Talk to us: a larger company is set up on Sovereign, on its own nodes.'},
 {'q': 'Who is the contract with?', 'a': 'Wise Data Pte. Ltd. (UEN 202317584K), a Singapore company.'}])
m += cta()
written.append(page('office/pricing/', 'Pricing', 'Wise Office pricing: Team US$990, Business US$2,900, Enterprise US$9,900 a month, billed yearly, per company. See the full cost model, a workflow cost calculator and how a scoped pilot works.', m))

# ---------- enterprise ----------
m = hero([('Wise Office', '/office/'), ('Enterprise', None)], 'Wise Office for Enterprise', 'Your nodes. Your models.',
         'Run the private AI office at the edge: on your company’s own nodes, on your premises, with models on your own servers. Our team configures it around your processes; your IT runs the nodes.',
         [('Discuss a workflow', '/office/#start', 'btn-primary'), ('For your security team', '/office/security/', 'btn-ghost')])
m += caps([{'t': 'On your devices', 'd': 'Always. Files are encrypted on each person’s device, and a private model can answer on the device itself, in a browser with WebGPU.'},
           {'t': 'Your company’s nodes', 'd': 'Nodes your company runs on its own hardware. They keep the workspace’s encrypted files and run routines while everyone is away. A node that does that holds your vault’s key, so on your hardware only you can read it.'},
           {'t': 'At the edge', 'd': 'Your nodes and devices connect peer to peer; our relay helps them find each other and passes on sealed messages. With AI models on your own servers, what your agents read is never sent to a model outside them; web research sends only the search words.'}],
          kc='Where it runs', title='Three places it can run.')
rows = [['Requirement', 'Wise Office'],
        ['Encryption on the device, keys held by you', 'Yes'],
        ['Company nodes on your own hardware', 'Yes'],
        ['AI models on your own servers', 'Yes'],
        ['Human approval for payments, new recipients and deletions outside the vault', 'Yes, always'],
        ['Log of AI use beyond the device', 'Yes, in each person’s vault'],
        ['Data processing agreement', 'Agreed in your contract'],
        ['Configuration around your workflows', 'Yes, scoped with your team']]
t = '<div class="wo-tw"><table class="wo-t wo-ent2"><thead><tr><th scope="col">Requirement</th><th scope="col">Wise Office</th></tr></thead><tbody>%s</tbody></table></div>' % ''.join(
    '<tr><th scope="row">%s</th><td>%s</td></tr>' % (e(a), e(b)) for a, b in rows[1:])
m += '<section class="band bt"><div class="wrap"><span class="kc-h">Requirements</span><h2>What IT will ask.</h2><p class="lede">Our answers, in plain words.</p>%s<p class="wo-more"><a href="/office/security/">Read the technical overview <span aria-hidden="true">→</span></a></p></div></section>' % t
steps = [('A use-case session', 'We find the first pieces of work worth handing to agents, and who approves them.'),
         ('Your deployment design', 'Your agents, their permissions, the approvals they wait for, and where it all runs.'),
         ('A pilot', 'One department tries it on real work, measured against criteria agreed up front.'),
         ('A security briefing', 'Your IT gets the architecture, the cryptography and the list of what our servers can see.'),
         ('One contract', 'An order form with Wise Data Pte. Ltd. under Singapore law, the plan billed yearly in US dollars.'),
         ('Your nodes, started', 'Your IT starts the company’s nodes with our help, and we help your team sign in and hire the first agents.')]
m += '<section class="band bt"><div class="wrap"><span class="kc-h">Rollout</span><h2>From first call to live.</h2><div class="path" style="margin-top:30px;max-width:760px">%s</div></div></section>' % ''.join(
    '<div><span class="w">STEP %d</span><div><b>%s.</b><span class="s">%s</span></div></div>' % (i + 1, e(a), e(b)) for i, (a, b) in enumerate(steps))
m += faq([{'q': 'Can we run it with no connection to Wise Data at all?', 'a': 'Files, models and agents run on your own node and servers. Devices find each other through our relay, and connecting outside AI tools passes through it. Your files cross it sealed; an agent’s web-search words pass through it to the search engine. In the Design step we map what must stay inside your network.'},
          {'q': 'How do people sign in?', 'a': 'With passkeys. A leaver is removed from each team space, which changes its key.'},
          {'q': 'How is Enterprise priced?', 'a': 'Enterprise covers up to 500 people for one price per company, billed yearly. An isolated deployment for a bank, a government body or a large group is Sovereign, agreed in an order form. All prices are on the pricing page.'}])
m += cta()
written.append(page('office/enterprise/', 'Enterprise', 'Wise Office for Enterprise: your company’s own nodes on your premises, models on your own servers, human approval for payments and new recipients.', m))

# ---------- data ----------
m = hero([('Wise Office', '/office/'), ('Data', None)], 'Wise Data', 'Your data is your edge.',
         'Contracts, spreadsheets, correspondence and meeting notes hold what your company knows. Wise Office turns them into answers, reports and decisions, and hands them to no one.',
         [('Discuss a workflow', '/office/#start', 'btn-primary'), ('How it stays private', '/office/security/', 'btn-ghost')])
m += caps([{'t': 'Gather', 'd': 'Files, sheets and notes go into an encrypted Drive. Each is sealed on your device before it leaves it.'},
           {'t': 'Understand', 'd': 'Agents read only what you allow. They summarise, compare, pull out figures and dates, and research the web around them.'},
           {'t': 'Remember', 'd': 'What the office learns becomes company knowledge you can read and correct, so the next task starts from it.'},
           {'t': 'Decide', 'd': 'Reports, tables and drafts land in your Drive for a person to check. Sending anything to someone new waits for your yes.'}],
          kc='From records to intelligence', title='Data mining, the way an office does it.').replace('class="caps"', 'class="caps wo-c4"')
qs = ['Find every renewal and notice date across the contracts folder.', 'Turn this month’s invoices into a variance note for the board.',
      'Compare what customers asked this quarter with the last.', 'Build a chronology of the matter from the correspondence.',
      'List the suppliers we pay most, and what each contract allows.', 'Draft the investor update from the numbers in Drive.']
m += '<section class="band bt"><div class="wrap"><span class="kc-h">Ask</span><h2>Ask your data in plain words.</h2><p class="lede">A few of the questions a company can put to its own files.</p><div class="wo-qs">%s</div></div></section>' % ''.join('<span>%s</span>' % e(q) for q in qs)
m += '<section class="band bt"><div class="wrap"><span class="kc-h">Digital gold, kept yours</span><h2>Data is only an asset while it is yours.</h2><div class="intg">%s</div><p class="note">Files are encrypted on your devices, so nothing we or any cloud hold can be read, mined or sold. When you turn on network AI, its operator reads each request to answer it; on your device or your own server, no one else does.</p><p class="wo-more"><a href="/office/security/">Read the technical overview <span aria-hidden="true">→</span></a></p></div></section>' % ''.join(
    '<div><b>%s</b><span>%s</span><span class="fine" style="font-family:var(--f-mono);font-size:12px">%s</span></div>' % (e(a), e(b), e(c)) for a, b, c in [
        ('Private by default', 'Files are encrypted on each person’s device with keys made there, from a passkey or 24 recovery words. Your files are sealed before they leave your devices; the network keeps only what it cannot open.', 'AES-256-GCM file blocks, keys never leave the device'),
        ('A new kind of encryption', 'Sharing between people uses a hybrid post-quantum key exchange, so what you share today stays sealed against tomorrow’s computers.', 'X-Wing: X25519 with ML-KEM-768'),
        ('A ledger of record', 'Signatures and credit entries are sealed on a permissioned ledger, so a later change to a record shows. It carries fingerprints, never content.', 'Hyperledger Besu, QBFT consensus')])
m += cta(title='Make your data work.')
written.append(page('office/data/', 'Data', 'Your data is your edge: Wise Office turns contracts, spreadsheets and correspondence into answers and decisions, encrypted on your own devices.', m))

# ---------- security (technical overview) ----------
def ul(items):
    return '<ul>%s</ul>' % ''.join('<li>%s</li>' % i for i in items)

S = [
 ('read', 'Who can read what', 'The short answer to most security questionnaires. “Sealed” means encrypted with a key the party does not hold.',
  '<div class="wo-tw"><table class="wo-t"><thead><tr><th scope="col"><span class="sr">Data</span></th><th scope="col">Relay and storage servers</th><th scope="col">Your company’s node</th><th scope="col">The AI model</th></tr></thead><tbody>'
  + ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(map(e, r)) for r in [
      ('Files, documents, notes', 'Sealed', 'Readable if it keeps a backup', 'Only what a request sends it'),
      ('Passwords and secrets', 'Sealed, each item apart', 'Readable if it keeps a backup', 'Never sent'),
      ('Meetings (audio, video)', 'Sealed frame by frame', 'Live calls are not stored; a recording or notes are kept like any file', 'Captions are made on the device; a transcript goes to your chosen AI when you ask for notes'),
      ('An AI request', 'Not seen', 'Seen by the model you run on it', 'On your device or server: stays there. Your own API key: that provider. Network AI: its operator reads it'),
      ('Size classes, times, IP addresses, who a sealed message is for', 'Seen', 'Seen', 'The IP address of a request')])
  + '</tbody></table></div><p class="note">A node that only stores blocks holds no key. A node that keeps a backup, or runs routines while everyone is away, holds a vault’s root key and can read that vault: put it on hardware you control if only you may read.</p>'),
 ('keys', 'Identity and keys', 'There is no account on our side. A person is a key pair made on their own device.', ul([
  'Root: 32 random bytes, shown once as 24 English words (the BIP-39 word list, 256 bits with a checksum).',
  'Every other key is derived from the root with HKDF-SHA-256, one label per purpose: identity, documents, sync, mailbox, device mesh, search index.',
  'A Wise ID is an Ed25519 public key, written as 52 characters.',
  'Passkey sign-in: the passkey’s PRF output is stretched with HKDF-SHA-256 into an AES-256-GCM key that wraps the root. The wrapped root stays on that device.',
  'A new device needs the 24 words, or a link from a signed-in device: a one-time secret, an X25519 exchange, a six-digit code shown on both screens, valid for ten minutes.',
  'The vault locks itself after 15 minutes without use, by default.',
  'Moving to new words makes a new root and Wise ID and re-seals records and documents; both identities sign the succession. What the old words could read stays readable to whoever saw them.'])),
 ('files', 'Files', 'A file becomes sealed blocks on the device that adds it. Nothing else is uploaded.', ul([
  'Chunking: content-defined (gear hash), 32 KiB minimum, 128 KiB on average, 256 KiB maximum.',
  'Each block: a 12-byte IV, AES-256-GCM ciphertext and a 16-byte tag. The file key is random per file; encryption and IV keys are derived from it with HKDF.',
  'Addressing: a block’s name is the SHA-256 of its ciphertext (CIDv1). It is checked on every write and read, and the whole file’s hash is checked after decryption.',
  'The list of blocks (the manifest) is itself encrypted.',
  'What storage sees: opaque blocks padded to a few size classes, their names, and the IP address and time of a request.',
  'A read capability, once given, cannot be taken back: to withdraw access from someone who has opened a file, re-encrypt it.'])),
 ('sharing', 'Sharing', 'Three ways to share, each with its own key.', ul([
  '<b>To a person:</b> the key is sealed to their Wise ID with X-Wing (X25519 together with ML-KEM-768), then HKDF-SHA-256 and AES-256-GCM, and the envelope is signed with Ed25519.',
  '<b>By link:</b> the content key travels in the part of the link after #, which browsers do not send to a server. A link lasts an hour, a day, a week, a month or until it is turned off. Turning it off stops new opens.',
  '<b>Team spaces:</b> a random 32-byte space key, sent to each member as a sealed message. Removing a member makes a new key and re-invites the others; what the removed member already held stays readable to them.',
  '<b>One-time secrets:</b> the key is in the link, the store keeps only hashes, the link lasts 15 minutes, an hour or a day, and five wrong passphrases destroy it.'])),
 ('meetings', 'Meetings', 'Calls are peer to peer between up to 12 people, with every media frame sealed in the browser.', ul([
  'Each encoded audio and video frame is sealed with AES-256-GCM under a key per sender and per epoch, derived with HKDF.',
  'The call key travels in the link’s fragment. The host draws a new secret whenever someone joins or leaves.',
  'Relays (TURN) carry sealed frames when a direct path fails; “Hide my IP address” forces that path.',
  'Limits: the host’s device holds every epoch’s secret, and the call ends when the host leaves. Tested on Chromium browsers.'])),
 ('records', 'Signatures and records', 'Everything that must be provable later is signed by the person who did it.', ul([
  'Every record is an Ed25519 signature over a fixed domain string, a kind and canonical JSON.',
  'Since 10 December 2026, origin records anchored in the ledger also carry a hybrid post-quantum signature: ML-DSA-65 (FIPS 204) together with Ed25519, checked against the official test vectors. Once a signer binds a post-quantum key, the relay refuses classical-only records from that signer.',
  'Sign: each step of an envelope (sent, opened, signed, declined) is a signed event that carries the hash of the one before. A finished PDF carries its stamp, a certificate page and the signed record.',
  'A signed PDF is checked on your device against its record. The file is not uploaded; the times of its seals are read from the ledger.',
  'These are simple electronic signatures: not certificate-based (PAdES) signatures, and without a third-party timestamp.'])),
 ('ledger', 'The ledger', 'A permissioned Hyperledger Besu network seals fingerprints, so that a later change to a record shows. It carries no content.', ul([
  'Consensus: QBFT, five validators, four of five must sign a block. Blocks every two seconds, final at once.',
  'No coin and no fees: the gas price is zero, and only listed nodes and accounts may write.',
  'What is written: the root of a batch of signing-step fingerprints (a SHA-256 Merkle tree), short anchors of record logs, and the issue and use of AI credits.',
  'What is never written: files, document text, names or email addresses. A credit entry carries a payment reference, which only we can link to a customer.',
  'Credits are entries in a contract with no transfer out of a company: they are issued to it, moved among its members, used, revoked or refunded.',
  'Who runs it: the ledger is operated by Wise Data’s technology provider, and one team runs all five validators today. It is a pilot network, not an independent public chain: it proves a record was not changed after sealing to anyone who trusts those validators.',
  'On your own premises, the ledger can run as your own Besu network: we install and configure the validators with your team, with no tokens and no payments.'])),
 ('ai', 'AI and agents', 'You choose where a model runs, and each answer records which one it was.', ul([
  '<b>On the device:</b> a 560 MB model (Qwen, WebGPU) runs in the browser. Its files are pinned by SHA-256. Nothing leaves.',
  '<b>On your server:</b> any endpoint that speaks the OpenAI or Ollama interface.',
  '<b>With your own API key:</b> the request goes to that provider under its terms.',
  '<b>Network AI:</b> an operator’s server answers and reads the request to do so. Requests are signed, valid for two minutes and refused if replayed.',
  'Consent is per source and per provider, every use beyond the device is logged in your vault, and a locked vault means no.',
  'Office agents ask a person every time before sending a message, sharing or deleting a file, paying, signing in, running a tool or doing anything with a recipient, and the “yes” is signed on one of that person’s devices. “Always allow” can be set only for saving a file or a page and adding an event to the person’s own calendar.',
  'Outside AI tools connect through MCP with OAuth 2.1 (PKCE, access tokens of one hour, rotating refresh tokens of 30 days); this passes through our relay and needs a node that holds the vault.'])),
 ('attacks', 'Under attack', 'Five ways someone tries to get in, what they come away with, and why.', table([
  ['', 'What they get', 'Why it holds'],
  ['Someone takes over a relay or storage server', 'Sealed blocks and envelopes, with their size classes, times and IP addresses. No content, no keys and no sender.', 'Keys are made on devices and never sent. Each file has its own random key. A changed block no longer matches its address and is refused.'],
  ['Someone records traffic now to decrypt it with a future quantum computer', 'Shared keys stay sealed: X25519 and ML-KEM-768 would both have to be broken. Stored content is symmetric AES-256.', 'Signatures on origin records are hybrid post-quantum since 10 December 2026. Not yet covered: identity signatures, device linking, call key exchange and the transport between peers are classical. See the table below.'],
  ['An insider at Wise Data, or a legal order sent to us', 'No accounts to search, no keys to hand over and no reset to perform. What our servers see is listed above.', 'A person is a key pair made on their own device. A node that keeps a backup holds a root key, so it belongs on your hardware.'],
  ['A laptop is stolen', 'A sealed vault on its disk.', 'The root key is wrapped by the passkey or opened by the 24 words, and the vault locks after 15 minutes. An unlocked device can read what its user can.'],
  ['Someone impersonates a colleague or our login page', 'A passkey prompt that does not work on a fake site.', 'Passkeys are bound to the real domain. Linking a new device needs a six-digit code shown on both screens, valid for ten minutes.'],
 ])),
 ('quantum', 'Quantum readiness', 'Which parts already resist a quantum computer, and which are still classical.', table([
  ['', 'Protects', 'Against a quantum computer', 'Status'],
  ['AES-256-GCM, HKDF-SHA-256, SHA-256', 'File, note and password content, call frames', 'About 128 bits of security remain', 'Resists today'],
  ['X-Wing: X25519 with ML-KEM-768', 'Messages, invitations and keys shared between people', 'Both halves would have to be broken', 'Resists today'],
  ['Passkey PRF, 24-word root', 'Unlocking and recovery', 'Symmetric 256-bit secrets', 'Resists today'],
  ['ML-DSA-65 with Ed25519 (hybrid signatures)', 'Origin records anchored in the ledger', 'Both halves would have to be broken', 'Resists today. Live since 10 December 2026'],
  ['Ed25519 signatures', 'Wise IDs and approvals', 'Could forge future signatures; sealed data stays sealed', 'Classical. Moving to the same hybrid next'],
  ['X25519 device linking, Noise transport between peers', 'Adding a device, connections between peers', 'Classical; the transport carries content that is already sealed', 'Classical. Hybrid upgrade planned'],
 ])),
 ('limits', 'Limits, stated plainly', 'What this design does not do, so that nobody finds out later.', ul([
  'The app is the trusted base. An unlocked device, or a modified app, can read what its user can.',
  'Servers see limited metadata: size classes rather than exact sizes, times, IP addresses and the Wise ID a sealed message is for. The sender travels inside the seal.',
  'Your network log will show hosts that are not ours: on first use the app fetches its on-device models from Hugging Face, which sees your IP address, and the relay answers from our technology provider’s domain.',
  'Post-quantum by default: key exchange for messages, invitations and shared keys, and, since 10 December 2026, signatures on origin records (ML-DSA-65 with Ed25519). Still classical: identity signatures, device linking, call key exchange, the transport between peers and ledger transactions.',
  'Access already given cannot be recalled: a removed member or a link’s reader keeps what they opened.',
  'No recovery by us: without the 24 words or a signed-in device, a vault cannot be opened by anyone.',
  'No single sign-on, admin console or uptime commitment yet.'])),
 ('algorithms', 'Algorithms', 'Standard, published primitives. Nothing home-made.',
  '<div class="wo-tw"><table class="wo-t"><thead><tr><th scope="col">Purpose</th><th scope="col">Algorithm</th></tr></thead><tbody>' + ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (e(a), e(b)) for a, b in [
      ('Content encryption', 'AES-256-GCM'), ('Key derivation', 'HKDF-SHA-256'), ('Hashing and addressing', 'SHA-256 (CIDv1)'), ('Signatures', 'ML-DSA-65 with Ed25519 on origin records; Ed25519 for identities'),
      ('Key exchange for sharing', 'X-Wing: X25519 with ML-KEM-768'), ('Device linking', 'X25519, XChaCha20-Poly1305'), ('Recovery words', 'BIP-39 word list, 24 words'),
      ('Passkeys', 'WebAuthn with the PRF extension'), ('Ledger', 'Hyperledger Besu, QBFT consensus')]) + '</tbody></table></div>'
  + '<p class="note">Built on the open-source <a href="/ghostdrive/">Ghostdrive</a> protocol, whose code can be read and checked. Questions from your security team: <a href="mailto:be@wisedata.sg">be@wisedata.sg</a>.</p>'),
]
five = '<ol class="five">%s</ol>' % ''.join('<li>%s</li>' % e(x) for x in [
    'Each person’s root key is 32 random bytes, made on their device and shown as 24 recovery words. It is never sent to us.',
    'Files are cut into blocks and sealed with AES-256-GCM before they leave the device. Storage holds ciphertext and its address.',
    'Sharing between people uses a hybrid post-quantum key exchange: X25519 together with ML-KEM-768.',
    'Office agents stop for a person before paying, sending to someone new, signing in or deleting outside the vault. A device signs each yes.',
    'Signing records and credit entries are sealed on a permissioned Hyperledger Besu ledger. No content is ever written to it.'])
m = hero([('Wise Office', '/office/'), ('Security', None)], 'Technical overview', 'How Wise Office works.',
         'Keys are made on your devices, content is encrypted there, and servers carry what they cannot open. This page says how, with the algorithms, and where the limits are.',
         [('Book a security briefing', '/office/#start', 'btn-primary'), ('Enterprise', '/office/enterprise/', 'btn-ghost')])
nav = '<nav class="tech-nav" aria-label="On this page">%s</nav>' % ''.join('<a href="#%s">%s</a>' % (k, e(t)) for k, t, _, _ in S)
m += '<section class="band bt"><div class="wrap"><span class="kc-h">In five lines</span><h2>The short version.</h2>%s<p class="fine" style="margin-top:18px">Version 1.4, 10 December 2026, Wise Data Pte. Ltd.</p>%s<div class="tech">%s</div></div></section>' % (
    '<div class="tech" style="margin-top:0"><section style="border:0;padding-top:10px">' + five.replace('<ol class="five">', '<ul class="five">').replace('</ol>', '</ul>') + '</section></div>',
    nav, ''.join('<section id="%s"><h2>%s</h2><p class="lede">%s</p>%s</section>' % (k, e(t), e(l), b) for k, t, l, b in S))
m += cta(title='Questions from your security team?', lede='We brief your IT on the architecture, the cryptography and the list of what our servers can see.')
written.append(page('office/security/', 'Security', 'How Wise Office works: keys made on your devices, AES-256-GCM, hybrid post-quantum key exchange (X25519 with ML-KEM-768) in supported sharing flows, a permissioned ledger, and the limits stated plainly.', m))

# ---------- sitemap ----------
sm = os.path.join(OUT, 'sitemap.xml')
s = open(sm, encoding='utf8').read()
add = ''.join('  <url><loc>https://wisedata.sg/%s</loc></url>\n' % p for p in written if 'https://wisedata.sg/%s<' % p not in s)
s = s.replace('</urlset>', add + '</urlset>')
open(sm, 'w', encoding='utf8').write(s)
print('wrote', len(written), 'Wise Office pages and assets/site.css')
