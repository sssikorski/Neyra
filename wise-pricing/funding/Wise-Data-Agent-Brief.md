# Wise Data / Wise Office: outreach and application brief

Version: 11 December 2026. Owner: Wise Data founders. Contact for all outreach: be@wisedata.sg

This is the single source of truth for agents who write to funds, accelerators, government agencies and partners, and who fill in application forms on behalf of Wise Data. Use the wording here. If a question is not covered, or an item is marked **[CONFIRM]**, do not guess: leave the field for the founders and list it in your hand-back.

---

## 0. Rules for agents (read first)

1. **Never invent facts.** No customer names, revenue, LOIs, user counts, awards, partnerships, certifications or funding that are not in this document.
2. **Be honest about stage.** Wise Office is pre-revenue. The product is built. The first pilots started in December 2026 and their commercial terms are not agreed yet. Never call pilots "paying customers" or "contracts".
3. **Projections are plans, not facts.** Always label them "plan" or "target" (section 9).
4. **Do not claim certifications we do not hold.** Pentests, Cyber Trust and ISO 27001 are planned, not done (section 10). Do not mention a cryptography audit or SOC 2: they are not in the plan.
5. **Respect competitors.** Name them only where a form asks; never disparage them; no logos.
6. **Formatting:** no "·" dot separators in lists; write "AI" (not "Ai"); use US$ unless a form asks for another currency.
7. **Ghostdrive / GhostDrive:** do not mention it in customer-facing material. In investor or grant forms that ask about IP origin or prior work, you may say the core engine was created by our co-founder Roman Tykhovskyy; name GhostDrive only if the founders approve for that application **[CONFIRM per application]**.
8. **Technology claims:** only those in section 4. Do not claim blockchain or testnet components as production features. Do not mention Hyperledger Besu (not confirmed).
9. **Personal data:** do not share founders' personal emails, phone numbers, ID numbers or addresses. Use be@wisedata.sg.
10. **Before sending anything that commits the company** (signing, paying fees, agreeing terms, booking meetings with fixed dates) ask the founders.
11. **Keep a log** of every submission: program, date, URL, what was sent, login used, next step (use `application-tracker.csv`).

---

## 1. Company facts

| Field | Value |
|---|---|
| Legal name | WISE DATA PTE. LTD. |
| Country of incorporation | Singapore |
| UEN / registration number | 202317584K |
| Date of incorporation | 7 May 2023 |
| Company type and status | Exempt private company limited by shares; live company |
| Primary activity (SSIC) | 63119, data analytics, processing and related activities n.e.c. |
| Paid-up capital | S$1,000 (1,000 ordinary shares), per the ACRA profile of 7 May 2023 **[CONFIRM current]** |
| Singapore-resident director | Yes: a Singapore citizen director has been in place since incorporation |
| Registered address | 883 North Bridge Road, #17-05, Southbank, Singapore 198785 |
| Websites | wisedata.sg, wiseoffice.ai |
| Contact | be@wisedata.sg |
| Product | Wise Office |
| Stage | Pre-revenue; product built; first pilots from December 2026 |
| Business model | B2B SaaS, company-wide subscription; Sovereign deployments for B2G and regulated enterprises |
| Founders | 3 (section 7) |
| Shareholding | **Do not state shareholders, directors or ownership percentages in any outreach.** ACRA profile dated 30 March 2026: the three founders are the shareholders, and a Singapore citizen holds 30%, which meets the 30% local-shareholding rule of Startup SG Tech, EDGE and Enterprise Singapore funding for Eurostars. Confirm nothing has changed before each application |
| Technical employees | **[CONFIRM number]** engineers, led by the technical co-founder |
| External funding raised to date | None known; development funded internally **[CONFIRM]** |
| Raising now | Pre-seed. Financial model assumes US$1.5M **[CONFIRM amount]** |

---

## 2. One-liners and pitches (copy as needed)

**Tagline:** The sovereign AI office. Post-quantum secure.

**One sentence (≈150 characters):**
Wise Office is a private AI workspace where companies work, communicate and run AI on their own hardware, with keys that never leave their devices.

