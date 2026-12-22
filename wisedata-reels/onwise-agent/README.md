# OnWise, "Put it on it": 27 s, 60 fps, no voice

One agent, one deal: he lands, finds a buyer, answers inside your limits, brings the deal, and you sign.

- `?v=a` desktop 2560x1440, `?v=m` phone 1320x2868. `sh render.sh a`, `sh render.sh m`.
- Every move is a sum of springs (`spr`, `tr`) on a 120 BPM grid (`B`), with motion blur (mean of 7 moments per frame).
- The agent stays black and keeps its shape; only place, size, turn, eyes and symbols change.
- Facts: finding partners, negotiating inside a limit, the deal card, Face ID in the chat: onwise.ai. Companies and numbers are examples, labelled on screen.
- `timeline_a.json` only gives the length; `out/vo_a.wav` must be a silent track of that length for `../kit/music.py` and `mix.sh`.
