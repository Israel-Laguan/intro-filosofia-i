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


def build():
    fonts = BytesIO()
    instantiateVariableFont(TTFont(FONTS / 'Sans.ttf'), {'wght': 600, 'wdth': 100}).save(fonts)
    doc = pdf.open()
    books = {(v, folder): pdf.open(folder / f'vol{v}.pdf')
             for v in (1, 2, 3) for folder in (first.OUTPUT, PRINT)}
    toc = []
    for k, (vol, tag, section, title, note) in enumerate(CASES * 2):
        facing = k >= 4
        page = doc.new_page(width=960, height=768)
        page.draw_rect(page.rect, color=None, fill=IVORY)
        page.insert_font(fontname='Plex', fontbuffer=fonts.getvalue())
        page.insert_font(fontname='Charter', fontfile=str(FONTS / 'XCharter-Roman.otf'))
        page.insert_font(fontname='Slant', fontfile=str(FONTS / 'XCharter-Italic.otf'))

        def label(x, y, text, size=10, face='Plex', ink=RED):
            page.insert_text((x, y), text, fontname=face, fontsize=size, color=ink)

        label(40, 40, section, 13)
        label(114, 42, title, 25, 'Charter', NAVY)
        label(715, 38, 'PRIVATE REVIEW     /     02      +      ' + str(k % 4 + 1) + ' OF 4')
        toc.append([1, ('In context' if facing else 'Compare') + '   /   ' + title, k+1])
        for side in range(2):
            folder = PRINT if side or facing else first.OUTPUT
            source = books[vol, folder]
            index = locate_page(vol, tag, source, folder)
            if facing:
                index = index - (index+1) % 2 + side
            x = 48+432*side if facing else 40+448*side
            label(x, 72, ('IN CONTEXT' if facing else 'PROOF ' + str(side+1).zfill(2))
                  + '     /     p. ' + source[index].get_label())
            rect = pdf.Rect(x, 80, x+432, 728)
            page.draw_rect(rect, color=TAN, width=.5, fill=(1,1,1))
            page.show_pdf_page(rect, source, index)
        label(48, 752, note, 13, 'Slant', NAVY)
        label(780, 751, 'COMPARE     +' if facing else 'SEE IN CONTEXT     +')
    for i, page in enumerate(doc):
        page.insert_link({'kind': pdf.LINK_GOTO, 'from': pdf.Rect(765, 729, 930, 767), 'page': (i+4) % 8})
    doc.set_toc(toc)
    doc.set_metadata({'title': 'Illustrated interiors · Second proofs', 'author': 'Israel Antonio Rosales Laguan'})
    doc.save(PRINT / 'compare.pdf', deflate=True, garbage=4)
    with (STUDIES / 'placements.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Section', 'Proof 02', 'After', 'Folio', 'Width (in)', 'EPUB width', 'Print file'])
        for entry in first.placements():
            n, path, line, width, asset, row = revise(entry)
            v = int(path.split('/')[1][-1])
            doc = books[v, PRINT]
            index = locate_page(v, n, doc, PRINT)
            writer.writerow([f'{n:02}', row[0], 'Revised' if n in CHANGES else 'Retain', f'{path}#L{line}',
                             doc[index].get_label(), width, f'{min(100, max(42, round(width * 28)))}%', asset])


if __name__ == '__main__':
    build()
