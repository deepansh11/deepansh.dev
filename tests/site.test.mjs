import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFile, readdir, stat } from 'node:fs/promises';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { spawnSync } from 'node:child_process';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const dist = resolve(root, 'dist');
async function* walk(directory) {
  for (const entry of await readdir(directory, { withFileTypes: true })) {
    const path = resolve(directory, entry.name);
    if (entry.isDirectory()) yield* walk(path);
    else yield path;
  }
}

test('production output excludes drafts and personal contact details', async () => {
  for await (const path of walk(dist)) {
    if (!/\.(html|xml|json)$/.test(path)) continue;
    const text = await readFile(path, 'utf8');
    assert.doesNotMatch(text, /learning-to-own-memory|the-smallest-useful-debugging-note|deepansh65@gmail|98266|DRAFT · LOCAL PREVIEW/);
  }
});

test('all generated internal page and asset links resolve', async () => {
  for await (const path of walk(dist)) {
    if (!path.endsWith('.html')) continue;
    const html = await readFile(path, 'utf8');
    for (const [, href] of html.matchAll(/(?:href|src)="(\/[^"#?]*)(?:[?#][^"]*)?"/g)) {
      assert(!href.startsWith('//'), 'Protocol-relative URLs should not be used');
      let target = resolve(dist, `.${decodeURIComponent(href)}`);
      if (href.endsWith('/')) target = resolve(target, 'index.html');
      assert((await stat(target)).isFile(), `${path}: missing ${href}`);
    }
  }
});

test('RSS and sitemap expose only published pages', async () => {
  const rss = await readFile(resolve(dist, 'rss.xml'), 'utf8');
  assert.match(rss, /<rss version="2.0"/);
  assert.match(rss, /an-open-notebook/);
  assert.equal((rss.match(/<item>/g) || []).length, 1);
  const sitemap = await readFile(resolve(dist, 'sitemap.xml'), 'utf8');
  assert.match(sitemap, /projects\/auction-room/);
  assert.doesNotMatch(sitemap, /learning-to-own-memory/);
});

test('supplied social profiles appear on the homepage and About page', async () => {
  for (const page of ['index.html', 'about/index.html']) {
    const html = await readFile(resolve(dist, page), 'utf8');
    assert.match(html, /href="https:\/\/github\.com\/deepansh11" rel="me"/);
    assert.match(html, /href="https:\/\/www\.linkedin\.com\/in\/deepansh-pahwa-663aa4159\/" rel="me"/);
  }
});

test('CLI validates kind and title without creating files', () => {
  const result = spawnSync(process.execPath, ['scripts/new-note.mjs', 'invalid', 'hello'], { cwd: root, encoding: 'utf8' });
  assert.equal(result.status, 1);
  assert.match(result.stderr, /Usage:/);
});
