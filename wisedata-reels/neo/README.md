# The light style (`neo/`)

White sheet, hairlines with corner marks, small grey labels, black agents. Used from Reel 28 on (trial, under discussion).

- `core.js` clock, easing, text, icons. `cast.js` agents and people. `stage.js` cells, buttons, papers, captions, the travelling agent.
- `mk.py` builds a reel's `scene.js` from its `body.js`. Voice, timeline, music, mix and render are the shared ones in `../kit`.
- `sheet/` draws the character sheets: `cd sheet && python make.py && node shot.mjs 1.25,8`.

## Agents

`agent(x, y, R, t, { st: 'listening' })` or `{ seq: [[time, state], ...] }`. On a change the eyes close to a line and open as the next state.

- Redrawn from the reference supplied by the client: listening, disabled, thinking, notsure, confused, excited.
- New in the same language: happy, wink, surprised, curious, searching, working, speaking, alert, done, secure, love, sleepy, angry, sad.

The author of the reference is not known to us. Before paid advertising, either get the author's permission or move the six states further from the original.

## People

`people.js`: `person(who, x, bottom, R, t, { mood, brow, look, st, talk, tilt, blank })`. Business people drawn as the agents' relatives: the same rounded head, a suit as one flat mass, a face of two short strokes and a thin mouth. Agents never have a body, people always do. Blue is kept for the client. The first cartoon version with large ring eyes was rejected as too childish; `sheet/make2.py` draws the options that were compared.
