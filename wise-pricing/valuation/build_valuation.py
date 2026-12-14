import re
S='/tmp/claude-0/-home-user-Neyra/cef94298-38b7-566f-873f-aac60d1b176a/scratchpad'
base=open(S+'/val-base.css').read()
extra='''<style>
.g2{display:grid;grid-template-columns:1fr 1fr;gap:12mm;margin-top:7mm}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:9mm;margin-top:7mm}
.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:7mm;margin-top:7mm}
.card{border-top:1px solid var(--ink);padding-top:3mm}
.card h3{font-family:var(--d);font-size:12.5pt;font-weight:600;margin-top:1.4mm;letter-spacing:-0.01em}
.card p{font-size:8.6pt;color:var(--soft);line-height:1.5;margin-top:1.6mm}
.card ul{list-style:none;margin-top:2mm}
.card li{font-size:8.4pt;color:var(--soft);line-height:1.45;padding:1.6mm 0;border-top:1px solid var(--line)}
.card li b{font-weight:500;color:var(--ink)}
.hero .num{font-size:34pt;margin-top:2.4mm}
.hero span.s{display:block;font-size:8.6pt;color:var(--muted);margin-top:1.4mm;line-height:1.45}
.tag{display:inline-block;font-family:var(--m);font-size:6pt;letter-spacing:.12em;text-transform:uppercase;border:1px solid var(--line);border-radius:1mm;padding:.6mm 1.6mm;color:var(--soft);margin-top:2mm}
.sm3{display:grid;grid-template-columns:repeat(3,1fr);gap:9mm;margin-top:5mm}
.sm3 .ch{height:52mm;display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;align-items:end;border-bottom:1px solid var(--ink);margin-top:3mm}
.sm3 .ch div{display:flex;flex-direction:column;justify-content:flex-end;height:100%;text-align:center}
.sm3 .ch i{display:block;background:var(--ink);border-radius:1mm 1mm 0 0}
.sm3 .c0 .ch i{background:#9AA1B2}.sm3 .c1 .ch i{background:#4A5163}.sm3 .c2 .ch i{background:#0A0D17}
.sm3 .ch b{font-size:7.4pt;font-weight:500;margin-bottom:1mm}
.sm3 .yx{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;font-family:var(--m);font-size:6pt;color:var(--muted);text-align:center;margin-top:1.2mm}
.sm3 h3{font-family:var(--d);font-size:12pt;font-weight:600;margin-top:1.4mm}
.sm3 p{font-size:8pt;color:var(--muted);margin-top:1mm;line-height:1.4}
td.l,th.l{text-align:left}
tbody td{white-space:nowrap}
.path{display:grid;grid-template-columns:repeat(4,1fr);margin-top:8mm;border-top:1px solid var(--ink)}
.path>div{padding:3mm 5mm 0 0}.path>div+div{padding-left:5mm;border-left:1px solid var(--line)}
.path .num{font-size:20pt;margin-top:2mm}.path span.s{display:block;font-size:8.2pt;color:var(--muted);margin-top:1.2mm;line-height:1.4}
.src{font-size:6.4pt;color:var(--muted);line-height:1.5}
.srcs{columns:2;column-gap:10mm;margin-top:5mm}
.srcs p{font-size:7.4pt;color:var(--soft);line-height:1.45;break-inside:avoid;margin-bottom:1.6mm}
.srcs b{font-weight:500;color:var(--ink)}
h1,h2,h3{text-wrap:balance} p,li,span{text-wrap:pretty}
.note{margin-top:5mm;border:1px solid var(--line);border-radius:2mm;padding:3.4mm 5mm;background:var(--tint);font-size:8.6pt;color:var(--soft);line-height:1.5}
.note b{color:var(--ink);font-weight:500}
</style>'''
style=base.replace('</style>','')+extra.replace('<style>','')
N=9
def hd(n,t): return f'<div class="hd"><span><span class="n">{n:02d}</span> &nbsp;{t}</span><img src="../assets/wisedata-logo.png" alt="Wise Data"></div>'
def ft(n,txt): return f'<div class="ft"><span>{txt}</span><span class="p">{n:02d} / {N:02d}</span></div>'

