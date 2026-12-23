# Wise Data: pre-seed budget, 18 months

Ask: **US$1.0M**.
Priority: trust and compliance first, then go-to-market.
All figures in US$. Ranges are 2025–2026 market prices from public vendor sources. Final quotes are still needed.

Wise Office runs on the client's premises, and Wise Data holds no client data or keys. So the budget covers what clients actually rely on: tested software, a secure release chain and certifications for our own company. Cloud-provider certifications (SOC 2, MTCS) and a separate cryptography audit are not needed at this stage. See WiseData-Compliance-Plan.md for the reasoning.

## A. Trust and compliance: $300K (30%)

| # | Item | Budget | Market range and basis |
|---|---|---|---|
| A1 | Penetration tests by CREST-accredited, CSA-licensed testers: node, web, desktop and mobile clients, update channel; retests; second round at month 12 | 60K | S$15K–35K per grey-box scope (8–12 days), retest about 25% |
| A2 | Supply-chain security: release signing in an HSM, reproducible builds, SBOM, signed updates | 30K | HSM and tooling, plus engineering time |
| A3 | Public bug bounty and “Break Wise Office” challenge | 30K | Reward pool plus platform |
| A4 | CSA Cyber Trust mark: readiness and certification | 20K | Certification body fee by headcount and tier; CSA co-funding available |
| A5 | ISO/IEC 27001 for Wise Data: implementation and Stage 1 and 2 audit | 40K | Audit $7.5K–40K; consultants about $1.5K per day |
| A6 | AI governance: IMDA agentic AI framework alignment, AI Verify testing | 10K | Mostly internal time; AI Verify is free |
| A7 | Legal and regulatory: export-control classification and permits (Strategic Goods, Category 5 Part 2), PDPA programme and DPO, MAS TRM due-diligence pack, source-code escrow, open-source model licence review, Payment Services Act opinion, EULA, MSA and SLA | 70K | Law-firm fixed fees |
| A8 | Trademarks in Singapore, Indonesia and Malaysia | 15K | Agents plus filing fees |
| A9 | Insurance: cyber and professional indemnity / tech E&O, 18 months | 25K | Startup premiums $1.8K–8K a year per line, higher at enterprise limits |

## B. Go-to-market: $470K (47%)

| # | Item | Budget | Basis |
|---|---|---|---|
| B1 | Enterprise sales lead, Singapore: base plus commission, 15 months | 165K | Singapore enterprise security AE roles advertised from S$42K to over S$240K OTE |
| B2 | Solutions and integration engineer, 15 months | 100K | Singapore market rate |
| B3 | Eight NVIDIA DGX Spark pilot units via Eprom Data Systems | 55K | US$6,950 list price per 128 GB unit (Oct 2026); partner pricing from Eprom pending |
| B4 | Events and marketing: Singapore FinTech Festival, legal and wealth events, content, website, demo video | 70K | |
| B5 | Channel partners (IT integrators, MSPs): enablement and referral fees | 30K | |
| B6 | Indonesia and Malaysia entry: travel and local partner set-up | 40K | |
| B7 | Sales tools: CRM and data | 10K | |

## C. Engineering and operations: $230K (23%)

| # | Item | Budget | Basis |
|---|---|---|---|
| C1 | Compute for 369 AI agents (model APIs and GPU), 18 months | 130K | About $7K a month |
| C2 | Infrastructure: test nodes, CI, release servers | 30K | |
| C3 | Finance and legal operations: accounting, corporate secretary, annual audit | 35K | |
| C4 | Contingency | 35K | About 3.5% |

**Total: US$1,000K.**

## Not included (decisions for the founders)
- Founder salaries. If founders draw salaries from the round, the ask rises by that amount.
- Common Criteria (SCCS) and FIPS 140-3: only when a government or US buyer requires them; seed stage.

## If a client requires more
A bank may ask for a cryptography review or a SOC 2-style report as a condition of a large contract. That cost is scoped per client and can be built into the Sovereign contract price ($40K+ a month).

## Sources
- Penetration tests in Singapore: kolonell.com (2026), getastra.com/pentest-services/singapore.
- ISO 27001: secureframe.com/blog/iso-27001-certification-cost; EDGE grant: enterprisesg.gov.sg.
- CSA Cyber Trust mark: csa.gov.sg; TÜV SÜD and BSI fee notes.
- Strategic goods and encryption: customs.gov.sg (Strategic Goods Control, Category 5 Part 2, cryptographic questionnaire).
- MAS TRM Guidelines (2021); Payment Services Act 2019: mas.gov.sg.
- IMDA Model AI Governance Framework for Agentic AI, v1.5: imda.gov.sg.
- DGX Spark: 128 GB at US$6,950 from October 2026, 64 GB from US$4,999 (The Register, ServeTheHome, Micro Center).
- AE salaries: advertised Singapore roles on builtin.com, apply.workable.com, glints.com (2026).
- Insurance: The Star (14 Sep 2026), singsaver.com.sg, secureframe.com.
