// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import vercel from '@astrojs/vercel';
import tailwindcss from '@tailwindcss/vite';

// Site URL comes from the environment. Default: https://onwise.ai
const site = process.env.SITE_URL || 'https://onwise.ai';

export default defineConfig({
  site,
  // Static output. Only /api/lead opts out of prerendering (see src/pages/api/lead.ts).
  output: 'static',
  adapter: vercel(),
  trailingSlash: 'never',
  integrations: [
    sitemap({
      filter: (page) => !page.includes('/api/') && !page.endsWith('/404'),
    }),
  ],
  vite: { plugins: [tailwindcss()] },
});
