import type { APIRoute } from 'astro';
export const GET: APIRoute = ({ site }) => {
  const configured = site && !['localhost', '127.0.0.1'].includes(site.hostname);
  return new Response(configured ? `User-agent: *\nAllow: /\nSitemap: ${new URL('/sitemap.xml', site).href}\n` : 'User-agent: *\nDisallow: /\n', {
    headers: { 'Content-Type': 'text/plain; charset=utf-8' },
  });
};
