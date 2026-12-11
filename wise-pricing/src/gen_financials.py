"""Wise Office financial model: writes financials/Wise-Office-Financials.xlsx and financials/financials.html.
All inputs live in INPUTS below; the xlsx carries live formulas so assumptions can be edited."""
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L

root = Path(__file__).resolve().parent.parent
out = root / "financials"; out.mkdir(exist_ok=True)

P = ["H1","H2"]*4                                     # half-years 2027–2030
M = ["2027","2027","2028","2028","2029","2029","2030","2030"]
CLIENTS_END = [35,100,180,280,400,550,720,900]               # paying companies at period end
SOV_END     = [0,1,2,3,4,6,8,10]                          # Sovereign contracts at period end
ARPA = 4000; SOV = 40000; COGS = 0.15
TEAM = [250,500,900,1400,2000,2700,3400,4100]              # $K per half-year
GTM  = [400,700,1200,1700,2300,2900,3500,4100]
TRUST= [150,200,250,300,350,400,450,500]
PRESEED = 1500; SEED = 4000; SEED_AT = 2                 # $K; seed lands at start of H3 (January 2028)

# ---------- python mirror of the model (for the PDF) ----------
rows = []; cash = 0; prev_c = 0; prev_s = 0
for i in range(8):
    c, s = CLIENTS_END[i], SOV_END[i]
    rev_sub = (prev_c + c) / 2 * ARPA * 6 / 1000
    rev_sov = (prev_s + s) / 2 * SOV * 6 / 1000
    rev = rev_sub + rev_sov; cogs = rev * COGS; gp = rev - cogs
    opex = TEAM[i] + GTM[i] + TRUST[i]; ebitda = gp - opex
    fund = (PRESEED if i == 0 else 0) + (SEED if i == SEED_AT else 0)
    cash = cash + fund + ebitda
    arr = (c * ARPA * 12 + s * SOV * 12) / 1000
    rows.append(dict(c=c, s=s, rev=rev, cogs=cogs, gp=gp, team=TEAM[i], gtm=GTM[i], trust=TRUST[i],
                     opex=opex, ebitda=ebitda, fund=fund, cash=cash, arr=arr))
    prev_c, prev_s = c, s
years = [{k: sum(r[k] for r in rows[2*y:2*y+2]) for k in ("rev","cogs","gp","opex","ebitda","team","gtm","trust","fund")} | {"arr": rows[2*y+1]["arr"], "c": rows[2*y+1]["c"], "s": rows[2*y+1]["s"], "cash": rows[2*y+1]["cash"]} for y in range(4)]
for r in rows: print({k: round(v) for k, v in r.items()})
for y in years: print({k: round(v) for k, v in y.items()})

# ---------- xlsx with formulas ----------
wb = Workbook()
H = Font(bold=True, color="FFFFFF"); HF = PatternFill("solid", fgColor="0A0D17")
IN = PatternFill("solid", fgColor="EEF1FF"); B = Font(bold=True)
thin = Border(bottom=Side(style="thin", color="C9CEDD"))
K = '#,##0;[Red](#,##0)'

ws = wb.active; ws.title = "Assumptions"
ws["A1"] = "Wise Office (Wise Data Pte. Ltd.): model assumptions"; ws["A1"].font = Font(bold=True, size=14)
ws["A2"] = "Blue cells are inputs. US$. All other sheets are calculated from this one."
a = [("Average subscription per client, $/month", ARPA), ("Sovereign contract, $/month", SOV),
     ("Cost of revenue, % of revenue", COGS), ("Pre-seed round, $K (start of H1)", PRESEED),
     ("Seed round, $K (start of H3, January 2028)", SEED)]
for i, (k, v) in enumerate(a, start=4):
    ws.cell(i, 1, k); c = ws.cell(i, 2, v); c.fill = IN
    if isinstance(v, float): c.number_format = "0%"
ws["A10"] = "Per half-year, 2027 to 2030"; ws["A10"].font = B
for j, (p, m) in enumerate(zip(P, M)):
    ws.cell(10, 3 + j, f"{p} ({m})").font = B
