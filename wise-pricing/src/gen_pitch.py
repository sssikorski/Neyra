import re
src=open('src/deck.template.html').read()
head,*secs=src.split('<section class="slide">')
workspace,concept=secs[0],secs[1]
N=12
def top(n,label,logo=False):
    right='<img src="assets/wisedata-logo.png" alt="Wise Data">' if logo else '<span class="eyebrow"><span class="d">Wise Office by Wise Data</span></span>'
    return f'<div class="top"><span class="eyebrow"><i class="bar"></i>{n:02d} <span class="d">/ {label}</span></span>{right}</div>'
def foot(n,notes=''):
    return f'<div class="foot"><span class="notes">{notes}</span><span>{n:02d} / {N}</span></div>'
def retop(sec,n,label):
    sec=re.sub(r'<div class="top">.*?</div>',top(n,label),sec,count=1,flags=re.S)
    sec=re.sub(r'<span>\d\d / 04</span>',f'<span>{n:02d} / {N}</span>',sec)
    return sec

css='''
/* ================= PITCH ================= */
.cover{flex:1;display:grid;grid-template-columns:1.25fr 1fr;gap:12mm;align-items:center}
.cover h1{font-size:46pt;line-height:.98}
.cover .lede{font-size:12.5pt;color:var(--muted);line-height:1.5;margin-top:6mm;max-width:34em}
.cover .lede b{color:var(--fg);font-weight:500}
.cover .meta{display:flex;gap:8mm;margin-top:9mm}
.cover .meta div{border-left:1.5px solid var(--blue);padding-left:3mm}
.cover .meta b{display:block;font-family:var(--f-display);font-size:11pt;font-weight:600}
.cover .meta span{font-size:8.4pt;color:var(--muted)}
.pillars{display:flex;flex-direction:column;gap:2.4mm}
.pillars>div{display:flex;gap:3.4mm;align-items:center;border:1px solid var(--line);border-radius:3.4mm;background:var(--panel);padding:3.6mm 4.4mm}
.pillars>div.hi{border-color:rgba(123,151,255,.55)}
.pillars svg{width:6mm;height:6mm;stroke-width:1.6;color:var(--blue-hi);flex:0 0 auto}
.pillars b{display:block;font-family:var(--f-display);font-size:11.5pt;font-weight:600}
.pillars span{display:block;font-size:8.6pt;color:var(--muted);margin-top:.5mm;line-height:1.35}
.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:4mm}
.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:3.4mm}
.card{border:1px solid var(--line);border-radius:4mm;background:var(--panel);padding:4.4mm 5mm;display:flex;flex-direction:column}
.card.hi{border-color:rgba(123,151,255,.55)}
.card .ch{display:flex;align-items:center;gap:2.6mm;color:var(--blue-hi)}
.card .ch svg{width:5.4mm;height:5.4mm;stroke-width:1.7}
.card h3{font-family:var(--f-display);font-size:16pt;font-weight:600;letter-spacing:-0.012em;line-height:1.2;margin-top:3mm}
.card p{font-size:10pt;color:var(--muted);line-height:1.5;margin-top:2.2mm}
.card p b{color:var(--fg);font-weight:500}
.card .stat{margin-top:auto;padding-top:3.4mm;border-top:1px solid var(--line);display:flex;gap:3mm;align-items:baseline}
.card .stat .n{font-family:var(--f-display);font-size:30pt;font-weight:600;letter-spacing:-0.03em;line-height:1;flex:0 0 auto}
.card .stat .n sup{font-size:7.5pt;color:var(--blue-hi);vertical-align:top;margin-left:1px}
.card .stat .t{font-size:9pt;color:var(--muted);line-height:1.35}
.body{flex:1;min-height:0;display:flex;flex-direction:column;margin-top:5mm}
.body>.g3,.body>.g4{flex:1}
.band{margin-top:3.4mm;border:1px solid var(--line);border-radius:4mm;background:var(--panel);display:grid}
.band>div{padding:3mm 5mm;border-right:1px solid var(--line);display:flex;gap:3.4mm;align-items:center}
.band>div:last-child{border-right:0}
.band .k{flex:0 0 auto}
.band .n{font-family:var(--f-display);font-size:18pt;font-weight:600;letter-spacing:-0.03em;flex:0 0 auto}
.band .n sup{font-size:7pt;color:var(--blue-hi);vertical-align:top}
.band .t{font-size:8.2pt;color:var(--muted);line-height:1.35}
.big{font-family:var(--f-display);font-size:36pt;font-weight:600;letter-spacing:-0.035em;line-height:1;margin-top:3mm}
.big sup{font-size:8pt;color:var(--blue-hi);vertical-align:top;margin-left:1px}
.big small{font-size:11pt;color:var(--muted);font-weight:500;letter-spacing:0;margin-left:1.4mm}
.tags2{display:flex;flex-wrap:wrap;gap:1.6mm;margin-top:4mm}
.tags2 i{font-style:normal;font-size:8.4pt;color:#C9D0E3;border:1px solid var(--line);border-radius:999px;padding:.5mm 2.6mm}
.tags2 .k{width:100%;font-size:6.6pt;color:var(--dim);margin-bottom:.4mm}
.so{margin-top:auto;padding-top:3.4mm;border-top:1px solid var(--line);font-size:9.2pt;color:#C9D0E3;line-height:1.45;display:flex;gap:2.4mm}
.so svg{width:4.4mm;height:4.4mm;stroke-width:2;color:var(--blue-hi);flex:0 0 auto;margin-top:.4mm}
.cmpt .c{display:block}
.vb{margin-top:4mm;display:flex;flex-direction:column;gap:3mm}
.vb .l{display:flex;justify-content:space-between;font-size:9pt;color:var(--muted)}
.vb .l b{font-family:var(--f-display);font-size:13pt;color:var(--fg);font-weight:600}
.vb .tr{height:2.6mm;border-radius:2mm;background:rgba(132,156,255,.12);margin-top:1.2mm;overflow:hidden}
.vb .tr i{display:block;height:100%;background:#4A5472}
.vb .us .tr i{background:var(--blue)}
.vb .us .l b{color:#9FB3FF}
.fills{display:flex;flex-direction:column;gap:2.4mm;margin-top:4mm;flex:1}
.fills>div{flex:1;border:1px dashed rgba(233,182,92,.5);border-radius:3mm;padding:2.6mm 3.4mm}
.fills .k{font-size:6.6pt;color:var(--amber)}
.fills p{font-size:9pt!important;color:rgba(233,182,92,.75)!important;margin-top:1mm!important}
.g3 .card p{font-size:11pt;line-height:1.5}
.g3 .card h3{font-size:18pt}
.tags2 i{font-size:9.2pt!important;padding:.8mm 3mm!important}
.g4 .big,.mkt .big{font-size:46pt;margin-top:5mm}
.g4 .card p{font-size:10.8pt;margin-top:3.4mm}
.mkt .card .t2{font-size:10.8pt!important;margin-top:3.4mm!important}
.so{font-size:10pt!important}
.funnel b{font-size:12.4pt!important}.funnel span{font-size:9.8pt!important}
.tl b{font-size:13pt!important}.tl span{font-size:10pt!important}
.moat li{font-size:10pt!important;margin-top:4mm!important}
.ok{list-style:none;margin-top:auto;padding-top:3mm;border-top:1px solid var(--line)}
.ok li{display:flex;gap:2.4mm;font-size:9.8pt;color:#C9D0E3;line-height:1.4;margin-top:2mm}
.ok li svg{width:4.4mm;height:4.4mm;stroke-width:2;color:var(--live);flex:0 0 auto;margin-top:.3mm}
.ok .k{display:block;margin-bottom:1mm}
/* tech */
.tech{flex:1;min-height:0;display:grid;grid-template-columns:1.35fr 1fr;gap:5mm;margin-top:5mm}
.tstack{display:flex;flex-direction:column;gap:2mm}
.layer{flex:1;display:grid;grid-template-columns:34mm 1fr;border:1px solid var(--line);border-radius:3.4mm;background:var(--panel);overflow:hidden}
.layer .lh{display:flex;align-items:center;gap:2.6mm;padding:0 4mm;border-right:1px solid var(--line);color:var(--blue-hi)}
.layer .lh svg{width:5mm;height:5mm;stroke-width:1.7}
.layer .lh b{font-family:var(--f-display);font-size:11pt;font-weight:600;color:var(--fg)}
.layer .lb{padding:2.6mm 4.4mm;display:flex;flex-direction:column;justify-content:center}
.layer .lb b{font-size:9.4pt;font-weight:500;color:var(--fg)}
.layer .lb span{font-size:8.4pt;color:var(--muted);line-height:1.4;margin-top:.5mm}
.side{display:flex;flex-direction:column;gap:3mm}
.breach{display:grid;grid-template-columns:1fr 1fr;gap:2.4mm;margin-top:2.6mm}
.breach>div{border:1px solid var(--line);border-radius:3mm;padding:3mm 3.4mm}
.breach>div.us{border-color:rgba(43,213,118,.45)}
.breach .k{font-size:6.4pt}
.breach ul{list-style:none;margin-top:1.6mm}
.breach li{font-size:8.6pt;color:var(--muted);line-height:1.5}
.breach .us li{color:#C9D0E3}
.moat li{display:flex;gap:2.4mm;font-size:8.8pt;color:var(--muted);line-height:1.42;margin-top:2.2mm}
.moat li svg{width:4.4mm;height:4.4mm;stroke-width:2;color:var(--live);flex:0 0 auto;margin-top:.3mm}
.moat li b{color:var(--fg);font-weight:500}
.moat{list-style:none}
/* market */
.mkt{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr 1fr 1.25fr;gap:3.4mm;margin-top:5mm}
.mkt .card .t2{font-size:10pt;color:var(--muted);line-height:1.45;margin-top:2mm}
.calc{display:flex;flex-direction:column;gap:3.4mm;margin-top:4mm}
.calc>div{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid var(--line);padding-top:2mm}
.calc span{font-size:9.4pt;color:var(--muted)}
.calc b{font-family:var(--f-display);font-size:15pt;font-weight:600}
.calc .tot b{color:#9FB3FF;font-size:16pt}
.seg{display:flex;flex-wrap:wrap;gap:1.6mm;margin-top:2.6mm}
.seg i{font-style:normal;font-size:7.8pt;color:#C9D0E3;border:1px solid var(--line);border-radius:999px;padding:.4mm 2.4mm}
/* business model */
.bm{flex:1;min-height:0;display:grid;grid-template-columns:1.1fr 1fr 1fr;gap:4mm;margin-top:5mm}
.formula{font-family:var(--f-display);font-size:21pt;font-weight:600;letter-spacing:-0.02em;margin-top:3mm;line-height:1.15}
.formula span{color:var(--muted);font-size:11pt;font-weight:500;letter-spacing:0}
.rows{margin-top:3mm}
.rows>div{display:flex;justify-content:space-between;align-items:baseline;border-top:1px solid var(--line);padding:3.2mm 0}
.rows span{font-size:9pt;color:var(--muted)}
.rows b{font-family:var(--f-display);font-size:12.5pt;font-weight:600}
.steps2{display:flex;flex-direction:column;gap:2mm;margin-top:3mm}
.steps2>div{display:grid;grid-template-columns:7mm 1fr;gap:2mm;border-top:1px solid var(--line);padding-top:3mm}
.steps2{gap:3mm!important}
.steps2 em{font-style:normal;font-family:var(--f-mono);font-size:7pt;color:var(--blue-hi);letter-spacing:.1em;margin-top:.6mm}
.steps2 b{display:block;font-family:var(--f-display);font-size:10.8pt;font-weight:600}
.steps2 span{display:block;font-size:8.6pt;color:var(--muted);line-height:1.4;margin-top:.4mm}
/* competition */
.cmpt{flex:1;min-height:0;margin-top:5mm;border:1px solid var(--line);border-radius:4mm;background:var(--panel);display:grid;grid-template-rows:auto repeat(5,1fr);overflow:hidden}
.cmpt>div{display:grid;grid-template-columns:58mm 1fr 1fr;border-top:1px solid var(--line)}
.cmpt>div:first-child{border-top:0}
.cmpt>div>*{padding:2.6mm 5mm;border-right:1px solid var(--line);display:flex;flex-direction:column;justify-content:center}
.cmpt>div>*:last-child{border-right:0}
.cmpt .hd>*{font-family:var(--f-mono);font-size:6.8pt;letter-spacing:.16em;text-transform:uppercase;color:var(--dim);padding-top:2.4mm;padding-bottom:2.4mm}
.cmpt b{font-family:var(--f-display);font-size:12pt;font-weight:600}
.cmpt i{font-style:normal;font-size:7.8pt;color:var(--dim);margin-top:.5mm}
.cmpt span{font-size:9.6pt;color:var(--muted);line-height:1.45}
.cmpt .us{background:rgba(123,151,255,.06)}
.cmpt .us b{color:#9FB3FF}
.cmpt .us span{color:#DCE2F2}
/* gtm */
.gtm{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;gap:4mm;margin-top:5mm}
.funnel{display:flex;flex-direction:column;gap:2mm;margin-top:3mm;flex:1}
.funnel>div{flex:1;display:grid;grid-template-columns:30mm 1fr;align-items:center;border:1px solid var(--line);border-radius:3mm;padding:0 4mm}
.funnel>div:nth-child(2){margin:0 4mm}.funnel>div:nth-child(3){margin:0 8mm}.funnel>div:nth-child(4){margin:0 12mm;border-color:rgba(123,151,255,.55)}
.funnel b{font-family:var(--f-display);font-size:10.6pt;font-weight:600}
.funnel span{font-size:8.4pt;color:var(--muted);line-height:1.38}
.tl{display:flex;flex-direction:column;margin-top:3mm;flex:1}
.tl>div{flex:1;display:grid;grid-template-columns:24mm 1fr;gap:3mm;border-top:1px solid var(--line);padding-top:2.4mm}
.tl em{font-style:normal;font-family:var(--f-mono);font-size:7.4pt;letter-spacing:.12em;color:var(--blue-hi);text-transform:uppercase;margin-top:.6mm}
.tl b{display:block;font-family:var(--f-display);font-size:10.8pt;font-weight:600}
.tl span{display:block;font-size:8.6pt;color:var(--muted);line-height:1.4;margin-top:.4mm}
.chan{display:flex;flex-wrap:wrap;gap:1.6mm;margin-top:3mm}
.chan i{font-style:normal;font-size:7.8pt;color:#C9D0E3;border:1px solid var(--line);border-radius:999px;padding:.4mm 2.4mm}
/* team */
.team{flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;margin-top:5mm}
.av{width:15mm;height:15mm;border-radius:50%;border:1px solid var(--line-strong);display:flex;align-items:center;justify-content:center;font-family:var(--f-display);font-size:14pt;font-weight:600;color:#9FB3FF}
.team .role{font-family:var(--f-mono);font-size:7pt;letter-spacing:.16em;text-transform:uppercase;color:var(--blue-hi);margin-top:1.4mm}
.fill{margin-top:3mm;border:1px dashed rgba(233,182,92,.55);border-radius:3mm;padding:2.6mm 3.4mm;font-size:8.6pt;color:var(--amber);line-height:1.45}
.why{margin-top:3.4mm;border:1px solid rgba(123,151,255,.45);border-radius:4mm;background:var(--panel);padding:3.4mm 5mm;font-size:9.4pt;color:#C9D0E3;line-height:1.5}
.why b{color:var(--fg);font-weight:600;font-family:var(--f-display)}
/* ask */
.ask{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr 1.1fr;gap:4mm;margin-top:5mm}
.alloc{flex:1;display:flex;flex-direction:column;justify-content:space-around;margin-top:2mm}
.alloc .l{font-size:10pt!important}
.alloc .l{display:flex;justify-content:space-between;font-size:9pt;color:#C9D0E3}
.alloc .l b{font-family:var(--f-display);font-weight:600;color:var(--fg)}
.alloc .tr{height:2mm;border-radius:2mm;background:rgba(132,156,255,.12);margin-top:1.2mm;overflow:hidden}
.alloc .tr i{display:block;height:100%;background:var(--blue)}
.alloc p{font-size:8pt;color:var(--muted);margin-top:.8mm;line-height:1.35}
.ms li{display:flex;gap:2.6mm;font-size:10.4pt;color:#C9D0E3;line-height:1.42;border-top:1px solid var(--line);padding-top:3mm}
.ms{list-style:none;flex:1;display:flex;flex-direction:column;justify-content:space-around;margin-top:2mm}
.ms li svg{width:4.4mm;height:4.4mm;stroke-width:2;color:var(--blue-hi);flex:0 0 auto;margin-top:.3mm}
.close h2{font-family:var(--f-display);font-size:23pt;font-weight:600;letter-spacing:-0.02em;line-height:1.15;margin-top:3mm}
.close h2 span{color:#9FB3FF}
.close p{font-size:10.4pt;color:var(--muted);line-height:1.5;margin-top:3mm}
.close .ct{margin-top:auto;border-top:1px solid var(--line);padding-top:3mm}
.close .ct b{display:block;font-family:var(--f-display);font-size:15pt;font-weight:600;color:#9FB3FF}
.close .ct span{font-size:8.4pt;color:var(--muted)}
</style>'''
head=head.replace('</style>',css).replace('<title>Wise Office — The secure operating environment for enterprise AI</title>','<title>Wise Office Pitch</title>')

