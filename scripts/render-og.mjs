import { chromium } from '@playwright/test';
import { readFile } from 'node:fs/promises';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const browser = await chromium.launch();
try {
  const page = await browser.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  const svg = await readFile(resolve(root, 'public/og.svg'), 'utf8');
  await page.setContent(`<style>body { margin: 0; }</style>${svg}`);
  await page.screenshot({ path: resolve(root, 'public/og.png') });
  console.log('Rendered public/og.png (1200×630) from public/og.svg.');
} finally {
  await browser.close();
}
