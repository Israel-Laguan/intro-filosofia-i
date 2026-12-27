# Working on this book with an AI agent

Read this first. It says how the work is done, what counts as true, and when a piece is finished. The linked files hold the detail, and they win if this page disagrees with them.

## Where things are

| Folder | What it holds |
|---|---|
| [`manuscript/`](manuscript/) | The book: chapters, `edition.json` (volumes and reading order), `bibliography.bib`, `assets/` |
| [`editorial/`](editorial/) | [Voice guide](editorial/VOICE-GUIDE.md), [`rules.yaml`](editorial/rules.yaml) (word lists and limits), [planning board](editorial/plans/README.md) |
| [`research/`](research/) | Source texts (`refs/`), checked facts and names (`registry/`), reading leads to check (`leads/`), raw AI research and the planning conversation (`investigations/results/`) |
| [`materials/`](materials/README.md) | Sources for maps, figures and illustrations; notes on the cast and the story, if the book has one |
| [`tools/`](tools/) | The engine, the same in every book made from this template |
| [`tools/local/`](tools/local/) | This book's own checks and scripts |
| [`tests/`](tests/) | Engine tests on a tiny [sample book](tests/sample-book/); this book's tests go in `tests/local/` |

## How a change is made

Idea → plan → spike → feedback → task → done.

