# Contributing

Corrections, sources, better sentences, images and fixes to the tools are all welcome.

## The rules

1. **Sources, not assumptions.** Invent no speech, events, page numbers, DOIs or quotations. Every claim you add or correct needs a work that can be found: see the [research rules](research/investigations/README.md).
2. **The voice is written down.** Changes to `manuscript/` follow the [voice guide](editorial/VOICE-GUIDE.md) and pass `make lint`.
3. **Images need a credit.** Add a row to [`ATTRIBUTIONS.md`](manuscript/assets/ATTRIBUTIONS.md) with the source and the licence.

## If you use AI

You may, and you say so. Point the tool at [`AGENTS.md`](AGENTS.md), then:

- name the tool and model, and what it did, in the issue or pull request;
- check every work, quotation and number it gives you against the real source;
- keep raw research output, unedited, in `research/investigations/results/`;
- read every line you submit. You are responsible for it.

## How to send a change

1. Open an issue, or pick a task from the [planning board](editorial/plans/README.md).
2. Branch from `staging`, never from `main`.
3. Run `make lint` and `make test`. After a change to the bibliography, also run `python3 tools/sources_index.py`.
4. Open a pull request to `staging` and fill in the template.

GitHub runs the lint, the tests, a grammar and style report, and a LaTeX check. A person then reads the change.