pages=[]
# 1 summary
pages.append(f'''<section class="pg">{hd(1,'Valuation scenarios')}
<h1>Wise Data: what the company could be worth,<br><em>and what has to happen first.</em></h1>
<p class="lead">Internal analysis for the founders, December 2026. Three scenarios to 2030, built from deal sizes, the base financial model and 2026 market multiples from open sources. Every figure is a planning estimate, not a forecast or an offer.</p>
<div class="g3" style="margin-top:9mm">
<div class="card hero"><span class="k">Conservative: B2B only, slower</span><div class="num">$144M</div><span class="s">Valuation at the end of 2030. $18M ARR at 8x. About 360 companies, no government contracts.</span></div>
<div class="card hero"><span class="k">Base: the current plan</span><div class="num">$576M</div><span class="s">$48M ARR at 12x. 900 companies and 10 Sovereign deployments, as in the financial model.</span></div>
<div class="card hero"><span class="k">Upside: base plus government</span><div class="num">$1.1B</div><span class="s">$75M ARR at 15x. Adds ministry contracts and national programmes in three countries.</span></div>
</div>
<div class="note"><b>Today the value is mostly potential.</b> Wise Data is pre-revenue, and its central asset, the exclusive enterprise licence to Ghostdrive, is not yet signed. A signed licence, first paid clients and one government contract move the company from a pre-seed valuation of about $6–10M toward a Series A of $60–80M. The rest of this deck shows how.</div>
<div class="path">
<div><span class="k">Today</span><div class="num">Pre-revenue</div><span class="s">Product built, pilots in discussion, licence unsigned</span></div>
<div><span class="k">Pre-seed, Q1 2027</span><div class="num">$6–10M</div><span class="s">Post-money, once the licence is signed</span></div>
<div><span class="k">Series A, 2028</span><div class="num">$64M</div><span class="s">Base case: $5.3M ARR at 12x</span></div>
<div><span class="k">End of 2030</span><div class="num">$144M–1.1B</div><span class="s">Conservative to upside</span></div>
</div>
{ft(1,'ARR: annual recurring revenue at year end. Multiples: enterprise value to ARR, see slide 6. Base ARR follows Wise-Office-Financials.')}
</section>''')

# 2 value drivers
pages.append(f'''<section class="pg">{hd(2,'What creates value')}
<h1>Investors pay for assets they can check.<br><em>Today, four of them carry the value.</em></h1>
<div class="g4">
<div class="card"><span class="k">01 / Exclusive licence</span><h3>The right to sell Ghostdrive to every company and government</h3><p>Worldwide B2B and B2G rights. Worth a lot only once signed, long-term and irrevocable.</p><span class="tag">Not signed yet</span></div>
<div class="card"><span class="k">02 / Own product</span><h3>Wise Office: 16 products on one encrypted base</h3><p>The enterprise layer, integrations and deployment tools belong to Wise Data. A fork of the open core does not include them.</p><span class="tag">Built</span></div>
<div class="card"><span class="k">03 / Trust</span><h3>Certifications and test reports in Wise Data's name</h3><p>Cyber Trust mark, ISO 27001, penetration tests, export permits. Hard to copy, and required by banks and governments.</p><span class="tag">Funded by the pre-seed</span></div>
<div class="card"><span class="k">04 / Contracts</span><h3>Clients, pilots and government programmes</h3><p>Recurring revenue is what multiples apply to. Government contracts add scale and credibility.</p><span class="tag">Pilots and talks</span></div>
</div>
<div class="g2" style="margin-top:9mm">
<div class="card"><span class="k">What raises the multiple</span><ul>
<li><b>Post-quantum cybersecurity plus private AI</b> in one product: AI-native security trades at 15–20x revenue in 2026 M&amp;A</li>
<li><b>Sovereign demand:</b> governments are the main buyers of sovereign infrastructure</li>
<li><b>85% gross margin:</b> clients run AI on their own hardware, so no compute on our books</li></ul></div>
<div class="card"><span class="k">What lowers it today</span><ul>
<li><b>Unsigned licence and key-person risk:</b> the core technology sits with the founder and CTO</li>
<li><b>Open core:</b> code can be forked, so value must sit in brand, certifications and contracts</li>
<li><b>Government cycles:</b> procurement can take years, and revenue arrives in large, uneven blocks</li></ul></div>
</div>
{ft(2,'Multiples for AI-native security: Windsor Drake, Cybersecurity M&amp;A Activity Q1 2026. Gross margin: Wise-Office-Financials, base plan.')}
</section>''')

