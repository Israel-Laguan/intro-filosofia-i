"""This book's own rules, on the trial page in the voice guide and on sentences the notes forbid."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import lint  # noqa: E402


def found(text, rel="vol-1/ch-01-test.md"):
    doc = lint.Doc(rel, f"# Chapter I-1\n## Test\n\n{text}\n")
    return {i["check"] for i in lint.lint(doc, {"gazetteer": lint.load_gazetteer(), "gaz_rows": []})} - {"length", "sentence"}


def test_the_trial_page_passes():
    guide = (ROOT / "editorial/VOICE-GUIDE.md").read_text(encoding="utf-8")
    page = guide.partition("<!-- TEST_PASSAGE_START -->")[2].partition("<!-- TEST_PASSAGE_END -->")[0]
    assert page.strip()
    assert found(page) == set()


@pytest.mark.parametrize("text, check, rel", [
    ("I did not yet know why she looked away.", "winking", "vol-1/ch-01-test.md"),
    ("I would later realise what it meant.", "winking", "vol-1/ch-01-test.md"),
    ("I had no idea what she meant.", "winking", "vol-1/ch-01-test.md"),
    ("It was for the last time.", "winking", "vol-1/ch-01-test.md"),
    ("In hindsight, I should have asked.", "winking_hindsight", "vol-1/ch-01-test.md"),
    ('"It cost him forty pesos," she said.', "unnamed_country", "vol-1/ch-01-test.md"),
    ("He took the bus back to Bogotá.", "unnamed_country", "vol-1/ch-01-test.md"),
    ('"Wait up, boludo," he said.', "unnamed_country", "vol-1/ch-01-test.md"),
    ('"I hate math," she said.', "british_english", "vol-1/ch-01-test.md"),
    ("Their zippers closed at 8:25.", "british_english", "vol-1/ch-01-test.md"),
    ("Nicolas closed the door.", "name_policy", "vol-1/ch-01-test.md"),
    ('"Ask Martin about it," she said.', "cast_accents_in_dialogue", "vol-1/ch-01-test.md"),
    ("He was holding space for his grief.", "therapy_speak", "vol-1/ch-01-test.md"),
    ("It was not a classroom; it was a courtroom.", "not_x_but_y", "vol-1/ch-01-test.md"),
    ("She had prosopagnosia.", "disclosure", "vol-2/ch-05-test.md"),
    ("He filed a nonconformity report.", "disclosure", "vol-2/ch-06-test.md"),
    ("His brother Martín was killed in a robbery.", "disclosure", "vol-1/ch-18-test.md"),
    ("I walked Bruno to student support.", "disclosure", "vol-2/ch-09-test.md"),
    ("The Ring of Gyges [verify] comes first.", "scaffolding", "vol-1/ch-01-test.md"),
])
def test_what_the_notes_forbid_is_caught(text, check, rel):
    assert check in found(text, rel)


def test_martin_luther_king_is_not_flagged_as_cast_name():
    assert "cast_accents_in_dialogue" not in found("Martin Luther King, Jr. wrote from jail.")
