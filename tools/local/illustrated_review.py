"""Assemble the facing-page review copy from the three complete interior proofs.

Run from the project root with PyMuPDF 1.26 or later and fontTools.
"""
from io import BytesIO
import json
from pathlib import Path

from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
import pymupdf as pdf

BASE = Path('materials/visuals')
FONTS = BASE / 'interior-v1/fonts'
OUT = Path('build/proofs/pdf/interior-01')
NAVY = (21/255, 34/255, 50/255)
RED = (181/255, 49/255, 29/255)
IVORY = (248/255, 243/255, 231/255)
TAN = (.78, .74, .67)
VOLUMES = ['Assignment', 'Discussion', 'Final Paper']


def build():
    data = json.loads((BASE / 'production-01/series.json').read_text())
    face = TTFont(FONTS / 'Sans.ttf')
    medium = instantiateVariableFont(face, {'wght': 600, 'wdth': 100})
    stream = BytesIO()
    medium.save(stream)
    fonts = {'Label': stream.getvalue(), 'Book': (FONTS / 'XCharter-Roman.otf').read_bytes(),
             'Slant': (FONTS / 'XCharter-Italic.otf').read_bytes()}
    review = pdf.open()
    toc = [[1, 'Illustrated spreads', 1]]
    links = []

    def sheet():
        page = review.new_page(width=960, height=756)
        page.draw_rect(page.rect, color=None, fill=IVORY)
        for name, buf in fonts.items():
            page.insert_font(fontname=name, fontbuffer=buf)
        return page

    def write(pg, x, y, text, size=11, face='Label', colour=NAVY):
        pg.insert_text((x, y), text, fontsize=size, fontname=face, color=colour)

    cover = sheet()
    write(cover, 48, 50, 'INTRODUCTION TO PHILOSOPHY I     /     ISRAEL ANTONIO ROSALES LAGUAN', 11, colour=RED)
    write(cover, 48, 106, 'Illustrated spreads', 44, 'Book')
    write(cover, 48, 140, 'Choose a drawing to see it in the book. The heading on each spread returns here.', 16, 'Slant')
    for v, title in enumerate(VOLUMES, 1):
        x = 48 + (v-1)*296
        cover.draw_line((x, 182), (x+268, 182), color=RED, width=1)
        write(cover, x, 216, 'I'*v + '   ' + title, 23, 'Book')
        items = [item for item in data if item['section'].split('-')[0] == 'I'*v]
        for row, item in enumerate(items):
            y = 252 + 24*row
            write(cover, x, y, item['id'], 10, colour=RED)
            write(cover, x+27, y, item['caption'], 13, 'Book')
            links.append((pdf.Rect(x, y-15, x+265, y+4), int(item['id'])))
    write(cover, 48, 717, 'PRIVATE PROOF     /     01      •      CONTAINS SPOILERS', 10, colour=RED)
    for v, title in enumerate(VOLUMES, 1):
        book = pdf.open(OUT / f'vol{v}.pdf')
        places = (OUT / f'vol{v}.plates').read_text().splitlines()
        toc.append([1, title, len(review)+1])
        for line in places:
            idx, folio = line.split(',')
            item = data[int(idx)-1]
            assert item['id'] == idx and len(review) == int(idx)
            printed = next(j for j, page in enumerate(book) if page.get_label() == folio)
            left = printed if printed % 2 else printed - 1
            pg = sheet()
            write(pg, 48, 38, item['section'] + '    /    ' + title.upper(), 11, colour=RED)
            write(pg, 383, 38, item['caption'], 18, 'Slant')
            write(pg, 824, 38, idx + '   /   45', 11)
            pg.draw_rect(pdf.Rect(48, 60, 912, 708), color=TAN, width=.4, fill=(1,1,1))
            for side in (0, 1):
                x = 48 + side*432
                pg.show_pdf_page(pdf.Rect(x, 60, x+432, 708), book, left+side)
            pg.draw_line((480, 60), (480, 708), color=TAN, width=.55)
            write(pg, 48, 736, 'PRIVATE PROOF     /     01', 9, colour=RED)
            write(pg, 808, 736, 'DRAWING    /    p. ' + folio, 9)
            pg.insert_link({'kind': pdf.LINK_GOTO, 'from': pdf.Rect(40, 5, 914, 57), 'page': 0})
            toc.append([2, idx + '   ' + item['caption'], int(idx)+1])
        book.close()
    cover = review[0]
    for rect, number in links:
        cover.insert_link({'kind': pdf.LINK_GOTO, 'from': rect, 'page': number})
    review.set_toc(toc)
    review.set_metadata({'title': 'Introduction to Philosophy I · Illustrated spreads · Private proof 01',
                         'author': 'Israel Antonio Rosales Laguan'})
    # Keep nested vector patterns intact. Compress only standalone RGB illustrations.
    done = set()
    for page in review:
        for xref, mask, width, height, bits, colour, *_ in page.get_images(full=True):
            if xref in done or mask or width < 900 or bits != 8 or colour != 'DeviceRGB':
                continue
            done.add(xref)
            image = pdf.Pixmap(review, xref)
            data = image.tobytes('jpeg', jpg_quality=91)
            review.update_stream(xref, data, compress=False)
            review.xref_set_key(xref, 'Filter', '/DCTDecode')
            review.xref_set_key(xref, 'DecodeParms', 'null')
    review.save(OUT / 'spreads.pdf', garbage=4, deflate=True)


if __name__ == '__main__':
    build()