# 3 market
pages.append(f'''<section class="pg">{hd(3,'Market')}
<h1>Governments are already buying sovereignty.<br><em>The budgets are growing fast.</em></h1>
<div class="g4">
<div class="card hero"><span class="k">Sovereign cloud, world</span><div class="num">$80B</div><span class="s">Spending in 2026, up 35.6%; $110.6B in 2027. Governments are the main buyers. Gartner, Feb 2026.</span></div>
<div class="card hero"><span class="k">Sovereign cloud, Europe</span><div class="num">$23.1B</div><span class="s">In 2027, up from $12.6B in 2026. Europe passes North America in 2027. Gartner.</span></div>
<div class="card hero"><span class="k">Post-quantum cryptography</span><div class="num">$2.8–4.6B</div><span class="s">By 2030, from under $1B in 2025, growing about 40% a year. MarketsandMarkets, Mordor.</span></div>
<div class="card hero"><span class="k">Singapore government ICT</span><div class="num">S$3.3B</div><span class="s">Projected procurement in FY2024. From April 2026, ICT tenders up to S$1M can use Tender Lite. GovTech, MOF.</span></div>
</div>
<div class="g2" style="margin-top:9mm">
<div class="card"><span class="k">Public sector is moving away from foreign clouds</span><ul>
<li><b>Germany:</b> about 8,500 openDesk licences in the federal administration (April 2026); a seven-year framework for the Bundeswehr</li>
<li><b>Austria:</b> the armed forces moved 16,000 workstations off Microsoft Office; the economy ministry moved 1,200 staff to Nextcloud</li>
<li><b>Switzerland:</b> an open-source workplace for 3,000 federal staff</li></ul></div>
<div class="card"><span class="k">Sovereign AI is where the capital goes</span><ul>
<li><b>Mistral AI:</b> about $400M ARR (Jan 2026), valued at $13.8B</li>
<li><b>Cohere:</b> $240M ARR in 2025 from private, on-premises enterprise AI; merging with Aleph Alpha with government support; new round reported at about $20B</li>
<li><b>Ukraine:</b> Ministry of Digital Transformation budget of UAH 10.16B for 2026; Diia.AI and own LLMs on national servers</li></ul></div>
</div>
{ft(3,'Sources on slide 9. Figures from vendors and research firms differ in scope; treat market sizes as indicative.')}
</section>''')

# 4 deal ladder
pages.append(f'''<section class="pg t">{hd(4,'Deal levels')}
<h1>Five deal levels.<br><em>What each one adds to the company's value.</em></h1>
<table><thead><tr><th>Level</th><th>Typical buyer</th><th>Size and price basis</th><td>Annual revenue</td><td>Adds to valuation at 12x</td><td>Sales cycle</td></tr></thead><tbody>
<tr><th>1. Business</th><th class="l">Law firm, family office, clinic</th><th class="l">Up to 100 people, $2,900 a month</th><td>$35K</td><td>$0.4M</td><td>1–3 months</td></tr>
<tr><th>2. Enterprise</th><th class="l">Corporate finance, regional group</th><th class="l">Several hundred people, $9,900 a month</th><td>$119K</td><td>$1.4M</td><td>3–6 months</td></tr>
<tr class="b"><th>3. Sovereign deployment</th><th class="l">Bank, insurer, agency, defence unit</th><th class="l">Isolated deployment, from $40,000 a month</th><td>$480K</td><td>$5.8M</td><td>6–12 months</td></tr>
<tr class="b"><th>4. Ministry</th><th class="l">A ministry or large agency</th><th class="l">About 5,000 staff at about $25 per user a month</th><td>$1.5M</td><td>$18M</td><td>9–18 months</td></tr>
<tr class="b"><th>5. National programme</th><th class="l">Government-wide platform</th><th class="l">About 50,000 civil servants at $8–17 per user a month</th><td>$5–10M</td><td>$60–120M</td><td>12–36 months</td></tr>
</tbody></table>
<div class="g3" style="margin-top:8mm">
<div class="card"><span class="k">Why per-user prices hold</span><p>$25 a user a month for a ministry is close to the Business plan ($2,900 for up to 100 people) and below a typical stack of eight cloud subscriptions.</p></div>
<div class="card"><span class="k">How government is counted</span><p>Only signed, recurring contracts count. Multi-year frameworks such as the Bundeswehr's seven-year openDesk agreement are counted at their annual value.</p></div>
<div class="card"><span class="k">One national contract changes the stage</span><p>A single level 5 contract adds more value than 1,000 Business clients, and makes the next country far easier to sell.</p></div>
</div>
{ft(4,'Levels 1–3 use Wise Office list prices. Levels 4–5 are planning assumptions for government pricing, not quotes. Valuation effect = annual revenue x 12, the base multiple on slide 6.')}
</section>''')

