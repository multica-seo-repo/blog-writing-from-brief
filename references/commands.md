# Reading and validation

Python 3.10+ standard library only. Resolve script paths relative to this skill.
Use authorized task paths for all inputs, manifests, logs and outputs.

- `python3 <skill-dir>/scripts/read_input.py <input.docx-or-text>` prints the source
  SHA-256 and supplied text in document order, including table rows and notes.
  Inspect DOCX visually when important information depends on formatting or
  graphics. The extractor does not OCR images. Link relationships and colors
  may require DOCX inspection; never infer missing linked instructions.
- Write one reviewed article TXT per article, using `references/article-txt-v1.md`.
  Example name: `<article-id>_v<N>_<YYYY-MM-DD>.txt`, unless another naming
  convention applies. Create files exclusively; increment on collision.
- `python3 <skill-dir>/scripts/article_txt.py <article.txt>` validates syntax and
  returns a SHA-256 and counts. Correct malformed input before handing it over.
- Preserve a source manifest with source filename/hash, article ID, output hash,
  and, for a multi-brief, the identified source block. Record which source and
  task instructions governed writing. Do not place personal machine paths,
  credentials or client-irrelevant working data in deliverables.

Native-reader review is an editorial pass, not just a validator result. Check
all requested sections, keywords, links, figures and requirements. An existing
outline can be used directly: do not require another agent to prepare it.
Outline-only input delivers TXT; a missing destination DOCX does not block writing.

If metadata has a pixel limit, use an authorized rendering tool with explicit
font family, size, weight, fallback and scale recorded in notes. An unspecified
profile can support only a labelled estimate. Never assert a pixel pass from
character length. Report unresolved constraints without inventing a pass.

After TXT validation, run `python3 <skill-dir>/scripts/check_toc.py <article.txt>`; add `--required` when the task/source requires a TOC. This validates clean paragraph entries, exact heading labels, all FAQ questions and conclusion in article order.
