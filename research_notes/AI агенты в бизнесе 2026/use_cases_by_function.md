# AI agents and GenAI use cases by business function: what works, how, measured impact (as of Dec 2026)

Method note: compiled from 18 web searches (Dec 2026). Most company figures are **self-reported by vendors or the deploying company** and are marked [VENDOR] or [COMPANY]. Figures marked [RCT] or [SURVEY] come from academic or analyst work. Where a figure came only from a search-engine summary of the page, not a full fetch, it is marked (snippet). Verify those before quoting.

## 1. Function-by-function: use cases, how they are solved, measured KPIs

### Takeaway
Customer service, software engineering and IT/internal helpdesk are the three functions with the most mature, most measured agent deployments. They have real headcount effects at named companies (Salesforce, Klarna, IBM, ServiceNow). Finance/AP, HR, legal, claims and procurement have strong vendor case studies but thin independent evidence.

### Cited Findings

**A. Customer service / contact centre (most deployed, most measured)**
- How it is solved: an LLM agent sits on chat/email/voice, is grounded in a knowledge base (RAG), and gets tool access (order lookup, refunds, account changes) through CRM/helpdesk integrations. It hands off to a human on low confidence, policy limits or customer request. Leading vendors: Intercom Fin, Sierra, Decagon, Salesforce Agentforce, Zendesk, Ada.
- Klarna (Feb 2024) [COMPANY]: AI assistant handled ~2.3M conversations in 35+ languages, "doing the work of 700 agents". In **May 2025** the CEO said cost-cutting had gone too far and quality had been "lower". Klarna began rehiring humans in an "Uber-type" remote setup, while saying AI now does work equal to ~100 more agents than the year before. — [Bloomberg, May 2025](https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service); [CMSWire](https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/); [Tech.co](https://tech.co/news/klarna-reverses-ai-overhaul)
- Salesforce (Sept 2025) [COMPANY, Benioff interview]: support staff cut from ~9,000 to ~5,000 (~4,000 roles), framed as "rebalance" and not backfilling. ~1.5M conversations ran through help.agentforce.com, and AI handles ~half of customer conversations. Fortune cites a 17% reduction in support costs since early 2025 (Benioff's own figure). — [The Register](https://www.theregister.com/2025/09/02/salesforce_4000_jobs_ai); [ITPro](https://www.itpro.com/technology/artificial-intelligence/marc-benioff-says-salesforce-has-already-cut-4-000-customer-support-staff-for-ai-agents-and-workforce-productivity-hasnt-dipped); [Fortune](https://dc.fortune.com/2025/09/02/salesforce-ceo-billionaire-marc-benioff-ai-agents-jobs-layoffs-customer-service-sales)
- Intercom Fin [VENDOR]: average resolution rate **67% (March 2026)** across customers, up from the previously advertised 51% "out of the box". Best case is up to 86% (Anthropic case study). **Caveat:** in late 2025 Intercom changed the resolution-rate definition to exclude "Fin Constrained" conversations from the denominator, which raises the reported rate. — [Intercom blog](https://www.intercom.com/blog/automate-customer-service-while-improving-customer-experience/); [Intercom help on metric change](https://www.intercom.com/help/en/articles/15599377); [Claude case study](https://claude.com/customers/intercom); [Sacra](https://sacra.com/research/intercom) (snippet)
- Sierra / Decagon [VENDOR, single-customer]: Duolingo ~80% (Decagon, which critics say is deflection, not resolution); Airtable "up to 80%" and WeightWatchers ~70% contained in week one (Sierra). A third-party review of published case studies puts the median reported resolution at ~70% for both vendors. Another analysis says claimed 65–86% often compresses to **40–70% in production**. Sierra reportedly prices outcome-based at ~$1.50/resolution; Decagon's reported median contract is ~$433K/yr. — [dragapp comparison](https://www.dragapp.com/blog/decagon-vs-sierra/); [Sacra Sierra vs Decagon](https://sacra.com/research/sierra-vs-decagon/); [eesel](https://eesel.ai/blog/decagon-vs-sierra) (snippets; third-party blogs, some written by competitors)
- Commonwealth Bank of Australia (Aug 2025) [COMPANY/press]: cut 45 call-centre roles after a voice bot reduced calls by ~2,000/week. After a Finance Sector Union challenge at the Fair Work Commission showed workloads were rising, the bank called the decision an "error" and reversed it. — [Bloomberg](https://www.bloomberg.com/news/articles/2025-08-21/commonwealth-bank-reverses-job-cuts-decision-over-ai-chatbots); [The Register](https://www.theregister.com/2025/08/22/commonwealth_ban_chatbot_fail_rehiring/)
- Academic [RCT/quasi-experiment]: Brynjolfsson, Li & Raymond (QJE 2025, ~5,000 support agents): an AI assistant raised issues resolved per hour by ~14% on average. Gains were much larger for novices and minimal for experienced agents. — [NBER w31161](https://www.nber.org/papers/w31161); [MIT PDF](https://economics.mit.edu/sites/default/files/2026-11/GenerativeAIatWork_qjae044.pdf)
- Gartner [FORECAST/SURVEY]: by 2029 agentic AI will autonomously resolve 80% of common service issues, cutting operating costs ~30% (Mar 2025 forecast). Survey of 321 service leaders (Sep–Oct 2025): 91% are under executive pressure to implement AI, and >80% expect to reduce agent headcount within 18 months (mostly attrition and hiring pauses). Apr 2026 release: 85% are *expanding* human agent responsibilities and 75% are moving agents into new roles. Customer survey (5,801 US, Jan–Feb 2025): 54% trust human agents more than AI for recommendations vs 32% who trust AI more. — [Gartner Mar 2025](https://www.gartner.com/en/newsroom/press-releases/2025-03-05-gartner-predicts-agentic-ai-will-autonomously-resolve-80-percent-of-common-customer-service-issues-without-human-intervention-by-20290); [Gartner Dec 2025](https://gartner.com/en/newsroom/press-releases/2025-12-17-customer-service-and-support-leaders-must-prioritize-blending-human-strengths-with-ai-intelligence-in-2026); [Gartner Apr 2026](https://www.gartner.com/en/newsroom/press-releases/2026-04-28-gartner-survey-finds-eighty-five-percent-of-service-and-support-leaders-are-expanding-human-agent-responsibilities-despite-expectations-of-mass-ai-layoffs)

**B. Software engineering / coding agents (fastest-growing, most contested numbers)**
- How it is solved: IDE assistants (GitHub Copilot, Cursor) and autonomous or terminal agents (Claude Code, Devin, OpenAI Codex) read the repo, edit multiple files, run tests and open PRs. Humans review before merge.
- Share of AI-written code [COMPANY claims, not comparable definitions]: Google ~25% (Oct 2024) → ~50% (late 2025) → **75% of new code (Apr 2026, Pichai)**, with human engineers reviewing before merge. Microsoft 20–30% "in some projects" (Nadella, Apr 2025). Anthropic: CFO said "90%-plus"; a spokesperson gave a 70–90% company-wide range (2026). — [TechSpot on Google](https://www.techspot.com/news/112152-google-ai-now-generates-75-new-code-up.html); [MobileSyrup](https://mobilesyrup.com/2026/04/24/ai-is-generating-most-of-googles-code/); [TechSpot on Anthropic](https://www.techspot.com/news/112408-anthropic-more-than-90-code-now-written-ai.html); [Fortune Jan 2026](https://fortune.com/2026/01/29/100-percent-of-code-at-anthropic-and-openai-is-now-ai-written-boris-cherny-roon/)
- Copilot field RCTs [RCT] (Cui, Demirer et al.; Microsoft, Accenture, Fortune-100 firm; 4,867 developers): pooled **+26% completed pull requests/week**, largest gains for junior and short-tenure developers. Effects varied by firm; the Accenture-only estimate is ~+8.7%. — [MIT draft](https://economics.mit.edu/sites/default/files/inline-files/draft_copilot_experiments.pdf); [Management Science suppl.](https://pubsonline.informs.org/doi/suppl/10.1287/mnsc.2025.00535/suppl_file/mnsc.2025.00535.sm1.pdf)
- METR RCT (Jul 2025) [RCT]: 16 experienced open-source developers, 246 tasks on their own mature repos, mostly Cursor + Claude 3.5/3.7 Sonnet. **19% slower with AI**, though developers predicted a 24% speedup and afterwards believed they had been 20% faster. METR cautions that this does not generalise to all settings or to later models. — [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/); [arXiv 2507.09089](https://arxiv.org/pdf/2507.09089)
- McKinsey State of AI 2025: cost benefits at the use-case level are most often reported in software engineering, manufacturing and IT. In tech-industry firms, 24% use agents in software engineering. — [McKinsey 2025](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-2025)

**C. IT operations / internal helpdesk**
- How it is solved: an L1 agent on the ITSM platform (ServiceNow, Moveworks, Jira SM) handles password resets, access requests, software provisioning and triage, executing workflows through ITSM and IAM integrations and escalating the rest.
- ServiceNow "Now on Now" [COMPANY]: internal AI specialist resolves cases "99% faster". 46% of eligible incidents are resolved by the L1 agent (one source cites 90% autonomous). AI supports 72% of self-service interactions with ~3x case deflection, and 2.3M employee hours were saved in 2025. 85% of staff were redeployed (SecOps, AI Ops), not cut. — [Fortune May 2026](https://fortune.com/2026/05/05/servicenow-knowledge-2026-autonomous-workforce-microsoft-nvidia-ai-announcements/); [ServiceNow autonomous IT desk](https://www.servicenow.com/latam/customers/now-on-now-autonomous-it-service-desk.html); [CX Today](https://cxtoday.com/servicenow-ran-agentic-ai-on-itself-heres-what-happened); [ServiceNow self-service](https://www.servicenow.com/customers/now-on-now-customer-self-service.html) (snippets)
- City of Raleigh (2026) [VENDOR press release]: 98% deflection and **66% lower IT service desk costs**. — [ServiceNow IR](https://investor.servicenow.com/news/news-details/2026/Raleigh-North-Carolina-reduces-IT-service-desk-costs-by-66-with-ServiceNow-AI-agents/default.aspx)

**D. Sales and marketing**
- How it is solved: AI SDR agents (11x, Artisan, AiSDR, Agentforce SDR) research prospects, write personalised sequences, reply and book meetings. Content and personalisation run on generative tools inside marketing suites.
- Evidence is weak and mixed. Reporting in 2025 said 11x had churn problems, with ZoomInfo saying it performed worse than its own SDRs. An anonymous claim of 70–80% three-month churn is **unverified**. LinkedIn briefly banned Artisan over data scraping. TechCrunch (Apr 2025) reported that some customers got too few responses and others too many low-quality ones. — [TechCrunch Apr 2025](https://techcrunch.com/2025/04/09/artisan-the-stop-hiring-humans-ai-agent-startup-raises-25m-and-is-still-hiring-humans)
- SaaStr (self-run, 2025) [OPERATOR]: 19,847 AI-SDR messages over 6 months, 6.7% response rate vs ~3% industry average, and ~$1M in pipeline in 90 days. It needed significant founder and staff oversight time (a critic estimates 15–20 hrs/week). — [SaaStr](https://saastr.com/6-months-of-ai-sdrs-whats-worked-how-they-brought-in-1m-in-90-days-and-the-real-data-everyones-asking-for/)
- 11x list price ~$45K/yr (Growth plan). — [11x guide](https://www.11x.ai/guides/artisan-vs-aisdr-vs-11x) (snippet)

**E. Finance and accounting (AP/AR, close)**
- How it is solved: document-AI plus an LLM agent extracts invoices, matches them to PO and receipt (2/3-way match), codes GL, flags duplicates and exceptions, and routes approvals inside the ERP (Oracle Payables Agent, SAP, AppZen, Tungsten, Genpact). Humans handle exceptions.
- Deloitte case (2026) [CONSULTANCY]: Zora AI agents reached **92% touchless** invoice processing, targeting ~99%. — [Deloitte](https://www.deloitte.com/us/en/what-we-do/case-studies/hands-off-the-task-eyes-on-the-outcome.html)
- Genpact [VENDOR]: case studies at 65% and 80% touchless AP. — [Genpact 65%](https://www.genpact.com/case-studies/powering-65-percent-touchless-accounts-payable-with-agentic-ai); [Genpact 80%](https://www.genpact.com/case-studies/from-manual-to-80-percent-touchless-accounts-payable-at-enterprise-scale)
- AppZen benchmark [VENDOR]: touchless rate goes from ~20% (RPA baseline) to ~70% (in production) to ~90% (mature). — [AppZen](https://www.appzen.com/blog/ai-agents-for-accounts-payable-roi-measurement)
- Cost per invoice baseline (Ardent Partners 2025, via secondary sources): ~$9–15 average vs ~$2.78 best-in-class. Figures differ between sources. — [Stealth Agents summary](https://stealthagents.com/research/ai-invoice-processing-automation-statistics-2026) (secondary)

**F. HR and recruiting**
- IBM AskHR [COMPANY]: automates 80+ HR tasks and handles >2.1M employee conversations/yr. It contributed to a **40% reduction in HR operating costs over four years**. — [IBM case study](https://ibm.com/case-studies/ibm-askhr)
- Adecco on Agentforce [VENDOR]: end-to-end hiring 28% faster. — [Salesforce/Adecco](https://www.salesforce.com/uk/customer-stories/the-adecco-group/agentic-hiring/)
- Workable [VENDOR]: ~200K candidates went through AI recruiting interviews, and nearly all continued with the AI when offered a human. — [Workable](https://resources.workable.com/inside-hr/what-200000-ai-interviews-taught-us-about-candidate-experience/)
- Unilever's frequently cited AI-hiring figures (4 months → 2 weeks; ~£1M/yr savings) were found only in a LinkedIn post and are older (pre-GenAI). **Unverified.**

**G. Legal and compliance**
- How it is solved: legal-specific LLM platforms (Harvey, Legora, CoCounsel) handle drafting, contract review, due diligence and research inside the firm's document management system, with mandatory lawyer review.
- Harvey [COMPANY/analyst estimates]: ~$190M ARR at end-2025 (CEO); Sacra estimates ~$300M ARR by May 2026. 1,500+ customers, ~50% of the AmLaw 100 (42% in Aug 2025). Legora reportedly reached $100M ARR in Apr 2026. Many firms sign one-year deals and hot-swap seats between vendors. — [Artificial Lawyer Jan 2026](https://www.artificiallawyer.com/2026/01/08/harvey-hits-190m-arr-building-memory-personalisation/); [Sacra](https://sacra.com/research/harvey-at-195m-arr/); [Artificial Lawyer Aug 2025](https://www.artificiallawyer.com/2025/08/04/harvey-reaches-100m-arr-42-of-amlaw-100/); [Bloomberg Gov](https://news.bgov.com/legal-ops-and-tech/harveys-8-billion-question-can-ai-startup-match-its-hype)
- Bloomberg Government (2026): surveys show legal AI tools are **not yet leading to fewer lawyers or dramatically less time** on tasks. Transactional use is moving to daily workflow, while litigation lags. — [Bloomberg Gov](https://news.bgov.com/legal-ops-and-tech/harveys-8-billion-question-can-ai-startup-match-its-hype) (snippet)

**H. Knowledge work / back office (claims, KYC)**
- Allianz Project Nemo (2025) [COMPANY]: 7 specialised agents on simple food-spoilage/storm claims (intake, coverage, fraud, payout calc, audit summary), with a **human making the payment decision**. Processing went from days to hours. — [Allianz](https://allianz.com/en/mediacenter/news/articles/251103-when-the-storm-clears-so-should-the-claim-queue.html)
- Allianz co-insurance on AWS [VENDOR]: agentic deployment in <100 days, with claims handling and implementation times cut 80%. — [AWS](https://aws.amazon.com/solutions/case-studies/innovators/allianz/) (snippet)
- Allianz partnered with Anthropic (Jan 2026) and plans to cut 1,500–1,800 travel-insurance roles over 12–18 months, a reported link to AI. — [Insurance Business](https://www.insurancebusinessmag.com/nz/news/technology/allianz-partners-with-anthropic-to-advance-ai-adoption-across-operations-561507.aspx) (snippet)
- Lloyds Banking Group: enterprise agentic deployment in 2026, *projected* £100M of value from automating fraud investigations. This is a projection, not a result. — [PYMNTS](https://www.pymnts.com/insurance/2026/insurance-claims-lose-the-paper-chase-as-ai-gets-to-work/) (snippet; attribution to verify)

**I. Procurement and supply chain**
- Walmart + Pactum (2023 data, still the most-cited case) [COMPANY/VENDOR]: autonomous negotiation chatbot used with tail-spend suppliers. Deals were closed with ~68% of suppliers approached, at ~3% average savings, and 75% of suppliers preferred it to a human. Scope is limited to low-value contracts. — [Bloomberg 2023](https://brp-prod-bcc.bloomberg.com/news/articles/2023-04-26/walmart-uses-pactum-ai-tools-to-handle-vendor-negotiations); [Engadget](https://www.engadget.com/walmarts-suppliers-would-rather-negotiate-with-ai-than-a-human-162131831.html)
- Pactum [VENDOR]: 50,000+ negotiations for 50+ enterprises; >$21M in discounts. — [Pactum](https://pactum.com/commercial-terms/)

### Inferences
- The mature pattern everywhere is narrow-scope agent + tool integrations + human approval on money or legal decisions. Allianz (human approves payouts), ServiceNow (L1 only), AP (exceptions to humans) and Pactum (tail spend only) all follow it.
- Headcount effects are real but mostly come through attrition, no-backfill and redeployment (Salesforce, ServiceNow, Gartner's 85% expansion figure), not mass layoffs. Two public reversals (Klarna, CBA) both happened in customer service.

### Gaps
- No independent (non-vendor) audited resolution-rate data for Sierra or Decagon. No 2026 Microsoft AI-code share found.
- No reliable 2025–26 KYC/AML productivity numbers, and no Lemonade data found.
- No independent cost-per-contact figures for AI vs human service (common vendor claims of ~$0.5–1.5/AI resolution vs ~$5–15 per human contact could not be sourced in this pass).
- MIT NANDA "95% of GenAI pilots show no P&L return" (Aug 2025) was not verified in this pass; the report writer should check it before using it.
- Sales/marketing: no independent RCT on AI SDR pipeline impact found.

## 2. Ranking of use cases by adoption and by value created

### Takeaway
By both adoption and documented value, the ranking is roughly: (1) customer service, (2) software engineering, (3) IT/internal helpdesk, (4) back-office document processing (AP, claims), then HR self-service, legal, sales/SDR and procurement. Firm-level P&L impact remains small for most companies.

### Cited Findings
- McKinsey State of AI 2025: no more than 10% of respondents in any single function report scaling agents. 39% attribute any EBIT impact to AI, and most of those say it is <5% of EBIT. — [McKinsey 2025](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-2025)
- McKinsey State of AI 2026: 37% report a positive EBIT contribution (flat vs 2025). Among large firms, the share scaling agents in ≥1 function rose from 27% to 40%, while smaller firms stayed flat at ~22%. "High performers" are flat at ~6%. — [McKinsey 2026](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai) (snippet; verify exact wording)
- Use-case cost benefits are most often reported in software engineering, manufacturing and IT (McKinsey 2025). — [McKinsey 2025](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai-2025)
- Gartner (Jun 2025): >40% of agentic AI projects will be cancelled by end-2027 because of cost, unclear value or weak risk controls. Only ~130 of thousands of "agentic" vendors are genuine ("agent washing"). — [Gartner](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)

### Inferences
Suggested ranking, by adoption × evidence of value:

| Rank | Use case | Why |
|---|---|---|
| 1 | Customer service (chat/email first, voice second) | Largest named headcount effects (Salesforce −4,000; Klarna); 50–70% autonomous resolution typical in vendor data |
| 2 | Coding agents | Near-universal adoption at big tech (Google 75% of new code); RCT gains +26% (Copilot) but −19% for experts on mature repos (METR) |
| 3 | IT helpdesk / employee service | Repetitive, low-risk, structured; ServiceNow −66% cost (Raleigh), IBM HR −40% opex |
| 4 | AP / invoice, claims, document back office | 65–92% touchless in case studies; humans on exceptions and payouts |
| 5 | HR (employee Q&A, recruiting scheduling/screening) | IBM AskHR; Adecco −28% time-to-hire |
| 6 | Legal drafting/review | Fast revenue growth (Harvey ~$190–300M ARR) but no proven time/headcount reduction |
| 7 | Sales SDR agents | High churn, heavy oversight; best case ~2x reply rates |
| 8 | Procurement negotiation | Proven only on tail spend (~3% savings) |

### Gaps
- No single cross-industry survey ranks agent use cases by *realised value*. The ranking above is a synthesis of the sources in this file.

## 3. Achievable improvement ranges vs hype claims

### Takeaway
Realistic ranges from case studies and RCTs are far below marketing headlines. Treat any single-customer "80–90%" figure as best case, not as an expectation.

### Cited Findings
- Service resolution: vendor averages are 51–67% (Intercom), best case 80–90%. Production rates are often 40–70%. — [Intercom](https://www.intercom.com/blog/automate-customer-service-while-improving-customer-experience/); [dragapp](https://www.dragapp.com/blog/decagon-vs-sierra/)
- Agent productivity with copilot-style assist: ~+14% (RCT), concentrated in novices. — [NBER](https://www.nber.org/papers/w31161)
- Developer output: +26% PRs pooled (RCT, +8.7% at Accenture alone) vs −19% for experts on mature repos (METR). — [MIT](https://economics.mit.edu/sites/default/files/inline-files/draft_copilot_experiments.pdf); [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
- Service operating cost: Gartner forecasts −30% by 2029. Salesforce reports −17% in support costs (2025, CEO-reported). — [Gartner](https://www.gartner.com/en/newsroom/press-releases/2025-03-05-gartner-predicts-agentic-ai-will-autonomously-resolve-80-percent-of-common-customer-service-issues-without-human-intervention-by-20290); [Fortune](https://dc.fortune.com/2025/09/02/salesforce-ceo-billionaire-marc-benioff-ai-agents-jobs-layoffs-customer-service-sales)
- AP touchless rate: from ~20% (RPA) to 65–92% (agentic case studies). Definitions differ across vendors. — [AppZen](https://www.appzen.com/blog/ai-agents-for-accounts-payable-roi-measurement); [Deloitte](https://www.deloitte.com/us/en/what-we-do/case-studies/hands-off-the-task-eyes-on-the-outcome.html)
- Procurement: ~3% savings on tail spend. — [Bloomberg](https://brp-prod-bcc.bloomberg.com/news/articles/2023-04-26/walmart-uses-pactum-ai-tools-to-handle-vendor-negotiations)

### Inferences
- "Achievable" planning ranges for 2026: service 40–70% autonomous resolution on chat (lower on voice); 15–30% support opex reduction over 1–2 years; 10–25% developer throughput gain (higher for juniors and greenfield work, possibly negative for experts on complex codebases); 60–90% touchless AP; 30–60% IT L1 ticket deflection.
- "Not yet achievable": fully autonomous sales prospecting without human oversight; measurable reductions in lawyer hours; firm-level EBIT uplift above 5% for most firms (McKinsey).

### Gaps
- Metric definitions (resolution vs deflection vs containment; touchless) are not standardised, so cross-vendor comparison is unreliable.

## 4. Where human oversight remains necessary; failure modes and backlash

### Takeaway
Failures cluster around quality erosion in customer-facing work (Klarna, CBA), over-estimated productivity (METR perception gap), low-quality outbound (AI SDRs) and governance/cost (Gartner's 40% cancellation forecast). Humans stay in the loop for payouts, legal output, code merges and complex or emotional service cases.

### Cited Findings
- Klarna: quality drop led to rehiring humans (May 2025). — [Bloomberg](https://www.bloomberg.com/news/articles/2025-05-08/klarna-turns-from-ai-to-real-person-customer-service)
- CBA: a voice bot was announced as cutting 2,000 calls/week, but workloads rose. The bank reversed the 45 job cuts and admitted an "error" after a union challenge (Aug 2025). — [The Register](https://www.theregister.com/2025/08/22/commonwealth_ban_chatbot_fail_rehiring/)
- Customer trust: 54% trust humans more than AI for recommendations (Gartner 2025). — [Gartner](https://gartner.com/en/newsroom/press-releases/2025-12-17-customer-service-and-support-leaders-must-prioritize-blending-human-strengths-with-ai-intelligence-in-2026)
- METR perception gap: developers believed AI made them 20% faster when it made them 19% slower. — [METR](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)
- Human review stays mandatory: Google code review before merge; Allianz human payout decision; ServiceNow L1-only scope. — [MobileSyrup](https://mobilesyrup.com/2026/04/24/ai-is-generating-most-of-googles-code/); [Allianz](https://allianz.com/en/mediacenter/news/articles/251103-when-the-storm-clears-so-should-the-claim-queue.html)
- AI SDR failure modes: low-quality volume, platform bans (LinkedIn/Artisan), customer churn (11x). — [TechCrunch](https://techcrunch.com/2025/04/09/artisan-the-stop-hiring-humans-ai-agent-startup-raises-25m-and-is-still-hiring-humans)
- Agentic project failure drivers: cost escalation, unclear value, inadequate risk controls, agent washing. — [Gartner](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027)

### Inferences
- Labour and regulatory pushback matters. The CBA reversal came through a union and Fair Work process, which suggests that in strong-labour or regulated markets (Australia, EU) replacing people with AI is slower than in the US.
- Productivity measured by self-report is unreliable (METR). Buyers should demand controlled pilots measured on outcome metrics.

### Gaps
- No systematic dataset of AI-agent hallucination or error incident rates in production was found in this pass.
