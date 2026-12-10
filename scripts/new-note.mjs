import { mkdir, writeFile } from 'node:fs/promises';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const [kind, ...words] = process.argv.slice(2);
if (!['essay', 'fieldnote', 'systems'].includes(kind) || !words.length) {
  console.error('Usage: npm run new:note -- <essay|fieldnote|systems> "Your title"');
  process.exit(1);
}
const title = words.join(' ').trim();
const slug = title.toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
if (!slug) throw new Error('Use a title containing at least one ASCII letter or digit');
const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const path = resolve(root, 'src/content/notes', `${slug}.md`);
await mkdir(dirname(path), { recursive: true });
const content = `---\ntitle: ${JSON.stringify(title)}\ndescription: "Add a short, specific description."
date: ${new Date().toISOString().slice(0, 10)}\nkind: ${kind}\ntags: []\ndraft: true\n---\n\n## The question\n\nWhat are you trying to understand?\n\n## The experiment\n\nRecord the setup, code, and observations.\n\n## What changed\n\nWhat will you carry into the next experiment?\n`;
try {
  await writeFile(path, content, { flag: 'wx' });
  console.log(`Created draft: ${path}\nPreview with npm run dev; publish by setting draft: false after review.`);
} catch (error) {
  if (error.code === 'EEXIST') {
    console.error(`Keeping existing note: ${path}`);
    process.exitCode = 1;
  } else throw error;
}
