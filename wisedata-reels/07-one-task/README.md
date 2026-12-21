> Status: style B was rejected by the client; the reel was rebuilt in ../07-one-task-3d.
# Reel 07 — One Task. Five Steps.

Wise Office agents. The first reel in **style B "Electric Paper"**. The script was approved by the user on 21 Dec 2026.

## Style B

- **Palette:** paper, ink and electric blue (#013FFD). Same brand fonts as before: Inter Tight and IBM Plex Mono.
- **Look:** flat, with a hairline grid. No glow, bloom or grain.
- **Type:** headlines rise from their own baseline through a mask. Key entrances land on the 8th-note grid at 118 BPM.
- **Scenes:** each change is a full-screen colour wipe (paper → blue → paper → ink → paper → blue), never a crossfade.
- **Captions:** ink or white type. The key word sits on a marker block.
- **Music, "Precision":** Fmaj7 – G6 – Am7 – Cmaj9 at 118 BPM.
  - FM mallets, a round sub with sidechain, rim, shaker and claps.
  - The hook has only a ticking clock.
  - The ink scene is a breakdown.
- **Sound design:** tactile.
  - Key clicks, and paper swishes on every wipe.
  - Magnetic snaps when things land on the grid.
  - Glass taps on a pass or an approval.
  - An air swell into the blue flood.

## Story

1. **Hook:** "16:00", "Client update due by 18:00", then four tasks marked YOU.
2. **Turn:** the blue flood. The task is typed into one field.
3. **Plan:** "One task. Five steps." Five rows with roles.
4. **Parallel:** two researchers work at once, then the writer.
5. **Review:** 78/100 in red, struck through. Draft v2 scores 91.
6. **Private:** the model picker set to this device. Nine files seal ("AES-256-GCM · encrypted on your device").
7. **Ready:** "Nothing has been sent." The approval card waits, then Approve.
8. **Result:** "One task. Five steps. One yes from you."
9. **Brand.**

## Sources

All from wisedata.sg Office:
- A plan of up to six steps, worked two at a time.
- A reviewer scores the result; work below 85/100 is redone.
- The Tan matter example and its five steps and roles.
- "Ready for you. Nothing has been sent."
- Sending to someone outside waits for a person.
- AES-256-GCM on the device; the model runs on the device, your server or your own key.

Example data, not real: the times, the scores 78 and 91, and the task text.

## Build

Same pipeline as before:
```
voiceover.py → timeline.py → music.py → render.mjs --layout → render.mjs
```
Then the ffmpeg mix with `alimiter=limit=0.80`.

## QA

- 1587 frames, 52.9 s
- −13.8 LUFS, peak −1.5 dBFS
- no black or frozen segments
- layout check clean
