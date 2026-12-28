"""Place three collages on existing blank versos in the selected Proof 04 books."""
import base64
import csv
from html import escape
from io import BytesIO
import shutil
from zipfile import ZIP_DEFLATED, ZipFile
from pathlib import Path
import subprocess
import xml.etree.ElementTree as ET

ART = Path('manuscript/assets/plates/interior-05')
STUDIES = Path('materials/visuals/interior-v5')
PRINT = Path('build/proofs/pdf/interior-05')
EPUB = Path('build/proofs/epub/interior-05')
WORK = Path('build/illustrated/interior-05')
SVG = 'http://www.w3.org/2000/svg'
XLINK = 'http://www.w3.org/1999/xlink'
ET.register_namespace('', SVG)
ET.register_namespace('xlink', XLINK)


def inline_links(path):
    """Package linked local artwork for librsvg while keeping the masters editable."""
    root = ET.parse(path).getroot()
    href = f'{{{XLINK}}}href'
    for node in root.findall('.//{*}image'):
        asset = path.parent / node.attrib.pop(href)
        if asset.suffix == '.svg':
            child = inline_links(asset)
            node.tag = child.tag
            node.set('viewBox', child.attrib['viewBox'])
            node.extend(child)
        else:
            assert asset.suffix == '.png'
            node.set(href, 'data:image/png;base64,' + base64.b64encode(asset.read_bytes()).decode())
    return root


def export(roman):
    src = ART / (roman + '.svg')
    dest = src.with_suffix('.pdf')
    subprocess.run(['rsvg-convert', '--unlimited', '-f', 'pdf', '-o', dest],
                   input=ET.tostring(inline_links(src)), check=True)
    return dest


# Labels count the unprinted verso. Never insert a page to make one fit.
VERSOS = {'I': '154', 'II': '186', 'III': '96'}


def selected(folder, volume):
    folder = folder.with_name('interior-04')
    return folder / 'more-art' if volume == 3 else folder


def place_print(volume, roman, artwork):
    import pymupdf as pdf
    src = selected(PRINT, volume) / f'vol{volume}.pdf'
    dest = PRINT / src.name
    with pdf.open(src) as book, pdf.open(artwork) as art:
        # TOC positions are one-based, so this is the next zero-based index.
        toc = {title: page for _, title, page in book.get_toc()}
        index = toc['Image credits']
        page = book[index]
        assert index % 2 and toc['Works cited'] == index + 2
        assert page.get_label() == VERSOS[roman] and page.rect == pdf.Rect(0, 0, 432, 648)
        assert not (page.get_text().strip() or page.get_image_info() or page.get_drawings())
        assert not (page.first_annot or page.get_links())
        box = art[0].rect
        x = (page.rect.width - box.width) / 2
        y = (page.rect.height - box.height) / 2 - 8
        page.show_pdf_page(box + (x, y, x, y), art, 0)
        book.save(dest, garbage=3, deflate=True)
    shutil.copyfile(src.with_suffix('.plates'), dest.with_suffix('.plates'))
    return index


def place_epub(volume, roman, artwork):
    src = selected(EPUB, volume) / f'vol{volume}.epub'
    stem = WORK / roman
    subprocess.run(['pdftoppm', '-singlefile', '-scale-to', '1800', '-jpeg',
                    '-jpegopt', 'quality=94', artwork, stem], check=True)
    layout = ET.parse(artwork.with_suffix('.svg'))
    title = escape(layout.findtext('{*}title'))
    alt = escape(layout.findtext('{*}desc'))
    page = f'''<?xml version="1.0" encoding="utf-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en">
<head>
  <title>{title}</title>
  <style>
    body {{ margin: 0; text-align: center; }}
    div {{ display: flex; align-items: center; min-height: 96vh; }}
    img {{ display: block; margin: 0 auto; width: 88%; max-width: 32em;
           height: auto; max-height: 88vh; object-fit: contain; }}
  </style>
</head>
<body epub:type="backmatter">
  <div><img src="../media/collage.jpg" alt="{alt}" /></div>
</body>
</html>
'''
    with ZipFile(src) as book, ZipFile(EPUB / src.name, 'w', ZIP_DEFLATED) as proof:
        path = 'EPUB/content.opf'
        opf = book.read(path).decode()
        package = ET.fromstring(opf)
        items = {it.get('id'): 'EPUB/' + it.get('href') for it in package.find('{*}manifest')}
        spine = [it.get('idref') for it in package.find('{*}spine')]
        credits, works = spine[-2:]
        assert b'id="image-credits"' in book.read(items[credits])
        assert b'>Works cited</h1>' in book.read(items[works])
        marker = f'<itemref idref="{works}" />'
        assert opf.count(marker) == opf.count('  </manifest>') == 1
        opf = opf.replace('  </manifest>', '''    <item id="collage" href="text/collage.xhtml" media-type="application/xhtml+xml" />
    <item id="collage-jpg" href="media/collage.jpg" media-type="image/jpeg" />
  </manifest>''').replace(marker, '<itemref idref="collage" />\n    ' + marker)
        for info in book.infolist():
            proof.writestr(info, opf.encode() if info.filename == path else book.read(info))
        proof.writestr('EPUB/text/collage.xhtml', page)
        proof.write(stem.with_suffix('.jpg'), 'EPUB/media/collage.jpg')


