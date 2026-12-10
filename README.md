# Deepansh / Engineering, in practice.

A personal engineering journal and a matching macOS coding desk. Inspired by the idea of keeping developer tools and learning in one place; original editorial layout, diagrams, typography, and content structure.

## Open the website

```sh
cd ~/Projects/deepansh.dev
npm install
npm run dev
```

Open the localhost URL printed by Astro (normally <http://localhost:4321>). Node **22.12+** is required; this was built with Node 24.2.0. No account, API key, database, or external fonts are required.

- **Writing** — essays, short field notes, search, topic and format filters.
- **Projects** — Markdown case studies, technology stack, optional source/demo links.
- **Systems log** — an explicitly planned roadmap and a chronological learning notebook.
- **About** — a conservative profile based on the provided résumé.
- **RSS**, sitemap, metadata, accessible navigation, light/dark theme, print styles, and a 404 page.

The public biography and introduction are **starter copy**: review them before publishing. The systems and debugging examples are clearly labeled **drafts**, not fabricated experiences. Drafts are visible in local development and excluded from production routes, listings, RSS, and sitemap. Future-dated notes are also excluded from production. Drafts in a *public Git repository* are still readable in the repository: do not put private material in any Markdown file.

No phone number, email, PDF résumé, employer revenue/customer metrics, or guessed social links were added. There are no analytics. The hosting platform may have its own access logs.

Your supplied GitHub and LinkedIn profiles appear on the About page and in the footer. Update them in `src/lib/profile.ts`. Individual project source/demo URLs remain unset until provided.

## Write your first note

```sh
npm run new:note -- systems "My first allocation experiment"
npm run new:note -- fieldnote "What I learned from a retry bug"
npm run new:note -- essay "The trade-off behind the design"
```

The CLI creates a new file without overwriting an existing note:

```yaml
---
title: "My first allocation experiment"
description: "The question, the experiment, and what changed."
date: 2026-11-13
kind: systems # essay | fieldnote | systems
tags: [memory, c]
draft: true
---
```

Write regular Markdown below the frontmatter. `##` headings become a table of contents; fenced code blocks get syntax highlighting. Use `updated:` for a revision date. Tag links open a filtered writing index. Keep tags lowercase and consistent.

When ready, review for confidentiality, set `draft: false`, and rebuild. This site uses **Markdown**, not MDX; `.astro` components provide interactivity separately. File names define URLs: `src/content/notes/my-note.md` → `/notes/my-note/`. Keep filenames stable after publishing.

### Add a project

Create `src/content/projects/project-name.md`:

```yaml
---
title: "A small system"
description: "What it does and the question it explores."
stack: [C, POSIX]
status: planned # planned | building | shipped
order: 3
draft: true
# source: https://github.com/YOUR-USERNAME/YOUR-REPO
# demo: https://YOUR-DEPLOYED-PROJECT
---
```

Only add actual public URLs. Without `source`/`demo`, no nonfunctional buttons appear.

## Build and verify

Run in this order (build creates the output checked by the tests):

```sh
npm run check
npm run build
npm test
npm run test:daily
npx playwright install chromium
npm run test:browser
```

The checks cover output links, draft/privacy exclusions, RSS, search/filter behavior, theme persistence, no-JavaScript reading, mobile overflow, and automated WCAG accessibility checks. These are useful automated checks, not a substitute for human accessibility testing.

## Publish later — nothing is deployed automatically

Connect this directory to a **personal** repository and your chosen static host (Cloudflare Pages, Netlify, Vercel, or equivalent):

1. Build command: `npm run build`
2. Output directory: `dist`
3. Configure Node 22.12+ (Node 24 recommended).
4. Set the build environment variable `SITE_URL` to your actual public URL, without a subpath.
5. Review the starter copy, biography, project status, links, metadata image, and date before launch.

Test a production URL locally with:

```sh
SITE_URL=https://YOUR-ACTUAL-DOMAIN npm run build
npm run preview
```

`SITE_URL` must be set in the process/build environment, not merely an unprocessed `.env` file. Until a non-local URL is configured, pages emit `noindex,nofollow`, omit canonical links, and robots.txt disallows crawling. The fallback feed/sitemap uses localhost. `noindex` is not access control. Do not deploy confidential content.

Social metadata uses the included 1200×630 `public/og.png`. To change it, edit `public/og.svg`, then run `npm run og:render` (requires the Playwright Chromium installation above).

## The matching coding desk

Already applied to this Mac, with backups. **Do not run the installer again just to activate the setup.** See [the full terminal guide](docs/terminal-guide.md).

| Tool | Purpose | Configuration |
| --- | --- | --- |
| Ghostty | OS windows, tabs, clipboard, font | `~/Library/Application Support/com.mitchellh.ghostty/config.ghostty` |
| Starship | Compact, context-aware Mocha prompt | `~/.config/starship.toml` |
| tmux | Persistent projects and terminal panes | `~/.tmux.conf` |
| lazygit | Git UI with matching Mocha colors, default bindings | `~/Library/Application Support/lazygit/config.yml` |
| LazyVim | Neovim IDE, with existing custom plugins preserved | `~/.config/nvim/` |
| daily | Reference, seven lessons, recall quiz | `~/daily.py` |

JetBrainsMono Nerd Font is installed for Neovim icons. The prompt/tmux statusline avoid depending on icons. No shell configuration was replaced: existing Java aliases, paths, and shell initialization remain as they were.

### Configuration snapshots

`dotfiles/` contains reviewed, reproducible copies, including the Neovim plugin lockfile. It intentionally excludes your complete shell config, credentials, and unrelated application settings.

```sh
# After intentionally editing live configs, refresh the tracked snapshot:
npm run dotfiles:snapshot

# On another Mac: preview before installing anything
python3 scripts/install-dotfiles.py

# Only after reviewing the preview; backs up each existing target first
python3 scripts/install-dotfiles.py --apply
```

The installer does not install dependencies, restart apps, or remove unlisted files/plugins. On a new Mac install Ghostty, Neovim, tmux, Starship, fzf, lazygit, ripgrep, and the font first. LazyVim also needs `git` and standard build tools. Review the imported language extras for your own machine. Your existing Dart/Go/Kotlin/Markdown/Python/Zig extras were preserved; Java, TypeScript, and Astro LSP extras can be enabled explicitly through `:LazyExtras` when you want them.

## Files worth knowing

```text
src/content/notes/       Markdown posts and systems logs
src/content/projects/    Markdown project pages
src/content.config.ts    Validated metadata schemas
src/styles/global.css    Palette, typography, responsive layout
src/layouts/Base.astro   Navigation, metadata, theme switch, footer
scripts/new-note.mjs     Safe draft generator
dotfiles/                Coding desk snapshots
docs/terminal-guide.md   Activation, learning path, rollback notes
tests/                   Website, browser, and Python tests
```

No GitHub repository, public deployment, DNS change, or commit has been made on your behalf.