S=[]
# 1 COVER
S.append(f'''{top(1,"Investor presentation, December 2026",True)}
  <div class="cover">
    <div>
      <span class="k">Wise Office by Wise Data</span>
      <h1 style="margin-top:4mm">The Sovereign<br><span class="aiw" style="font-weight:600">AI</span> Office.<br><span class="grad">Post-Quantum Secure.</span></h1>
      <p class="lede"><b>One private environment where companies work, communicate and run <span class="aiw">AI</span> departments that execute real tasks.</b> Encrypted on every device, with <span class="aiw">AI</span> running on hardware the company controls.</p>
      <div class="meta"><div><b>Pre-seed</b><span>Stage</span></div><div><b>Singapore</b><span>Headquarters</span></div><div><b>be@wisedata.sg</b><span>Contact</span></div></div>
    </div>
    <div class="pillars">
      <div class="hi">{{{{layers}}}}<div><b>Nine products, one environment</b><span>Drive, Docs, Sign, Messenger, Meet, Pass, OnWise <span class="aiw">AI</span>, <span class="aiw">AI</span> Departments and Wise City.</span></div></div>
      <div>{{{{lock-keyhole}}}}<div><b>Encrypted before data moves</b><span>Our servers only ever see encrypted data.</span></div></div>
      <div>{{{{atom}}}}<div><b>Post-quantum protection built in</b><span>Ready for the NIST 2030 and 2035 cryptography transition.</span></div></div>
      <div>{{{{server}}}}<div><b>Private <span class="aiw">AI</span> on your hardware</b><span>Models run next to company data, under keys only the company holds.</span></div></div>
    </div>
  </div>
  {foot(1,"Confidential. Prepared for investor review.")}''')

