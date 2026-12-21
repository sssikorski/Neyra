// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import tailwindcss from '@tailwindcss/vite';

// Site URL comes from the environment. Default: https://onwise.ai
const site = process.env.SITE_URL || 'https://onwise.ai';

export default defineConfig({
  site,
  // Fully static, served by GitHub Pages (see .github/workflows/deploy.yml).
  // Forms post to Web3Forms from the browser, so there is no server code.
  output: 'static',
  trailingSlash: 'ignore',
  build: { format: 'directory' },
  integrations: [
    sitemap({
      filter: (page) => !page.includes('/api/') && !page.endsWith('/404'),
    }),
  ],
  vite: { plugins: [tailwindcss()] },
});
