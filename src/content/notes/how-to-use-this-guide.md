---
title: "How to use this guide"
description: "What's in Somlyt and how to get the most out of your study sessions."
pubDate: 2026-12-20
subject: "Getting started"
tags: ["guide", "beginner"]
---

## What Somlyt is

Somlyt is a static study guide built with Astro. It publishes short, scannable
notes on medical topics and keeps a searchable glossary for the terminology you
need to recall quickly.

## Where things live

- **Learn** — topic pages grouped by subject.
- **Notes** — every Markdown note in the content collection, newest first.
- **Glossary** — a flat list of terms with one-line definitions.

## Adding a note

Drop a Markdown file into `src/content/notes/` with front matter:

```yaml
---
title: "My first note"
description: "A one-line summary shown in lists."
pubDate: 2026-12-25
subject: "Physiology"
tags: ["practice"]
---
```

Then write your content in the body. Anything you write is compiled into a
static page at build time.

## Deploying

Run `npm run build` and publish the generated `dist/` folder to any static host.