series = [("Paying clients at period end", CLIENTS_END), ("Sovereign contracts at period end", SOV_END),
          ("Team and operations, $K", TEAM), ("Go-to-market, $K", GTM), ("Trust and compliance, $K", TRUST)]
for i, (k, vals) in enumerate(series, start=11):
    ws.cell(i, 1, k)
    for j, v in enumerate(vals):
        c = ws.cell(i, 3 + j, v); c.fill = IN
ws.column_dimensions["A"].width = 44; ws.column_dimensions["B"].width = 12
for j in range(8): ws.column_dimensions[L(3 + j)].width = 15

pl = wb.create_sheet("Projections")
pl["A1"] = "Projected P&L and cash, $K, per half-year"; pl["A1"].font = Font(bold=True, size=14)
for j, (p, m) in enumerate(zip(P, M)):
    c = pl.cell(3, 2 + j, f"{p}\n{m}"); c.font = H; c.fill = HF; c.alignment = Alignment(horizontal="center", wrap_text=True)
pl.cell(3, 1, "").fill = HF
lines = ["Paying clients (end)", "Sovereign contracts (end)", "ARR at period end", "Subscription revenue", "Sovereign revenue",
         "Total revenue", "Cost of revenue", "Gross profit", "Team and operations", "Go-to-market", "Trust and compliance",
         "Operating expenses", "EBITDA", "Equity raised", "Cash at period end"]
for i, n in enumerate(lines): pl.cell(4 + i, 1, n)
for j in range(8):
    col = L(2 + j); ac = L(3 + j); prev = L(1 + j)
    r = lambda n: f"{col}{4 + lines.index(n)}"
    pc = f"Assumptions!{L(2 + j)}11" if j else "0"; ps = f"Assumptions!{L(2 + j)}12" if j else "0"
    f = {
        "Paying clients (end)": f"=Assumptions!{ac}11",
        "Sovereign contracts (end)": f"=Assumptions!{ac}12",
        "ARR at period end": f"=({r('Paying clients (end)')}*Assumptions!$B$4+{r('Sovereign contracts (end)')}*Assumptions!$B$5)*12/1000",
        "Subscription revenue": f"=({pc}+Assumptions!{ac}11)/2*Assumptions!$B$4*6/1000",
        "Sovereign revenue": f"=({ps}+Assumptions!{ac}12)/2*Assumptions!$B$5*6/1000",
        "Total revenue": f"={r('Subscription revenue')}+{r('Sovereign revenue')}",
        "Cost of revenue": f"=-{r('Total revenue')}*Assumptions!$B$6",
        "Gross profit": f"={r('Total revenue')}+{r('Cost of revenue')}",
        "Team and operations": f"=-Assumptions!{ac}13",
        "Go-to-market": f"=-Assumptions!{ac}14",
        "Trust and compliance": f"=-Assumptions!{ac}15",
        "Operating expenses": f"={r('Team and operations')}+{r('Go-to-market')}+{r('Trust and compliance')}",
        "EBITDA": f"={r('Gross profit')}+{r('Operating expenses')}",
        "Equity raised": "=Assumptions!$B$7" if j == 0 else ("=Assumptions!$B$8" if j == SEED_AT else "=0"),
        "Cash at period end": (f"={r('Equity raised')}+{r('EBITDA')}" if j == 0 else f"={prev}{4 + lines.index('Cash at period end')}+{r('Equity raised')}+{r('EBITDA')}"),
    }
    for i, n in enumerate(lines):
        c = pl.cell(4 + i, 2 + j, f[n]); c.number_format = K; c.border = thin
for n in ("Total revenue", "Gross profit", "EBITDA", "Cash at period end"):
    for j in range(9): pl.cell(4 + lines.index(n), 1 + j).font = B
pl.column_dimensions["A"].width = 30
for j in range(8): pl.column_dimensions[L(2 + j)].width = 13
pl.row_dimensions[3].height = 30

an = wb.create_sheet("Annual summary")
an["A1"] = "Annual summary, $K"; an["A1"].font = Font(bold=True, size=14)
for y in range(4):
    c = an.cell(3, 2 + y, f"{2027+y}"); c.font = H; c.fill = HF