**Two sentences:**
Wise Office gives companies one encrypted environment for files, documents, signatures, messaging, calls and passwords, plus private AI that runs on their own hardware and AI agents that act only with human approval. Even if servers are breached, attackers get only ciphertext, and not even we can read client data.

**Short paragraph (≈600 characters):**
Every company wants AI, but none can afford the leak. Wise Office is a sovereign AI office: an encrypted workspace (Drive, Docs, Sign, Messenger, Meet, Pass), private AI that runs on the client's own hardware, and governed AI agent workflows for legal, finance and operations that wait for a person to approve every sensitive action. Encryption happens on the device, keys stay with the client, and the platform uses post-quantum cryptography built only on published NIST standards. One company-wide price replaces a patchwork of SaaS tools and public AI.

**Under 999 characters (used for Invest Qatar):**
Wise Data is a Singapore tech company. Our product, Wise Office, is a sovereign AI office: an encrypted workspace with private AI that runs on the client's own hardware and AI agents that act only with human approval. Keys never leave the client's devices, and the platform is post-quantum secure, built on published NIST standards. The product is built and our first pilots started in December 2026. Qatar is the natural base for our Sovereign offering: government, banks and energy companies need AI but must keep sensitive data in-country and under their own control. We would value guidance on the best setup path (QSTP or QFC), introductions to pilot partners in the public and financial sectors, and information on funding and residency programmes. Our co-founders bring 25+ years in cybersecurity, regional go-to-market experience and a regulatory background (former advisor to the Monetary Authority of Singapore). Deck and financials: be@wisedata.sg

---

## 3. Problem, solution, product

**Problem**
- Companies want AI, but using it means sending contracts, financials and strategy to public models and a patchwork of SaaS tools.
- Three risks security teams cannot close today:
  1. Data leaves: sensitive work flows into public AI (59% of organisations plan to raise GenAI-protection spending in 2026; ETR, State of Security 2026).
  2. Agents act: agents are being connected to workflows and data, yet few organisations run agent-specific security controls in production (3%; ETR 2026).
  3. Encryption expires: NIST deprecates RSA and ECC after 2030 and disallows them after 2035 (NIST IR 8547). Data stolen today can be decrypted later ("harvest now, decrypt later").
- One breach is enough: in 2026 a ransomware attack hit a cloud region serving 495 firms in Japan, 81.3M email addresses leaked from a mail provider's clients, and two vendors lost their customers' cloud keys. Each provider held what the attacker needed. (IDC Frontier Oct 2026; PayCloud 6 Nov 2026; Radware 24 Nov 2026; easyDNS 27 Nov 2026.)

**Solution: three layers on one encrypted foundation**

| Layer | Products | Status |
|---|---|---|
| Workspace | Drive (encrypted files), Docs (Word, Excel, PDF), Sign (verifiable signatures), Messenger (post-quantum chat), Meet (encrypted calls), Pass (passwords, passkeys) | Ready today |
| Private AI | OnWise AI (assistant on local hardware), Wise City (permissioned company knowledge) | Ready today |
| Agent workflows | Legal (review, redline, summarise), Finance (reconcile, flag, report), Operations (route, schedule, follow up); every payment, new recipient or deletion waits for human approval; one kill switch halts every agent | Human-approved workflows |
| Foundation: Wise Data | On-device encryption, hybrid post-quantum key exchange, keys only the client holds | |
| Infrastructure | Standard: NVIDIA DGX Spark (128 GB, US$6,950 list price from October 2026; 64 GB model from US$4,999), supplied and installed with Eprom Data Systems Pte. Ltd. Alternatives: Mac mini, GPU servers or a dedicated node | |

**Not a chatbot.** AI prepares contracts, reconciliations and reports; a person approves sensitive actions.

---

## 4. Technology (approved claims)

