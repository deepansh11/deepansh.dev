import { defineConfig } from 'astro/config';

const site = process.env.SITE_URL || 'http://localhost:4321';
if (!/^https?:\/\//.test(site)) throw new Error('SITE_URL must be an absolute http(s) URL');

export default defineConfig({
  site,
  output: 'static',
  trailingSlash: 'always',
  devToolbar: { enabled: false },
  markdown: {
    shikiConfig: { theme: 'catppuccin-mocha', wrap: true },
  },
});
