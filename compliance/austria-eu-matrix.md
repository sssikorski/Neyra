# Austria and EU: compliance matrix (working draft)

Prepared 6 December 2026 for planning, not legal advice. Every "applies" column is a hypothesis for local counsel to confirm.
Items marked VERIFY need a check against the current official text before anyone relies on them.

## Roles Wise Data would hold

| Situation | GDPR role | Notes |
|---|---|---|
| Customer content in Wise Office / OnWise | None for content (cannot read it); processor for relay metadata, accounts and support | Content is encrypted on customer devices; keys never reach Wise Data |
| Website enquiries and sales contacts | Controller | Privacy policy covers this (PDPA-based; add GDPR section before EU marketing) |
| Deployment and support on customer hardware with remote access | Processor | Any remote session that can see decrypted data makes Wise Data a processor for that session; prefer customer-supervised access |

## Matrix

| Framework | What it asks of a supplier like us | Applies? | Current state | Gap / action | Owner |
|---|---|---|---|---|---|
| GDPR Art. 28 (processor terms) | Written DPA with the Art. 28(3) content | Yes, for EU customers | DPA summary on /dpa/; draft template in `dpa-template.md` | Lawyer to finalise; add EU SCCs module 2/3 annex | Legal |
| GDPR Art. 32 (security of processing) | Appropriate technical and organisational measures, documented | Yes | Measures described on /trust/ | Write the TOMs annex; evidence for each control | CTO |
| GDPR Ch. V (transfers) | Transfer tool for data leaving the EEA (Singapore has no adequacy decision) | Yes, for relay metadata and support data | None in place | SCCs + transfer impact assessment; consider EU-hosted relay option | Legal / CTO |
| GDPR Art. 27 (EU representative) | Non-EU controller/processor offering services to people in the EU appoints a representative, unless an exemption applies | Likely, once we actively serve EU customers | None | Appoint representative before first EU contract | Legal |
| GDPR Art. 30 (records) | Record of processing activities as processor | Yes | None | Create RoPA | Privacy |
| NIS 2 / Austria NISG 2026 (VERIFY in-force date and supplier provisions) | Essential/important entities must manage supply-chain risk; they pass requirements down to suppliers by contract | Indirect: we are a supplier to in-scope entities; probably not an in-scope entity ourselves (size, sector) | None | Prepare a supplier security pack: incident notification commitment (customer needs to meet 24 h early warning), vulnerability handling, access controls, MFA, cryptography policy, business continuity | CTO |
| EU AI Act (VERIFY application dates; the digital omnibus proposal may shift high-risk dates) | Depends on role: provider or deployer; general-purpose model obligations sit with model providers | We integrate third-party / open models; customer is deployer. Public-sector uses can be high-risk under Annex III (e.g. access to public services) | No mapping yet | Role analysis per use case; AI literacy (Art. 4) material; transparency notices for agents that write to people; logging to support deployers | Product / Legal |
| eIDAS (qualified e-signatures) | Only qualified trust service providers issue QES | Wise Sign is not QES | Stated on /trust/ and Sign pages | Keep the limit stated; integrate a QTSP if Austrian buyers require QES | Product |
| Austrian public procurement (BVergG 2018) | Tender conditions, suitability evidence, often ISO 27001 | When bidding | None | Procurement pack (see `procurement-pack.md`); partner with an Austrian integrator for local presence | Management |
| ISO/IEC 27001 | Certified ISMS | Expected by most EU public buyers | Preparation started | See `certification-plan.md` | Management |

## Questions for Austrian counsel

1. Is Wise Data itself in NISG 2026 scope in any customer scenario (e.g. as managed service provider)?
2. Do we need an EU representative before the first pilot, or only once we "offer" services in the EU?
3. Which public-sector use cases on our list would count as high-risk under the AI Act, and what does that require of us as supplier?
4. Does the Austrian Federal Procurement Agency (BBG) framework route make sense, or direct tenders?
