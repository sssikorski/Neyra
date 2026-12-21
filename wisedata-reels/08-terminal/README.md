# Reel 08 — Your Office, at a Prompt.

This reel is about Wise Terminal. It uses the house style of Reels 01–06, after the user rejected the light style B in Reel 07: a dark premium stage, blue light, UI panels, and the D-minor synth bed with its sound effects.

## Story

1. **Hook:** four app windows (Drive, Threads, Notes, Inbox), each with its own search box. The search boxes light up and menus drop. Four different queries are typed: "Four apps · four ways to ask".
2. **Turn:** on the rewind, the windows collapse into one terminal panel, "Wise Terminal". The status reads "Private model · this device".
3. **Ask:** the renewal question is typed and posted. Three answers appear (Acme, Orchid, Kinto), then "From your files" with three source chips, then "Answered by a private model on this device".
4. **Commands:** /office ("Handed to your agents"), /find ("14 results") and /remind ("runs on your company node").
5. **Voice:** a hold-to-talk mic. Your voice appears as a waveform, then the answer is read back as a blue waveform.
6. **Memory:** four memory rows become ciphertext with locks, then the pill "Sealed in your vault".
7. **Result:** "One line. / Your whole office."
8. **Brand.**

## Sources

Everything is from wisedata.sg:
- **Apps, Terminal:**
  - one private line that answers on the model you choose
  - /office, /find, /remind, /schedule
  - hold to talk, hear the answers read back
  - names the model that answered
  - memory indexed on the device and sealed in the vault
- **Office:** "Ask what the last three contracts say about renewal."

No post-quantum claim is made for Terminal.

Example data, not real: the contracts, the terms, the file names, the results and the reminders.

## Build

Same pipeline as Reel 06. The ffmpeg mix uses `alimiter=limit=0.80`. In the voice line, "read back" is spelled "red back" in the spoken text so it gets the past-participle pronunciation.

## QA

- 1434 frames, 47.8 s
- −14.0 LUFS, peak −1.4 dBFS
- no black or frozen segments
- layout check clean
