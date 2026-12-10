import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

test('homepage, navigation, responsive layout and theme persistence', async ({ page }) => {
  const errors: string[] = [];
  page.on('pageerror', (error) => errors.push(error.message));
  await page.goto('/');
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Engineering,in practice.');
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth)).toBe(true);
  await page.getByRole('button', { name: 'Switch to light theme' }).click();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
  await page.reload();
  await expect(page.locator('html')).toHaveAttribute('data-theme', 'light');
  await page.getByRole('navigation', { name: 'Main navigation' }).getByRole('link', { name: 'Systems log' }).click();
  await expect(page.getByRole('heading', { name: 'The notebook is open.' })).toBeVisible();
  await expect(page.locator('main')).not.toContainText('LOCAL PREVIEW');
  expect(errors).toEqual([]);
});

test('search, tag filter, URL state and empty results', async ({ page }) => {
  await page.goto('/writing/?tag=engineering');
  await expect(page.locator('.note-card:visible')).toHaveCount(1);
  await expect(page.getByLabel('Topic', { exact: true })).toHaveValue('engineering');
  await page.getByLabel('Search notes').fill('this-does-not-exist');
  await expect(page.locator('.note-card:visible')).toHaveCount(0);
  await expect(page.getByText('No notes match that search.')).toBeVisible();
  await page.getByLabel('Search notes').fill('notebook');
  await expect(page.locator('.note-card:visible')).toHaveCount(1);
  await expect(page).toHaveURL(/q=notebook/);
  await page.getByLabel('Format', { exact: true }).selectOption('systems');
  await expect(page.locator('.note-card:visible')).toHaveCount(0);
});

test('articles and projects remain readable without JavaScript', async ({ browser }) => {
  const context = await browser.newContext({ javaScriptEnabled: false });
  const page = await context.newPage();
  await page.goto('http://127.0.0.1:4322/notes/an-open-notebook/');
  await expect(page.getByRole('heading', { name: 'The workbench', exact: true })).toBeVisible();
  await page.goto('http://127.0.0.1:4322/projects/auction-room/');
  await expect(page.getByRole('heading', { name: 'The engineering questions' })).toBeVisible();
  await context.close();
});

test('light theme contrast and narrow viewport layout', async ({ page }) => {
  await page.goto('/');
  await page.getByRole('button', { name: 'Switch to light theme' }).click();
  const result = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa']).analyze();
  expect(result.violations).toEqual([]);
  for (const width of [320, 768]) {
    await page.setViewportSize({ width, height: 900 });
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth)).toBe(true);
  }
});

for (const path of ['/', '/writing/', '/notes/an-open-notebook/', '/projects/', '/about/', '/systems/']) {
  test(`accessibility and no overflow: ${path}`, async ({ page }) => {
    await page.goto(path);
    const result = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa']).analyze();
    expect(result.violations).toEqual([]);
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth)).toBe(true);
  });
}
