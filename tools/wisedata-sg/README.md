# wisedata.sg build helpers

After editing `wisedata-sg/index.html`, regenerate the derived files, in this order:

    python3 tools/wisedata-sg/build_pages.py           # privacy, terms, cookies, legal pages
    python3 tools/wisedata-sg/office/apply_office.py   # Wise Office page (office/main.html, office.css, office.js) into index.html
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