- Files, mail, notes and passwords are sealed on the user's device before they move. Keys never leave the client.
- We hold no keys, no account database and no admin access. Not even Wise Data can read client data.
- If servers are breached, attackers get ciphertext and minimal metadata (size class and traffic metadata, which we disclose).
- Cryptography, all published standards, nothing proprietary:
  - AES-256-GCM (FIPS 197, SP 800-38D) for content, one key per file
  - SHA-256 (FIPS 180-4) for block addresses and integrity; HKDF/HMAC for key derivation
  - X-Wing hybrid X25519 + ML-KEM-768 (FIPS 203) for mail, invitations and shared keys; post-quantum by default
  - Ed25519 + ML-DSA-65 (FIPS 204) hybrid signatures on origin records (released 10 December 2026)
  - Passkey (WebAuthn PRF) or 24-word recovery phrase (BIP-39, 256-bit)
- Hybrid design: an attacker must break both the classical and the post-quantum lock.
- Calls: end-to-end encryption is the only mode.
- Private AI runs on the client's hardware by default; nothing reaches an outside AI without explicit approval.
- Open to inspection: published protocol, test vectors, threat model available for technical due diligence.
- **Built in-house.** The encryption engine, protocol and product were built by our team, led by co-founder Roman Tykhovskyy. **[CONFIRM IP ownership/licence structure before any application that asks: who owns the IP, Wise Data or another entity?]**
- Upgrades on the roadmap (do not present as done): post-quantum device linking (ML-KEM), hybrid Noise transport.

---

## 5. Customers and use cases

Target customers: regulated mid-market companies with 20–500 employees, then enterprises and government.

| Segment | Use | Example plan (illustrative) |
|---|---|---|
| Law firms | NDA review, redlines, case summaries approved by a lawyer; privileged files never reach a public model | Business, 40 people, $2,900/month |
| Family offices and wealth managers | Portfolio reports, investor letters, KYC packs from own records; holdings stay under the office's keys | Team, 20 people, $990/month |
| Corporate finance | Governed workflow reconciles invoices, flags anomalies, drafts board memos; every payment waits for approval | Enterprise, 300 people, $9,900/month |
| Healthcare groups | Search records, referrals, encrypted chat; patient data on own hardware under PDPA | Business, 80 people, $2,900/month |
| Government, banks, energy (Sovereign) | Isolated deployment, in-country, client-held keys | Sovereign from $40,000/month |

**Traction (honest version):** pre-revenue; first pilot projects started December 2026; commercial terms not yet agreed. Number of pilots **[CONFIRM]**. LOIs **[none known; add if obtained]**.

---

## 6. Pricing and business model

- One monthly price per company, not per user. Every product and every agent workflow included. No add-ons, no token bills. Billed annually, US$.
  - Team: $990/month, up to 25 people
  - Business: $2,900/month, up to 100 people
  - Enterprise: $9,900/month, up to 500 people
  - Sovereign: from $40,000/month, isolated deployment for banks, government and large groups
- Land and expand: free sandbox, then one department, then company-wide, then Sovereign.
- No compute on our books: AI runs on the client's hardware, so gross margin stays high (model: 85%).
- Easy to justify: a 50-person company pays up to 56% less than for eight separate subscriptions ($6,628/month at public US list prices vs $2,900, December 2026).
- Model type for forms: B2B SaaS subscription; B2G and enterprise Sovereign contracts.

---

## 7. Team

Roman Tykhovskyy is the founder and CTO; Dmytro Kolomiitsev (CEO) and Ng Soo Yong (CFO) are co-founders. Do not list other companies they run, except where an application explicitly asks for founders' full professional history **[ask founders]**.

**Roman Tykhovskyy, Founder and CTO**
Roman has spent more than 25 years building systems that must stay secure under attack, from cybersecurity and cloud to distributed networks and AI agents. He designed the architecture of Wise Office from first principles: keys never leave the user and no server has to be trusted. A background in UX is why it stays simple to use.
- 25+ years in cybersecurity, AI and distributed systems
- Founded and built encrypted storage and privacy-first infrastructure
- Architect of the Wise Office encryption engine
- Owns architecture, cryptography, security roadmap, audits, signed builds and integrations

**Dmytro Kolomiitsev, Co-founder and CEO**
Dmytro turns emerging technology into working businesses. He has built companies across AI, data, fintech and investment infrastructure, taking products from idea to market and bringing in partners and capital. He has already launched a venture in Indonesia, the market Wise Office enters next.
- Company building and product commercialisation
- Go-to-market and strategic partnerships across Asia
- Owns go-to-market, pilots, partnerships, regional launches and investor relations
- Name as on the ACRA register: Dmytro Kolomiitsev

