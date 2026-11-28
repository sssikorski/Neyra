"""Business-account review mode for wisedata.sg (for example, Wise Business).
Takes off the site everything that reads as raising investment or handling other people's money:
the Wise Data Centre investor pages and their links, investor wording on the home page, and the
investor wording in the footer. The Wise Data Centre view and its script are removed from index.html (a copy is kept in datacentre/);
the router sends its addresses to the home page, and /datacentre/ redirects to /.
Safe to run again. Run after onwise/apply_onwise.py and before build_views.py.
To bring Wise Data Centre back: put datacentre/main.html back before the Wise Office <main> and datacentre.js
before the Ghostdrive script section, stop running this script, and restore 'datacentre' in build_views.py."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get('WD_OUT', os.path.join(HERE, '..', '..', 'wisedata-sg'))
P = os.path.join(OUT, 'index.html')
s = open(P, encoding='utf8').read()


def drop(pattern, new='', must=False):
    global s
    s2, n = re.subn(pattern, new, s, count=1, flags=re.S)
    if must:
        assert n == 1 or new in s, pattern
    s = s2


def rep(old, new):
    global s
    if old in s:
        s = s.replace(old, new)

# header: the Wise Data Centre product card, its section links and its call to action
drop(r'\s*<a class="mpc" href="/datacentre/" data-go="dc">.*?</a>')
drop(r'\s*<nav class="links v-dc" aria-label="Sections">.*?</nav>')
drop(r'\s*<a class="btn btn-primary v-dc" href="#dc-brief">[^<]*</a>')
drop(r'\s*<div class="menu-l v-dc">.*?</div>')
rep('<a href="#h-doors">Investors</a>', '<a href="#h-contact">Contact</a>')

# home: the compute card no longer links to the data centre page or mentions investors
s = re.sub(r'<a class="hm-card dc-rv" href="/datacentre/">(.*?)\s*<span class="hm-go">Wise Data Centre <span aria-hidden="true">→</span></span>\s*</a>',
           lambda m: '<div class="hm-card dc-rv">' + m.group(1) + '\n      </div>', s, count=1, flags=re.S)
rep('<p>NVIDIA nodes at your office or on our dedicated machines. Modular AI data centres in Johor, Malaysia and Indonesia, built with investors.</p>',
    '<p>NVIDIA nodes at your office or on our dedicated machines, set up for private AI.</p>')
rep('<span class="st t-road">DATA CENTRES IN DEVELOPMENT</span>', '')
# home: "Two ways in" (companies and investors) goes; the contact section follows directly
drop(r'<section class="band bt" id="h-doors">.*?</section>\s*')
rep('<option>Wise Data Centre (investor)</option>', '')

# footer
drop(r'<nav class="v-dc" aria-label="Footer">.*?</nav>')
drop(r'\s*<span class="v-dc">.*?</span>')
s = re.sub(r'<span class="v-home">[^<]*</span>',
           '<span class="v-home">Examples on this site are illustrative. Products marked in development are not yet available for purchase.</span>', s, count=1)
s = re.sub(r'(<nav class="v-home" aria-label="Footer">.*?)<a href="/datacentre/">Wise Data Centre</a>', r'\1', s, count=1, flags=re.S)

# router: Wise Data Centre addresses open the home page
rep("if(h==='datacentre'||h.indexOf('dc-')===0)return'dc';", "if(h==='datacentre'||h.indexOf('dc-')===0)return'home';")
rep("function pathView(){const p=location.pathname.replace(/index\\.html$/,'');for(const k in PATHS){if(k!=='home'&&p===PATHS[k])return k}return null}",
    "function pathView(){const p=location.pathname.replace(/index\\.html$/,'');for(const k in PATHS){if(k!=='home'&&k!=='dc'&&p===PATHS[k])return k}return null}")

# OnWise is in development: the home card must not say LIVE
s = re.sub(r'(<a class="hm-card dc-rv" href="/onwise/">.*?)<span class="st t-live">LIVE</span>', r'\1<span class="st t-road">IN DEVELOPMENT</span>', s, count=1, flags=re.S)

# Wise Data Centre in the home animation and the "why" stats: hidden, not deleted.
# To show it again, delete the block between DC-HIDE-START and DC-HIDE-END in the stylesheet.
rep('<span class="hm-d">NVIDIA nodes today. Data centres next.</span>', '<span class="hm-d">NVIDIA nodes today.<span class="dc-hide"> Data centres next.</span></span>')
rep('<div class="hm-stat dc-rv"><span class="hm-big hm-word">Johor</span>', '<div class="hm-stat dc-rv dc-hide"><span class="hm-big hm-word">Johor</span>')
H0, H1 = '/* DC-HIDE-START */', '/* DC-HIDE-END */'
hide = H0 + """
/* Wise Data Centre hidden for the business-account review. Delete this block to show it again. */
.dc-hide{display:none!important}
.hm-pl i[style*="lg-dc"],.hm-ci[style*="lg-dc"]{background-image:var(--lg-wd)!important}
@media (min-width:761px){.hm-stats:has(>.dc-hide){grid-template-columns:repeat(2,minmax(0,1fr))}}
""" + H1
if H0 in s:
    s = s[:s.index(H0)] + hide + s[s.index(H1) + len(H1):]
else:
    i = s.index('</style>', max(s.index('/* WO-CSS-START */'), 0))
    s = s[:i] + hide + '\n' + s[i:]

# a neutral example on the Wise Office page
rep('Draft the investor update from the numbers in the data room.', 'Draft the board update from the numbers in the data room.')

# the hidden Wise Data Centre view and its script leave the page; a copy is kept for when it comes back
KEEP = os.path.join(HERE, 'datacentre')
os.makedirs(KEEP, exist_ok=True)
m = re.search(r'<main id="datacentre" class="v-dc">.*?</main>\s*', s, flags=re.S)
if m:
    if not os.path.exists(os.path.join(KEEP, 'main.html')):
        open(os.path.join(KEEP, 'main.html'), 'w', encoding='utf8').write(m.group(0))
    s = s[:m.start()] + s[m.end():]
a = s.find('/* ===== Data centre page ===== */')
if a >= 0:
    b = s.index('/* ===== Ghostdrive page ===== */', a)
    if not os.path.exists(os.path.join(KEEP, 'datacentre.js')):
        open(os.path.join(KEEP, 'datacentre.js'), 'w', encoding='utf8').write(s[a:b])
    s = s[:a] + s[b:]
# the removed script also revealed every .dc-rv block on the site; keep that part
RV = '/* ===== Shared reveal for .dc-rv (kept from the data centre script) ===== */'
if RV not in s:
    i = s.index('/* ===== Ghostdrive page ===== */')
    s = s[:i] + RV + """
(function(){
const RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
const els=document.querySelectorAll('.dc-rv');
if(RM||!('IntersectionObserver' in window)){els.forEach(el=>el.classList.add('in'));return}
const tween=el=>{const to=+el.dataset.to,dec=+(el.dataset.dec||0),pre=el.dataset.pre||'',suf=el.dataset.suf||'';
  const t0=performance.now(),dur=1400;function f(t){const k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,3);el.textContent=pre+(to*e).toFixed(dec)+suf;if(k<1)requestAnimationFrame(f)}requestAnimationFrame(f)};
const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const el=e.target;el.classList.add('in');const n=el.querySelector('.dcs-n');if(n&&n.dataset.to)tween(n);io.unobserve(el)}),{threshold:.2});
els.forEach((el,i)=>{el.style.transitionDelay=((i%4)*90)+'ms';io.observe(el)});
})();
""" + s[i:]

open(P, 'w', encoding='utf8').write(s)
left = [w for w in ['/datacentre/', 'For investors', 'investor briefing', 'Investor briefing', 'seed round'] if w in re.sub(r'<main id="datacentre" class="v-dc">.*?</main>', '', s, flags=re.S)]
print('compliance mode applied; still present outside the hidden view:', left)
