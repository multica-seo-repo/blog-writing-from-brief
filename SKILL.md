---
name: blog-writing-from-brief
description: >-
  Write a finished blog article, meta title and meta description from a
  supplied completed content brief DOCX or outline, regardless of author.
  Use for requests to write an article from a brief or outline, including
  寫文章 and 根據 brief 或 outline 寫文. Read authorized supplied files or
  outline text; save one versioned UTF-8 article TXT per article inside
  the assigned task directory. Does not fill DOCX files or create outlines.
---

# Blog writing from a brief or outline

## Input

Read the supplied completed brief DOCX or outline, including relevant
tables, notes and linked supporting material supplied with the task.
No particular upstream author, agent or filename is required.

Resolve the article identity, language, audience, heading plan, keywords,
word-count target, factual material, internal links and special requirements
from the input and current task. Ask only about essential gaps or conflicts.
Do not require another outline approval when the user has instructed you
to write from the supplied outline.

For multiple articles, keep their identities and order separate.

## Writing

Follow the supplied heading hierarchy, section guidance, keyword roles,
word budget, tone and required tables or lists. Do not substitute a
sibling-language article's structure for the supplied outline.

Use the input's language. Traditional Chinese defaults to natural
Hong Kong 書面語 unless the task explicitly requests another register.

Write useful prose without inventing client claims, prices, statistics,
services, guarantees or links. Preserve supplied keyword labels and
priorities. Use supplied internal links where relevant.

Produce a meta title and meta description alongside the article.
Keep the meta title distinct from the article H1. Follow explicit
requirements to retain approved metadata; otherwise write metadata
appropriate to the article and primary keyword.

Honor supplied metadata limits. Pixel limits require a recorded rendering
profile and measurement, not a character-count substitution. If the
profile is unspecified, label any measurement as an estimate; do not
claim an exact pixel-limit pass.

## Review

Review naturalness, register, heading order, factual support, keyword
coverage, links, metadata and length before saving. Apply wording fixes
to the final TXT. Report the counting method, approximate length versus
target and any unresolved limitation.

## TXT contract

Use the article-txt-v1 format described below and shared with the filler.
Save one article per UTF-8 TXT, with metadata followed by the body.
Use H1:, H2: and H3: heading lines, blank-line-separated paragraphs,
Markdown lists, pipe tables and Markdown links where required.
Do not include outline guidance or review commentary inside the body.

Validate the TXT with the bundled validator before delivery.
Use versioned filenames inside the resolved task directory.
Never overwrite supplied inputs or previous outputs.

## Delivery

Deliver the article TXT containing the article, meta title and description.
Follow the live workspace policy sections for task-file locations,
downloadable attachments, handovers and Google Drive archival.
DOCX filling belongs to filling-article-to-brief.

## Bundled implementation

Read `references/article-txt-v1.md` for the shared format and
`references/commands.md` for extraction, validation and source manifests.
Run `python3 <skill-dir>/scripts/read_input.py <input.docx-or-text>` to inspect
input in document order. Use `scripts/article_txt.py` to validate each TXT.
These helpers use Python 3.10+ standard library only.