an.cell(3, 1).fill = HF
alines = [("Total revenue", "sum"), ("Gross profit", "sum"), ("Operating expenses", "sum"), ("EBITDA", "sum"),
          ("ARR at period end", "end"), ("Paying clients (end)", "end"), ("Cash at period end", "end")]
for i, (n, how) in enumerate(alines):
    an.cell(4 + i, 1, n)
    rr = 4 + lines.index(n)
    for y in range(4):
        a1, a2 = L(2 + 2*y), L(3 + 2*y)
        f = f"=SUM(Projections!{a1}{rr}:{a2}{rr})" if how == "sum" else f"=Projections!{a2}{rr}"
        c = an.cell(4 + i, 2 + y, f); c.number_format = K; c.border = thin
an.column_dimensions["A"].width = 30
for y in range(4): an.column_dimensions[L(2 + y)].width = 14

hi = wb.create_sheet("Historical")
hi["A1"] = "Historical financials: pre-revenue. No Wise Office revenue to date; first pilots started December 2026, commercial terms not yet agreed."; hi["A1"].font = Font(bold=True, size=14)
for j, h in enumerate(["", "FY2024", "FY2025", "FY2026"]):
    c = hi.cell(3, 1 + j, h); c.font = H; c.fill = HF
for i, n in enumerate(["Revenue from Wise Office"]):
    hi.cell(4 + i, 1, n)
    for j in range(3): hi.cell(4 + i, 2 + j, 0)
hi.column_dimensions["A"].width = 32
wb.save(out / "Wise-Office-Financials.xlsx")

# ---------- HTML for the PDF ----------
def k(v, paren=True):
    v = round(v)
    if v < 0 and paren: return f"({abs(v):,})"
    return f"{v:,}"
def mm(v): return f"${v/1000:.1f}M" if abs(v) >= 1000 else f"${round(v)}K"

hrows = ""
def tr(label, key, cls="", fmt=k):
    return f'<tr class="{cls}"><th>{label}</th>' + "".join(f"<td>{fmt(r[key])}</td>" for r in rows) + "</tr>"
neg = lambda key: (lambda r: -r[key])
def trn(label, key, cls=""):
    return f'<tr class="{cls}"><th>{label}</th>' + "".join(f"<td>{k(-r[key])}</td>" for r in rows) + "</tr>"
hrows += tr("Paying clients, end", "c", "sm", lambda v: f"{v:,}")
hrows += tr("Sovereign contracts, end", "s", "sm", lambda v: f"{v:,}")
hrows += tr("ARR, end of period", "arr", "sm")
hrows += tr("Revenue", "rev", "b")
hrows += trn("Cost of revenue", "cogs")
hrows += tr("Gross profit", "gp", "b")
hrows += trn("Team and operations", "team")
hrows += trn("Go-to-market", "gtm")
hrows += trn("Trust and compliance", "trust")
hrows += tr("EBITDA", "ebitda", "b")
hrows += tr("Equity raised", "fund")
hrows += tr("Cash, end of period", "cash", "b")

yrs = "".join(f'<div><span class="k">{2027+i}</span><div class="num">{mm(y["rev"])}</div><span>revenue</span><b>{mm(y["arr"])} ARR at year end</b><b>{y["c"]} clients{", " + str(y["s"]) + " Sovereign" if y["s"] else ""}</b><b class="{"pos" if y["ebitda"]>0 else "neg"}">EBITDA {mm(y["ebitda"]) if y["ebitda"]>0 else "(" + mm(-y["ebitda"]) + ")"}</b></div>' for i, y in enumerate(years))
mx = max(r["arr"] for r in rows)
bars = "".join(f'<div><i style="height:{max(r["arr"]/mx*100,1.2):.1f}%"></i><b>{mm(r["arr"])}</b><span>{m}</span></div>' for r, m in zip(rows, M))
low = min(r["cash"] for r in rows)
pre18 = sum(TEAM[:3]) + sum(GTM[:3]) + sum(TRUST[:3])