# 2 PROBLEM
S.append(f'''{top(2,"The problem")}
  <div class="s2head"><h1 style="font-size:27pt">AI Productivity or Data Security.<br><span class="grad">Today, Companies Must Choose.</span></h1><p><b>Every company is adopting <span class="aiw">AI</span>.</b> Most do it by sending contracts, financials and strategy into public models and a patchwork of SaaS tools.</p></div>
  <div class="body">
    <div class="g3">
      <div class="card"><div class="ch">{{{{globe-lock}}}}<span class="k">01 / Data leaves the company</span></div><h3>Sensitive work flows into public <span class="aiw">AI</span>.</h3><p>Prompts, files and chats are processed in third-party clouds, outside the company’s own policies and jurisdiction.</p>
        <div class="tags2"><span class="k">What leaks</span><i>Contracts and pricing</i><i>M&amp;A plans</i><i>Client records</i><i>Board strategy</i></div>
        <div class="stat"><span class="n">59%<sup>1</sup></span><span class="t">of organisations plan to raise spending on GenAI and LLM protection in 2026</span></div></div>
      <div class="card"><div class="ch">{{{{bot}}}}<span class="k">02 / Agents without control</span></div><h3>Agents now act, not just answer.</h3><p>They move funds, send messages and delete files. Without approval gates, one wrong step becomes a financial or legal incident.</p>
        <div class="tags2"><span class="k">What can go wrong</span><i>Wrong payment</i><i>Message to the wrong recipient</i><i>Deleted records</i></div>
        <div class="stat"><span class="n">3%<sup>1</sup></span><span class="t">have deployed agent-specific security controls broadly in production</span></div></div>
      <div class="card"><div class="ch">{{{{hourglass}}}}<span class="k">03 / Encryption with an expiry date</span></div><h3>Harvest now, decrypt later.</h3><p>Data stolen today can be decrypted once quantum computers mature. NIST deprecates RSA and ECC after 2030 and disallows them after 2035.</p>
        <div class="tags2"><span class="k">What is exposed</span><i>Long-term contracts</i><i>Trade secrets</i><i>Personal data</i><i>Archives</i></div>
        <div class="stat"><span class="n">41%<sup>2</sup></span><span class="t">cite limited cryptographic visibility as the top barrier to quantum readiness</span></div></div>
    </div>
    <div class="band" style="grid-template-columns:1fr 1fr 1fr">
      <div><span class="n">1,200<sup>3</sup></span><span class="t">app switches a day; just under 4 hours a week lost to refocusing</span></div>
      <div><span class="n">19%<sup>4</sup></span><span class="t">of the working week spent searching for and gathering information</span></div>
      <div><span class="n">8 tools</span><span class="t">a typical company pays for separately, about $133 per person a month at list prices</span></div>
    </div>
  </div>
  {foot(2,"1. ETR, State of Security 2026. 2. Entrust / Ponemon 2026. 3. Harvard Business Review, Aug 2022. 4. McKinsey Global Institute, 2012. NIST IR 8547, Oct 2026.")}''')