**Ng Soo Yong, Co-founder and CFO**
Soo Yong has spent more than 15 years in strategic management, regulation, risk and business development across energy, infrastructure, fintech and asset management in Asia. He founded an electricity retail company and sold it in 2017, and was appointed advisor to the Monetary Authority of Singapore in 2021.
- Advisor to the Monetary Authority of Singapore (2021)
- Founder with an exit in electricity retail (2017)
- MBA, University of Chicago Booth; Bachelor of Economics, National University of Singapore
- Fluent in Mandarin
- Owns regulated and financial-sector clients, MAS engagement and the compliance programme

**Team facts for forms:** a founder and two co-founders; engineering is led by the CTO with 369 AI agents; working together for the company has existed since May 2023 and the founders' working history together is **[CONFIRM years]**; all committed full-time for at least two years after funding **[CONFIRM for each founder]**; founder residency for relocation programmes (Qatar, UAE) **[CONFIRM who, if anyone, would relocate]**.

---

## 8. Market

- Asia/Pacific AI and GenAI spending: $555B by 2030, up from $121.5B in 2025 (IDC, September 2026).
- Post-quantum cryptography market: $2.84B by 2030, growing about 46% a year (MarketsandMarkets, 2025–2030).
- Singapore: 371K enterprises (Singapore Department of Statistics, 2025), our beachhead.
- Sequence: Singapore first; Indonesia and Malaysia from 2028; Qatar and the GCC for Sovereign deployments.
- SAM wording for forms: regulated mid-market companies (20–500 employees) in Singapore, Indonesia and Malaysia, in law, wealth management, finance and healthcare, plus government, banks and energy for Sovereign. Bottom-up SAM in US$ **[not yet calculated]**.

---

## 9. Financial plan (base plan, labelled as targets)

Source files: `wise-pricing/financials/Wise-Office-Financials.pdf` and `.xlsx`.

| | 2027 | 2028 | 2029 | 2030 |
|---|---|---|---|---|
| Paying clients, year end | 100 (+1 Sovereign) | 280 (+3) | 550 (+6) | 900 (+10) |
| Revenue | $2.2M | $9.8M | $21.6M | $38.5M |
| ARR, year end | $5.3M | $14.9M | $29.3M | $48.0M |
| EBITDA | ($0.4M) | $2.6M | $7.7M | $16.7M |

- Assumptions: average $4,000/month per client across Team, Business and Enterprise; Sovereign $40,000/month; cost of revenue 15%.
- December 2026 pilots expected to convert in Q1 2027; 35 clients by mid-2027, 100 by end of 2027.
- End-of-2027 targets: 100 paying clients, $440K MRR ($5.3M ARR).
- EBITDA positive from H2 2027 in the plan; lowest cash $1.06M.
- Funding in the plan: pre-seed $1.5M (early 2027), seed $4M (January 2028) for regional expansion **[CONFIRM amounts]**.
- Historical: pre-revenue, FY2024–FY2026 Wise Office revenue = 0. Product development funded internally.
- Monthly revenue growth (MoM): not applicable yet.
- The plan relies on the founders' enterprise and government network. If asked how 100 clients in year one is achievable: pilots in December 2026, founder-led sales into the founders' networks in Singapore and the region, land-and-expand from one department, partner channel. Strongest evidence would be LOIs **[none yet; add when obtained]**.

**Use of funds (pre-seed):**
- 50% go-to-market: pilots and commercial launch in Singapore, then Indonesia and Malaysia. Milestone: 100 paying clients and $440K MRR by end of 2027.
- 25% trust and compliance: penetration tests, signed builds, Cyber Trust mark and ISO 27001. Milestone: Cyber Trust mark and first test report by month 6.
- 25% team and operations: customer success, integration engineers, legal and finance. Milestone: delivery teams for three markets.
- No spend on building the core product from scratch; engineering spend is integrations and support.

---

