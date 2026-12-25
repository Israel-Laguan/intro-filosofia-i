# Markdown conventions

The build turns every chapter into LaTeX, EPUB, HTML and text with no hand work. It recognises each part of a page by **one fixed shape**. Anything written another way prints as plain text. The [test sheet](../../../tests/sample-book/conventions.md) holds one of most of them.

| Part | Write exactly | Prints as |
|---|---|---|
| Chapter head | `# Chapter I-2`, then `## Title`. A long title can add `{short="Short title"}` for the running head | "Chapter I-2" over the title |
| Front or back matter | `# Front Matter I-1` or `# Back Matter I-1`, then `## Title` | the title only |
| Section heading | `### Title` inside a chapter | a small bold heading; it isn't in the contents |
| Epigraph | `> *“quotation”*` and, on the next line of the same quote, `> — credit` | a small block, credit on its own line |
| Tag line | a paragraph that is only `**[V]**` (any word; the allowed ones are in `rules.yaml`) | small capitals under the title |
| Structural rules | `---` under the title block, and `---` directly before `## Notes` | nothing |
| Scene break | any other `---` | three centred stars |
| Note anchor | `[n]` after the claim, with a space before it | a raised number, linked to the Note |
| A Note mentioned in prose | "Note 11", or "I-5, Note 4": **no brackets** | plain text |
| Aside | a paragraph that opens with `— ` | a smaller, indented block |
| Notes | `## Notes`, then one paragraph per Note: `[n] ` and a mark | a numbered list at the end of the chapter |
| Marks | ✓ ~ ✗ ◇ ? as separate words | the same signs |
| Citation | `[@smith2010harbour, ch. 3]`, `Smith [-@smith2010harbour]` | (Smith 2010, chap. 3), Smith (2010) |
| How-to-read box | `::: howto` … `:::` | a ruled box |
| Figure | `![Caption. *(Credit.)*](../assets/<folder>/<file>)` alone in its paragraph | a numbered plate |
| Smaller figure | add `{#fig-name width=60%}` | an inset; link to it with `#fig-name` |
| Table | a pipe table with a header row | a ruled table that can cross pages |
| Glossary | a bullet list inside `::: glossary` | two columns |
| Two texts side by side | two `::: witness` blocks inside `:::: parallel-text` | two panels |

## Images

- Put the caption in the brackets, not in a paragraph below.
- PNG or JPEG, with the right extension, at least 1,350 pixels wide for a full-width figure. A smaller one gets a warning.
- For drawings, put a PDF beside the SVG and link to the SVG. The build picks the PDF for print.
- A missing or unusable file prints as a labelled box, so the rest of the book still builds.

## The page

The trim is 6 × 9 inches, with a text block of 4.5 × 7.2 inches in 11-point Noto Serif. Each volume is a book of its own, with its contents, works cited and image credits.
