# Reel 03 — AI That Asks Before It Acts (48 s, 1080×1920)

**Core idea:** Wise Office agents do the routine work, and anything risky waits for a person.

**Skills used:**
- explainer-video: story arc, and one stage that stays on screen for the whole film.
- chart-animation: counters and the counted thing drawn under them.
- motion-art-direction and animation-principles: the motion language from Reel 02 v2.
- copywriting and product-marketing: claims taken from `.agents/product-marketing.md` and the site.

## Script

| Cue | Line |
|---|---|
| hook1 | Four in ten companies already let AI make decisions without a person's approval. |
| hook2 | Only one in five has a mature way to govern those agents. |
| turn | Wise Office works like your best new hire. |
| work | Its agents research, draft and reconcile from your company's files, and the routine work simply gets done. |
| ask | But paying, sending to someone new, signing in or deleting always waits for a person. |
| yes | You approve it in one tap, and every step and every approval is recorded. |
| money | No setting, not even always allow, lets an agent pay on its own. |
| stop | And if anything looks wrong, one Stop key halts every agent at once. |
| result | Smart acts. Wise asks. |
| brand | Wise Office by Wise Data. See how it works at wisedata.sg. |

## Sources

- **Stats** (from the agents market report):
  - 40%: Deloitte, Oct 2026 — at least moderately let AI execute decisions without human approval.
  - 21%: Deloitte, Jan 2026 — have a mature governance model for autonomous agents.
  - On screen: "SOURCE: DELOITTE, 2026".
- **Product claims** (wisedata.sg Office page):
  - "Paying, sending to someone new, signing in and deleting … wait for a person."
  - "One Stop key halts them all."
  - "'always allow' never covers money."
  - "Agent steps and approvals are recorded."
- **UI data is example data:** the task names, S$12,400, Acme Supplies and 14:02.

## Build

```
python3 voiceover.py <kokoro-model-dir>   # vo/*.wav
python3 timeline.py                        # timeline.json, out/vo_track.wav
python3 music.py                           # out/music_sfx.wav
node render.mjs --layout                   # layout check: must print "layout clean"
node render.mjs                            # out/video_silent.mp4
```

Then run the same ffmpeg mix as Reel 02, writing `WiseData_Reel03_AI-That-Asks_1080x1920.mp4`.

## QA

- 1445 frames, 48.17 s
- −14.0 LUFS, peak −1.3 dBFS
- no black or frozen segments
- layout check clean