def ledger():
    prior = STUDIES.with_name('interior-v4')
    with (prior / 'placements.csv').open() as main, (prior / 'trial.csv').open() as trial:
        rows = [r for r in csv.reader(main) if not r[1].startswith('III-')]
        rows.extend(list(csv.reader(trial))[1:])
    rows[0][2] = 'Proof 05'
    for row in rows[1:]:
        row[2] = 'Adopt' if row[2] == 'Trial' else 'Retain'
    assert len(rows) == 49
    with (STUDIES / 'placements.csv').open('w', newline='') as out:
        csv.writer(out, lineterminator='\n').writerows(rows)


def review(indices):
    import pymupdf as pdf
    from fontTools.ttLib import TTFont
    from fontTools.varLib.instancer import instantiateVariableFont
    from illustrated_review import FONTS, IVORY, NAVY, RED, TAN, VOLUMES

    stream = BytesIO()
    instantiateVariableFont(TTFont(FONTS / 'Sans.ttf'), {'wght': 600, 'wdth': 100}).save(stream)
    fonts = {'Label': stream.getvalue(), 'Book': (FONTS / 'XCharter-Roman.otf').read_bytes(),
             'Slant': (FONTS / 'XCharter-Italic.otf').read_bytes()}
    doc = pdf.open()
    for _ in range(4):
        doc.new_page(width=960, height=768)

    def write(page, x, y, value, size=12, font='Label', colour=NAVY):
        page.insert_font(fontname=font, fontbuffer=fonts[font])
        page.insert_text((x, y), value, fontname=font, fontsize=size, color=colour)

    def link(page, rect, target):
        page.insert_link({'kind': pdf.LINK_GOTO, 'from': rect, 'page': target, 'to': pdf.Point(0, 0)})

    def mount(page, rect, book, number):
        page.draw_rect(rect, color=TAN, fill=(1, 1, 1), width=.6)
        page.show_pdf_page(rect, book, number)

    front = doc[0]
    front.draw_rect(front.rect, fill=IVORY, color=None)
    write(front, 48, 48, 'INTRODUCTION TO PHILOSOPHY I      /      INTERIOR PROOF 05', colour=RED)
    write(front, 48, 106, 'A second look at the studies', 40, 'Book')
    write(front, 48, 140, 'Three collages for the blank pages facing Works cited. Select a page to see the full spread.', 18, 'Slant')
    toc = [[1, 'Three collages', 1]]
    for v, (roman, folio) in enumerate(VERSOS.items(), 1):
        title = ET.parse(ART / f'{roman}.svg').findtext('{*}title')
        toc.append([1, f'{roman} · {title}', v+1])
        x = 48 + (v-1)*296
        write(front, x, 185, f'{roman}    /    {VOLUMES[v-1].upper()}', colour=RED)
        preview = pdf.Rect(x, 200, x+272, 608)
        sheet = doc[v]
        sheet.draw_rect(sheet.rect, fill=IVORY, color=None)
        write(sheet, 48, 31, f'PROOF 05     /     VOLUME {roman}     /     {folio}–{int(folio)+1}', colour=RED)
        write(sheet, 48, 63, title, 25, 'Book')
        write(sheet, 766, 52, 'BACK TO ALL THREE', 13, colour=RED)
        link(sheet, pdf.Rect(748, 29, 913, 68), 0)
        with pdf.open(PRINT / f'vol{v}.pdf') as book:
            mount(front, preview, book, indices[v-1])
            for side in range(2):
                left = 48 + 432*side
                mount(sheet, pdf.Rect(left, 80, left+432, 728), book, indices[v-1]+side)
        write(front, x, 649, title, 24, 'Book')
        write(front, x, 677, ['Squared paper, portrait and pen', 'A raised hand, a ticket and a knock',
                               'A paper stair and a list in two inks'][v-1], 15, 'Slant')
        write(front, x, 716, f'VIEW SPREAD    /    {folio}–{int(folio)+1}', colour=RED)
        link(front, pdf.Rect(x, 200, x+272, 732), v)
    doc.set_toc(toc)
    doc.set_metadata({'title': 'Introduction to Philosophy I · Proof 05 · Three collages'})
    doc.subset_fonts()
    doc.save(PRINT / 'collages.pdf', garbage=4, deflate=True)
    doc.close()


def build():
    for folder in (WORK, PRINT, EPUB, STUDIES):
        folder.mkdir(exist_ok=True, parents=True)
    indices = []
    for volume, roman in enumerate(VERSOS, 1):
        artwork = export(roman)
        indices.append(place_print(volume, roman, artwork))
        place_epub(volume, roman, artwork)
    ledger()
    review(indices)


if __name__ == '__main__':
    build()
