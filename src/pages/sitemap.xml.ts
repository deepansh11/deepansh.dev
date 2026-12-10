import type { APIRoute } from 'astro';
import { getNotes, getProjects, noteUrl } from '../lib/content';
import { escapeXml } from '../lib/xml';
export const GET: APIRoute = async ({ site }) => {
  const notes = (await getNotes()).filter((note) => !note.data.draft && note.data.date <= new Date());
  const projects = (await getProjects()).filter((project) => !project.data.draft);
  const paths = ['/', '/writing/', '/systems/', '/projects/', '/about/', '/colophon/', ...notes.map(noteUrl), ...projects.map((project) => `/projects/${project.id}/`)];
  return new Response(`<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${paths.map((path) => `<url><loc>${escapeXml(new URL(path, site).href)}</loc></url>`).join('')}</urlset>`, {
    headers: { 'Content-Type': 'application/xml; charset=utf-8' },
  });
};
