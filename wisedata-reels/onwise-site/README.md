# OnWise, the website film (calm version)

Same story and voice as `../onwise-film`, new picture: one chat for the whole film, one thing moving at a time,
warm white sheet, one line of text, blue only as the accent.

- `?v=a` desktop 2560x1440, `?v=m` phone 1320x2868. Render: `sh render.sh a`, `sh render.sh m`.
- `body.js` holds the scenes, `mk.py` builds `scene.js` from it and the shared kit.
- **The character is always black and always the same shape.** Only its eyes and the symbols inside change.
  `pure()` in `mk.py` removes the tints, the "thinking" blob, the "disabled" outline and the squash from `../neo/cast.js`.
- The window only scrolls; at "where it all began" it scrolls back to the first line of the deal.
- Names and numbers are examples, labelled "Example data" on screen.
- `embed.html`: code for the site (phone file under 768 px, desktop file above). Not tested on the live page.