# 3 WHY NOW
S.append(f'''{top(3,"Why now")}
  <div class="s2head"><h1 style="font-size:27pt">Four Forces Converge.<br><span class="grad">The Window Is Open Now.</span></h1><p><b>Companies are choosing their <span class="aiw">AI</span> architecture now.</b> The platform they pick will hold their knowledge, their workflows and their keys for years.</p></div>
  <div class="body">
    <div class="g4">
      <div class="card"><div class="ch">{{{{trending-up}}}}<span class="k">01 / <span class="aiw">AI</span> spend</span></div><div class="big">$555B<sup>1</sup></div><p><b><span class="aiw">AI</span> and GenAI spending in Asia/Pacific by 2030,</b> up from $121.5B in 2025. Budgets are moving from pilots to production.</p><div class="so">{{{{arrow-right}}}}<span>The budget exists. The open question is where <span class="aiw">AI</span> runs and who sees the data.</span></div></div>
      <div class="card"><div class="ch">{{{{atom}}}}<span class="k">02 / Quantum deadline</span></div><div class="big">2030<sup>2</sup></div><p><b>NIST deprecates quantum-vulnerable algorithms after 2030</b> and disallows them after 2035. Post-quantum cryptography grows from $0.42B to $2.84B by 2030.<sup>3</sup></p><div class="so">{{{{arrow-right}}}}<span>Every system holding long-lived data needs a migration plan. We start post-quantum.</span></div></div>
      <div class="card"><div class="ch">{{{{cpu}}}}<span class="k">03 / Private <span class="aiw">AI</span> hardware</span></div><div class="big">$4,999<sup>4</sup></div><p><b>A desktop <span class="aiw">AI</span> node now costs less than one month of SaaS</b> for a mid-size team. Capable open models run on hardware a company owns.</p><div class="so">{{{{arrow-right}}}}<span>Private <span class="aiw">AI</span> no longer needs a data centre. It fits on a desk.</span></div></div>
      <div class="card"><div class="ch">{{{{scale}}}}<span class="k">04 / Sovereignty rules</span></div><div class="big">PDPA<small style="display:block;margin:1.6mm 0 0;font-size:12pt">plus UU PDP and GDPR</small></div><p><b>Data-protection laws across Singapore, Indonesia and Europe</b> make it a board-level question where company data goes and who can read it.</p><div class="so">{{{{arrow-right}}}}<span>Sovereignty becomes a buying criterion, not a nice-to-have.</span></div></div>
    </div>
    <div class="why"><b>Our bet:</b> the next decade of <span class="aiw">AI</span> will be won by companies that keep control of their data. Wise Office lets them adopt <span class="aiw">AI</span> at full speed without giving that control away.</div>
  </div>
  {foot(3,"1. IDC, Asia/Pacific AI and GenAI spending, Sep 2026. 2. NIST IR 8547, Oct 2026. 3. MarketsandMarkets, PQC market 2025–2030. 4. NVIDIA DGX Spark, 64 GB OEM systems from $4,999; 128 GB lists at $6,950.")}''')

