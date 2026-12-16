"""Builds the Wise Data pre-seed investor shortlist (xlsx + md).

Data checked against public sources on 14 Dec 2026. Emails are listed only
where an official or press source publishes them; everything else is a
website, application form or warm-intro route.
"""
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter

COLS = ["#", "Tier", "Investor", "Type", "Base", "Stage and cheque",
        "Why it fits Wise Data", "Website", "Contact route", "Next step"]

# tier: 1 = approach now, 2 = approach in parallel, 3 = later or strategic
ROWS = [
    # ---------------- SINGAPORE ----------------
    (1, "SGInnovate", "Government-linked deep tech VC", "Singapore",
     "Pre-seed to Series A, co-invests",
     "Co-led pQCee's US$3.9M post-quantum seed (Jul 2026). Invests in deep tech, cybersecurity and AI from Singapore. Can unlock SEEDS Capital co-investment.",
     "sginnovate.com", "investmentsadmin@sginnovate.com (published co-investment contact); website form",
     "Email deck plus Security Review offer under NDA; ask for a deep tech investment partner call."),
    (1, "Lotus One Investment", "Family office (Lotus Singapore, Khetan Group)", "Singapore",
     "Seed, co-lead tickets",
     "Co-led pQCee's post-quantum seed; has a S$20M co-investment framework with NUS Enterprise. Already understands the PQC thesis.",
     "Website not verified", "Warm intro via NUS Enterprise or pQCee founders; LinkedIn",
     "Ask NUS Enterprise or an Antler mentor for an intro."),
    (1, "Wavemaker Partners", "VC (enterprise and deep tech)", "Singapore",
     "Seed, typically US$0.5-2M",
     "Co-investor in pQCee. Long-running enterprise B2B seed investor in Southeast Asia.",
     "wavemaker.vc", "Pitch form on website; warm intro preferred",
     "Submit deck via website; follow up with a partner on LinkedIn."),
    (1, "Singtel Innov8", "Corporate VC (Singtel)", "Singapore",
     "Seed to Series B, about US$1-5M",
     "Strategic: telco CVC with a cybersecurity focus. Singtel can be a channel to enterprise and government clients.",
     "innov8.singtel.com", "Website contact form; warm intro",
     "Position as strategic investor plus pilot inside Singtel or its enterprise clients."),
    (1, "Cocoon Capital", "VC (deep tech, enterprise)", "Singapore",
     "Pre-seed and seed, US$0.5-1.5M",
     "Invests at exactly this stage and ticket size in enterprise and deep tech. Can lead a US$1.0M round.",
     "cocooncap.com", "Pitch form on website (no public email found)",
     "Submit deck via website; request a call with the partner team."),
    (1, "SEEDS Capital", "Government co-investor (Enterprise Singapore)", "Singapore",
     "Co-invests 1:1 with partners; deep tech up to S$12M",
     "Matches private money in deep tech. Startup SG Equity was topped up by S$1B in Budget 2026. Does not invest without a partner VC.",
     "enterprisesg.gov.sg (SEEDS Capital)", "Through a co-investment partner (e.g. SGInnovate, Cocoon Capital)",
     "Ask the lead VC to bring SEEDS Capital in as co-investor."),
    (2, "ICE71", "Cybersecurity accelerator (Singtel and NUS)", "Singapore",
     "Accelerator programme; investor network",
     "The only cybersecurity-specific accelerator in Singapore. Connects to Singtel Innov8, CSA and enterprise buyers.",
     "ice71.sg", "Application on website (2026-27 intake not yet confirmed)",
     "Check the next intake; use as a route to Innov8 and CSA."),
    (2, "Peak XV Surge", "VC accelerator (Peak XV Partners)", "Singapore / India",
     "Pre-seed and seed, up to US$5M",
     "Large brand for a first round; rolling applications for Southeast Asia and India.",
     "surge.peakxv.com", "Online application (rolling)",
     "Apply online with the 10-slide deck."),
    (2, "Monk's Hill Ventures", "VC (Southeast Asia, B2B tech)", "Singapore",
     "Seed to Series A",
     "B2B and enterprise software focus in Southeast Asia; listed among active 2026 early-stage investors.",
     "monkshill.com", "Website form; warm intro",
     "Warm intro through Antler or a portfolio founder."),
    (2, "SUTD Venture Holdings", "University venture arm", "Singapore",
     "Seed",
     "Co-investor in pQCee's post-quantum seed; interested in deep tech with a Singapore base.",
     "Via sutd.edu.sg", "Warm intro; LinkedIn",
     "Approach after a lead is in place."),
    (2, "In Group Holdings and Apsara Investments", "Private investors", "Singapore",
     "Seed, follow-on tickets",
     "Both took part in pQCee's US$3.9M post-quantum seed in July 2026.",
     "Websites not verified", "Warm intro only",
     "Ask SGInnovate or Lotus One for an intro once in talks."),
    (2, "BANSEA", "Angel network", "Singapore",
     "S$100K to S$1M from angels",
     "Business Angel Network of Southeast Asia; can fill the round with experienced angels.",
     "bansea.org", "Online submission: bansea.org/submit-your-startup",
     "Submit for the next pitch session."),
    (2, "AngelCentral", "Angel network", "Singapore",
     "Angel syndicates",
     "Singapore angel platform with deal syndication; good for the last US$200-300K of the round.",
     "angelcentral.co", "Online application on website",
     "Apply after a lead investor commits."),
    (2, "Iterative", "VC (accelerator wound down Nov 2026)", "Singapore",
     "Pre-seed, US$150-500K",
     "Still writes pre-seed cheques in Southeast Asia, though the batch programme has ended.",
     "iterative.vc", "Website; warm intro",
     "Send deck as a co-investor ask."),
    (2, "East Ventures", "VC (Southeast Asia)", "Singapore / Jakarta",
     "Seed to growth",
     "Active seed investor with an Indonesia route to enterprise and government clients.",
     "east.vc", "Website form; warm intro",
     "Warm intro; lead with the regional government pipeline."),
    (3, "deepq ventures", "Family office (self-described)", "Singapore",
     "US$0.5-5M (stated)",
     "States focus on AI infrastructure, cybersecurity and agentic AI. Not independently verified.",
     "Not verified", "LinkedIn",
     "Verify identity and track record before sharing materials."),
    (3, "Kamet Capital", "Multi-family office", "Singapore",
     "Later stage, led an AI Series A",
     "Active in AI; better fit for the next round.",
     "Not verified", "LinkedIn; warm intro",
     "Build the relationship now for the Series A."),
    (3, "Other AI-active family offices: Kwee Investment, Tsao Family Office, Steff Capital, Raffles Family Office, Aglaia Family Office",
     "Family offices", "Singapore",
     "Varies",
     "Named in 2026 press as active in AI. Mandates and cheques not confirmed.",
     "Not verified", "Warm intro only (family offices rarely take cold decks)",
     "Use bank, law-firm or Antler network intros."),
    (3, "SG Growth Capital", "Government-linked growth investor", "Singapore",
     "Growth, venture debt",
     "Too late-stage for pre-seed; relevant after first paid rollouts.",
     "sggc.sg", "infohq@sggc.sg (published)",
     "Keep for the Series A or venture debt."),
    # ---------------- UAE ----------------
    (1, "Hub71 (Abu Dhabi)", "Government tech ecosystem", "Abu Dhabi",
     "Incentive up to AED250K in-kind plus AED250K cash via SAFE",
     "Gives access to Mubadala, ADQ and government buyers; cohorts open twice a year. Cohort 19 took 40 startups.",
     "hub71.com", "Online application; late entries roll to the next cohort",
     "Apply to the next cohort; use it for the UAE government channel."),
    (1, "CyberE71 (UAE Cyber Security Council)", "Government cybersecurity incubator", "Abu Dhabi / UAE",
     "Investment pillar launched May 2026",
     "Built for cybersecurity startups, backed by the national Cyber Security Council. Direct route to UAE government cyber buyers.",
     "Via the UAE Cyber Security Council", "Programme application (verify current call)",
     "Apply; position Wise Office as sovereign on-prem AI with post-quantum security."),
    (1, "Shorooq Partners", "VC (MENA, deep tech)", "Abu Dhabi",
     "Pre-seed and seed, US$100K-5M",
     "Invests at pre-seed in deep tech and B2B; can lead.",
     "shorooq.com", "Website form; warm intro",
     "Send deck via website and ask for a partner intro."),
    (1, "BECO Capital", "VC", "Dubai",
     "Seed and Series A, US$0.5-5M",
     "One of the largest early-stage funds in the region; closed US$370M across two funds in 2025.",
     "becocapital.com", "Website; deck submissions via OpenVC; warm intro preferred",
     "Warm intro; lead with the government pipeline and DGX Spark economics."),
    (1, "COTU Ventures", "VC (pre-seed and seed)", "Dubai",
     "US$0.5-2M from a US$54M fund",
     "Fund built for exactly this stage and cheque size.",
     "Website not verified", "LinkedIn; warm intro",
     "Find the partner on LinkedIn and send a short intro with the deck."),
    (2, "Global Ventures", "VC (MENA early stage)", "Dubai",
     "US$0.5-3M",
     "Early-stage generalist with B2B portfolio; accepts decks via OpenVC.",
     "global.vc", "Website; OpenVC deck submission",
     "Submit via OpenVC; follow up on LinkedIn."),
    (2, "Nuwa Capital", "VC (GCC)", "Dubai",
     "Seed and Series A",
     "Invests in SaaS, fintech and AI in the GCC; co-led a US$2M pre-seed in Sept 2026.",
     "nuwacapital.io", "Website; warm intro",
     "Send deck as a co-investor ask."),
    (2, "Flat6Labs Ignite (with DisruptAD / ADQ)", "Seed programme", "Abu Dhabi",
     "Up to US$150K seed plus US$200-500K follow-on",
     "Seed programme backed by ADQ's DisruptAD; cohorts every six months.",
     "flat6labs.com", "Online application per cycle",
     "Apply if Wise Data opens a UAE entity."),
    (2, "Dubai Angel Investors", "Angel network", "Dubai",
     "Angel tickets",
     "Pitch nights; a member of the investment committee sponsors the startup.",
     "Website not verified", "Sponsorship by a member; pitch events",
     "Get a member sponsor through the Dubai network."),
    (2, "MEVP", "VC (MENA)", "Dubai / Beirut",
     "Seed to growth",
     "Long-running MENA tech investor with B2B software in portfolio.",
     "mevp.com", "Website; warm intro",
     "Warm intro."),
    (3, "e& capital", "Corporate VC (e& group)", "Abu Dhabi",
     "Series A and later; US$250M fund",
     "Strategic: invests in cybersecurity; e& can resell to enterprise and government. Too early for pre-seed.",
     "Via eand.com", "Warm intro",
     "Build the relationship now; target for Series A."),
    (3, "Dubai Future District Fund", "Government fund of funds plus direct", "Dubai",
     "Mostly funds; few direct, later-stage deals",
     "Backed 19 startups and 11 funds by 2025, mostly later stages. Better as a Series A investor.",
     "dfdf.vc", "No public startup form found",
     "Approach at Series A."),
    (3, "CPX", "Strategic partner (Abu Dhabi cybersecurity)", "Abu Dhabi",
     "Not an investor",
     "National cybersecurity champion; possible distribution and integration partner in the UAE.",
     "cpx.net", "Partnerships via website",
     "Approach as a channel partner, not for equity."),
    (3, "VentureSouq", "VC (fintech focus)", "Dubai",
     "Seed",
     "Fintech focus; fit only for the bank and finance use case.",
     "venturesouq.com", "Website",
     "Low priority."),
]