# 5 pipeline
pages.append(f'''<section class="pg">{hd(5,'Government pipeline')}
<h1>Three governments in discussion.<br><em>None signed yet, so none counted in the base case.</em></h1>
<div class="g3">
<div class="card"><span class="k">Ukraine</span><h3>Ministry of Digital Transformation</h3><ul>
<li><b>Status:</b> talks started on use cases</li>
<li><b>Why it fits:</b> the ministry builds sovereign AI (Diia.AI, own LLMs on national servers) and calls its goal an "agentic state"</li>
<li><b>Budget:</b> UAH 10.16B in 2026, about 73% for defence technology grants; the rest covers digital services, registries and AI</li>
<li><b>Likely first deal:</b> level 3 or 4, often with donor funding</li></ul></div>
<div class="card"><span class="k">Austria</span><h3>Federal government</h3><ul>
<li><b>Status:</b> discussions in progress</li>
<li><b>Why it fits:</b> the government adopted national digital sovereignty measures in November 2025; ministries and the armed forces are leaving US office suites</li>
<li><b>Signals:</b> 16,000 military workstations moved; 1,200 staff of the economy ministry on Nextcloud</li>
<li><b>Likely first deal:</b> level 3 pilot, then level 4</li></ul></div>
<div class="card"><span class="k">Singapore</span><h3>Government agencies</h3><ul>
<li><b>Status:</b> in process</li>
<li><b>Why it fits:</b> home market, strong cybersecurity rules, Cyber Trust mark recognised by agencies</li>
<li><b>Route:</b> Tender Lite for ICT contracts up to S$1M from April 2026 suits a first pilot</li>
<li><b>Likely first deal:</b> level 3, through Tender Lite</li></ul></div>
</div>
<div class="note"><b>Upside scenario assumption:</b> one ministry contract signed in 2027, the first national programme in 2028, and three countries by 2030. Public-sector procurement "can sometimes take years" (Nextcloud CEO, 2026), so the base case does not rely on any of these.</div>
{ft(5,'Status as reported by the founders, December 2026. Context from public government sources, listed on slide 9.')}
</section>''')

# 6 multiples
pages.append(f'''<section class="pg t">{hd(6,'Valuation multiples')}
<h1>How the market prices security and sovereign AI.<br><em>We use 8x, 12x and 15x ARR.</em></h1>
<table><thead><tr><th>Benchmark</th><th>What it measures</th><td>Multiple</td><th>Source</th></tr></thead><tbody>
<tr><th>Private cybersecurity companies (157)</th><th class="l">EV / revenue, median and average</th><td>12.5x / 15.4x</td><th class="l">Finro, Q2 2026</th></tr>
<tr><th>Public cybersecurity companies</th><th class="l">EV / revenue, median and average</th><td>6.3x / 9.2x</td><th class="l">Windsor Drake, Q2 2026</th></tr>
<tr><th>AI-native security, M&amp;A</th><th class="l">Revenue multiple</th><td>15–20x+</td><th class="l">Windsor Drake, Q1 2026</th></tr>
<tr><th>Identity and data security, M&amp;A</th><th class="l">Revenue multiple</th><td>8–15x</td><th class="l">Windsor Drake, Q1 2026</th></tr>
<tr><th>Private security, $5–20M ARR, 25%+ growth</th><th class="l">ARR multiple</th><td>8–14x</td><th class="l">Sofer Advisors, 2026</th></tr>
<tr><th>Wiz, acquired by Google for $32B</th><th class="l">Forward revenue</th><td>30x+</td><th class="l">Public reporting, 2025</th></tr>
<tr><th>Mistral AI</th><th class="l">$13.8B on about $400M ARR</th><td>about 35x</td><th class="l">Sacra, 2026</th></tr>
<tr class="b"><th>Wise Data: conservative / base / upside</th><th class="l">EV / ARR at year end</th><td>8x / 12x / 15x</td><th class="l">This analysis</th></tr>
</tbody></table>
<div class="g2" style="margin-top:7mm">
<div class="card"><span class="k">Why 12x is the base</span><p>It sits at the private cybersecurity median and inside the 8–14x range for a $5–20M ARR company growing fast. We do not use the 30x+ of Wiz or Mistral: those are category leaders.</p></div>
<div class="card"><span class="k">Below $5M ARR, stage matters more than multiples</span><p>Carta, Q3 2026: median seed valuation $19.7M, median Series A $63.3M. Early rounds are priced on team, product and traction, not revenue alone.</p></div>
</div>
{ft(6,'Advisory-firm datasets overlap and differ in method; treat them as ranges, not precise comparables. Cohere is left out because its reported valuations conflict.')}
</section>''')

