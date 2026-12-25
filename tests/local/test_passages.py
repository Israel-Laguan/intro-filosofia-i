"""A quotation has to be in the chapter it claims, not only somewhere in the book."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools" / "local"))
import passages  # noqa: E402

FILLER = "The keeper wrote the weather down again that evening. " * 10
BOOK = f"""CONTENTS
CHAPTER I. Of harbours, and of the boats that never leave them
CHAPTER II. Of lamps
CHAPTER III. Of fog

CHAPTER I.
{FILLER}
CHAPTER II.
{FILLER} The lamp was lit by some-
body who could not see it. {FILLER}
CHAPTER III.
{FILLER}"""


def entry(**changes):
    return {"id": "T-1", "work": "The Lamp", "edition": "none", "url": "https://example.org", "rights": "public domain",
            "heading": "CHAPTER II.", "next_heading": "CHAPTER III.", "supports": "-",
            "quote": "the lamp was lit by somebody who could not see it", **changes}


def test_a_true_passage_passes():
    assert passages.verdict(entry(), BOOK) == (None, passages.verdict(entry(), BOOK)[1])


@pytest.mark.parametrize("changes, problem", [
    ({"heading": "CHAPTER I.", "next_heading": "CHAPTER II."}, "wrong chapter"),
    ({"quote": "Of harbours, and of the boats that never leave them", "heading": "CHAPTER I.",
      "next_heading": "CHAPTER II."}, "contents page"),
    ({"quote": "the lamp was lit by nobody at all that night"}, "not in the text"),
    ({"heading": "CHAPTER IX."}, "not before the quote"),
    ({"rights": "copyright", "quote": "The keeper wrote the weather down again that evening. The keeper wrote the weather down"},
     "protected text"),
])
def test_a_false_reference_fails(changes, problem):
    assert problem in passages.verdict(entry(**changes), BOOK)[0]


def test_pdf_page_and_html():
    assert passages.verdict(entry(), BOOK.replace("CHAPTER II.\n", "\fCHAPTER II.\n"))[1].startswith("page ")
    assert "secret" not in passages.to_text(b"<html><script>secret</script><p>caf\xc3\xa9</p>")


def test_a_robot_page_is_not_the_text():
    assert passages.is_robot_check("Checking your browser - reCAPTCHA. Click here if you are not redirected.")
    assert not passages.is_robot_check(BOOK + " captcha")
