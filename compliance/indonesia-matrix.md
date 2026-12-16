# Indonesia: compliance matrix (working draft)

Prepared 6 December 2026 for planning, not legal advice. VERIFY items need a check against current regulations with Indonesian counsel.

| Framework | What it asks | Applies? | Current state | Gap / action | Owner |
|---|---|---|---|---|---|
| UU PDP (Law 27/2022 on Personal Data Protection; obligations in force since Oct 2024) | Controller/processor duties, processing records, DPIA for high-risk processing, breach notification within 3 x 24 hours, cross-border transfer conditions | Yes when processing personal data of people in Indonesia | Not assessed | Map our processor role (as for GDPR); breach-notification commitment in the DPA that lets the customer meet 72 h; transfer basis for relay metadata | Legal |
| UU PDP implementing regulation (VERIFY status) and the PDP agency | Detailed rules and supervision | Yes | Unknown | Track issuance; adjust DPA | Legal |
| PSE registration (GR 71/2019; MOCI Reg. 5/2020 as amended) | Private electronic system operators serving users in Indonesia register with Komdigi (formerly Kominfo) | Likely if we offer a service accessed by users in Indonesia; less clear when software runs only on customer hardware | Not registered | Counsel to confirm whether an on-premise licence plus a relay counts as a PSE; register before launch if yes | Legal |
| Public-scope ESO data location (GR 71/2019) | Public-scope electronic systems manage and store data in Indonesia, with limited exceptions | Applies to government customers' systems | Our model fits: deployment on the agency's own hardware in-country | State in the government pack; confirm the relay can be hosted in Indonesia or disabled for public-scope deployments | CTO |
| SPBE (Presidential Reg. 95/2018; national architecture under Perpres 132/2022, VERIFY) | Government electronic systems follow the national SPBE architecture, use of national data centre and government cloud where required | For government projects | Not assessed | Position as on-premise application inside the agency's SPBE architecture; integrator partner | Management |
| BSSN guidance and SNI ISO/IEC 27001 | Security requirements for government ICT; ISO 27001 often requested | For government projects | Preparation started | ISO 27001; check BSSN product certification (VERIFY scheme for cryptographic modules) | CTO |
| Cryptography | National crypto policy for government classified data (BSSN) | Possibly for classified use | Not assessed | Do not pitch for classified information until BSSN position is known | Management |
| Local content (TKDN) in government procurement | Preference for local content in public tenders | When bidding | None | Local partner / integrator | Management |

## Questions for Indonesian counsel

1. Does an on-premise deployment with a Singapore-hosted relay make Wise Data a PSE?
2. Can the relay be hosted in Indonesia, or must it be disabled, for public-scope customers?
3. Is BSSN certification of the cryptographic module needed for any government use we target?