# 7 scenarios + chart
cons=[1.5,5.0,10.0,18.0]; base_=[5.3,14.9,29.3,48.0]; up=[6.8,22.9,46.8,75.0]
mult=[8,12,15]
vals=[[a*m for a in s] for s,m in zip([cons,base_,up],mult)]
mx=max(max(v) for v in vals)
def fmt(v): return f'${v/1000:.1f}B' if v>=1000 else f'${v:.0f}M'
def panel(i,name,desc,v):
    bars=''.join(f'<div><b>{fmt(x)}</b><i style="height:{x/mx*100*0.86:.1f}%"></i></div>' for x in v)
    return f'<div class="c{i}"><span class="k">{name}</span><h3>{desc}</h3><div class="ch">{bars}</div><div class="yx"><span>2027</span><span>2028</span><span>2029</span><span>2030</span></div></div>'
def row(lbl,a,cls=''):
    return f'<tr class="{cls}"><th>{lbl}</th>'+''.join(f'<td>{x}</td>' for x in a)+'</tr>'
pages.append(f'''<section class="pg t">{hd(7,'Scenarios to 2030')}
<h1>Three scenarios, one method:<br><em>ARR at year end times the multiple.</em></h1>
<div class="sm3">
{panel(0,'Conservative, 8x','B2B only, slower start',vals[0])}
{panel(1,'Base, 12x','The current financial model',vals[1])}
{panel(2,'Upside, 15x','Base plus government contracts',vals[2])}
</div>
<table style="margin-top:6mm"><thead><tr><th>Year-end, US$</th><td>2027</td><td>2028</td><td>2029</td><td>2030</td></tr></thead><tbody>
{row('Conservative: paying companies / Sovereign',['30 / 0','100 / 0','200 / 0','360 / 1'],'sm')}
{row('Conservative: ARR',['$1.5M','$5.0M','$10.0M','$18.0M'])}
{row('Base: paying companies / Sovereign',['100 / 1','280 / 3','550 / 6','900 / 10'],'sm')}
{row('Base: ARR',['$5.3M','$14.9M','$29.3M','$48.0M'],'b')}
{row('Upside: ministry / national contracts added',['1 / 0','2 / 1','5 / 2','8 / 3'],'sm')}
{row('Upside: ARR',['$6.8M','$22.9M','$46.8M','$75.0M'])}
</tbody></table>
{ft(7,'All three panels share one scale. Average B2B client $4,000 a month; Sovereign $40,000 a month; ministry $1.5M and national programme $5M a year. In the conservative case the 2027 value is stage-driven (see slide 6), so $12M is a floor, not a price.')}
</section>''')

# 8 rounds
pages.append(f'''<section class="pg t">{hd(8,'Funding path, base case')}
<h1>Three rounds to 2029.<br><em>Founders keep about half the company.</em></h1>
<table><thead><tr><th>Round</th><td>When</td><td>Raise</td><td>Post-money</td><td>New investors</td><td>Founders after round</td><th>What must be true</th></tr></thead><tbody>
<tr><th>Pre-seed</th><td>Q1 2027</td><td>$1.0M</td><td>$8M</td><td>12.5%</td><td>87.5%</td><th class="l">Licence signed, pilots running, team complete</th></tr>
<tr><th>Series A</th><td>H1 2028</td><td>$12M</td><td>$64M</td><td>18.8%</td><td>64.0%</td><th class="l">$5.3M ARR, Cyber Trust and ISO 27001, first Sovereign client; includes a 10% option pool</th></tr>
<tr><th>Series B</th><td>2029</td><td>$30M</td><td>$179M</td><td>16.8%</td><td>53.3%</td><th class="l">$14.9M ARR, a government contract, Indonesia and Malaysia live</th></tr>
<tr class="b"><th>End of 2030, base</th><td></td><td></td><td>$576M</td><td></td><td>53.3%</td><th class="l">Founders' stake worth about $307M before any later rounds</th></tr>
</tbody></table>
<div class="g3" style="margin-top:8mm">
<div class="card"><span class="k">Pre-seed at $6–10M post</span><p>A built product and an exclusive licence justify more than a typical idea-stage round. Antler's own standard terms (about $100–150K for about 10%) price much lower, so negotiate the pre-seed lead first.</p></div>
<div class="card"><span class="k">If 2027 lands conservative</span><p>Raise a seed of about $4M at about $20M post (near the Carta median) instead of a Series A. The founders keep about 70% before the option pool.</p></div>
<div class="card"><span class="k">If a ministry signs in 2027</span><p>The Series A can price on the upside: $6.8M ARR at 15x, about $100M post, with less dilution for the same raise.</p></div>
</div>
{ft(8,'Simplified: no SAFEs, no Antler cheque, no secondary sales. Post-money for Series A and B = previous year-end ARR x 12. The financial model still shows a $1.5M pre-seed and a $4M seed; update it to this path.')}
</section>''')

