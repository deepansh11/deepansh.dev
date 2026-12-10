import type { APIRoute } from 'astro';
import { getNotes, noteUrl } from '../lib/content';
import { escapeXml } from '../lib/xml';

export const GET: APIRoute = async ({ site }) => {
  // Even the development feed never includes drafts or future posts.
  const notes = (await getNotes()).filter((note) => !note.data.draft && note.data.date <= new Date());
  const origin = site || new URL('http://localhost:4321');
  const items = notes.map((note) => `<item><title>${escapeXml(note.data.title)}</title><link>${escapeXml(new URL(noteUrl(note), origin).href)}</link><guid isPermaLink="true">${escapeXml(new URL(noteUrl(note), origin).href)}</guid><description>${escapeXml(note.data.description)}</description><pubDate>${note.data.date.toUTCString()}</pubDate>${note.data.tags.map((tag) => `<category>${escapeXml(tag)}</category>`).join('')}</item>`).join('');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>Deepansh Pahwa / Engineering journal</title><link>${escapeXml(origin.href)}</link><description>Production lessons, personal projects, and a systems-programming journey.</description><language>en</language><atom:link href="${escapeXml(new URL('/rss.xml', origin).href)}" rel="self" type="application/rss+xml"/>${items}</channel></rss>`, {
    headers: { 'Content-Type': 'application/rss+xml; charset=utf-8' },
  });
};
