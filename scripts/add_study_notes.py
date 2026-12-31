"""Create missing topic notes without overwriting existing edits."""
import json
from html import escape
from pathlib import Path

from study_note_data import TOPICS

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = {
    "Nerves": 12, "Heart": 19, "Lungs": 22, "Cells": 3, "Bones": 6,
    "Muscles": 10, "Skin": 5, "Cardiovascular": 20, "Respiratory": 22,
}


def main():
    for slug, subject, title, intro, process, analogy, question, answer, panels in TOPICS:
        target = ROOT / "src/content/notes" / f"{slug}.md"
        if target.exists():
            continue
        image = f"/assets/notes/{subject.lower()}/{slug}"
        caption = escape(" → ".join(label for _, label in panels))
        alt = escape(f"{title}: " + ", ".join(label for _, label in panels), quote=True)
        quoted = lambda value: json.dumps(value, ensure_ascii=False)
        content = f"""---
title: {quoted(title)}
description: {quoted(intro)}
pubDate: 2026-12-31
subject: {quoted(subject)}
subtopic: {quoted(title)}
tags: [{quoted(subject.lower())}, "basics"]
---

<figure class="note-figure">
  <picture>
    <source media="(max-width: 520px)" srcset="{image}.mobile.svg" />
    <img src="{image}.svg" alt="{alt}" width="800" height="250" />
  </picture>
  <figcaption>{caption}. Simplified illustration.</figcaption>
</figure>

## The main idea

{intro}

## How it works

{process}

> **Analogy** {analogy}

## Check your understanding

{question}

<details>
<summary>Show answer</summary>
<p>{escape(answer)}</p>
</details>

## Further reading

[OpenStax Anatomy and Physiology 2e, Chapter {CHAPTERS[subject]} review](https://openstax.org/books/anatomy-and-physiology-2e/pages/{CHAPTERS[subject]}-chapter-review)
"""
        target.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