# 9 risks + sources
pages.append(f'''<section class="pg">{hd(9,'Risks and sources')}
<h1>What could break the numbers.<br><em>And where every figure comes from.</em></h1>
<div class="g2" style="margin-top:5mm;grid-template-columns:1fr 1.5fr">
<div class="card"><span class="k">Risks, in order of impact</span><ul>
<li><b>Licence:</b> without a signed, long-term exclusive licence, investors value Wise Data as a services company. Sign it before the pre-seed closes</li>
<li><b>Key person:</b> the CTO is the architect of Ghostdrive. Founder agreement, vesting and source escrow reduce the risk</li>
<li><b>Government timing:</b> contracts can take years and depend on budgets and donors; the upside case needs signed contracts, not talks</li>
<li><b>Open core:</b> a fork can copy code, not certifications, contracts or the brand</li>
<li><b>Execution:</b> 100 paying companies in 2027 is ambitious for a team that is still hiring sales</li></ul></div>
<div class="srcs">
<p><b>Gartner</b>, Sovereign cloud IaaS spending $80B in 2026, press release, 9 Feb 2026. gartner.com</p>
<p><b>The Register / DCD</b>, Europe sovereign cloud spend to triple by 2027, Feb 2026.</p>
<p><b>MarketsandMarkets</b>, PQC market $0.42B (2025) to $2.84B (2030); <b>Mordor Intelligence</b>, $4.6B by 2030.</p>
<p><b>Finro</b>, Cybersecurity valuation multiples Q2 2026. finrofca.com</p>
<p><b>Windsor Drake</b>, Cybersecurity valuations Q2 2026; M&amp;A activity Q1 2026. windsordrake.com</p>
<p><b>Sofer Advisors</b>, How to value a cybersecurity company, 2026.</p>
<p><b>Carta</b>, State of Private Markets Q3 2026; State of Pre-Seed Q3 2026. carta.com</p>
<p><b>Sacra</b>, Mistral AI ARR and valuation, 2026. sacra.com</p>
<p><b>TechCrunch / Fortune</b>, Cohere and Aleph Alpha merger, April 2026.</p>
<p><b>Wikipedia</b>, Wiz, Inc.: acquisition by Google for $32B.</p>
<p><b>GovTech Singapore</b>, FY24 ICT procurement; <b>MOF</b>, Committee of Supply FY2026 (Tender Lite up to S$1M). tech.gov.sg, mof.gov.sg</p>
<p><b>Government of Ukraine</b>, Mintsyfra priorities for 2026 and sovereign AI; <b>RazomUA</b>, UAH 10.16B budget for 2026. kmu.gov.ua</p>
<p><b>Interoperable Europe (OSOR)</b>, Austria's military goes open source; <b>Nextcloud</b>, Austrian economy ministry; Austrian Council of Ministers, 12 Nov 2025.</p>
<p><b>openDesk / ZenDiS</b>, public-sector adoption and Bundeswehr framework, 2026. opendesk.eu</p>
<p><b>Nextcloud</b>, 2025 results and public-sector procurement, 2026. nextcloud.com</p>
<p><b>Wise Data</b>, Wise-Office-Financials (base plan); list prices.</p>
</div></div>
{ft(9,'Prepared for the founders of Wise Data Pte. Ltd., December 2026. Not investment advice. Valuations are scenario estimates, not offers or forecasts.')}
</section>''')

html=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Wise Data valuation scenarios</title>
{style}</style></head><body>
{''.join(pages)}
</body></html>'''
open('/home/user/Neyra/wise-pricing/valuation/valuation.html','w').write(html)
print(vals)