# 4 SOLUTION (concept slide)
c=retop(concept,4,"The solution")
import re as _re
c=_re.sub(r'<div class="signals s3">.*?</div>\s*</div>\s*\n','',c,count=1,flags=_re.S)
c=_re.sub(r'<span class="notes">1\. McKinsey.*?</span>','<span class="notes">The chat is an illustrative example.</span>',c,flags=_re.S)
S.append(c.rsplit('</section>',1)[0])

# 5 PRODUCT (workspace slide)
w=retop(workspace,5,"The product")
S.append(w.rsplit('</section>',1)[0])

# 6 TECHNOLOGY
S.append(f'''{top(6,"Technology and moat")}
  <div class="s2head"><h1 style="font-size:27pt">Secure by Architecture.<br><span class="grad">Not by Promise.</span></h1><p><b>Security is built into the first line of code, not bolted on.</b> Even a full breach of our servers reveals nothing readable.</p></div>
  <div class="tech">
    <div class="tstack">
      <div class="layer"><div class="lh">{{{{fingerprint}}}}<b>Device</b></div><div class="lb"><b>Encrypted before data moves</b><span>Files, messages and secrets are encrypted on the user’s device (AES-256-GCM), with keys unlocked by a passkey or recovery phrase.</span></div></div>
      <div class="layer"><div class="lh">{{{{atom}}}}<b>Transport</b></div><div class="lb"><b>Hybrid post-quantum key exchange</b><span>Messaging combines X25519 with ML-KEM-768 (NIST FIPS 203). Signatures use Ed25519, with ML-DSA migration planned.</span></div></div>
      <div class="layer"><div class="lh">{{{{database}}}}<b>Servers</b></div><div class="lb"><b>Ciphertext only</b><span>Our infrastructure stores and relays encrypted data. Meet relays carry only encrypted packets.</span></div></div>
      <div class="layer"><div class="lh">{{{{server}}}}<b><span class="aiw">AI</span></b></div><div class="lb"><b>Models on customer hardware</b><span>OnWise <span class="aiw">AI</span> runs on the company’s own node or a dedicated one. Egress is deny-by-default.</span></div></div>
      <div class="layer"><div class="lh">{{{{shield-check}}}}<b>Agents</b></div><div class="lb"><b>Governed execution</b><span>Payments, new recipients, secrets and deletions stop for human approval. One kill switch halts every agent.</span></div></div>
    </div>
    <div class="side">
      <div class="card"><span class="k">What a server breach exposes</span>
        <div class="breach"><div><span class="k">Typical cloud workspace</span><ul><li>Readable files</li><li>Chat history</li><li>Prompts sent to <span class="aiw">AI</span></li></ul></div><div class="us"><span class="k" style="color:var(--live)">Wise Office</span><ul><li>Encrypted data only</li><li>No usable keys</li><li><span class="aiw">AI</span> context stays on-site</li></ul></div></div>
      </div>
      <div class="card" style="flex:1"><span class="k">Why it is hard to copy</span>
        <ul class="moat">
          <li>{{{{check}}}}<span><b>Can’t be retrofitted.</b> Incumbents built on server-side access would have to re-architect their products.</span></li>
          <li>{{{{check}}}}<span><b>Compounding context.</b> Every document and decision makes a company’s private <span class="aiw">AI</span> more useful, and harder to leave.</span></li>
          <li>{{{{check}}}}<span><b>Ready for 2030.</b> Post-quantum design today, while others plan migrations.</span></li>
          <li>{{{{check}}}}<span><b>Standards, not secrets.</b> Built on NIST-standardised algorithms that any security team can review.</span></li>
        </ul>
      </div>
    </div>
  </div>
  {foot(6,"Algorithms as published for the Wise Office technology stack, Dec 2026. ML-DSA (FIPS 204) migration is on the roadmap.")}''')

