import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';

const notes = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/notes' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    date: z.coerce.date(),
    updated: z.coerce.date().optional(),
    kind: z.enum(['essay', 'fieldnote', 'systems']),
    tags: z.array(z.string()).default([]),
    draft: z.boolean().default(true),
  }),
});

const projects = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    stack: z.array(z.string()),
    status: z.enum(['building', 'shipped', 'planned']),
    order: z.number(),
    draft: z.boolean().default(true),
    source: z.url().optional(),
    demo: z.url().optional(),
  }),
});

export const collections = { notes, projects };
