# The light style (`neo/`)

White sheet, hairlines with corner marks, small grey labels, black agents. The main style from Reel 28 on, approved by the client.

- `core.js` clock, easing, text, icons. `cast.js` agents and people. `stage.js` cells, buttons, papers, captions, the travelling agent.
- `mk.py` builds a reel's `scene.js` from its `body.js`. Voice, timeline, music, mix and render are the shared ones in `../kit`.
- `sheet/` draws the character sheets: `cd sheet && python make.py && node shot.mjs 1.25,8`.

## Two themes, one cast

- **OnWise reels: white.** The default.
- **Wise Data and Wise Office reels: dark**, the night blue of the reels before 28. Put `//THEME dark` in `body.js`; `mk.py` then adds `dark.js`, which translates every colour as it is set and gives the characters a rim of light. Scenes are always written in the light colours (`#000` card, `#fff` paper, `FG` text).
- The characters are the same in both.

## Agents

`agent(x, y, R, t, { st: 'listening' })` or `{ seq: [[time, state], ...] }`. On a change the eyes close to a line and open as the next state.

- Redrawn from the reference supplied by the client: listening, disabled, thinking, notsure, confused, excited.
- New in the same language: happy, wink, surprised, curious, searching, working, speaking, alert, done, secure, love, sleepy, angry, sad.

The author of the reference is not known to us. Before paid advertising, either get the author's permission or move the six states further from the original.

## People

`people.js`: `person(who, x, bottom, R, t, { seq, face, mood, brow, look, st, talk, tilt })`. The agent's head and eyes one to one, plus skin, hair and a suit; no mouth. People share the agents' eye expressions (`FACE`), through `face`, `seq: [[time, state], ...]` or the short `mood`/`brow`/`st`. Symbols (scan bar, cross, tick, lock, search, hearts) belong to agents only: they show a task or a system state. Agents are always black and never have a body. Blue is kept for the client.

Compared earlier and kept in `sheet/`: `strokes.js` (stroke eyes) and `detailed.js` (more detail).

## The agent never changes

Since 22 Dec 2026 the agent is always black and always the same shape; only its eyes and the symbols inside change. `pure.py` enforces it when `mk.py` builds a reel. Reels 28–30 were rendered before that.

## No "Example data" label

The videos are ads: never put "Example data" on them. A real market number keeps its source line.
