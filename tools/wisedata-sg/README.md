# wisedata.sg build helpers

The home page source is `source/index.html` (the full single-page app with all four views). Edit it, then run the
whole build, which starts from that file every time:

    tools/wisedata-sg/build.sh

Steps, in order (each can be run alone while working on it):

    build_pages.py            copies source/index.html into place; privacy, terms, cookies, legal, about, contact pages
    office/apply_office.py    Wise Office view (office/main.html, office.css, office.js)
    onwise/apply_onwise.py    OnWise view and its access dialog
    apply_compliance.py       Wise Data Centre and investor wording off the site
    build_views.py            /office/, /ghostdrive/, /onwise/ copies, 404, sitemap
    build_office.py           Wise Office sub-pages, assets/site.css, sitemap entries
    apply_currency.py         SGD prices with a USD toggle
    apply_customer_ready.py   removes draft and status wording
    build_trust.py            /trust/, /government/, /security/, /subprocessors/, /dpa/, /.well-known/security.txt (trust_pages.py)
    build_i18n.py             /ko/ /zh/ /ja/ /es/ /fr/ /pt-br/ /id/ /de/ /de-at/ overview pages and language switcher (i18n_pages.py)
    apply_seo.py              titles, descriptions, canonical, Open Graph (assets/og.png), JSON-LD, hreflang
    split_views.py            keeps only each page's own view, moves CSS to assets/app.<hash>.css and logos to assets/img/

The build is repeatable: running it twice gives the same files. `og/og.html` is the source of `assets/og.png`
(screenshot it at 1200 x 630).

## Wise Office

The Wise Office page follows the positioning of wiseoffice.ai, in the wisedata.sg design.

- `office/main.html`, `office/office.css`, `office/office.js`: the `/office/` view. Edit these, then run
  `apply_office.py`; editing the same block in `index.html` directly is overwritten on the next run.
- `office/content.json`: text of the nine app pages and seven solution pages, adapted from wiseoffice.ai
  (read 27 November 2026).
- `build_office.py`: writes `/office/<app>/`, `/office/for/<field>/`, `/office/pricing/`, `/office/enterprise/`,
  `/office/security/` and `/office/data/`. These pages reuse the header, menu, footer and styles of `index.html`
  (written to `assets/site.css`).

## OnWise and the waitlist

- `onwise/main.html`, `onwise.css`, `onwise.js`: the `/onwise/` view, built from the OnWise app prototype.
  Screens in `wisedata-sg/assets/onwise/` are captured from the prototype at 390 x 844.
- `seed/seed.html`, `seed.css`, `seed.js`: the OnWise waitlist dialog, opened by any element with `data-waitlist`
  (the seed-round toast is switched off). Submissions go through Web3Forms to the site's inbox.

## Localisation (l10n)

Every language is a word-for-word copy of the built English page: `l10n/l10n.py` (last build step) replaces only text, so layout, CSS, JS and animations are identical.

- Dictionaries: `l10n/dict/<lang>/<part>.json`, `{id: translation}`, id = first 7 hex of SHA-1 of the English string. Missing = stays English. `de-at` falls back to `de`.
- Parts: home, office, office-pages, ghostdrive, onwise, company.
- `python3 l10n/l10n.py todo <lang> [part]` lists missing strings; `python3 l10n/l10n.py` rebuilds all languages.
- Hero headlines use `HERO:<aria-label>` entries: lines split by `|`, words by spaces, `*` marks highlighted words.
- Legal pages (`/legal/ /privacy/ /terms/ /terms-of-service/ /cookies/ /refunds/ /dpa/`) stay English.
- Translations need native-speaker review before relying on them.

## Motion layer

`motion/` holds the shared design and motion layer: `motion.css`, `motion.js`, `scenes.py` (wordless SVG scenes) and
`apply_motion.py`, which places them on every page after `split_views.py` and before translation. Run the full `build.sh`
after any change. Scenes run only while on screen; with reduced motion or without scripts every page is complete and still.