# 7 MARKET
S.append(f'''{top(7,"Market")}
  <div class="s2head"><h1 style="font-size:27pt">A Market Being Rebuilt<br><span class="grad">Around Private AI.</span></h1><p><b>We start where trust matters most:</b> regulated and data-sensitive companies in Singapore, then across Southeast Asia.</p></div>
  <div class="mkt">
    <div class="card"><span class="k">The wave</span><div class="big">$555B<sup>1</sup></div><p class="t2"><b style="color:var(--fg);font-weight:500">Asia/Pacific <span class="aiw">AI</span> and GenAI spending by 2030.</b> Every company is buying <span class="aiw">AI</span>; most have nowhere safe to run it.</p><div class="so">{{{{arrow-right}}}}<span>We capture the share that must stay private.</span></div></div>
    <div class="card"><span class="k">The mandate</span><div class="big">$2.84B<sup>2</sup></div><p class="t2"><b style="color:var(--fg);font-weight:500">Post-quantum cryptography market by 2030,</b> growing 46% a year as the NIST deadline approaches.</p><div class="so">{{{{arrow-right}}}}<span>Security buyers are already budgeting for it.</span></div></div>
    <div class="card"><span class="k">The beachhead</span><div class="big">371K<sup>3</sup></div><p class="t2"><b style="color:var(--fg);font-weight:500">Enterprises in Singapore alone,</b> a regional hub for finance, legal and family offices with strict data rules.</p>
      <div class="seg"><i>Finance</i><i>Legal</i><i>Family offices</i><i>Healthcare</i><i>Gov suppliers</i></div><div class="so">{{{{arrow-right}}}}<span>Then Indonesia, Malaysia and the wider region.</span></div></div>
    <div class="card hi"><span class="k">Bottom-up revenue</span>
      <div class="calc">
        <div><span>Average client, 150 people</span><b>$4,400 / mo</b></div>
        <div><span>25 clients</span><b>$110K MRR</b></div>
        <div><span>100 clients</span><b>$5.3M ARR</b></div>
        <div class="tot"><span>1,000 clients across SEA</span><b>$53M ARR</b></div>
      </div>
      <div class="so"><span>$100K MRR, our first milestone, needs only about 23 clients of 150 people. Sovereign contracts from $40,000 a month come on top.</span></div></div>
  </div>
  {foot(7,"1. IDC, Sep 2026. 2. MarketsandMarkets, PQC market 2025–2030. 3. Singapore Department of Statistics, enterprises 2025. Revenue math uses Wise Office pricing: $650 + $25 per employee per month.")}''')

