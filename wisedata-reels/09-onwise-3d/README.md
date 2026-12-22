# Reel 09 — OnWise (3D film)

**Status: superseded by `../09-onwise-ui`. The user asked for the interface instead of abstract objects.**

70.9 s, 1080×1920, 30 fps. This replaces `../09-onwise`, which the user rejected because it showed cut-outs of the interface.
There are no screens here: every line of the approved script is told by a 3D object.

**Style.** Second generation of the Reel 05/06 look: ink background and blue light, now with real materials (satin metal,
glass), studio reflections, a mirror floor, and one camera that flies through nine stages without a cut.
Amber = needs you, green = settled.

| Line | Image |
|---|---|
| One messenger | Three loops close into the OnWise mark; team, clients and AI departments gather round it |
| By morning | Loose pages fall into three stacks, then one column at dawn, money and risk first |
| Client | A sphere opens: three orbits (the deal, what you owe, who is late), then a ring of your voice |
| Share | A glass vault; one chosen cube leaves; its path turns green when logged |
| Times | A dial with three lights; one pick lands in two dials |
| Deal | Two voices, three plates lock into one card; the agent settles between two limits |
| Ask | The question ripples through a field; two points rise; one OK clears both |
| Secure | Four sealed objects; a file inside a curve (X25519) and a lattice (ML-KEM-768) |

**Security wording.** "Encrypted" for messages, calls, deals and documents; "hybrid post-quantum" for shared files only.

**Build.** `python3 voiceover.py && python3 timeline.py && python3 music.py`, then `node render.mjs` (or `--part i/n` in
parallel, joined with ffmpeg concat). `--stills 9,20` and `--layout` check frames. Mix chain as in Reel 07.
Everything is synthesised in code (`scene.js`, `music.py`): no stock assets.
