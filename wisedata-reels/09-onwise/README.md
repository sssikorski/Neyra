# Reel 09 — OnWise

**Status: rejected by the user (interface cut-outs). Replaced by `../09-onwise-ui`.**

A 71 s Reel (1080×1920, 30 fps) reviewing what OnWise does. The content is OnWise Pro, but it is named simply "OnWise".
It is built in the OnWise design system, taken from the OnWise Light artifact: light #F2F3F5, white cards, ink #0A0B0F,
blue #2C55F0, Inter Tight and the double-loop mark.

## How it is made
- **Real interface.** `record.mjs` drives the real OnWise Light prototype (`proto/`, served locally) and records it in
  virtual time, frame by frame (780×1688). It follows the voiceover schedule in `take.json`: taps, typing and scrolling.
  Output goes to `take/f_*.png` plus `take/events.json` (the tap positions). This output is not committed; regenerate it
  with `node record.mjs` (`--from S` resumes and saves frames from S seconds only).
- **Motion design, not a screen recording.** `scene.html` (three.js) does three things:
  - It cuts UI elements out of the recorded screens (tabs, chat rows, AI departments, the Overnight digest, decision cards,
    time slots, the deal card, terms and agent negotiation) and choreographs them as 3D cards. Some elements are "live":
    they play their part of the take, so the taps happen on the element itself.
  - The phone appears only where the process is the story: the client chat and the data request (18–34 s), and asking
    OnWise (47–53 s). Cards rise off its glass in 3D.
  - It paints its own elements: the two calendars, the security cards and the end cards.
- Pipeline: `voiceover.py` → `timeline.py` → `music.py` (100 BPM, D major, tap clicks) → `render.mjs` → ffmpeg mix (see below).

## Claims and sources
- The features come from the prototype itself and from the in-app guide "About OnWise". Each feature on screen is a real
  screen of the prototype.
- Security wording follows the agreed rule:
  - messages, calls, deals and documents are "encrypted";
  - "hybrid post-quantum" is used only for shared files (X25519 + ML-KEM-768);
  - nothing is called "fully post-quantum" or "quantum-proof".
- No price is shown, because the prototype's prices vary.

## Render
```
python3 voiceover.py && python3 timeline.py && python3 music.py
node render.mjs --stills 9,20.5,44   # check frames
node render.mjs --layout             # collisions / crops
node render.mjs                      # out/video_silent.mp4
```
The mix chain is the same as in Reel 07 (voice EQ + compression, music −4 dB, loudnorm −14 LUFS, limiter 0.80).
