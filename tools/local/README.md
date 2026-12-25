# This book's own tools

Code that only this book needs. Everything else in `tools/` is the engine, the same in every book made from the template.

A lint check of your own is a function in `lint_rules.py`, named in the `checks` lists of [`editorial/rules.yaml`](../../editorial/rules.yaml):

```python
def c_no_dragons(doc, ctx):
    for line, paragraph in doc.paras:
        if "dragon" in paragraph:
            yield "warning", line, "is this dragon in the sources?"
```

`passages.py` opens the URL of every passage in `research/refs/RU-*.json` and checks that the words are there, in the chapter that the entry names. Run `python3 tools/local/passages.py check`.

Tests for this book's data go in `tests/local/`.
