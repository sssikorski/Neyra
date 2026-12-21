# Reel 04 — Two Companies. Two AI Offices. (OnWise, 53 s, 1080×1920)

**Core idea:** OnWise lets your AI office settle a deal with the partner's AI office. Everything is encrypted, and a person makes the call.

The script was approved by the user before production. Their condition: mention encryption and post-quantum protection.

**Skills used:**
- explainer-video: the two offices stay on stage the whole film, and the space between them changes.
- motion-art-direction and animation-principles: the same motion language as Reels 02 and 03.
- copywriting and product-marketing: claims and words to avoid.

## Script

| Cue | Line |
|---|---|
| hook1 | Closing one deal with a partner still means a long chain of emails, calls and attachments. |
| hook2 | And every step waits for someone to find the time. |
| turn | OnWise lets your AI office talk to theirs. |
| settle | Your office and theirs settle the details between them: the time, the documents and the next steps. |
| share | Each side shares only what it allows. Their office can see when you're free, but it can never read your inbox. |
| seal | Every message, call and document in the room is encrypted, and every file you share is wrapped in hybrid post-quantum encryption. |
| room | It all happens in one deal room, from the first introduction to the final signature. |
| decide | And nothing is agreed or paid until a person approves it. |
| result | Two companies. Two AI offices. One deal. |
| brand | OnWise by Wise Data. See how it works at wisedata.sg. |

## Sources

wisedata.sg, OnWise page:
- "Your office and theirs settle the details: times, documents, next steps."
- "Each side shares only what it allows."
- The permissions example: free/busy ✓, deal folder ✓, read inbox ✗.
- Deal room stages: Intro → Terms → Your call → Signed.
- "Nothing is agreed or paid until you approve it."
- "Files and room memory are encrypted on your devices."

Other claims:
- Encryption of messages and calls: stated by the user.
- Hybrid post-quantum (X25519 + ML-KEM-768, NIST FIPS 203): used for shared files, per the Trust Center map. Never "fully post-quantum".

Example data, not real: names, times and file names.

## Build

Same pipeline as Reel 03:
```
voiceover.py → timeline.py → music.py → render.mjs --layout → render.mjs
```
Then the same ffmpeg mix.

## QA

- 1585 frames, 52.83 s
- −14.1 LUFS, peak −1.4 dBFS
- no black or frozen segments
- layout check clean

## Before publishing

The OnWise page on wisedata.sg still says "In development" and "Join the waitlist". Update it so the site matches the reel.
