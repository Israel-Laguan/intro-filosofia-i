# Introduction to Philosophy I

*Notes from the 2026 course.* A trilogy that explains philosophy to people who have other things to do.

Twenty engineering students take an easy elective at seven in the morning. The teacher asks each of them for one question they would really like answered, and promises to look into it.

| Volume | The question |
|---|---|
| I. [Assignment](manuscript/vol-1/README.md) | What can philosophy say about my life? |
| II. [Discussion](manuscript/vol-2/README.md) | What have we figured out as humanity? |
| III. [Final Paper](manuscript/vol-3/README.md) | How did we get here? |

**Status:** Volume I is drafted (20 student chapters, front and back matter) and waits for a human read. Volume II is drafted too (12 chapters, front and back matter) and waits for the same read. Volume III is drafted as well (8 chapters, front and back matter) and waits for it too.

## What is where

| Folder | What it holds |
|---|---|
| [`manuscript/`](manuscript/) | The three volumes, and `edition.json` with their order |
| [`editorial/`](editorial/) | The [idea](editorial/plans/idea.md), the [planning board](editorial/plans/README.md), the [voice guide](editorial/VOICE-GUIDE.md), the [lint rules](editorial/rules.yaml) |
| [`materials/`](materials/README.md) | The cast, the story and the world. **Full of spoilers** |
| [`research/`](research/) | [Reading leads](research/leads/README.md), checked facts, and the [conversation](research/investigations/results/conversation/) the book came from, in Spanish |
| [`tools/`](tools/), [`tests/`](tests/) | The engine that checks and builds the book |

Working on it, by hand or with an AI tool, starts at [`AGENTS.md`](AGENTS.md). GitHub isn't set up yet: see [`SETUP.md`](SETUP.md), step 4.

```sh
make lint                     # check every chapter
tools/build/build.sh vol1     # build Volume I as PDF
```

Made from [book-template](https://github.com/Israel-Laguan/book-template). The tools are under the [Apache 2.0 licence](LICENSE). The text of the book is not: all rights reserved.