NON_DILUTIVE = [
    ("CSA CyberCall 2026", "Singapore", "Grant, up to S$1M over 24 months (CCDF)",
     "CSA funds AI-security and quantum-risk projects; 13 companies shared S$5.6M in the last round.",
     "csa.gov.sg"),
    ("Antler", "Singapore", "Pre-seed (application in progress)",
     "Already in process.", "antler.co"),
    ("Dubai AI Campus (DIFC Innovation Hub)", "Dubai", "Subsidised AI licence and office",
     "Landing base for a UAE entity; not an investor.", "difc.ae"),
]

SG_TIER_ORDER = ROWS


def write_xlsx(path):
    wb = Workbook()
    ws = wb.active
    ws.title = "Investors"
    ws.append(COLS)
    for i, r in enumerate(ROWS, 1):
        ws.append([i, r[0], *r[1:]])
    widths = [4, 6, 34, 26, 16, 28, 60, 26, 40, 44]
    for c, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(c)].width = w
    hdr = PatternFill("solid", fgColor="1F2430")
    for cell in ws[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = hdr
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    for row in ws.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
    ws.freeze_panes = "C2"
    ws.auto_filter.ref = ws.dimensions

    ws2 = wb.create_sheet("Non-dilutive and other")
    ws2.append(["Programme", "Base", "What", "Why", "Website"])
    for r in NON_DILUTIVE:
        ws2.append(list(r))
    for c, w in enumerate([34, 12, 34, 60, 22], 1):
        ws2.column_dimensions[get_column_letter(c)].width = w
    for cell in ws2[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = hdr
    for row in ws2.iter_rows(min_row=2):
        for cell in row:
            cell.alignment = Alignment(vertical="top", wrap_text=True)
    wb.save(path)


def md_table(rows, start):
    out = ["| # | Investor | Type, cheque | Why it fits | Website and contact |",
           "|---|---|---|---|---|"]
    for n, r in enumerate(rows, start):
        tier, name, typ, base, cheque, why, site, contact, _ = r
        out.append(f"| {n} | **{name}**<br>{base} | {typ}. {cheque} | {why} | {site}<br>{contact} |")
    return "\n".join(out)


def write_md(path):
    sg = [r for r in ROWS if "Abu Dhabi" not in r[3] and "Dubai" not in r[3]]
    uae = [r for r in ROWS if r not in sg]
    parts = [
        "# Wise Data pre-seed investor shortlist",
        "",
        "Singapore and UAE. US$1.0M pre-seed round. Checked against public sources on 14 December 2026.",
        "",
        "Tier 1 means approach now, tier 2 means approach in parallel, tier 3 means build the relationship for the next round. "
        "Emails appear only where an official or press source publishes them. Everything else goes through a website form, an online application or a warm intro. "
        "Entries marked \"not verified\" need a check before any materials are shared.",
        "",
        "## Recommended lead structure",
        "",
        "1. **Lead (US$400-600K):** SGInnovate, Cocoon Capital or Lotus One. SGInnovate and Lotus One co-led pQCee's post-quantum seed in July 2026, so they already hold the thesis.",
        "2. **Co-investor (match):** SEEDS Capital, through the lead VC.",
        "3. **Strategic:** Singtel Innov8 in Singapore; Hub71 or CyberE71 in the UAE for the government channel.",
        "4. **Fill:** BANSEA, AngelCentral or Dubai Angel Investors for the last US$100-300K.",
        "",
        "**Caveats.** pQCee is an adjacent post-quantum company, so its investors may see a conflict; disclose the overlap early. "
        "Gulf funds usually expect a warm intro and often a local entity (DIFC, ADGM or Hub71). "
        "Cheque sizes come from fund statements and press; confirm them on the first call. Share the Security Review only under NDA.",
        "",
    ]
    for title, rows, start in (("Singapore", sg, 1), ("UAE: Dubai and Abu Dhabi", uae, len(sg) + 1)):
        for tier in (1, 2, 3):
            tr = [r for r in rows if r[0] == tier]
            if not tr:
                continue
            label = {1: "tier 1, approach now", 2: "tier 2, in parallel", 3: "tier 3, next round or strategic"}[tier]
            parts += [f"## {title}, {label}", "", md_table(tr, start), ""]
            start += len(tr)
    parts += ["## Non-dilutive and supporting programmes", "",
              "| Programme | What | Why | Website |", "|---|---|---|---|"]
    for name, base, what, why, site in NON_DILUTIVE:
        parts.append(f"| **{name}**<br>{base} | {what} | {why} | {site} |")
    parts.append("")
    open(path, "w").write("\n".join(parts))


if __name__ == "__main__":
    import sys
    base = sys.argv[1] if len(sys.argv) > 1 else "."
    write_xlsx(f"{base}/WiseData-PreSeed-Investors.xlsx")
    write_md(f"{base}/WiseData-PreSeed-Investors.md")
