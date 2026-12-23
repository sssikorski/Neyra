# AI and AI agents: effects on employees, productivity and jobs (evidence as of December 2026)

Method note: built from web search on 18 Dec 2026. Direct page fetches to federalreserve.gov, stlouisfed.org, fred.stlouisfed.org and mitsloan.mit.edu failed (those hosts are not on this session's network allowlist). Figures from those sources come from search-result excerpts of the pages cited, not from reading the full documents. Evidence tiers used below: **[RCT/field]** = randomised or field experiment; **[ADMIN]** = administrative or payroll data; **[SURVEY]** = self-reported survey; **[ANNOUNCED]** = company or Challenger announcements; **[FORECAST]** = model or projection.

## 1. Productivity gains per task/worker, quality effects, and who benefits (measured evidence)

### Takeaway
Controlled studies show real task-level gains: about 14–15% in customer support, and 12–40% on tasks "inside the frontier" for consultants. The biggest gains go to less-experienced or less-educated workers. Gains can be zero or negative on tasks outside AI's competence and for expert developers working in familiar code. Large-sample real-world estimates are much smaller (about 2–5% of hours saved).

### Cited Findings
- **[RCT/field] Customer support, Brynjolfsson, Li & Raymond.** The original NBER WP w31161 (2023) found AI assistance raised issues resolved per hour by **14%** on average — [NBER w31161](https://www.nber.org/papers/w31161). The published *Quarterly Journal of Economics* version, summarised by Stanford, reports about **15%**. Less-experienced and lower-skilled agents gained most; the most experienced saw small speed gains and **small quality declines** — [Stanford Digital Economy Lab](https://digitaleconomy.stanford.edu/publication/generative-ai-at-work). The QJE paper also reports that gains persisted during AI outages, which suggests learning or knowledge transfer — [QJE PDF (MIT, Nov 2026 posting)](https://economics.mit.edu/sites/default/files/2026-11/GenerativeAIatWork_qjae044.pdf).
- **[RCT/field] BCG/Harvard "Jagged Frontier" (Dell'Acqua et al.).** An RCT with **758 BCG consultants**. On tasks inside AI's frontier, workers gained substantially in quality and productivity. On tasks outside the frontier, AI users were faster but less accurate, and their wrong answers were rated more persuasive. The paper was published in *Organization Science* in 2026 — [INFORMS PDF](https://pubsonline.informs.org/doi/pdf/10.1287/orsc.2025.21838?download=true); [SSRN 4573321](https://papers.ssrn.com/abstract=4573321).
  - The widely quoted headline numbers come from the paper's abstract: **+12.2% tasks completed, 25.1% faster, >40% higher quality** inside the frontier, and **19 percentage points less likely to be correct** outside it. **I could not re-verify them in this session** because the PDF host was blocked and search snippets did not show them. Check against [SSRN 4573321](https://papers.ssrn.com/abstract=4573321) before publishing.
- **[RCT/field] Procter & Gamble "Cybernetic Teammate" (NBER w33641).** A field experiment with **776 professionals**. Individuals with AI matched the performance of two-person teams without AI. AI also reduced functional silos: R&D and commercial staff produced more balanced proposals. Published in *Organization Science*, June 2026 — [NBER w33641](https://www.nber.org/papers/w33641).
- **[RCT] Education gaps (NBER w34851, Cruces et al., Feb 2026).** A randomised study with **1,174 adults**. AI raised productivity for all participants, and AI access closed about **three-quarters of the productivity gap** between higher- and lower-education groups — [NBER w34851](https://www.nber.org/papers/w34851).
- **[RCT] METR experienced open-source developers (2025).** 16 developers worked 246 real tasks of about 2 hours each. With AI tools they took **19% longer**. Beforehand they expected a 24% speed-up, and afterwards they still believed AI had sped them up by 20% — [METR, Jul 2025](https://metr.org/blog/2025-07-10-early-2025-AI-experienced-os-dev-study); [arXiv 2507.09089](https://arxiv.org/pdf/2507.09089).
- **METR follow-up (24 Feb 2026).** The new experiment, run from August 2025, gives an "unreliable signal". A growing share of developers refuse to take part because they do not want to work without AI, which biases the estimate downward. METR says developers are likely **more sped up in early 2026 than in early 2025**, and calls the original −19% likely a lower bound. **No new headline number was published** — [METR, Feb 2026](https://metr.org/blog/2026-02-24-uplift-update/).
- **[RCT/field] Microsoft Copilot six-month trial (NBER w33795, Dillon et al.).** **7,137 workers at 66 firms**. Being offered access produced **no detectable change in meeting or document counts**; the authors note that access is not the same as adoption. Changes in work rhythm, such as fewer but longer email sessions, are reported only as tentative — [summary PDF](https://microsoft.github.io/nfw-reader/downloads/shifting-work-patterns.pdf).
- **[ADMIN + SURVEY] Denmark (Humlum & Vestergaard).** Survey data on 25,000 workers in 11 exposed occupations, linked to employer–employee registers. The authors find **precise null effects on earnings and recorded hours**, ruling out effects larger than **1%** (first version) or **2% two years after ChatGPT** (NBER w33777). Average time savings were **3%**, and pass-through to wages was weak — [BFI WP 2025-56](https://bfi.uchicago.edu/working-paper/large-language-models-small-labor-market-effects/); [NBER w33777 "Still Waters, Rapid Currents"](https://www.nber.org/papers/w33777).
  - Adjustment happens through **task reorganisation**: new tasks in content generation, AI oversight and AI integration, plus moves into higher-paying occupations where AI is more relevant — [NBER w33777](https://www.nber.org/papers/w33777).
- **[SURVEY, nationally representative] Bick et al. (NBER w35677, 2026).** Generative AI use is "widespread but shallow"; fewer than half of workers in most occupations have adopted it — [NBER w35677](https://www.nber.org/papers/w35677).

### Inferences
- Measured gains form a clear ladder:
  - narrow, well-scoped tasks in an RCT: **+14–40%**;
  - real-world, whole-job averages: **2–5% of hours**;
  - earnings and hours in administrative data: **about 0** so far.
- The gap between the first and last rung is the central fact for any "AI ROI" claim.
- "Who benefits" is fairly consistent across studies: novices and lower-skilled workers gain most per task (call centre, education RCT). Experts can lose on familiar or out-of-frontier tasks (METR, jagged frontier). This is the reverse of the employment pattern (section 3), where juniors lose hiring.

### Gaps
- No clean 2026 RCT on autonomous *agents*, as distinct from copilots, doing end-to-end business work. METR's 2026 redesign has not reported results.
- The jagged-frontier headline numbers were not re-verified in-session.

## 2. Realistic time savings per employee: measured vs claimed

### Takeaway
Representative US data put average savings at about **2% of all work hours** (about **5.4% for users**). Vendor and consultancy surveys report much larger savings for subsets of heavy users: BCG says **42% of regular frontline users save at least one workday a week**. A defensible planning range is about 1–4 hours a week for the average user, and 8+ hours only for power users in marketing, IT or HR-type roles.

### Cited Findings
- **[SURVEY, representative — St. Louis Fed Real-Time Population Survey]**
  - Share of employed adults using generative AI for work in the past week rose from **28.2% (Q3 2024) to 39.2% (Q2 2026)** — [St. Louis Fed / FRBSF System Research, Oct 2026](https://www.frbsf.org/research-and-insights/publications/system-research-st-louis-fed/2026/10/new-survey-findings-ai-adoption-effects-employment-productivity/).
  - Time saved as a share of **all** employed adults' work hours: **1.81% (Q2 2025) → 2.16% (Q1 2026)** — [FRED series RPSGENAITSALL](https://fred.stlouisfed.org/series/RPSGENAITSALL); [FRED blog, Aug 2026](https://fred.stlouisfed.org/blog/2026/08/does-generative-ai-save-time-at-work/).
  - Among users (Nov 2024 survey), the average saving was **5.4% of work hours**, implying about a **1.1% aggregate productivity** effect — [St. Louis Fed, Feb 2025](https://www.stlouisfed.org/on-the-economy/2025/feb/impact-generative-ai-work-productivity).
  - In hours: 5.4% of a 40-hour week is about 2.2 hours a week per user (author's calculation).
- **[ADMIN-linked SURVEY] Denmark.** Average time savings of **3%** — [BFI](https://bfi.uchicago.edu/working-paper/large-language-models-small-labor-market-effects/).
- **[SURVEY — BCG AI at Work 2026, 11,749 workers in 14 markets, 3 Jun 2026]**
  - **74%** of frontline employees are regular AI users. **42%** of regular frontline users save a full workday or more per week — [BCG press release](https://www.bcg.com/press/3june2026-ai-reshaping-jobs-faster-than-companies-reshaping-work); [BCG article](https://www.bcg.com/publications/2026/ai-at-work-why-strategy-matters-more-than-tools).
  - Share saving at least 8 hours a week, by function: **marketing 60%, IT 53%, HR 50%** — [BCG article](https://www.bcg.com/publications/2026/ai-at-work-why-strategy-matters-more-than-tools).
  - **66%** get little or no direction on how to use the reclaimed time, and more than half do not put it into strategic work — [BCG press](https://www.bcg.com/press/3june2026-ai-reshaping-jobs-faster-than-companies-reshaping-work).
- **[SURVEY] Hidden time cost.** The Stanford/BetterUp "workslop" study (2025, 1,150 US workers) found about **15.4%** of work content received counts as low-quality AI output. The authors estimate **more than $9M a year** lost for a 10,000-person firm — [Axios, Sep 2025](https://www.axios.com/2025/09/24/ai-workslop-workplace-efficiency-study).
- **[SURVEY, vendor — Zety, Feb 2026]** Two-thirds of respondents say they spend up to six or more hours a week fixing AI errors. Not peer-reviewed — [Zety](https://zety.com/blog/rise-of-workslop-report); [HR Dive](https://www.hrdive.com/news/workslop-AI-attitudes-changing-widespread-zety/812683/).

### Inferences
- The "one day per week" claims describe a self-selected subset of heavy users and are self-reported. Representative measures are an order of magnitude lower across the whole workforce.
- Net savings must deduct verification and rework time (workslop).
- Most firms do not redirect saved time (BCG: 66% get no guidance). This is a key reason gains do not show up in output.

### Gaps
- No representative 2026 time-use data for Europe, Asia or the Middle East comparable to the St. Louis Fed RPS.
- BCG regional sub-samples are self-reported (see section 8).

## 3. Entry-level hiring and young workers

### Takeaway
The best payroll evidence (Stanford "Canaries", ADP data to June 2026) shows a **about 19% relative employment decline for 22–25-year-olds in the most AI-exposed, automation-type occupations**. It runs through **reduced hiring, not layoffs**. The finding is descriptive, and several aggregate studies (Yale Budget Lab, Fairlie & Wu, the OECD) find little or no aggregate youth effect yet. The debate is unresolved.

### Cited Findings
- **[ADMIN — ADP payroll] Brynjolfsson, Chandar & Chen, "Canaries in the Coal Mine?"**
  - The 2025 version found a **13% relative decline** — [Stanford DEL](https://digitaleconomy.stanford.edu/publication/canaries-in-the-coal-mine/). (Search summaries also quote 16% for the 2025 version; the 13% headline is from the paper page.)
  - The August 2026 revision, with data through June 2026, puts the gap at **about 19%** — [Stanford DEL, 12 Aug 2026](https://digitaleconomy.stanford.edu/news/canariesaug26/).
  - Mechanism: reduced hiring of young workers, not more separations.
  - Declines concentrate in occupations where AI automates tasks. Where AI augments workers, employment is flat or rising, especially for experienced workers. Adjustment shows in employment, not base pay.
  - Caveats: the patterns are descriptive, not causal. Some of the divergence predates generative AI, it shrinks when controlling for education, and it is larger in ADP than in national survey benchmarks — [Stanford DEL, Aug 2026](https://digitaleconomy.stanford.edu/news/canariesaug26/).
  - A monthly "Canaries Dashboard" now tracks these results — same source.
- **[ADMIN — CPS] Fairlie & Wu (IZA DP 18945).** No statistically significant increase in recent-graduate unemployment in summer 2026; it was "not unusually high relative to earlier summers" — [IZA DP 18945](https://docs.iza.org/dp18945.pdf); [NPR, Aug 2026](https://www.npr.org/2026/08/18/nx-s1-5910677).
- **New York Fed.** Recent-graduate unemployment was **5.6%** against **4.2%** overall, and the rate is unchanged from a year earlier. Firms are less likely to hire new graduates into remotable roles — [ABC News](https://abc7ny.com/post/is-ai-blame-hiring-woes-faced-college-graduates/19186503/); [Fortune, Jun 2026](https://fortune.com/2026/06/25/gen-z-graduates-unemployment-ai-economic-factors/).
- **Yale Budget Lab.** No meaningful change in churn or unemployment duration in high- versus no-exposure jobs — [NPR, Aug 2026](https://www.npr.org/2026/08/18/nx-s1-5910677).
- **[Job postings] University of Minnesota analysis.** The share of entry-level postings in high-AI-exposure occupations has fallen by nearly **8%** since 2022 — [UMN LSBE](https://lsbe.d.umn.edu/articles/aiexposure).
- **Counter-evidence.** At firms with the largest AI investments, entry-level headcount grew **12%** in the two years after adoption — [NPR, Aug 2026](https://www.npr.org/2026/08/18/nx-s1-5910677).
  - **IBM** reportedly **tripled entry-level hires for 2026** — [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/ibm-triples-entry-level-hires-for-2026-despite-ai-adoption-bucking-industry-trends-chief-hr-officer-says-that-ai-can-do-most-entry-level-jobs-but-work-still-requires-a-human-touch).
- **OECD (2026).**
  - Initial negative effects, though rare, concentrate among labour-market entrants and younger workers. The OECD calls the evidence on young workers "so far limited" — [OECD blog, Aug 2026](https://www.oecd.org/en/blogs/2026/08/young-people-labour-markets-and-ai-what-oecd-evidence-shows.html); [OECD Employment Outlook 2026](https://www.oecd-ilibrary.org/en/publications/oecd-employment-outlook-2026_7e710f54-en).
  - Only **1%** of AI-adopting employers say AI played a major role in headcount reductions — [OECD, The employment impact of AI](https://www.oecd.org/en/publications/the-employment-impact-of-ai_2d7de510-en/full-report.html).
- **IMF.**
  - Entry-level jobs are more exposed, and US evidence shows AI adoption reduces entry-level hiring for automatable tasks; how much of the graduate-hiring change is due to AI "remains uncertain" — [IMF blog, Jan 2026](https://www.imf.org/en/blogs/articles/2026/01/14/new-skills-and-ai-are-reshaping-the-future-of-work); [IMF Annual Report 2026](https://www.imf.org/annual-report/2026/in-focus/ai-deployment-and-disruption/).
  - IMF chief Georgieva at Davos in January 2026 called AI a "tsunami" hitting entry-level jobs — [Fortune, Jan 2026](https://fortune.com/2026/01/23/imf-chief-warns-ai-tsunami-entry-level-jobs-gen-z-middle-class/).
- **[SURVEY] ZipRecruiter.** **47%** of recent graduates say AI already affected hiring in their field — [NPR](https://www.npr.org/2026/08/18/nx-s1-5910677).

### Inferences
- The best-identified signal is a **hiring freeze at the bottom of automatable occupations**, not mass layoffs.
- This matters for firms because a thinner junior pipeline risks a future mid-level talent shortage, as IBM's HR head warned — [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/ibm-triples-entry-level-hires-for-2026-despite-ai-adoption-bucking-industry-trends-chief-hr-officer-says-that-ai-can-do-most-entry-level-jobs-but-work-still-requires-a-human-touch).

### Gaps
- No comparable payroll-based entry-level studies found for Europe, Asia or the Middle East.

## 4. Layoffs and hiring freezes attributed to AI: announcements and Challenger counts

### Takeaway
In the US, AI-attributed announced cuts jumped from about **55k (2025)** to **142,393 Jan–Nov 2026** (about **21%** of all announced cuts). AI was the top-cited reason in March–May 2026. Total announced cuts in 2026 were **41% lower** than in 2025, and announcements are not realised layoffs. Many economists suspect AI is partly a label for cost-cutting.

### Cited Findings
- **[ANNOUNCED] Challenger, Gray & Christmas, 2026**
  - **Jan–Nov 2026:** 692,510 announced cuts, **41% below** the 1.17M in Jan–Nov 2025 and the lowest since 2023. AI was cited for **142,393 (about 21%)**, up **160%** from 54,694 in Jan–Nov 2025. Cumulative AI-attributed cuts since 2023: **214,218** — [CFO Dive, Dec 2026](https://www.cfodive.com/news/ai-related-job-cuts-resurge-november-layoffs/876337/); [IBTimes](https://www.ibtimes.com/us-job-cuts-ai-november-2026-3810542); [HCAMag](https://www.hcamag.com/us/specialization/recruitment/ai-job-cuts-near-21000-the-highest-monthly-total-since-may/600171).
  - **November 2026:** 75,321 cuts, of which **20,992 (28%)** cited AI. October had only 1,265 AI-cited cuts — same sources.
  - **Sector:** technology leads 2026 with 178,450 cuts (26%). **"Economic conditions" (155,638)** remains the top reason year to date — [IBTimes](https://www.ibtimes.com/us-job-cuts-ai-november-2026-3810542).
  - **AI as the #1 monthly reason:**
    - March 2026: 15,341 of 60,620 cuts — [Search Engine Journal](https://searchenginejournal.com/ai-leads-all-reasons-for-u-s-job-cuts-in-march-report-says/571065)
    - April 2026: 21,490, more than 25% — [CBS News](https://www.cbsnews.com/news/ai-layoffs-job-cuts-challenger-report-april-2026/)
    - May 2026: a record **38,579** — [Fox Business](https://foxbusiness.com/economy/ai-remains-top-reason-us-job-cuts-third-straight-month-employers-axed-97000-workers-may); [CFO Dive](https://www.cfodive.com/news/ai-cited-top-reason-us-job-cuts-third-straight-month/822029/)
  - **Full-year 2025:** AI-attributed cuts of about **54,836** — [eWeek](https://eweek.com/news/ai-top-reason-us-job-cuts-may-2026). Secondary sources differ slightly between 54,694 and 54,836, because the first is a Jan–Nov figure and the second a full-year figure.
  - **Caveat (Andy Challenger):** whether or not individual jobs are replaced by AI, the money for those roles is being redirected to AI — [HCAMag](https://www.hcamag.com/us/specialization/transformation/ai-blamed-for-112713-job-cuts-but-the-labor-data-isnt-buying-it/594129).
- **[ANNOUNCED] Company cases**
  - **Block (26 Feb 2026):** cut about **4,000** employees, nearly half its workforce, framed explicitly as a bet on AI productivity — [Axios](https://www.axios.com/2026/02/26/block-layoffs-ebay-dorsey-amazon-facebook).
  - **Salesforce:** cut about **4,000 support roles in 2025** and hundreds more from February 2026. Benioff said AI does **30–50%** of the work at the company — [CBS News](https://www.cbsnews.com/news/ai-layoffs-2026-artificial-intelligence-amazon-pinterest).
  - **Amazon:**
    - About **14,000** corporate cuts (about 4% of corporate staff) in October 2025; Reuters had reported up to 30,000 — [NPR, Oct 2025](https://www.npr.org/2025/10/28/nx-s1-5588545/amazon-layoffs-corporate-workers-ai); [TechCrunch](https://techcrunch.com/2025/10/28/amazon-to-cut-14000-corporate-jobs).
    - Jassy wrote in June 2025 that AI "will reduce our total corporate workforce" — [Inc.](https://www.inc.com/jason-aten/amazon-just-announced-14000-layoffs-ceo-andy-jassy-meant-it-when-he-said-ai-would-replace-jobs/91256885).
    - A further **16,000** cuts in January 2026; the memo framed them as reducing bureaucracy, not AI — [CBS News](https://www.cbsnews.com/news/ai-layoffs-2026-artificial-intelligence-amazon-pinterest).
  - **Coinbase** cut 14% of staff in May (year unverified in search, likely 2026), "largely because of AI". **Standard Chartered, Pinterest, CrowdStrike and Chegg** also cited AI — [CBS News](https://www.cbsnews.com/news/ai-layoffs-2026-artificial-intelligence-amazon-pinterest).
  - **Klarna:** said its AI assistant did the work of **700 agents** and froze hiring for more than 12 months. In 2025 it began rehiring humans in a flexible, "Uber-type" model after quality concerns — [Entrepreneur](https://www.entrepreneur.com/business-news/klarna-ceo-reverses-course-by-hiring-more-humans-not-ai/491396); [CX Dive](https://www.customerexperiencedive.com/news/klarna-reinvests-human-talent-customer-service-AI/747586/). The CEO disputes the "reversal" framing — [CMSWire](https://www.cmswire.com/contact-center/klarna-ceo-were-giving-ai-more-customer-service-work-not-less/).
  - **IBM:**
    - 2023: paused hiring for back-office roles; about **7,800** roles were "replaceable" — [Bloomberg](https://www.bloomberg.com/news/articles/2023-05-01/ibm-to-pause-hiring-for-back-office-jobs-that-ai-could-kill).
    - 2025: the CEO said AI replaced hundreds of HR staff and total headcount rose as savings were redirected into programmers and sales — [Entrepreneur](https://www.entrepreneur.com/business-news/ibm-ceo-ai-replaced-hundreds-of-human-resources-staff/491341).
    - 2026: tripled entry-level hiring — [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/ibm-triples-entry-level-hires-for-2026-despite-ai-adoption-bucking-industry-trends-chief-hr-officer-says-that-ai-can-do-most-entry-level-jobs-but-work-still-requires-a-human-touch).
- **Macro attribution (Goldman Sachs).** AI has reduced US monthly payroll growth by about **16,000 jobs** over the past year and raised unemployment by about **0.1pp** — [Goldman Sachs](https://www.goldmansachs.com/insights/articles/how-will-ai-affect-the-us-labor-market).
- **Fed surveys.** An Atlanta Fed executive survey (March 2026) found little evidence of near-term aggregate employment declines, though large firms anticipate cuts. Cited via the Fed's AI evidence hub — [Federal Reserve, Nov 2026](https://www.federalreserve.gov/econres/feds/artificial-intelligence-and-the-us-economy-current-evidence.htm). Page not fetched; content from search excerpt.
- **ECB (euro area SAFE survey, 6,000+ firms).** No evidence of aggregate labour shedding. Heavy AI users are about **4% more likely to hire** — [ECB blog, Mar 2026](https://ecb.europa.eu/press/blog/date/2026/html/ecb.blog20260304~d9e34fc95f.en.html); [ECB Economic Bulletin box 2026/2](https://ecb.europa.eu/press/economic-bulletin/focus/2026/html/ecb.ebbox202602_06~c9f485c478.en.html).

### Inferences
- AI-attributed cuts, at about 142k in 2026, are a small share of a **US labour market of roughly 160M**.
- "AI" is increasingly a **budget-reallocation narrative**: AI capex funded by cutting opex headcount.
- The clearest real displacement is in **customer support, HR/back-office and tech roles**.
- Klarna shows the risk of over-automating customer-facing work.

### Gaps
- The December 2026 and full-year 2026 Challenger figures had not been released when searched.
- **Duolingo**'s "AI-first" contractor policy (2025) was not covered by the searches. It is reported in the press, but no source was retrieved here, so it is not cited.
- No Europe or Asia equivalent of Challenger AI-attribution counts was found.

## 5. Macro productivity: is AI visible in the statistics?

### Takeaway
Not yet in a clearly attributable way. Fed research in November 2026 says AI's aggregate productivity effect is "small so far". The recent US productivity pickup is narrow and largely predates generative AI. Forecasts range from about 0.1pp a year (CBO) to 1.8pp a year (Anthropic).

### Cited Findings
- **Federal Reserve Board (FEDS 2026-074, updated Nov 2026).** AI's effect on aggregate productivity growth "appears to be small so far". The recent pickup likely reflects pre-generative-AI factors — [FEDS 2026-074](https://www.federalreserve.gov/econres/feds/files/2026074pap.pdf); [Fed hub](https://www.federalreserve.gov/econres/feds/artificial-intelligence-and-the-us-economy-current-evidence.htm); [Fed Note, Jul 2026](https://federalreserve.gov/econres/notes/feds-notes/the-ai-buildout-and-the-economy-publicly-available-data-to-assess-ais-impact-20260717.html). Search excerpts only.
- **St. Louis Fed (Jul 2026).**
  - Utilization-adjusted TFP grew only **0.07%** in the four quarters to Q1 2026.
  - Earlier work estimated generative AI added about **1.1%** to productivity by late 2024; overall US productivity growth was 2.3% in 2024 and 1.6% in 2023.
  - Sources: [St. Louis Fed, Jul 2026](https://www.stlouisfed.org/on-the-economy/2026/jul/ai-productivity-what-firms-say-earnings-calls); [Fortune, 31 Jul 2026](https://fortune.com/2026/07/31/ai-productivity-doesnt-show-up-in-data-earnings-calls-st-louis-fed).
- **Kansas City Fed.** The productivity pickup is "not yet broad-based"; a few industries account for most of it (via search summary of Fed hub). **San Francisco Fed (Feb 2026):** most macro studies find limited evidence of a significant AI effect — [FRBSF Economic Letter 2026-06](https://www.frbsf.org/wp-content/uploads/el2026-06.pdf).
- **[FORECAST] CBO** assumes generative AI adds about **+0.1pp a year to TFP** over the next decade. **Anthropic (Nov 2025)** estimates **+1.8pp a year** in labour productivity — both via [BMO Economics](https://economics.bmo.com/en/publications/detail/af5d566a-afe5-4423-ac06-76be99060018) (sell-side secondary source).
- **[FORECAST] Goldman Sachs.** About **+15%** to the labour-productivity level in the US and developed markets at full adoption. **6–7%** of jobs displaced over the adoption period (range 3–14%). Unemployment rises about **0.5–0.6pp** temporarily. About **25%** of US work hours are automatable — [Goldman Sachs](https://www.goldmansachs.com/insights/articles/how-will-ai-affect-the-us-labor-market); [Fortune, Jan 2026](https://fortune.com/2026/01/13/humans-could-go-the-way-of-horses-goldman-ai-job-apocalypse-unemployment/).
- **[FORECAST] IMF.** About **40%** of jobs globally are exposed to AI: about **60%** in advanced economies and about 23–26% in low-income countries. AI could raise annual output in **advanced Asian economies by 0.5–1pp** — [IMF blog, Jan 2026](https://www.imf.org/en/blogs/articles/2026/01/14/new-skills-and-ai-are-reshaping-the-future-of-work); [People Matters](https://www.peoplematters.in/news/ai-and-emerging-tech/ai-threatens-40percent-of-jobs-globally-imf-chief-warns-of-risks-to-young-workers-52679).
- **[FORECAST] WEF Future of Jobs 2025 (Jan 2025).**
  - **170M** jobs created and **92M** displaced by 2030 (net **+78M**, about 7%).
  - **39%** of core skills will change by 2030; **59 of 100** workers will need reskilling.
  - The skills gap is the top barrier for **63%** of employers.
  - Sources: [WEF press release](https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/); [WEF report](https://www.weforum.org/publications/the-future-of-jobs-report-2025/).
- **OECD (Jul 2026).** Total OECD employment hit a record in May 2026, with unemployment at **4.9%** — [OECD press release](https://www.oecd.org/en/about/news/press-releases/2026/07/oecd-job-markets-remain-strong-but-real-wages-are-lagging.html).

### Inferences
- A "productivity J-curve" is plausible: firms are investing (capex) while measured output gains lag.
- For 2026 planning, treat macro uplift as unproven. Firm-level ROI has to be shown by the firm itself.

### Gaps
- No 2026 Eurostat or Asian national-accounts analysis attributing productivity to AI was found.

## 6. Employee usage, "shadow AI", agents, wellbeing and skills

### Takeaway
Use is now majority behaviour among white-collar workers: **74%** of frontline staff in BCG's 2026 survey, and **39%** of all US employed adults weekly. About **45–60%** use unapproved tools. Agent use is growing fast from a low base (Microsoft: **15x** active agents year on year). The wellbeing evidence is thin and mostly from vendor surveys.

### Cited Findings
- **Microsoft Work Trend Index 2026 (5 May 2026; 20,000 AI-using workers in 10 countries, plus Microsoft 365 telemetry, with Harvard Business School)**
  - Active agents on Microsoft 365 rose **15x** year on year, and **18x** in large enterprises.
  - "Frontier Professionals" are about **16%** of workers globally.
  - **80%** of Frontier Professionals say their manager makes space for experimentation, against **61%** of others.
  - The report describes a "Transformation Paradox": employees are ahead of their organisations.
  - Sources: [Microsoft WorkLab](https://microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization); [Microsoft Asia](https://news.microsoft.com/source/asia/2026/06/08/2026-work-trend-index-report-reveals-how-frontier-firms-are-rebuilding-the-operating-model-for-the-age-of-ai/).
- **Anthropic Economic Index**
  - **Jan 2026** (Nov 2025 data): augmentation **52%** (+5pp), automation **45%** (−4pp) on Claude.ai — [Anthropic, Jan 2026](https://www.anthropic.com/research/anthropic-economic-index-january-2026-report).
  - **Mar 2026** (Feb 2026 data): Claude.ai shifted slightly toward augmentation. Coding work is moving from augmentative chat to **automated API workflows**, which points to enterprise automation via agents. The top 10 tasks were 19% of traffic — [Anthropic, Mar 2026](https://www.anthropic.com/research/economic-index-march-2026-report).
- **Shadow AI (2026 surveys, not comparable with each other)**
  - **BlackFog** (Jan 2026, 2,000 UK/US workers): **49%** use unapproved AI tools; **51%** have connected AI tools to work systems without IT approval — [CIO](https://www.cio.com/article/4124760/roughly-half-of-employees-are-using-unsanctioned-ai-tools-and-enterprise-leaders-are-major-culprits.html).
  - **Ricoh:** **45%** use shadow AI at least monthly — [Tech Insider](https://tech-insider.org/shadow-ai-45-percent-workers-ricoh-deloitte-2026/).
  - **Deloitte UK 2026:** **46%** of generative AI users use free tools at work; **17%** pay for their own — [Deloitte UK](https://www.deloitte.com/uk/en/issues/generative-ai/genai-workforce-survey-shadow-ai.html).
  - **TrustedTech:** **65%** of decision-makers use shadow AI, against **31%** of other employees — [Help Net Security, May 2026](https://www.helpnetsecurity.com/2026/05/25/trustedtech-workplace-shadow-ai-use-report/).
  - **Nexos.ai/Cint** (Nov 2026, 1,002 US workers): **59%** used non-provided or unapproved AI. **81%** of those whose employer does provide tools still used an unapproved one — [Unite.AI](https://www.unite.ai/nexos-ai-survey-personal-ai-agents-at-work/).
- **Wellbeing and trust**
  - Workslop lowers how recipients see their colleagues — [Axios 2025](https://www.axios.com/2025/09/24/ai-workslop-workplace-efficiency-study).
  - **Zety (Jan 2026, n=1,000 US):** **55%** received workslop from a manager; **85%** say it damages trust. **Zety (Feb 2026):** workslop adds to stress (29%) and burnout (21%). Both are vendor surveys — [HR Dive](https://www.hrdive.com/news/workslop-AI-attitudes-changing-widespread-zety/812683/); [Zety](https://zety.com/blog/rise-of-workslop-report).
  - OECD: worry about job loss is higher among less-educated workers — [OECD employment impact of AI](https://www.oecd.org/en/publications/the-employment-impact-of-ai_2d7de510-en/full-report.html).
- **Skills.** WEF: **39%** of skills will change by 2030 — [WEF](https://www.weforum.org/press/2025/01/future-of-jobs-report-2025-78-million-new-job-opportunities-by-2030-but-urgent-upskilling-needed-to-prepare-workforces/). The IMF finds demand for AI skills is about twice as high in exposed jobs — [Nation Thailand (IMF, Oct 2026)](https://www.nationthailand.com/business/tech/40072171).

### Inferences
- Shadow AI is roughly half the workforce. Employees, including executives, outpace their firms' governance, which creates both data risk and a demand signal for sanctioned agent platforms.
- The shift of API traffic from augmentation toward automation is early evidence that agentic workflows are moving into production.

### Gaps
- No peer-reviewed 2026 longitudinal study on AI and burnout or wellbeing was found.

## 7. How companies redeploy staff

### Takeaway
The documented pattern is to **freeze hiring or cut in automatable functions (support, HR, back-office) and redirect budget to engineers, sales and AI**: IBM, Salesforce and Amazon. Workers take on new oversight and integration tasks (Denmark data). Most firms lack a deliberate plan for freed time.

### Cited Findings
- **IBM:** hundreds of HR roles replaced by AI, with total headcount up as hiring moved to programmers and sales — [Entrepreneur, May 2025](https://www.entrepreneur.com/business-news/ibm-ceo-ai-replaced-hundreds-of-human-resources-staff/491341).
- **Challenger:** money for AI-affected roles is being "redirected" — [HCAMag](https://www.hcamag.com/us/specialization/transformation/ai-blamed-for-112713-job-cuts-but-the-labor-data-isnt-buying-it/594129). **Pinterest** cited reallocation of resources to AI — [CBS News](https://www.cbsnews.com/news/ai-layoffs-2026-artificial-intelligence-amazon-pinterest).
- **Denmark admin data:** new tasks in AI oversight and integration, and moves of adopters into higher-paid, AI-relevant occupations. Firm-led investment boosts adoption and narrows demographic gaps — [NBER w33777](https://www.nber.org/papers/w33777); [BFI](https://bfi.uchicago.edu/working-paper/large-language-models-small-labor-market-effects/).
- **BCG 2026:** **66%** of users get no direction on reclaimed time — [BCG](https://www.bcg.com/press/3june2026-ai-reshaping-jobs-faster-than-companies-reshaping-work).
- **Microsoft WTI 2026:** "Frontier Firms" rebuild operating models around human–agent teams rather than layering AI on top — [Microsoft WorkLab](https://microsoft.com/en-us/worklab/work-trend-index/agents-human-agency-and-the-opportunity-for-every-organization).
- **Klarna:** moved to hybrid AI plus a flexible human pool after a quality backlash — [CX Dive](https://www.customerexperiencedive.com/news/klarna-reinvests-human-talent-customer-service-AI/747586/).

### Inferences
- Realised value comes from **work redesign plus redeployment**, not tool rollout alone.

### Gaps
- No systematic dataset on redeployment and retraining rates was found; the evidence is anecdotal or company-reported.

## 8. Regional splits (US / Europe / Asia / Middle East)

### Takeaway
The US has the richest measured evidence (payroll, Challenger, Fed). Europe shows lower firm adoption (**20%** of EU firms) and **no** job shedding (ECB). Asia and the Middle East lead in self-reported usage (India, the GCC) and in per-capita Claude usage (Israel, Singapore, South Korea), but have little causal labour-market evidence.

### Cited Findings
- **US:** see sections 2–5. Weekly generative AI use is **39.2%** of employed adults (Q2 2026) — [FRBSF/St. Louis Fed](https://www.frbsf.org/research-and-insights/publications/system-research-st-louis-fed/2026/10/new-survey-findings-ai-adoption-effects-employment-productivity/).
- **Europe**
  - **20.0%** of EU firms with 10+ employees used AI in 2025, up from 13.5% in 2024. **Denmark 42%**, Romania 5.2%; large firms **55%** — [Eurostat, Dec 2025](https://ec.europa.eu/eurostat/web/products-eurostat-news/w/ddn-20251211-2).
  - ECB: AI adoption is positively associated with employment growth — [ECB blog](https://ecb.europa.eu/press/blog/date/2026/html/ecb.blog20260304~d9e34fc95f.en.html).
  - Denmark admin data: precise null effects on wages and hours — [NBER w33777](https://www.nber.org/papers/w33777).
- **Asia**
  - Microsoft WTI 2026: **1 in 3** Indian AI users work with agents on multi-step work; Malaysia **24%**, Hong Kong **18%** "Frontier" — [Microsoft India](https://news.microsoft.com/source/asia/2026/09/03/indias-ai-advantage-is-human-microsoft-work-trend-index-2026-finds-india-among-the-worlds-leading-frontier-workforces/).
  - Per-capita Claude use: **Singapore 4.57x**, Australia 4.10, South Korea 3.73 — [Anthropic, Sep 2025](https://www.anthropic.com/research/anthropic-economic-index-september-2025-report).
  - IMF: AI could add **0.5–1pp** a year to output in advanced Asia; developing Asia needs 150M jobs over the decade — [IMF](https://www.imf.org/en/blogs/articles/2026/01/14/new-skills-and-ai-are-reshaping-the-future-of-work).
- **Middle East**
  - BCG 2026: **93%** of GCC frontline employees use AI weekly; **58%** save at least 8 hours a week, against a **42%** global average (self-reported) — [Zawya](https://www.zawya.com/en/press-release/research-studies/the-gcc-leads-global-ai-adoption-with-93-of-frontline-employees-using-ai-weekly-bcg-report-finds-475233); [Khaleej Times](https://www.khaleejtimes.com/business/more-than-9-out-of-10-uae-and-gcc-employees-use-ai-says-report?amp=1).
  - **Israel** has the highest per-capita Claude usage (AUI **7.0**) — [Anthropic, Sep 2025](https://www.anthropic.com/research/anthropic-economic-index-september-2025-report).

### Inferences
- High self-reported GCC and India usage is consistent with young, digitally native and expatriate-heavy workforces. Self-reports are probably inflated relative to measured savings, as the US gap between survey and representative data shows.

### Gaps
- No administrative or payroll studies of AI's employment effects were found for Asia or the Middle East.
- No Challenger-style layoff attribution exists outside the US.
