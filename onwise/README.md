# OnWise marketing site

Marketing site for **OnWise**, a product of Wise Data Pte. Ltd. (Singapore).
Astro (static) + Tailwind CSS v4 + TypeScript. One serverless function: `/api/lead`.

## Run, build, preview

```bash
npm install
npm run dev          # http://localhost:4321 (Astro 7 runs dev as a background server: `npx astro dev logs`, `npx astro dev stop`)
npm run build        # static pages in dist/client, Vercel output in .vercel/output
npm run preview      # serves dist/client with clean URLs and a local /api/lead stub
npm run check:copy   # banned words, "Ghostdrive", roadmap features outside "Coming next" (run after build)
```

Node 22+ (the preview server loads `src/lib/lead.ts` with Node's built-in type stripping).

## Environment variables

Copy `.env.example` to `.env`.

| Variable | Default | What it does |
|---|---|---|
| `SITE_URL` | `https://onwise.ai` | Canonical URLs, sitemap, Open Graph, robots.txt |
| `PUBLIC_PLAUSIBLE_DOMAIN` | empty (analytics off) | Set to turn on Plausible |
| `PUBLIC_PLAUSIBLE_SRC` | `https://plausible.io/js/script.tagged-events.js` | Script URL, e.g. self-hosted Plausible |

Analytics events (create them as goals in Plausible): `Hero CTA`, `Pricing View`, `Waitlist Sent`, `Demo Sent`.

## Deploy

**Vercel (set up):** import the repo, set **Root Directory** to `onwise`, framework preset Astro, and add `SITE_URL`.
The `@astrojs/vercel` adapter builds the static pages and one function for `/api/lead`.

**Cloudflare Pages (alternative):** `npm i @astrojs/cloudflare`, swap `vercel()` for `cloudflare()` in `astro.config.mjs`.
Build command `npm run build`, output `dist`. The API route works unchanged.

## Where things live

```
src/content/          copy and data, edit without touching layout
  site.json           company details, nav, footer, form options, sign-up mode
  home.json           Home page, block by block
  product.json        /product sections (each item tagged live or beta) and "Coming next"
  pricing.json        ALL prices (SGD/USD) and the pricing FAQ
  network.json, office.json, security.json, about.json
  legal/*.md          Terms / Privacy section headings (no legal text yet)
src/components/
  PhoneFrame.astro    phone frame with an image slot (see below)
  screens/*.astro     HTML placeholder screens in the app's style
  CtaButton.astro     every "Get OnWise" button
  LeadForm.astro      waitlist + demo form (one component)
  WaitlistDialog.astro, PricingCards.astro, CurrencyToggle.astro, FeatureRow.astro, ...
src/lib/lead.ts       form validation (shared by the API and the preview server)
src/pages/api/lead.ts the serverless endpoint
scripts/              preview server, copy check, screenshots, OG image
```

## Design source: OnWise Light

The design system and the screens come from the OnWise Light prototype (artifact YFMLd3Y5trAqrZsgwt8yNG):
Inter Tight, headlines at weight 600 with -0.045em tracking and a muted #8C919C line, 52px pill buttons,
24px cards with soft shadows, agent tiles, bottom sheets, and the OnWise mark (`public/brand/`).
The phone screens in `public/screens/` are screenshots of the running prototype, taken at 390x844 @2x.

## Real screenshots

Screens are real prototype screenshots (390x844 @2x, WebP). Replace a file to update it; delete it and the HTML placeholder comes back:

| File | Used on |
|---|---|
| `public/screens/chats.webp` | Home hero (chat list, Office folder) |
| `public/screens/office.webp` | Home (Office), Product (Your organization), Wise Office |
| `public/screens/promises.webp` | Home (Promises) |
| `public/screens/deal.webp` | Home and Product (Deal rooms) |
| `public/screens/network.webp` | Home (Profile and Discover), Network |
| `public/screens/decisions.webp` | Home (You stay in control), Product (Decisions) |
| `public/screens/companies.webp` | Product (Chats) |
| `public/screens/gpt.webp` | Product (OnWise) |
| `public/screens/discover.webp` | Product (Profile and Discover) |
| `public/screens/ceo.webp` | spare: CEO agent chat |

Each phone has an "Example: Demo companies and data" caption. Turn it off with `caption={false}` once screens show real data.

## Switching from waitlist to real sign-up

In `src/content/site.json` set `signup.mode` to `"link"` and `signup.url` to the sign-up URL (and `signInUrl`).
Every "Get OnWise" button then links there instead of opening the waitlist form.

## Forms

Both forms post to `/api/lead`, which validates the input, drops honeypot spam and **only logs** the lead.
`TODO(destination)` in `src/pages/api/lead.ts`: send to the team inbox and CRM (e.g. Resend/Postmark + CRM API, with a secret from env).
No captcha yet; add Turnstile or hCaptcha if spam gets through the honeypot.

## Planned, not built: public network profiles

Public company profile pages are ROADMAP. Planned routes (pick one, [DECIDE] in the brief):

- `src/pages/n/[company].astro` → `onwise.ai/n/{company}`, or
- a separate site on `network.onwise.ai`.

Each page: server-rendered guest view (profile, ratings, reviews, team), locked blocks (offers, contacts, deals, Message)
opening the "Join through Wise Office" sheet already used on `/network`. Only if companies opt in to being public.

## Other scripts

```bash
node scripts/make-og.mjs                       # re-render public/og.png
node scripts/screenshots.mjs <outDir> / /pricing  # full-page shots at 390 and 1280 (needs preview running)
```