## 10. Trust and compliance roadmap (planned, not done)

- Why this list: Wise Office runs on the client’s premises and Wise Data holds no client data or keys, so cloud certifications (SOC 2, MTCS) and a separate cryptography audit are not needed. Clients rely on tested software and a secure release chain. Details: antler/WiseData-Compliance-Plan.md.
- Months 0–9 (funded by this round): penetration testing (CREST-accredited) and public bug bounty; secure release chain (HSM code signing, reproducible builds, SBOM); regulatory baseline (PDPA programme, Singapore export-control classification for encryption, MAS TRM due-diligence pack); CSA Cyber Trust mark (SS 712).
- Months 9–18 and beyond: ISO/IEC 27001; alignment with IMDA’s Model AI Governance Framework for Agentic AI and AI Verify testing; encryption export permits and data protection as Indonesia and Malaysia open; Common Criteria (CSA SCCS) only when a government tender requires it.
- Plus: legal opinions on electronic signatures (Singapore Electronic Transactions Act), cyber and professional indemnity insurance.
- Available now for due diligence: security review document, threat model, protocol specification **[CONFIRM what may be shared under NDA]**.

---

## 11. Competition, USP and SWOT

**Positioning:** others solve one piece; we combine four in one product for one company-wide price:
1. A complete encrypted workspace
2. Private AI on the client's hardware
3. Agent workflows that execute, under human approval
4. Post-quantum protection built in

Phrase it as: "No other platform we know of combines all four." Do not write "the only one in the world".

**Competitor categories (with links when a form requires them):**
- Productivity suites with AI: Microsoft 365 Copilot (microsoft.com/microsoft-365/copilot), Google Workspace with Gemini (workspace.google.com)
- Encrypted suites: Proton for Business (proton.me/business)
- Enterprise AI and agent platforms: Writer (writer.com), Glean (glean.com)
- Public AI platforms: ChatGPT, Claude
- Future: large suites adding client-side encryption and on-device AI.

**USP:** privacy is the architecture, not a setting. Keys never leave the client, AI runs on the client's hardware, and one company-wide price covers everything.

**SWOT**
- Strengths: working product built in-house; published NIST standards only, fully auditable; no compute costs; founders with 25+ years in cybersecurity plus regulatory (former MAS advisor) and Asian go-to-market experience.
- Weaknesses: early commercial stage; audits and certifications still ahead; small team.
- Opportunities: NIST deadline for RSA/ECC after 2030; companies want AI but cannot send data to public models; data-sovereignty laws across Asia and the Gulf; banks and governments need isolated deployments.
- Threats: large suites adding client-side encryption and on-device AI; long enterprise sales cycles; certification costs.

---

## 12. Answer bank for common form questions

**Do you have a working prototype or MVP? When was it launched?**
Yes. Wise Office is a working product: encrypted Drive, Docs, Sign, Messenger, Meet and Pass, plus private AI on the client's own hardware. The core encryption engine has been in production releases since **[CONFIRM year]**; the latest release (10 December 2026) added hybrid post-quantum signatures. First enterprise pilots started in December 2026.

**How long have you been working on the solution?**
Wise Data was incorporated in Singapore in May 2023 (more than three years). Core engine development: since **[CONFIRM year; third-party databases list 2018 for the underlying project, do not use unless the founders confirm]**. A public product from this team has been available since 2023; the iOS app listing shows WISE DATA PTE. LTD. as the seller. Wise Office enterprise product: since **[CONFIRM year]**.

**How many technical employees?**
**[CONFIRM N]** engineers, led by our technical co-founder (25+ years in cybersecurity, AI and distributed systems).

**Is the technology built in-house?**
Yes. The encryption engine, protocol and product are built in-house. We use only published, peer-reviewed standards (NIST FIPS 197, 203, 204) and no proprietary ciphers, so every part can be independently audited.

**Business model (B2B/B2G…)?**
B2B SaaS with a company-wide subscription instead of per-user pricing (Team $990, Business $2,900, Enterprise $9,900 per month), plus B2G and Sovereign deployments for banks, government and large groups from $40,000/month. AI runs on client hardware, so we carry no compute costs.

