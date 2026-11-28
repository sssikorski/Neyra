# wisedata.sg build helpers

After editing `wisedata-sg/index.html`, regenerate the derived files, in this order:

    python3 tools/wisedata-sg/build_pages.py           # privacy, terms, cookies, legal pages
    python3 tools/wisedata-sg/office/apply_office.py   # Wise Office page (office/main.html, office.css, office.js) into index.html
    python3 tools/wisedata-sg/onwise/apply_onwise.py   # OnWise page and the seed-round toast with its waitlist form
    python3 tools/wisedata-sg/build_views.py           # /office/, /datacentre/, /ghostdrive/, /onwise/, 404, sitemap
    python3 tools/wisedata-sg/build_office.py          # Wise Office sub-pages, assets/site.css, sitemap entries

`index.html` is the single source: the product URLs are copies of it with their own title and canonical,
and the router in the page chooses the view from the URL path.

## Wise Office

The Wise Office page follows the positioning of wiseoffice.ai, in the wisedata.sg design.

- `office/main.html`, `office/office.css`, `office/office.js`: the `/office/` view. Edit these, then run
  `apply_office.py`; editing the same block in `index.html` directly is overwritten on the next run.
- `office/content.json`: text of the nine app pages and seven solution pages, adapted from wiseoffice.ai
  (read 27 November 2026).
- `build_office.py`: writes `/office/<app>/`, `/office/for/<field>/`, `/office/pricing/`, `/office/enterprise/`,
  `/office/security/` and `/office/data/`. These pages reuse the header, menu, footer and styles of `index.html`
  (written to `assets/site.css`).

## OnWise and the seed-round toast

- `onwise/main.html`, `onwise.css`, `onwise.js`: the `/onwise/` view, built from the OnWise app prototype.
  Screens in `wisedata-sg/assets/onwise/` are captured from the prototype at 390 x 844.
- `seed/seed.html`, `seed.css`, `seed.js`: the seed-round toast shown on every product page, and the waitlist
  dialog opened by any element with `data-waitlist`. Submissions go through Web3Forms to the site's inbox.
  The toast shows again on every page load and every switch between product pages; nothing is stored in the browser.