# 8 BUSINESS MODEL
S.append(f'''{top(8,"Business model")}
  <div class="s2head"><h1 style="font-size:27pt">One Subscription.<br><span class="grad">Predictable, Recurring Revenue.</span></h1><p><b>A company-wide plan, not per-app licences.</b> No <span class="aiw">AI</span> add-ons or token billing for clients; customer-owned hardware keeps compute off our cost base.</p></div>
  <div class="bm">
    <div class="card hi"><span class="k">Pricing</span><div class="formula">$650 + $25<br><span>platform plus per employee, per month</span></div>
      <div class="rows"><div><span>10 people (minimum)</span><b>$990</b></div><div><span>50 people</span><b>$1,900</b></div><div><span>150 people</span><b>$4,400</b></div><div><span>500 people</span><b>$13,150</b></div><div><span>1,000 people</span><b>$25,650</b></div><div><span>Sovereign, isolated deployment</span><b>from $40,000</b></div></div></div>
    <div class="card"><span class="k">Value for the client</span><div class="big">71%<small>lower</small></div><p><b>subscription spend</b> than eight separate tools at public list prices, for a 50-person company.</p>
      <div class="vb"><div><div class="l"><span>Eight separate subscriptions</span><b>$6,628</b></div><div class="tr"><i style="width:100%"></i></div></div><div class="us"><div class="l"><span>Wise Office, every employee</span><b>$1,900</b></div><div class="tr"><i style="width:28.7%"></i></div></div></div>
      <ul class="ok"><span class="k">Included, not sold separately</span><li>{{{{check}}}}<span>Encryption on every device</span></li><li>{{{{check}}}}<span>Private <span class="aiw">AI</span> and <span class="aiw">AI</span> departments</span></li><li>{{{{check}}}}<span>Governed agents with human approval</span></li></ul></div>
    <div class="card"><span class="k">Land and expand</span>
      <div class="steps2">
        <div><em>01</em><div><b>Personal sandbox, $0</b><span>An executive tries private <span class="aiw">AI</span> on local files.</span></div></div>
        <div><em>02</em><div><b>One department</b><span>Legal, Finance or Ops goes live in parallel with existing tools.</span></div></div>
        <div><em>03</em><div><b>Company-wide</b><span>Every employee on one subscription; redundant tools retired.</span></div></div>
        <div><em>04</em><div><b>Sovereign</b><span>Isolated deployment, customer key management and SLA.</span></div></div>
      </div><div class="so">{{{{trending-up}}}}<span>A 150-person client growing from a $990 pilot to company-wide ($4,400) expands revenue 4.4 times.</span></div></div>
  </div>
  {foot(8,"US$, billed annually, excl. taxes. Hardware and managed nodes are contracted separately. Comparison: eight selected services at public US list prices, Dec 2026; actual savings depend on existing licences.")}''')

# 9 COMPETITION
S.append(f'''{top(9,"Competition")}
  <div class="s2head"><h1 style="font-size:27pt">Others Solve One Piece.<br><span class="grad">We Built the Whole Environment.</span></h1><p><b>Respect for strong products.</b> But no single one combines an encrypted workspace, private <span class="aiw">AI</span> on your hardware and governed agents.</p></div>
  <div class="cmpt">
    <div class="hd"><span>Category</span><span>Strength</span><span>Gap for sensitive work</span></div>
    <div><div><b>Productivity suites with <span class="aiw">AI</span></b><i>Microsoft 365, Google Workspace</i></div><span><span class="c">Ubiquitous tools and a broad ecosystem.</span></span><span><span class="c"><span class="aiw">AI</span> runs in the vendor’s cloud, often as a per-seat add-on.</span></span></div>
    <div><div><b>Public <span class="aiw">AI</span> platforms</b><i>ChatGPT, Claude</i></div><span><span class="c">Leading models and fast innovation.</span></span><span><span class="c">Data is processed in the vendor’s cloud, separate from where work and records live.</span></span></div>
    <div><div><b>Encrypted suites</b><i>Proton and similar</i></div><span><span class="c">End-to-end encrypted mail and storage.</span></span><span><span class="c">Not built around <span class="aiw">AI</span> departments that execute company workflows.</span></span></div>
    <div><div><b>Enterprise agent platforms</b><i>Writer and similar</i></div><span><span class="c">Agent orchestration and enterprise context.</span></span><span><span class="c">Cloud-hosted, without an encrypted workspace for daily work.</span></span></div>
    <div class="us"><div><b>Wise Office</b><i>Wise Data</i></div><span><span class="c">Encrypted workspace, private <span class="aiw">AI</span> and governed agents in one environment.</span></span><span><span class="c">Post-quantum protection built in, on hardware the client controls, for one company-wide price.</span></span></div>
  </div>
  {foot(9,"Based on public product information, Dec 2026. Product names are trademarks of their respective owners and are used for comparison only.")}''')

