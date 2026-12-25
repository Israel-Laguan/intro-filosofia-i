"""This book's own rules, on the trial page in the voice guide and on sentences the notes forbid."""
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import lint  # noqa: E402


def found(text):
    doc = lint.Doc("vol-1/ch-01-test.md", f"# Chapter I-1\n## Test\n\n{text}\n")
    return {i["check"] for i in lint.lint(doc, {"gazetteer": lint.load_gazetteer(), "gaz_rows": []})} - {"length", "sentence"}


def test_the_trial_page_passes():
    guide = (ROOT / "editorial/VOICE-GUIDE.md").read_text(encoding="utf-8")
    page = guide.partition("<!-- TEST_PASSAGE_START -->")[2].partition("<!-- TEST_PASSAGE_END -->")[0]
    assert page.strip()
    assert found(page) == set()


@pytest.mark.parametrize("text, check", [
    ("I did not yet know why she looked away.", "winking"),
    ("I would later realise what it meant.", "winking"),
    ('"It cost him forty pesos," she said.', "unnamed_country"),
    ("Nicolas closed the door.", "name_policy"),
    ("The Ring of Gyges [verify] comes first.", "scaffolding"),
])
def test_what_the_notes_forbid_is_caught(text, check):
    assert check in found(text)
