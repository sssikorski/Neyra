# Reel 09 — OnWise, the messenger at work

70.9 s, 1080×1920, 30 fps. Current version. It replaces `../09-onwise` (cut-outs of the prototype) and `../09-onwise-3d`
(abstract 3D objects that did not explain the product). Voice and script are unchanged.

**Idea.** One messenger window on screen from start to end. The OnWise interface is redrawn as vectors in the Reel 05/06
look, large enough to read on a phone. Each spoken line is one tap and its visible result.

| Line | On screen |
|---|---|
| One messenger | Live chat list; tabs Team, Companies, Office (Finance, Operations, Marketing, Sales) |
| By morning | Inbox: 4 meetings, 3 promises, 2 replies; then one list, money and risk move to the top |
| Client | Chat opens with "Where things stand"; a reminder is drafted in the composer and sent |
| Share | Data request; one switch on, three fields stay; logged in the chat |
| Times | Three free times sent; Rina picks 14:00; it lands in both calendars |
| Deal | Join, three terms agreed, limits set, agent settles inside them |
| Ask | "What needs me today?" and one OK |
| Secure | The same messages, call, deal and document turn to ciphertext; a shared file gets two locks |

**Security wording.** "Encrypted" for messages, calls, deals, documents; "hybrid post-quantum" for shared files only.
All names and numbers on screen are demo data.

**Build.** `python3 voiceover.py && python3 timeline.py && node render.mjs --events && python3 music.py`, then
`node render.mjs --part i/4` in parallel, joined with ffmpeg concat. `--stills 9,20` and `--layout` check frames.
`--layout` reports short overlaps while rows swap places (1.4 s, 2.4 s) and while the shared field flies off (30.5 s): intended.
