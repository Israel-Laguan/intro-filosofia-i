"""Checks that only this book needs. tools/lint.py loads them; editorial/rules.yaml switches them on."""
import re

MONEY = re.compile(
    r"[$€£]\s?\d|\b(pesos?|dollars?|euros?|soles?|reales|reais|bolívares|bolivares|colones|"
    r"quetzales|guaraníes|guaranies|lempiras|córdobas|cordobas)\b",
    re.I,
)
REAL_PLACES = re.compile(
    r"\b(Colombia|Mexico|México|Argentina|Peru|Perú|Chile|Ecuador|Bolivia|Uruguay|Paraguay|"
    r"Venezuela|Bogotá|Bogota|Lima|Buenos Aires|Santiago|Quito|Caracas|Montevideo|Medellín|Medellin)\b"
)
SLANG = re.compile(
    r"\b(che|wey|güey|parcero|parce|chamo|pana|cachai|boludo|chido|bacán|chévere)\b",
    re.I,
)
US_LEXIS = re.compile(
    r"\b(math|mom|mommy|zippers?|gotta|gonna|wanna|realize[sd]?|recognize[sd]?|"
    r"analyz(?:e|ed|ing)|behavior|favor|color|neighbor|center|defense|offense|"
    r"catalog|gray|enroll(?:ed|ing)?)\b",
    re.I,
)
UNACCENTED_CAST = re.compile(r"\b(Nicolas|Andres|Lucia|Joaquin|Tomas|Martin(?! Luther\b))\b")
HINDSIGHT = re.compile(r"\b(looking back|in hindsight|with hindsight)\b", re.I)
NOT_X_BUT_Y = re.compile(
    r"\b(it|this|that|he|she) (was not|wasn['’]t|is not|isn['’]t) "
    r"(a |an |just |merely )?[^.,;?!]{3,40}[;—]\s*(it|this|that|he|she) (was|is)\b",
    re.I,
)
PROSOPAGNOSIA = re.compile(r"\b(prosopagnosia|face[- ]blind(?:ness)?)\b", re.I)
NONCONFORMITY = re.compile(r"\bnonconformity report\b", re.I)
MARTIN_KILLING = re.compile(r"\b(robbery|murdered|was killed)\b", re.I)
MARTIN_REF = re.compile(r"\b(Martín|Martin|brother)\b", re.I)
BRUNO_SUPPORT = re.compile(r"\bstudent support\b", re.I)
BRUNO_REF = re.compile(r"\bBruno\b")


def _strip_quotes(t):
    t = re.sub(r"^\*[^*].*\*(\s*\[\d+\])?$", " ", t)
    return re.sub(r"\*?“[^”]*”\*?|\*?\"[^\"]*\"\*?", " ", t)


def _vol_ch(rel):
    """Return (vol, chapter_num) from a path like 'vol-2/ch-07-ethics.md', or (None, None)."""
    m = re.match(r"vol-(\d+)/ch-(\d+)", rel)
    if not m:
        return None, None
    return int(m.group(1)), int(m.group(2))


def c_unnamed_country(doc, ctx):
    """materials/world/setting.md: the country stays unnamed, so money is what it buys. Dialogue counts too."""
    for line, text in enumerate(doc.lines, 1):
        for money in MONEY.finditer(text):
            yield "error", line, f"currency hints at a country: “{money[0]}”"
        for place in REAL_PLACES.finditer(text):
            yield "error", line, f"real place hints at a country: “{place[0]}”"
        for slang in SLANG.finditer(text):
            yield "error", line, f"regional slang hints at a country: “{slang[0]}”"


def c_british_english(doc, ctx):
    """editorial/VOICE-GUIDE.md: single-dialect British English across narration and dialogue."""
    for line, text in enumerate(doc.lines, 1):
        for m in US_LEXIS.finditer(text):
            yield "error", line, f"US spelling or lexis: “{m[0]}”"


def c_cast_accents_in_dialogue(doc, ctx):
    """Check accented cast names across full lines, including inside quotation marks."""
    for line, text in enumerate(doc.lines, 1):
        for m in UNACCENTED_CAST.finditer(text):
            yield "error", line, f"unaccented cast name: “{m[0]}”"


def c_winking_hindsight(doc, ctx):
    """Warn on hindsight framing in Volume I and Volume II (allowed in Volume III's 2029 frame)."""
    if not doc.rel.startswith(("vol-1/", "vol-2/")):
        return
    for ln, p in doc.paras:
        t = _strip_quotes(p)
        for m in HINDSIGHT.finditer(t):
            yield "warning", ln, f"hindsight framing in Vol I–II: “{m[0]}”"


def c_not_x_but_y(doc, ctx):
    """Warn on 'it was not X; it was Y' constructions outside quotation marks."""
    for ln, p in doc.paras:
        t = _strip_quotes(p)
        for m in NOT_X_BUT_Y.finditer(t):
            yield "warning", ln, f"“it's not X, it's Y” pattern: “{m[0]}”"


def c_disclosure(doc, ctx):
    """Chapter-gated spoiler checks matching materials/story/disclosure.md."""
    vol, ch = _vol_ch(doc.rel)
    if vol is None:
        return
    for ln, p in doc.paras:
        if (vol == 1 or (vol == 2 and ch < 6)) and PROSOPAGNOSIA.search(p):
            yield "error", ln, "premature disclosure: Sara's face-blindness before II-6"
        if (vol == 1 or (vol == 2 and ch < 7)) and NONCONFORMITY.search(p):
            yield "error", ln, "premature disclosure: Ricardo's nonconformity report before II-7"
        if vol == 1 and ch < 16 and MARTIN_KILLING.search(p) and MARTIN_REF.search(p):
            yield "error", ln, "premature disclosure: how Martín died before Mateo's chapter"
        if (vol == 1 or (vol == 2 and ch < 10)) and BRUNO_SUPPORT.search(p) and BRUNO_REF.search(p):
            yield "error", ln, "premature disclosure: Bruno's student support before II-10"