**Customer base, TAM/SAM, acquisition?**
TAM: Asia/Pacific AI and GenAI spending $555B by 2030 (IDC); PQC market $2.84B by 2030 (MarketsandMarkets). SAM: regulated mid-market companies with 20–500 employees in Singapore, Indonesia and Malaysia (Singapore alone: 371K enterprises, SingStat 2025). Existing base: pre-revenue, first pilots from December 2026. Acquisition: founder-led enterprise sales starting with a free CISO and TCO review, then a pilot in one department, then company-wide rollout; channels: IT integrators, managed service providers, hardware partners, industry associations; regulatory network in Singapore and launch experience in Indonesia.

**Direct competitors?** See section 11.

**USP and SWOT?** See section 11.

**Milestones in the past six months?** Use only what is true:
- Launched Wise Office as an enterprise product (workspace, private AI, agent workflows on one encrypted foundation)
- Post-quantum encryption (X25519 + ML-KEM-768) by default for mail and shared keys; hybrid post-quantum signatures released 10 December 2026
- Published a full security review with threat model and protocol specification
- Defined company-wide pricing and the enterprise offer
- First pilot projects started December 2026
- **[add LOIs, partnerships, events only if real]**

**Revenue model?** Subscription (SaaS) per company, billed annually; Sovereign contracts; free sandbox for land-and-expand.

**MoM revenue growth?** Not applicable yet: pre-revenue, first pilots from December 2026.

**Funding raised to date?** Bootstrapped: product funded internally, no external equity raised **[CONFIRM]**. Now raising a pre-seed round for audits, certifications and go-to-market.

**Willing to set up operations locally and hire full-time locally? (Qatar, UAE etc.)**
Operations: yes, a local entity to serve government, financial and energy clients who need in-country data and infrastructure. Hiring: yes, first hires in enterprise sales, solution engineering and customer success, growing with contracts. **[CONFIRM per country]**

**Founders planning to reside locally?** **[CONFIRM per program; do not answer Yes without founder approval]**

**Full-time commitment for two years?** Yes, all three co-founders **[CONFIRM]**.

**Why Qatar / the GCC?**
Qatar is the natural base for our Sovereign offering. Government entities, financial institutions and energy companies need AI but must keep sensitive data in the country and under their own control, which is exactly how Wise Office is deployed: on local hardware, with keys held only by the client. Priorities: a local entity and a first pilot with a government-linked or financial client; alignment with Qatar's Personal Data Privacy Protection Law and national cybersecurity requirements; partnerships with local integrators and data-centre providers; Qatar as the base for GCC expansion.

**Qatar collaborators (Startup Qatar portal):** QSTP first; if multiple, QSTP, QRDI, MCIT, QFC, QIA.

**Anything else to add?** Use the 999-character text in section 2.

---

## 13. Funding pipeline: priorities and deadlines

Full list: `wise-pricing/funding/Wise-Data-Funding-Report.html`, `Wise-Data-Funding-Database.xlsx` (264 programs), `application-tracker.csv`. Many items are marked NV (needs verification on the official site before submitting).

Urgent:
- **CSA CyberCall 2026 (Singapore)**: proposals due 9 January 2027, 23:59 SGT. Best sector fit (quantum-safe, security for AI, privacy-enhancing tech). Use a new, not-yet-started project scope.
- **Eurostars Call 12**: opens about 17 December 2026, closes 4 March 2027; Singapore funding via Enterprise Singapore not confirmed for this call; 30% local shareholding rule.
- **EIC Accelerator**: short proposal possible now; full proposal needs an EU entity; realistic cut-offs 1 September or 4 November 2027.

Quick, no-cost applications (credits, not cash): NVIDIA Inception, Microsoft for Startups, Google for Startups Cloud Program, AWS Activate, Intel Liftoff, Cloudflare for Startups.

Applications in progress (founders): Antler, QDB / Startup Qatar (F6S), Invest Qatar **[CONFIRM status]**.

**Grant rules agents must respect:**
- Most Singapore grants fund only projects that have not started. Do not describe the December 2026 pilots as the grant project.
- One project scope can be funded by only one government programme; separate scopes per application.
- Never declare the same cost to two grants. Credits are not cash and cannot be used as matching funds.
- Disclose other support where a form asks.