1. **Idea.** [`idea.md`](editorial/plans/idea.md) says what the book is, for whom, and how it is laid out. Anything you propose carries a ◆ until the author approves it. When the author's instructions disagree, the latest one wins.
2. **Plan.** The strategy documents in `editorial/plans/` say what we want and why.
3. **Spike.** A question the plan can't answer gets a short investigation of its own, from the [spike template](editorial/plans/templates/spike.md). It ends in a dated decision.
4. **Feedback.** Closing a spike updates the plans it names and the decision log on the planning board.
5. **Task.** Only then is work written into the chapter or area file, with a *done when* line.
6. **Done.** See [below](#when-a-chapter-is-done).

A new question found along the way becomes a spike. It is never settled silently in the text.

## What to read for each job

| Job | Read first |
|---|---|
| Shape the book | [`idea.md`](editorial/plans/idea.md) |
| Write or revise a chapter | The voice guide; the chapter's file in `editorial/plans/tasks/chapters/`; the end of the chapter before and the start of the one after |
| Format a chapter | [Markdown conventions](editorial/plans/registry/markdown-conventions.md) |
| Change a fact or a Note | [`facts.md`](research/registry/facts.md); the voice guide's sections on Notes and citations |
| Use a name | [`gazetteer.csv`](research/gazetteer.csv) for places, [`characters.yaml`](research/registry/characters.yaml) for people |
| Add or check a source | [`sources.md`](research/registry/sources.md); the [research rules](research/investigations/README.md) |
| Ask a specialist, or use an answer | [`specialists/`](research/investigations/specialists/README.md) |
| Place an image | [`ATTRIBUTIONS.md`](manuscript/assets/ATTRIBUTIONS.md) |
| Change the tools | [`tools/build/README.md`](tools/build/README.md); the tests of the part you touch |
| Release | [`PUBLISHING.md`](editorial/PUBLISHING.md) |

## Voice in short

The [voice guide](editorial/VOICE-GUIDE.md) decides. These points matter most:

- Read the source, then write in your own sentences. New spelling on the source's syntax is still copying.
- The narrative carries the story and what a listener needs. Notes carry the evidence and the arguments.
- Open on a concrete detail, not a recap. End on something that leads into the next chapter.
- Invent no speech, events or private thoughts. Attribute doubtful figures.
- Quote for flavour, not for information, and only words you can find in `research/refs/` or another text you have opened.
- Put `[n]` right after the claim it covers. Each Note opens with one verdict: ✓ corroborated, ~ plausible, ✗ Gabriel got this wrong, and the Note puts it right, ◇ legend or hearsay, ? contested.

## What counts as true

**AI output is a lead, not a source.** That includes yours. Nothing enters the manuscript on a tool's word alone.

- **Works:** every cited work must resolve to a DOI, publisher page or library record. If it doesn't, mark it `unconfirmed` and don't use it.
- **Quotations:** use one only if you can see the passage. Otherwise paraphrase and attribute the position.
- **Page numbers:** give none that you haven't seen in the source. Numbers supplied by a tool count as unseen.
- **Dates and numbers:** a ✓ needs one primary source or two independent ones.
- **Disputes:** record each side and who holds it. Your own verdict is never the verdict.
- **Wikipedia and blogs** can lead to a source. They are never cited.
- **Raw research** goes untouched into `research/investigations/results/`, headed with the tool, model and date. Never edit it afterwards. Check at least 10 of its citations, or all of them if there are fewer; if under 80% hold up, run the research again.
- "Not found" is a good answer. A guess is not.

## When a chapter is done

- `python3 tools/lint.py -v <file>` reports no errors.
- Every lint warning has been looked at. Warnings are prompts for a reader, not faults to silence.
- Every backlog item in the chapter's task file is resolved, or deferred with a reason.
- Its images are placed or deferred.
- **A person has read it for voice.** You can't do this step, so never report a chapter as done without it. Say it is ready for the human read.

Don't get a chapter to pass by changing `rules.yaml` or by padding or trimming to a word count.

## Checks

```sh
make lint             # every chapter
make test             # fast tests
make test-toolchain   # tests that need pandoc and LaTeX
tools/build/build.sh vol1
```

- After a change to `bibliography.bib`, run `python3 tools/sources_index.py` and include `research/registry/sources.md`.
- Say what you ran and what you didn't.

## Changing the tools

- Data belongs to the book, code to the engine. A word list, limit or choice of checks goes in `editorial/rules.yaml`; names, volumes and covers go in `edition.json`.
- A check or script that only this book needs goes in [`tools/local/`](tools/local/README.md).
- If a book can't be made without editing the engine, that is a fault in the template. Fix it there too, with a test on the sample book.

## Stop and ask

- A source can't be opened, or two sources disagree and the registry has no decision.
- The change would alter a rule, a limit, a naming decision or an entry in the decision log.
- It would change `slug` in `edition.json` after the first release: readers of the EPUB lose their bookmarks.
- It would delete research, artwork or raw results.
- It is a release, a sign-off or a merge to `main`. Those are the owner's.

## Git

Branch from `staging` and open the pull request to `staging`, never to `main`. Fill in the [template](.github/pull_request_template.md), including which AI tool did what. See [`CONTRIBUTING.md`](CONTRIBUTING.md).

## This book

*Introduction to Philosophy I* is a trilogy for ordinary readers. Gabriel Salcedo, a philosophy teacher, answers the questions of twenty engineering students during one course in 2026, and narrates it himself. The people are invented; the philosophy is real, and the trust rules above apply to it in full.

- **What is drafted:** all of Volume I: the 20 student chapters and the front and back matter. No person has read it for voice yet. All of Volume II is drafted too, also unread. In Volume III the eight chapters are drafted, also unread; its front and back matter are not.
- **Spoilers:** `materials/` gives away the whole story. Never quote it in a public issue or pull request.
- **What is settled:** in `materials/`, `research/leads/` and the voice guide, a ◆ on a heading covers everything under it. No mark means the author decided it. The author approved the ◆ in `materials/` as they stood on 2026-12-26; the leads and the voice guide are still proposals. See [`materials/README.md`](materials/README.md).
- **Before any scene:** the [disclosure plan](materials/story/disclosure.md) and the sheet in [`materials/characters/`](materials/characters/README.md) of *everyone* who appears.
- **Gabriel knows only what he sees, reads or is told.** He never winks at what comes later.
- **The country is never named or hinted at:** no currency, slang, real places or institutions. See [the setting](materials/world/setting.md).
- **Philosophy:** the works in [`research/leads/`](research/leads/README.md) come from an AI tool. A tag there, `[verified]` included, doesn't replace opening the source.
- **Language:** English first, although the planning conversation is in Spanish. No Spanish edition unless the author asks.
- **Spelling:** British English. The students' speech is still a proposal: see the voice guide.
- **Model chapter:** [I-19, Mateo](manuscript/vol-1/ch-19-mateo.md).
