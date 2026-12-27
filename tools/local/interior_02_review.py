"""Four comparison sheets, then four actual openings. Requires PyMuPDF and fontTools."""
from io import BytesIO
from pathlib import Path
import csv

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import pymupdf as pdf

from interior_02 import CHANGES, PRINT, STUDIES, first, revise
from illustrated_review import FONTS, IVORY, NAVY, RED, TAN

CASES = [
    (1, 10, 'I-20', 'Correcting a tibia', 'At actual size, do the glasses and the height of the chalk give him away?'),
    (2, 16, 'II-3', 'Before seven', 'Follow the cable along the floor from the projector to the plug beside Tomás’s knee.'),
    (3, 32, 'III-2', 'Seven days with a question', 'The mark belongs to another student. How long before you notice Gabriel?'),
    (3, None, 'III-8', 'Room underneath', 'The last question has a page to itself. The Notes begin overleaf.'),
]


def locate_page(volume, tag, book, folder):
    if tag is None:
        return next(i for i, page in enumerate(book) if 'how it is spelt' in ' '.join(page.get_text().split()))
    numbers = dict(csv.reader((folder / f'vol{volume}.plates').read_text().splitlines()))
    return next(i for i, page in enumerate(book) if page.get_label() == numbers[f'{tag:02}'])


def build(*, cases=CASES, previous=first.OUTPUT, current=PRINT, studies=STUDIES,
          changes=CHANGES, revision=revise, proof=2, write_register=True, trial=False):
    count = len(cases)
    fonts = BytesIO()
    instantiateVariableFont(TTFont(FONTS / 'Sans.ttf'), {'wght': 600, 'wdth': 100}).save(fonts)
    doc = pdf.open()
    books = {(v, folder): pdf.open(folder / f'vol{v}.pdf')
             for v in dict.fromkeys(c[0] for c in cases) for folder in (previous, current)}
    toc = []
    for k, (vol, tag, section, title, note) in enumerate(cases * 2):
        facing = k >= count
        page = doc.new_page(width=960, height=768)
        page.draw_rect(page.rect, color=None, fill=IVORY)
        page.insert_font(fontname='Plex', fontbuffer=fonts.getvalue())
        page.insert_font(fontname='Charter', fontfile=str(FONTS / 'XCharter-Roman.otf'))
        page.insert_font(fontname='Slant', fontfile=str(FONTS / 'XCharter-Italic.otf'))

        def label(x, y, text, size=10, face='Plex', ink=RED):
            page.insert_text((x, y), text, fontname=face, fontsize=size, color=ink)

        label(40, 40, section, 13)
        label(114, 42, title, 25, 'Charter', NAVY)
        if tag is not None:
            label(618, 38, f'PLATE  {tag:02}')
        label(715, 38, f'PRIVATE REVIEW     /     {proof:02}      +      {k % count + 1} OF {count}')
        toc.append([1, ('In context' if facing else 'Compare') + '   /   ' + title, k+1])
        for side in range(2):
            folder = current if side or facing else previous
            source = books[vol, folder]
            if trial and folder == previous:
                # A new plate has no earlier ID. Compare the same printed folio.
                revised = books[vol, current]
                folio = revised[locate_page(vol, tag, revised, current)].get_label()
                index = next(i for i, p in enumerate(source) if p.get_label() == folio)
            else:
                index = locate_page(vol, tag, source, folder)
            if facing:
                index = index - (index+1) % 2 + side
            x = 48+432*side if facing else 40+448*side
            heading = ('18 PLATES', '21 PLATES')[side] if trial else f'PROOF {proof - 1 + side:02}'
            label(x, 72, ('IN CONTEXT' if facing else heading)
                  + '     /     p. ' + source[index].get_label())
            rect = pdf.Rect(x, 80, x+432, 728)
            page.draw_rect(rect, color=TAN, width=.5, fill=(1,1,1))
            page.show_pdf_page(rect, source, index)
        label(48, 752, note, 13, 'Slant', NAVY)
        label(780, 751, 'COMPARE     +' if facing else 'SEE IN CONTEXT     +')
    for i, page in enumerate(doc):
        page.insert_link({'kind': pdf.LINK_GOTO, 'from': pdf.Rect(765, 729, 930, 767), 'page': (i + count) % len(doc)})
    doc.set_toc(toc)
    title = 'Volume III · Additional artwork' if trial else f'Illustrated interiors · Proof {proof:02}'
    doc.set_metadata({'title': title, 'author': 'Israel Antonio Rosales Laguan'})
    doc.save(current / 'compare.pdf', deflate=True, garbage=4)
    if not write_register:
        return
    with (studies / 'placements.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Section', f'Proof {proof:02}', 'After', 'Folio', 'Width (in)', 'EPUB width', 'Print file'])
        for entry in first.placements():
            n, path, line, width, asset, row = revision(entry)
            v = int(path.split('/')[1][-1])
            doc = books[v, current]
            index = locate_page(v, n, doc, current)
            writer.writerow([f'{n:02}', row[0], 'Revised' if n in changes else 'Retain', f'{path}#L{line}',
                             doc[index].get_label(), width, f'{min(100, max(42, round(width * 28)))}%', asset])


if __name__ == '__main__':
    build()
