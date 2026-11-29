import assert from 'node:assert/strict';
import { existsSync } from 'node:fs';
import { readFile } from 'node:fs/promises';
import { join, resolve } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';

const root = resolve(fileURLToPath(new URL('..', import.meta.url)));
const languages = ['pt', 'en', 'es'];
const pages = new Map([
  [1, 'index.md'],
  [2, 'architecture.md'],
  [3, 'operations.md'],
]);

test('GitPageDocs menu opens project pages in every language', async () => {
  const sitePath = join(root, 'gitpagedocs/config.json');
  assert.ok(existsSync(sitePath), 'The project needs a GitPageDocs site config');

  const site = JSON.parse(await readFile(sitePath, 'utf8'));
  assert.equal(site.site.name, 'AI-Driven Software Engineering');
  assert.equal(site.site.docsVersion, '1.0.0');
  assert.equal(site.site.rendering, 'https://vidigal-code.github.io/ai-driven-software-engineering/');
  for (const language of languages) {
    assert.equal(site.site.languages[language], true);
  }

  const versionPath = join(root, site.VersionControl.versions[0].path);
  const version = JSON.parse(await readFile(versionPath, 'utf8'));
  assert.deepEqual(version['routes-md'].map((route) => route.id), [...pages.keys()]);
  assert.deepEqual(version['menus-header-md'].map((menu) => menu.id), [...pages.keys()]);

  for (const route of version['routes-md']) {
    for (const language of languages) {
      const expectedPath = 'gitpagedocs/docs/versions/1.0.0/' + language + '/' + pages.get(route.id);
      assert.equal(route.path[language], expectedPath);
      const document = await readFile(join(root, expectedPath), 'utf8');
      assert.match(document, /^# .+/m);
      const menu = version['menus-header-md'].find((item) => item.id === route.id);
      assert.equal(menu[language]['path-click'], expectedPath);
      assert.ok(menu[language].title.length > 0);
    }
  }
});
