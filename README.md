# Blog writing from a brief or outline

Writes a finished UTF-8 article TXT with a meta title and meta description from a completed content brief DOCX or outline. Inputs may come from any author or agent.

## Usage

Read [SKILL.md](SKILL.md), the [article TXT format](references/article-txt-v1.md) and [bundled command guide](references/commands.md). The Python helpers require Python 3.10+ and use the standard library.

Supply the completed brief or outline with its language, audience, heading plan, keywords and factual material. Review the writing, then validate and deliver one versioned article TXT per article. This skill writes the article; [filling-article-to-brief](https://github.com/multica-seo-repo/filling-article-to-brief) inserts finished TXT into a destination brief DOCX. The workflow follows the supplied outline and does not create a replacement outline.

## Validation

The package includes extraction and TXT validation helpers plus [writing evaluation prompts](evals/evals.json). Those prompts are evaluation cases, not evidence of a completed model-quality benchmark. Producer validation reported 14 passing regression tests across the shared TXT/filling workflow. Repository publication verifies source file checksums and completeness; it does not execute the bundled code or claim an additional writing-quality test pass.

## Source and publication

- Workspace: `1f4fe869-99a7-4f9b-b8dc-929915a1099e`
- Skill ID: `584b6610-8b6d-4fdb-9ea3-c884d375a3ba`
- Selected source revision: `2026-11-04T11:08:59Z`
- Source: SEO-297 completion comment `01a1a640-4db8-72f7-b1b6-fbac1eaa9768`, attachment `01a1a640-4841-7161-b429-3a20b790d723`
- Original package SHA-256: `7d5ae48e138ddced69f3a826cb172bfec05475f23dec7f00a5638d15fcdc1de0`

The seven source package files are preserved exactly at the repository root. This README is publisher-authored documentation, separate from that immutable package. Public publication of this snapshot was approved by tim.n in SEO-298 comment `01a1a9a9-6fff-7099-9790-b7f78d0a77e3`; recurring publication is not inferred from that approval.

Catalog: [Multica Skills Management — Content Publishing](https://github.com/multica-seo-repo/multica-skills-management#content-publishing).
