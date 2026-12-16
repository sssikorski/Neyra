# Wise Data: which audits, certifications and licences we actually need

December 2026. Internal working document for the founders.

## The starting point: what we are, and what we are not

Wise Office is installed on the client's own hardware (NVIDIA DGX Spark nodes in the client's office). Data, keys, open-source AI models and agents all run there. Wise Data has:

- no cloud service that holds client data;
- no account database and no admin access to client nodes;
- no keys, so nothing we could hand over or leak.

Most of the usual "trust the vendor" certifications are built for cloud and outsourcing providers that hold or process customer data. They are not what our clients need from us.

What a client does have to trust is **the software we ship and the way we ship it**: the code, the updates, the signing keys, and the people who install and support the system. Our compliance should prove exactly that, and nothing more.

## What we need

| Priority | What | Why it matters for us | When | Budget |
|---|---|---|---|---|
| 1 | **Penetration tests** by a CREST-accredited, CSA-licensed firm: node, web, desktop and mobile clients, the update channel. Two rounds with retests | Every regulated buyer asks for the latest pen test report. MAS TRM expects banks to test what they deploy, and our report saves them that work | Months 3 and 12 | $60K |
| 2 | **Supply-chain security**: release signing key in an HSM, reproducible builds, SBOM with every release, signed updates | In an on-prem zero-knowledge product, the update channel is the one path into the client. This is our real attack surface | Months 1–6 | $30K |
| 3 | **Public bug bounty** | Continuous outside testing of the open core, cheaper than any audit | From month 6 | $30K |
| 4 | **CSA Cyber Trust mark** | Singapore's own certification for an organisation's cybersecurity, recognised by local buyers and agencies, with CSA co-funding | Month 6 | $20K |
| 5 | **ISO/IEC 27001** for Wise Data as a company (development, release, support) | Bank and large-enterprise procurement checklists still ask for it, even for on-prem vendors | Month 12 | $40K |
| 6 | **Export-control classification and permits** (Singapore Strategic Goods Control, Category 5 Part 2, information security). Singapore Customs uses a cryptographic questionnaire for this | Wise Office contains strong encryption. Shipping or transferring it to Indonesia and Malaysia may need a permit. This is a legal requirement, not a nice-to-have | Before the first sale outside Singapore | in legal, $70K |
| 7 | **PDPA programme**: Data Protection Officer, policies | Required for every Singapore company. Small, since we hold only business contact data | Month 1 | in legal |
| 8 | **MAS TRM due-diligence pack** for banks and insurers: security whitepaper, pen test summary, SBOM, secure development description, source-code escrow | Banks must assess their technology vendors. A ready pack shortens every sale by months | Month 6 | in legal |
| 9 | **Open-source model licence review** | We pre-install open models on client hardware. Licences differ (Apache 2.0 vs custom licences with use restrictions). Ship only models whose licence allows it | Month 1 | in legal |
| 10 | **Payment Services Act opinion** | The consumer Ghostdrive network uses wallets and on-chain payments. The enterprise Wise Office build must run without tokens or wallets, and a legal opinion should confirm we need no MAS licence | Month 1 | in legal |
| 11 | **Contracts**: licence agreement (EULA), support SLA, MSA | Enterprise sales cannot close without them | Month 3 | in legal |
| 12 | **AI governance**: alignment with IMDA's Model AI Governance Framework for Agentic AI, testing with AI Verify | Voluntary, but our agents act on company systems. Shows that human approval and limits are by design | Month 9 | $10K |
| 13 | **Insurance**: cyber and professional indemnity (tech E&O) | Enterprise contracts require it | Month 3 | $25K |
| 14 | **Trademarks** in Singapore, Indonesia, Malaysia | Protects Wise Office and Wise Data | Month 1 | $15K |

Total trust and compliance: **$300K**, of which legal and regulatory work (items 6–11) is $70K.

## What we do not need now, and why

| Item | Why not |
|---|---|
| **Independent cryptography audit** | Ghostdrive uses only published, standardised algorithms (FIPS 203, 204, AES-256-GCM, X25519, Ed25519), the core is open, and the protocol and test vectors are published. Pen tests plus a public bug bounty cover the practical risk. If a bank later requires a crypto review, it can be scoped for that client |
| **SOC 2 Type II** | SOC 2 reports on a service organisation that stores or processes customer data. We do not: everything runs on the client's premises. ISO 27001 and the Cyber Trust mark cover our own company |
| **ISO/IEC 42001** | Useful for companies that run AI services. Our models run on the client's hardware under the client's control. IMDA alignment and AI Verify give the signal for a fraction of the cost |
| **Indonesia PSE registration** | Applies to operators of electronic systems serving users in Indonesia. With on-prem delivery, the client operates the system. Needed only if we run an online service there |
| **MTCS SS 584** | Singapore's cloud security standard. We are not a cloud provider |

## Later, when a specific market asks for it

- **Common Criteria** through CSA's Singapore Common Criteria Scheme (SCCS): for government and defence buyers. Seed stage, once there is a concrete tender.
- **FIPS 140-3**: only for US government or buyers that require it. The cheaper path is to build on an already validated cryptographic module rather than certify our own.

## How to say it to investors and clients

"Wise Office runs on the client's premises, and we hold no client data or keys. So we invest in what clients actually rely on: independently tested software, a secure release and update chain, and Singapore's Cyber Trust and ISO 27001 certifications for our own company."

## Sources

- Singapore Customs, Strategic Goods Control: overview, permit and registration requirements, strategic goods guidebook (Category 5 Part 2, "Information Security"), cryptographic questionnaire. customs.gov.sg
- CSA, Cyber Trust and Cyber Essentials marks: certification and funding support. csa.gov.sg
- MAS Technology Risk Management Guidelines (2021): third-party due diligence, source code review, security testing. mas.gov.sg
- MAS, Payment Services Act 2019 and licensing guidelines PS-G01. mas.gov.sg
- IMDA, Model AI Governance Framework for Agentic AI, v1.5 (May 2026). imda.gov.sg
- CSA, Singapore Common Criteria Scheme. csa.gov.sg
- Price ranges: see WiseData-PreSeed-Budget.md.

This is a planning document, not legal advice. Items 6 and 10 need confirmation from a Singapore law firm.
