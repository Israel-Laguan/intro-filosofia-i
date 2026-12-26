# Research with AI tools

AI research is a **lead, not a source**. These rules turn leads into facts the book can use.

1. **Ask.** Write the question as a spike, with a prompt that stands on its own: the tool can't see this repository. Ask for a table of findings with a verdict (confirmed, corrected, disputed, not found), the sources with a DOI or stable link, and how sure it is. Say that "not found" is a good answer and that Wikipedia, blogs and unseen page numbers are not allowed. Questions for somebody with professional or first-hand knowledge are ready to paste in [`specialists/`](specialists/README.md).
2. **Keep.** Paste the whole answer into `results/S-NN-raw.md`, headed with the tool, the model and the date. Never edit it afterwards.
3. **Check.** Open at least 10 of its citations, or all of them if there are fewer. Write the share that held up in the spike. If it is under 80%, ask again with stricter instructions instead of rescuing the answer.
4. **Record.** Only checked results go into the registry. A gap becomes a new question, never a guess.

| What | Rule |
|---|---|
| Cited works | Must resolve to a DOI, publisher page or library record. If one doesn't, mark it `unconfirmed` and don't use it. |
| Quotations | Only if you can see the passage. Otherwise paraphrase and attribute the position. |
| Page numbers | None that you haven't seen. Numbers from a tool count as unseen. |
| Dates and numbers | One primary source or two independent ones before a ✓. |
| Disputes | Each side, and who holds it. The tool's verdict is never the verdict. |
| Wikipedia and blogs | Can lead you to a source. Never cited. |

## Where checked results go

| File | What |
|---|---|
| [`bibliography.bib`](../../manuscript/bibliography.bib) | Every work, with its status in a comment above the entry |
| [`sources.md`](../registry/sources.md) | A readable list, made by `python3 tools/sources_index.py` |
| [`facts.md`](../registry/facts.md) | Each claim, its verdict and its source |
| [`gazetteer.csv`](../gazetteer.csv), [`characters.yaml`](../registry/characters.yaml) | Places and people, and the form of each name |
| [`name-keys.csv`](../registry/name-keys.csv) | Scholars named in Notes and the keys of their works, so the lint can spot a missing citation |
| `../refs/` | Plain text of the works the book retells or quotes. Check that each one may be shared before you commit it to a public repository. |
