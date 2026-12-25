"""Checks that only this book needs. tools/lint.py loads them; editorial/rules.yaml switches them on."""
import re

MONEY = re.compile(r"[$€£]\s?\d|\b(pesos?|dollars?|euros?)\b", re.I)


def c_unnamed_country(doc, ctx):
    """materials/world/setting.md: the country stays unnamed, so money is what it buys. Dialogue counts too."""
    for line, text in enumerate(doc.lines, 1):
        for money in MONEY.finditer(text):
            yield "error", line, f"currency hints at a country: “{money[0]}”"