---

## 14. Documents and attachments

| Document | File | Status |
|---|---|---|
| Pitch deck (investor, 12 slides) | `wise-pricing/Wise-Office-Pitch.pdf` | Ready |
| Client deck (4 slides) | `wise-pricing/Wise-Office-Deck.pdf` | Ready (pricing format differs from pitch; use pitch for investors) |
| Financials (PDF + Excel model) | `wise-pricing/financials/` | Ready |
| Security review (28 pages) | founders' copy | Ready; mentions Ghostdrive, share only with approval |
| Founder profiles / one-pager | not yet made | To do |
| ACRA business profile | version dated 30 March 2026 on file | Ready; refresh before grant applications |
| Constitution | founders | **[CONFIRM]** |
| Cap table | founders | **[CONFIRM]** |
| IP ownership / licence documents | founders | **[CONFIRM]**, often asked by EIC, QDB and grant bodies |
| Product demo video / live demo link | not yet made | To do; strongly recommended |
| Technical architecture and R&D plan | partly in security review | To do as a short standalone document |
| LOIs from pilot or network companies | none yet | Highest-impact item to collect |
| Founders' CVs and LinkedIn links | founders | **[CONFIRM]** |

---

## 15. Outreach templates

**Short email to a fund or accelerator**

Subject: Wise Office: sovereign, post-quantum AI workspace (Singapore, pre-seed)

Hello [Name],

I'm writing on behalf of Wise Data, a Singapore company building Wise Office: a private AI workspace where companies work, communicate and run AI on their own hardware, with encryption keys that never leave their devices and post-quantum protection built on NIST standards.

The product is built, our first enterprise pilots started in December 2026, and we are raising a pre-seed round to fund independent security testing, certifications and go-to-market in Singapore, Indonesia and Malaysia. Our founders combine 25+ years in cybersecurity, regional go-to-market experience and a regulatory background in Singapore.

I think we fit [program/fund] because [one specific reason from their thesis]. May we send our deck and financials, or book a short call?

Best regards,
Wise Data team
be@wisedata.sg

**Short note to a government agency or innovation programme**

Subject: Enquiry about [programme] for Wise Office (Singapore deep-tech, cybersecurity and private AI)

Hello,

Wise Data Pte. Ltd. (Singapore) develops Wise Office, an encrypted enterprise workspace with private AI on the client's own hardware and post-quantum cryptography. We are pre-revenue with first pilots since December 2026, and we would like to confirm our eligibility for [programme], in particular [specific question: foreign company / local entity / shareholding / project start date]. Could you advise on the next application cycle and required documents?

Kind regards,
Wise Data team
be@wisedata.sg

**Follow-up (7–10 days later):** one short paragraph, restate one line of value, attach deck, ask for a specific next step.

---

## 16. Open items for the founders (agents: do not fill these in)

1. Done: ACRA bizfile of 30 March 2026 is on file.
2. Done: the Singapore-citizen co-founder holds 30%, so the 30% rule is met.
3. Pre-seed: US$1.0M for 18 months (line-by-line budget in antler/WiseData-PreSeed-Budget.md); terms to confirm
4. Done: the CTO plus 369 AI agents; the round adds an enterprise sales lead and a solutions engineer
5. Number of pilots and pilot company sectors (names only with permission)
6. IP: Wise Data holds the exclusive worldwide rights to sell Ghostdrive technology to enterprises; keep the agreement ready for due diligence
7. Years working together; full-time commitment of each founder
8. Who could relocate (Qatar, UAE, Korea, Luxembourg programmes)
9. Whether Ghostdrive may be named in investor and grant applications
10. Exact start year of the core engine development
11. Any external funding or grants received in the past
12. LOIs: collect 5–10 from network companies to support the 100-client plan

13. Done: the 2026 register lists the three founders as shareholders. Zhao Ming remains a director without shares; agents should not describe his role.
14. Annual returns, AGM and financial statements for FY2023 to FY2025: confirm filed; grant bodies check this.
