# article-txt-v1

UTF-8 text, one article per file. Five single-line fields in the exact order
below, then the delimiter on its own line. All field values are nonempty.
Use a portable unique Article-ID; Language is a language tag such as en or
zh-Hant-HK. Metadata is plain text, not markup. Meta title is the page-title
field, separate from the H1; they may share wording when appropriate.

```text
Format: article-txt-v1
Article-ID: article-1
Language: en
Meta title: Example meta title
Meta description: Example meta description
=== BODY ===
H1: Example article heading

Opening paragraph.

H2: Example section

Article content with [descriptive link text](https://example.com/page).

- First list item
- Second list item

| Option | Detail |
| --- | --- |
| One | Description |
```

Exactly one H1, first in the body. H2/H3 must not skip a parent level. Separate
paragraphs with blank lines; wrapped lines within a paragraph are joined with
spaces. Lists use `- ` or `1. ` prefixes, one item per line (no nesting).
Tables start/end each row with pipes, have a header and `---` separator row,
consistent 1–8 columns and at least one body row. Encode a literal pipe inside
a table cell as `&#124;`. Links support absolute http, https or mailto targets;
percent-encode parentheses/spaces in URLs. No raw HTML, images, bold/code markup,
embedded line breaks in cells or duplicate body delimiters. Unsupported syntax
is rejected rather than silently lost. Reviewers' notes and source/mapping
manifests stay outside the body.

Run `python3 <skill-dir>/scripts/article_txt.py <article.txt>` before delivery
or filling. The summary provides a SHA-256 and descriptive counts, not an SEO
quality pass. Whitespace token counts and Han character counts are separate;
use the brief's requested counting convention. Pixel width is not a character
count; record any rendering profile and measurement separately.
