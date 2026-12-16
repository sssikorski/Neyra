# Data Processing Agreement: template draft

DRAFT, 6 December 2026. Prepared as a starting point for counsel. Not reviewed by a lawyer. Do not send to a customer
until it has been. Square brackets mark choices to make per contract.

---

**Between** [Customer legal name], [address] ("**Customer**") **and** Wise Data Pte. Ltd., UEN 202317584K,
883 North Bridge Road, #17-05, Southbank, Singapore 198785 ("**Wise Data**").

This Data Processing Agreement ("**DPA**") forms part of the order form dated [date] (the "**Agreement**").

## 1. Scope and roles

1.1 This DPA applies to personal data that Wise Data processes on behalf of the Customer in providing the services
under the Agreement ("**Customer Personal Data**"), described in Annex 1.

1.2 Customer content in Wise Office and OnWise is encrypted on the Customer's devices with keys that Wise Data does
not receive. Wise Data cannot access that content and does not process it in readable form. Customer Personal Data
under this DPA is therefore limited mainly to account data, connection metadata at the Wise Data relay, and support
communications, unless Annex 1 says otherwise.

1.3 For Customer Personal Data, the Customer is the controller (GDPR) or organisation (PDPA), and Wise Data is the
processor (GDPR) or data intermediary (PDPA).

## 2. Instructions

2.1 Wise Data processes Customer Personal Data only on the Customer's documented instructions, which are the Agreement,
this DPA and the Customer's use and configuration of the services, unless law requires otherwise; in that case
Wise Data informs the Customer first unless the law prohibits it.

2.2 Wise Data tells the Customer promptly if, in its opinion, an instruction infringes applicable data protection law.

## 3. Confidentiality

Wise Data ensures that persons authorised to process Customer Personal Data are bound by confidentiality.

## 4. Security

4.1 Wise Data implements the technical and organisational measures in Annex 2, and may update them provided the
overall level of protection does not decrease.

4.2 Remote access by Wise Data to Customer systems takes place only when the Customer requests or approves it, and
[under the Customer's supervision / through the Customer's access tool].

## 5. Subprocessors

5.1 The Customer authorises the subprocessors listed at wisedata.sg/subprocessors as at the date of the Agreement.

5.2 Wise Data gives at least 30 days' notice before adding or replacing a subprocessor that processes Customer Personal
Data. The Customer may object on reasonable data protection grounds within that period; the parties then discuss in
good faith, and if no solution is found the Customer may terminate the affected service and receive a pro-rata refund
of prepaid fees.

5.3 Wise Data imposes on each subprocessor data protection obligations no less protective than this DPA and remains
responsible for its subprocessors.

## 6. Personal data breaches

6.1 Wise Data notifies the Customer without undue delay, and in any event within [24 / 48] hours, after becoming aware
of a breach affecting Customer Personal Data.

6.2 The notice includes, as far as then known, the nature of the breach, categories and approximate numbers of
individuals and records, likely consequences, and measures taken or proposed. Wise Data supplements it as information
becomes available, so the Customer can meet its own obligations (PDPC within 3 calendar days of assessment under the
PDPA; supervisory authority within 72 hours under the GDPR; UU PDP within 3 x 24 hours where it applies).

## 7. Assistance

Wise Data assists the Customer, taking into account the nature of the processing, with requests from individuals,
data protection impact assessments and prior consultations, and with the Customer's security obligations.

## 8. International transfers

8.1 Where Customer Personal Data is transferred outside Singapore, Wise Data ensures the recipient is bound by legally
enforceable obligations giving a comparable standard of protection, as required by the PDPA transfer limitation
obligation.

8.2 Where the GDPR applies to a transfer to a country without an adequacy decision, the parties enter into the EU
Standard Contractual Clauses (Commission Implementing Decision (EU) 2021/914), [Module 2 / Module 3], incorporated by
reference, with Annex 1 and Annex 2 of this DPA completing their annexes. [Add the UK addendum or Swiss amendments if
needed.]

## 9. Return and deletion

At the end of the services, Wise Data deletes Customer Personal Data within [30] days, or returns it on the Customer's
written request made before that date, unless law requires storage. Data on Customer-owned hardware remains under the
Customer's control throughout.

## 10. Audit

10.1 Wise Data makes available the information necessary to show compliance with this DPA, including completed
security questionnaires and, once they exist, independent audit reports.

10.2 If that information is not sufficient, or a regulator requires it, the Customer may carry out an audit, by itself
or through an independent auditor bound by confidentiality, on 30 days' notice, during business hours, no more than
once a year, at the Customer's cost.

## 11. Liability and precedence

Liability under this DPA is subject to the limits in the Agreement [unless law prevents it]. If this DPA conflicts
with the Agreement on data protection, this DPA prevails; the SCCs prevail over both.

## 12. Governing law

This DPA is governed by the law that governs the Agreement, except that the SCCs are governed by the law they specify.

---

## Annex 1: Description of processing

| Item | Description |
|---|---|
| Categories of individuals | Customer's users (employees, contractors); people they communicate with through the service |
| Categories of personal data | Account identifiers (Wise ID, name, work email); device and connection metadata at the relay (IP address, account identifiers of sender and recipient, timestamps, message sizes); support communications |
| Special categories | None intended. Customer content may contain them but is encrypted and not accessible to Wise Data |
| Nature and purpose | Providing, securing and supporting the services; relaying sealed traffic; account administration |
| Duration | Term of the Agreement plus the deletion period in section 9 |
| Relay metadata retention | [to be set by CTO, e.g. 30 days] |
| Location of processing | Singapore; relay hosting region [to be confirmed by CTO]; subprocessor locations as listed |

## Annex 2: Technical and organisational measures (outline for CTO to complete)

- Encryption: content encrypted on device with AES-256-GCM; hybrid X25519 + ML-KEM-768 key establishment in supported
  sealed-sharing flows; Ed25519 signatures; TLS in transit.
- Key management: keys generated on user devices; Wise Data holds no content keys; recovery with 24 recovery words.
- Access control at Wise Data: [MFA on all admin accounts; least privilege; access reviews every quarter].
- Logging and monitoring of the relay: [what is logged, retention, who can access].
- Vulnerability management: disclosure policy at wisedata.sg/security; patching timelines [critical within 7 days].
- Secure development: [code review, dependency scanning, signed releases].
- Incident response: [procedure reference; notification commitments in section 6].
- Business continuity: [relay redundancy; behaviour of customer nodes if the relay is unavailable].
- AI controls: agent permissions; human approval for payments, new recipients, access changes and deletions; one stop
  control; activity trail.
