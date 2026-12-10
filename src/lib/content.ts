import { getCollection, type CollectionEntry } from 'astro:content';

export async function getNotes() {
  const notes = await getCollection('notes');
  return notes.filter((note) => import.meta.env.DEV || (!note.data.draft && note.data.date <= new Date()))
    .sort((a, b) => b.data.date.valueOf() - a.data.date.valueOf());
}

export async function getProjects() {
  const projects = await getCollection('projects');
  return projects.filter((project) => import.meta.env.DEV || !project.data.draft)
    .sort((a, b) => a.data.order - b.data.order);
}

export const formatDate = (date: Date) => new Intl.DateTimeFormat('en', {
  day: '2-digit', month: 'short', year: 'numeric', timeZone: 'UTC',
}).format(date);

export const readingTime = (body = '') => Math.max(1, Math.ceil(body.trim().split(/\s+/).length / 220));
export const noteUrl = (note: CollectionEntry<'notes'>) => `/notes/${note.id}/`;
export const kindLabel = { essay: 'Essay', fieldnote: 'Field note', systems: 'Systems log' };
