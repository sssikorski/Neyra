# Reel 05 — Your AI. Your Hardware. (59 s, 1080×1920)

**Core idea:** with Wise Data, your AI runs on hardware you own.

The proof is one real process, month-end in finance. Sensitive data never leaves, and the agents keep working with the internet unplugged.

**Approval.** Version v3 of the script was approved by the user, with the team line and without the price line.

**Skills used:**
- explainer-video: the company outline is the stage, and one device morphs Mac mini → DGX Spark → GPU servers.
- chart-animation: the hook counts the thing, 4 of 10 conversations turning red.
- motion-art-direction and animation-principles.
- copywriting and product-marketing.

## Script

| Cue | Line |
|---|---|
| hook1 | Somewhere in your company, someone just pasted a contract into a chatbot. |
| hook2 | Nearly four in ten AI conversations at work contain sensitive data, and a public chatbot processes all of it on someone else's servers. |
| turn | With Wise Data, your AI runs on hardware you own. |
| scale | Start with a Mac mini on a desk. Grow into a server room when you need it. |
| usecase | Take month-end. Your finance agent matches every invoice against the ledger, flags what doesn't fit, and drafts the payments for a person to approve. |
| private | Supplier prices and bank details stay encrypted on your own machines, and no outside AI sees them unless you connect one yourself. |
| offline | Unplug the internet, and your agents keep working. |
| team | Our team in Singapore sets it up, moves your files and trains your people. |
| result | Your AI. Your hardware. Your rules. |
| brand | Wise Data. Wisdom that runs. See how it works at wisedata.sg. |

On screen only: "Hybrid post-quantum encryption for anything you share".

## Sources

- **Hook stat:** Cyberhaven 2026, "39.7% of employee AI interactions involve sensitive data". On screen: "Source: Cyberhaven, 2026".
- **Hardware tiers and outside models:** wisedata.sg Deployment.
  - Mac mini, NVIDIA DGX Spark, multi-node GPU servers.
  - "Outside AI models are optional, off unless the customer connects one".
- **Finance use case:**
  - From the user's agents ROI report: back-office AP has the cleanest ROI, with "a person approves the money".
  - The site's Office finance examples: reconciliation, and payment drafts a person approves.
- **Offline operation:** confirmed by the user, 21 Dec 2026.
- **Setup by our team in Singapore:** positioning doc.
- **Example data, not real:** invoice IDs, supplier names and amounts.
- **Third-party names:** product names are used as compatibility facts. No third-party logos.

## Build

Same pipeline as Reel 04. The mix adds `alimiter=limit=0.82` after loudnorm to hold the peak at −1.5 dBFS.

## QA

- 1773 frames, 59.1 s
- −14.0 LUFS, peak −1.5 dBFS
- no black or frozen segments
- layout check clean
