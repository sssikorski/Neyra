# Style test: the living cursor (for Reel 25 v2)

24 s built from real Reel 25 scenes and voice, shown before rebuilding the whole reel. **Not chosen:** the images were not clear enough. Kept for reference.

- **People** are silhouettes shaped by light (`person()` in `cast.js`), no faces.
- **The agent** is a living text cursor (`agent()`): blank and blinking on day one, blue and full of writing once it knows the company.
- **Knowledge** is words. The founder's silhouette filled with company words is the company brain.

`python3 mk.py` joins `look.js` and `cast.js` into `scene.js`; then `node render.mjs --part i/n`. Names and prices are examples.