html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Wise Office Financials</title>
<style>
@font-face{{font-family:'Inter Tight';font-weight:400 700;src:url(../assets/inter-tight.woff2) format('woff2')}}
@font-face{{font-family:'IBM Plex Sans';font-weight:400 600;src:url(../assets/plex-sans.woff2) format('woff2')}}
@font-face{{font-family:'Plex Mono';font-weight:400;src:url(../assets/plex-mono-400.woff2) format('woff2')}}
@page{{size:297mm 210mm;margin:0}}
:root{{--ink:#0A0D17;--soft:#3A4154;--muted:#6B7388;--line:#DDE1EB;--accent:#3E5BD8;--pos:#178A55;--neg:#B5483C;--bg:#FFFFFF;--tint:#F4F6FB;
--d:"Inter Tight",Arial,sans-serif;--b:"IBM Plex Sans",Arial,sans-serif;--m:"Plex Mono",monospace}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:var(--b);color:var(--ink);background:var(--bg);-webkit-print-color-adjust:exact;print-color-adjust:exact;font-feature-settings:"tnum" 1}}
.pg{{width:297mm;height:210mm;padding:13mm 16mm 10mm;display:flex;flex-direction:column;break-after:page;position:relative;overflow:hidden}}
.pg:last-child{{break-after:auto}}
.hd{{display:flex;justify-content:space-between;align-items:center;font-family:var(--m);font-size:6.8pt;letter-spacing:.2em;text-transform:uppercase;color:var(--muted)}}
.hd .n{{color:var(--accent)}}
.hd img{{height:6mm;filter:invert(1)}}
h1{{font-family:var(--d);font-weight:600;font-size:26pt;letter-spacing:-0.03em;line-height:1.05;margin-top:7mm}}
h1 em{{font-style:normal;color:var(--muted)}}
.lead{{font-size:10pt;color:var(--soft);line-height:1.55;margin-top:3mm;max-width:60em}}
.k{{font-family:var(--m);font-size:6.6pt;letter-spacing:.18em;text-transform:uppercase;color:var(--accent)}}
.num{{font-family:var(--d);font-weight:500;letter-spacing:-0.04em;line-height:1}}
.ft{{margin-top:auto;display:flex;justify-content:space-between;gap:10mm;font-size:6.6pt;color:var(--muted);line-height:1.5;padding-top:3mm}}
.ft .p{{font-family:var(--m);letter-spacing:.18em;white-space:nowrap}}
.yrs{{display:grid;grid-template-columns:repeat(4,1fr);margin-top:8mm;border-top:1px solid var(--ink)}}
.yrs>div{{padding:4mm 6mm 0 0}}
.yrs>div+div{{padding-left:6mm;border-left:1px solid var(--line)}}
.yrs .num{{font-size:30pt;margin-top:3mm}}
.yrs span:not(.k){{display:block;font-size:8.6pt;color:var(--muted);margin-top:1mm}}
.yrs b{{display:block;font-size:9pt;font-weight:500;color:var(--soft);margin-top:1.6mm}}
.yrs b.pos{{color:var(--pos)}} .yrs b.neg{{color:var(--neg)}}
.two{{display:grid;grid-template-columns:1.25fr 1fr;gap:12mm;margin-top:auto}}
.chart{{display:grid;grid-template-columns:repeat(8,1fr);gap:2.4mm;height:44mm;align-items:end;border-bottom:1px solid var(--ink);margin-top:3mm}}
.chart>div{{height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:stretch;text-align:center}}
.chart i{{display:block;background:var(--accent);opacity:.85}}
.chart>div:nth-child(-n+3) i{{background:var(--ink)}}
.chart b{{order:-1;font-size:7pt;font-weight:500;margin-bottom:1mm}}
.cx{{display:grid;grid-template-columns:repeat(8,1fr);gap:2.4mm;font-family:var(--m);font-size:5.8pt;color:var(--muted);text-align:center;margin-top:1.2mm}}
.facts div{{display:grid;grid-template-columns:30mm 1fr;border-top:1px solid var(--line);padding:2.4mm 0;font-size:8.8pt;color:var(--soft);line-height:1.45}}
.facts div b{{font-weight:500;color:var(--ink)}}
table{{width:100%;border-collapse:collapse;margin-top:6mm;font-size:8.6pt}}
thead td,thead th{{font-family:var(--m);font-size:6.4pt;letter-spacing:.12em;text-transform:uppercase;color:#fff;background:var(--ink);padding:2.2mm 2mm;text-align:right;font-weight:400}}
thead th{{text-align:left}}
tbody th{{text-align:left;font-weight:400;color:var(--soft);padding:1.9mm 2mm}}
tbody td{{text-align:right;padding:1.9mm 2mm;color:var(--soft)}}
tbody tr{{border-bottom:1px solid var(--line)}}
tr.b th,tr.b td{{font-weight:600;color:var(--ink)}}
tr.b{{background:var(--tint)}}
tr.sm th,tr.sm td{{color:var(--muted);font-size:8pt}}
.ph{{font-family:var(--m);font-size:6.4pt;letter-spacing:.12em;color:var(--muted);text-transform:uppercase}}
.cols3{{display:grid;grid-template-columns:repeat(3,1fr);gap:9mm;margin-top:7mm}}
.cols3 h3{{font-family:var(--d);font-size:13pt;font-weight:600;margin-top:1.6mm}}
.cols3 ul{{list-style:none;margin-top:3mm}}
.cols3 li{{font-size:8.8pt;color:var(--soft);line-height:1.5;padding:2mm 0;border-top:1px solid var(--line)}}
.cols3 li b{{font-weight:500;color:var(--ink)}}
.hist{{margin-top:6mm;border:1px solid var(--line);border-radius:2mm;padding:4mm 5mm;background:var(--tint)}}
.hist p{{font-size:9pt;color:var(--soft);line-height:1.55;margin-top:1.6mm}}
.hist table{{margin-top:3mm;font-size:8.4pt}}
.hist tbody td{{color:var(--muted)}}
.pg.t tbody th,.pg.t tbody td{{padding:1.35mm 2mm}}
.pg.t table{{margin-top:4mm}}
</style></head><body>

<section class="pg">
  <div class="hd"><span><span class="n">01</span> &nbsp;Financial summary</span><img src="../assets/wisedata-logo.png" alt="Wise Data"></div>
  <h1>Wise Office financials.<br><em>Historical position and four-year projection.</em></h1>
  <p class="lead">Wise Data Pte. Ltd., Singapore. Pre-revenue: the product is built and the first pilots started in December 2026. Projections are the base plan built on the founders' enterprise and government network in Singapore and the region, starting from the pre-seed round and follows the go-to-market plan in our pitch deck. US$, thousands unless stated.</p>
  <div class="yrs">{yrs}</div>
  <div class="two">
    <div><span class="k">ARR at the end of each half-year</span><div class="chart">{bars.replace('<span>','<span style="display:none">')}</div><div class="cx">{"".join(f"<span>{p} {m}</span>" for p, m in zip(P, M))}</div></div>
    <div class="facts">
      <div><b>Funding</b><span>Pre-seed ${PRESEED/1000:.1f}M at start; seed ${SEED/1000:.0f}M planned for January 2028</span></div>
      <div><b>Break-even</b><span>EBITDA positive from {next(p + " " + m for r, p, m in zip(rows, P, M) if r["ebitda"] > 0)}</span></div>
      <div><b>Lowest cash</b><span>${round(low):,}K, never below zero</span></div>
      <div><b>Gross margin</b><span>{round((1-COGS)*100)}%: clients run <span>AI</span> on their own hardware, so no compute on our books</span></div>
    </div>
  </div>
  <div class="ft"><span>Projections are planning targets, not a guaranteed forecast. Revenue assumes an average of ${ARPA:,} a month per client across Team, Business and Enterprise plans, plus Sovereign contracts from ${SOV:,} a month.</span><span class="p">01 / 03</span></div>
</section>

<section class="pg t">
  <div class="hd"><span><span class="n">02</span> &nbsp;Projected P&amp;L and cash</span><span>Wise Office</span></div>
  <h1 style="font-size:22pt">Per half-year, 2027 to 2030.<br><em>US$ thousands.</em></h1>
  <table><thead><tr><th>&nbsp;</th>{"".join(f"<td>{p} {m}</td>" for p, m in zip(P, M))}</tr></thead><tbody>{hrows}</tbody></table>
  <table style="margin-top:6mm;width:62%"><thead><tr><th>Annual summary</th>{"".join(f"<td>{2027+i}</td>" for i in range(4))}</tr></thead><tbody>
  <tr class="b"><th>Revenue</th>{"".join(f"<td>{k(y['rev'])}</td>" for y in years)}</tr>
  <tr><th>Gross profit</th>{"".join(f"<td>{k(y['gp'])}</td>" for y in years)}</tr>
  <tr><th>Operating expenses</th>{"".join(f"<td>{k(-y['opex'])}</td>" for y in years)}</tr>
  <tr class="b"><th>EBITDA</th>{"".join(f"<td>{k(y['ebitda'])}</td>" for y in years)}</tr>
  <tr><th>ARR at year end</th>{"".join(f"<td>{k(y['arr'])}</td>" for y in years)}</tr>
  <tr><th>Cash at year end</th>{"".join(f"<td>{k(y['cash'])}</td>" for y in years)}</tr></tbody></table>
  <div class="ft"><span>Revenue in each period uses the average of opening and closing clients. Cost of revenue at {round(COGS*100)}%: hosting of relays, support and onboarding. The full model with live formulas is in Wise-Office-Financials.xlsx.</span><span class="p">02 / 03</span></div>
</section>

<section class="pg">
  <div class="hd"><span><span class="n">03</span> &nbsp;History and assumptions</span><span>Wise Office</span></div>
  <h1 style="font-size:22pt">Where we start.<br><em>What the plan assumes.</em></h1>
  <div class="hist">
    <span class="k">Historical financials</span>
    <p><b>Pre-revenue.</b> Wise Office has not recognised revenue to date, so there are no historical revenue, margin or growth figures to report. Product development to date was funded internally. In December 2026 the first pilot projects started; their commercial terms are still being agreed and are not included in this plan.</p>
    <table><thead><tr><th>US$ thousands</th><td>FY2024</td><td>FY2025</td><td>FY2026</td></tr></thead>
    <tbody><tr><th>Revenue from Wise Office</th><td>0</td><td>0</td><td>0</td></tr><tr><th>Status</th><td>Development</td><td>Development</td><td>Product ready, pilots from December</td></tr></tbody></table>
  </div>
  <div class="cols3">
    <div><span class="k">Revenue</span><h3>Clients and pricing</h3><ul>
      <li><b>{CLIENTS_END[1]} clients</b> by end of 2027, {CLIENTS_END[3]} by end of 2028, {CLIENTS_END[5]} by end of 2029, {CLIENTS_END[7]} by end of 2030. December 2026 pilots convert in Q1 2027</li>
      <li><b>${ARPA:,} a month</b> average across Team $990, Business $2,900 and Enterprise $9,900</li>
      <li><b>Sovereign:</b> first contract in H2 2027, {SOV_END[3]} by end of 2028, {SOV_END[7]} by end of 2030, at ${SOV:,} a month</li></ul></div>
    <div><span class="k">Costs</span><h3>Use of funds</h3><ul>
      <li><b>2027, ${(sum(TEAM[:2])+sum(GTM[:2])+sum(TRUST[:2]))/1000:.2f}M:</b> funded by the pre-seed round and first revenue; go-to-market is the largest line</li>
      <li><b>Trust and compliance:</b> cryptography audit, penetration tests, Cyber Trust, ISO 27001, SOC 2</li>
      <li><b>No R&amp;D build cost</b> for the core product; engineering spend is integrations and support</li></ul></div>
    <div><span class="k">Markets</span><h3>Expansion</h3><ul>
      <li><b>Singapore</b> first, then Indonesia and Malaysia from 2028</li>
      <li><b>Qatar and the GCC</b> for Sovereign deployments with a local entity and team</li>
      <li><b>Seed round</b> in January 2028 funds the regional build-out</li></ul></div>
  </div>
  <div class="ft"><span>Prepared December 2026. Contact: be@wisedata.sg</span><span class="p">03 / 03</span></div>
</section>
</body></html>"""
(out / "financials.html").write_text(html)
