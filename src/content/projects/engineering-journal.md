---
title: The Engineering Journal
description: This corner of the web — a Markdown-first home for projects, software notes, and learning in public.
stack: [Astro, TypeScript, Markdown]
status: building
order: 2
draft: false
---

## The brief

Make a personal publishing space that feels like an engineering notebook, not a second social-media feed.

Writing, projects, and the systems-programming journey each need room to grow. Publishing should be as simple as adding a Markdown file.

## Decisions

- **Static by default:** the site builds to HTML, with no database to operate.
- **Local content:** Markdown and metadata live beside the code.
- **Limited JavaScript:** search filters and the theme toggle are enhancements, not requirements for reading.
- **Private drafts:** local development shows drafts with a clear label; production builds exclude them.
- **One visual language:** the terminal and journal share a Mocha-inspired palette without pretending that a website is a terminal.

## What’s next

Replace the starter outlines with real notes. Add repository links. Set a production URL, review the biography, and publish when the content is ready.
