# Wise Data claims register (public website)

Status vocabulary: VERIFIED IN PRODUCTION · IMPLEMENTED, NOT PRODUCTION-VERIFIED · PILOT · PLANNED · UNVERIFIED · NOT SUPPORTED · REQUIRES LEGAL REVIEW.
Evidence reviewed: Ghostdrive Whitepaper 3.0 (Nov 2026), llms.txt, the wisedata.sg site and its build sources. No source code or infrastructure of Wise Office was available to this review, so every Wise Office item below that depends on code is UNVERIFIED until the technical owner confirms it.

| ID | Claim (as published) | Status | Evidence / limit | Owner |
|---|---|---|---|---|
| C1 | Wise Data Pte. Ltd., UEN 202317584K, Singapore | Corporate record, to be confirmed | Footer, legal pages | Management |
| C2 | Wise Office is set up on hardware the customer owns; Wise Data does not host customer data or rent compute | Stated by management (Dec 2026) | Needs deployment documentation | CTO |
| C3 | Files encrypted on the device with AES-256-GCM | Whitepaper 3.0: live for Ghostdrive; Wise Office usage UNVERIFIED | Wise Office build to confirm same path | CTO |
| C4 | Hybrid X25519 + ML-KEM-768 key establishment in supported sealed-sharing flows | Whitepaper 3.0: live in sealed messages; scope of Wise Office use UNVERIFIED | Not every flow; signatures are Ed25519 (classical) | CTO |
| C5 | Payments, new recipients, access changes, deletions wait for a person; one stop control | UNVERIFIED in code; described in product docs | Application policy vs architecture enforcement to be separated | CTO |
| C6 | Ghostdrive core published under Apache-2.0 or MIT | Whitepaper 3.0 §13 | Applications are not in the public repository | Legal |
| C7 | No certification, no independent audit completed | True per management and whitepaper | Must stay until a report exists | Management |
| C8 | PDPC Trustmark, IM8, Cyber Trust, AI Verify, ISO 27001, SOC 2 | PLANNED / starting; named as assessment targets only | Not claimed as held | Management |
| C9 | EU/Indonesia (GDPR, NISG 2026, EU AI Act, UU PDP, PSE) | PLANNED assessments; REQUIRES LEGAL REVIEW | No legal opinion obtained | Legal |
| B1 | BLOCKED: "quantum-proof", "fully compliant", "government approved", "military grade", "zero-knowledge", "no external access" | NOT SUPPORTED | Whitepaper: AI operators can read prompts; relays see metadata; sign is not a qualified e-signature | — |
