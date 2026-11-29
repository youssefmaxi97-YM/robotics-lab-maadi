import { defineConfig } from 'astro/config';
import vercel from '@astrojs/vercel/serverless';
import tailwind from '@astrojs/tailwind';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: process.env.PUBLIC_SITE_URL || 'https://robotics-lab-maadi.vercel.app',
  output: 'server',
  adapter: vercel(),
  integrations: [tailwind(), sitemap()],
});