# 10 GTM
S.append(f'''{top(10,"Go-to-market")}
  <div class="s2head"><h1 style="font-size:27pt">Land One Department.<br><span class="grad">Expand to the Whole Company.</span></h1><p><b>Founder-led sales in Singapore first,</b> then partners and regional expansion across Southeast Asia.</p></div>
  <div class="gtm">
    <div class="card"><span class="k">How we sell</span>
      <div class="funnel">
        <div><b>CISO and TCO review</b><span>A free assessment of <span class="aiw">AI</span> exposure and software spend.</span></div>
        <div><b>Department pilot</b><span>One team live in days, alongside existing tools.</span></div>
        <div><b>Company-wide</b><span>Every employee on one plan.</span></div>
        <div><b>Sovereign</b><span>Isolated, SLA-backed deployment.</span></div>
      </div>
      <div class="chan"><span class="k" style="margin-right:1mm;align-self:center">Channels</span><i>Founder-led sales</i><i>IT integrators</i><i>Managed service providers</i><i>Hardware partners</i></div>
    </div>
    <div class="card"><span class="k">Plan, next 18 months</span>
      <div class="tl">
        <div><em>Q1 2027</em><div><b>First pilots in Singapore</b><span>Finance, legal and family-office design partners.</span></div></div>
        <div><em>Q2 2027</em><div><b>First paying clients</b><span>Convert pilots to company-wide subscriptions.</span></div></div>
        <div><em>H2 2027</em><div><b>Partner channel and audit</b><span>IT integrators onboarded; independent security audit.</span></div></div>
        <div><em>2028</em><div><b>Regional expansion</b><span>Indonesia and Malaysia; ML-DSA signatures; $100K MRR target.</span></div></div>
      </div>
    </div>
  </div>
  {foot(10,"Timeline and targets are plans, not commitments.")}''')

# 11 TEAM
def member(ini,name,role):
    return f'''<div class="card"><div class="av">{ini}</div><h3 style="margin-top:3.4mm">{name}</h3><span class="role">{role}</span>
      <div class="fills"><div><span class="k">Background</span><p>Add previous companies and roles.</p></div><div><span class="k">Key achievement</span><p>Add one result: a product shipped, revenue grown, a team built.</p></div><div><span class="k">Focus at Wise Data</span><p>Add what this person owns.</p></div></div></div>'''
S.append(f'''{top(11,"Team")}
  <div class="s2head"><h1 style="font-size:27pt">Builders of Trust.<br><span class="grad">Engineering, Product and Market.</span></h1><p><b>Security engineering, product and enterprise go-to-market under one roof,</b> building from Singapore.</p></div>
  <div class="team">
    {member("DS","Dmitry Sikorski","Founder and CEO")}
    {member("RT","Roman Tykhovskyy","Co-founder")}
    {member("SN","Soo Yong Ng","Co-founder")}
  </div>
  <div class="why"><b>Why us:</b> we chose the hardest path, security from the first line of code, because we believe companies should never have to choose between the productivity of <span class="aiw">AI</span> and the safety of their data.</div>
  {foot(11,"")}''')

# 12 ASK
S.append(f'''{top(12,"The ask",True)}
  <div class="s2head"><h1 style="font-size:27pt">Build the Operating Environment<br><span class="grad">for the AI-Powered Company.</span></h1><p><b>Raising a pre-seed round</b> to turn a working product into the first wave of enterprise clients.</p></div>
  <div class="ask">
    <div class="card"><span class="k">Use of funds</span>
      <div class="alloc">
        <div><div class="l"><span>Product and security engineering</span><b>45%</b></div><div class="tr"><i style="width:45%"></i></div><p>Agents, connectors, ML-DSA signatures.</p></div>
        <div><div class="l"><span>Go-to-market in Singapore</span><b>30%</b></div><div class="tr"><i style="width:30%"></i></div><p>Founder-led sales, pilots, partners.</p></div>
        <div><div class="l"><span>Security audit and certification</span><b>15%</b></div><div class="tr"><i style="width:15%"></i></div><p>Independent audit for enterprise buyers.</p></div>
        <div><div class="l"><span>Operations</span><b>10%</b></div><div class="tr"><i style="width:10%"></i></div><p>Legal, finance and infrastructure.</p></div>
      </div></div>
    <div class="card"><span class="k">Milestones this round unlocks</span>
      <ul class="ms">
        <li>{{{{flag}}}}<span>Design-partner pilots with regulated Singapore companies</span></li>
        <li>{{{{flag}}}}<span>First company-wide paying clients</span></li>
        <li>{{{{flag}}}}<span>Independent security audit completed</span></li>
        <li>{{{{flag}}}}<span>Partner channel through IT integrators</span></li>
        <li>{{{{flag}}}}<span>Path to $100K MRR and a seed round</span></li>
      </ul></div>
    <div class="card hi close"><span class="k">Our vision</span>
      <h2>Private intelligence. Shared knowledge. <span>Autonomous execution.</span></h2>
      <p>Every company will run on <span class="aiw">AI</span>. We are building the environment where it can do so safely, with its data, its keys and its models under its own control.</p>
      <div class="ct"><b>be@wisedata.sg</b><span>Wise Data, Singapore</span></div></div>
  </div>
  {foot(12,"Allocation and milestones are planned and will be refined with investors.")}''')

out=head+''.join('<section class="slide">\n  '+s+'\n</section>\n' for s in S)+'</body>\n</html>\n'
open('src/pitch.template.html','w').write(out)
