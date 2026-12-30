# Somlyt — Med Study Guide

A static Astro template for a medical study guide: Markdown notes in a content
collection, a searchable glossary, and pages grouped by subject.

## Commands

```bash
npm install      # install dependencies
npm run dev      # local dev server
npm run build    # build static site to dist/
npm run preview  # preview the production build
npm run check    # type-check Astro and TS files
```

## Structure

```
src/
  components/      Site header, footer
  content/         Markdown notes and glossary JSON entries
  content.config.ts
  layouts/         Base and page layouts
  pages/           Routes: home, notes, notes/[id], learn, learn/[subject], glossary
  styles/          Global design tokens and base styles
public/            Static assets (favicon)
```

## Adding content

- **Note:** create `src/content/notes/my-note.md` with front matter
  (`title`, `description`, `pubDate`, `subject`, optional `tags`, `draft`).
- **Glossary term:** create `src/content/glossary/my-term.json` with `term`,
  `definition`, optional `subject` and `related`.

Both collections are wired in `src/content.config.ts`. Build picks up new
content automatically.

## Notes

- Set `site` in `astro.config.mjs` before deploying so canonical URLs and the
  sitemap are correct.
- There is no backend; everything is generated at build time and can be hosted
  on any static host (Netlify, Vercel, GitHub Pages, S3, etc.).