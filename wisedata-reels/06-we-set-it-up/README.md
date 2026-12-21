# Reel 06 — We Set It Up

Managed deployment. Script approved by the user on 21 Dec 2026.

## Story

1. **Hook.** Ten agentic AI projects head for production, and four stop and are cancelled ("40%+ cancelled by the end of 2027"). Then the three reasons appear: costs climb, value unclear, no rules. Source: Gartner, 2025.
2. **Turn.** The board collapses into one deployment track with five stations. "With Wise Data, setting it up is our job."
3. **Scope.** The work the agents take on, and how results are measured, agreed before anything is installed.
4. **Install.** The hardware is installed, four devices are connected and tested.
5. **Move.** Files fly from the shared drive into your vault and become ciphertext with locks: "encrypted on your devices". On-screen pill: "Hybrid post-quantum encryption for every file you share".
6. **Rules.** Approval rules, and a payment that waits for the finance lead.
7. **Train.** Three people and three example questions, "Day one".
8. **Support.** A Singapore pin, one point of contact, and chips for PDPA SG, PDPA MY and the Indonesian PDP Law.
9. **Price.** A flat line ("your compute") against a climbing dashed curve ("token bills").
10. **Result.** "Set up by us. / Run by you."
11. **Brand.** Wise Data, "Wisdom that runs", wisedata.sg.

## Sources and claims

- Gartner press release, 25 June 2025: over 40% of agentic AI projects will be cancelled by the end of 2027, due to escalating costs, unclear business value or inadequate risk controls.
- wisedata.sg, Apps, Managed deployment:
  - We install nodes and hardware, move files from shared drives, set approval rules and train teams.
  - Support team in Singapore, one point of contact.
  - Help mapping to PDPA (Singapore, Malaysia) and Indonesia's PDP Law.
  - "Compute is yours, so the price stays flat." No token bills.
- wisedata.sg, Ghostdrive: "We agree the measures before anything is set up". Files are encrypted on the device before they move.
- Hybrid post-quantum encryption is claimed only for shared files (X25519 + ML-KEM-768).

PDPA is described as "help mapping", never "compliant". Hardware is not implied to be included in the price.

Example data, not real: the project names, agents, metrics, the 12,480 file count, the payment and the questions.

## Build

Same pipeline as Reel 05:
```
voiceover.py → timeline.py → music.py → render.mjs --layout → render.mjs
```
Then the same ffmpeg mix with `alimiter=limit=0.80`.

## QA

- 1923 frames, 64.1 s
- −14.0 LUFS, peak −1.7 dBFS
- no black or frozen segments
- layout check clean
