"""The selected 48 illustrations and three separate ornaments in Proof 05."""
import csv
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / 'manuscript/assets/plates/interior-05'
PRINT = ROOT / 'build/proofs/pdf/interior-05'
EPUB = ROOT / 'build/proofs/epub/interior-05'


def test_selected_illustrations():
    base = ROOT / 'materials/visuals'
    with (base / 'interior-v5/placements.csv').open() as f:
        rows = list(csv.DictReader(f))
    assert sorted(int(r['ID']) for r in rows) == list(range(1, 49))
    assert [r['ID'] for r in rows if r['Proof 05'] == 'Adopt'] == ['46', '47', '48']
    for v, count in enumerate([10, 17, 21], 1):
        prefix = 'I' * v + '-'
        chosen = [r for r in rows if r['Section'].startswith(prefix)]
        assert len(chosen) == count
        prior = 'trial.csv' if v == 3 else 'placements.csv'
        with (base / 'interior-v4' / prior).open() as f:
            source = [r for r in csv.DictReader(f) if r['Section'].startswith(prefix)]
        for row, old in zip(chosen, source, strict=True):
            assert all(old[key] == val for key, val in row.items() if key != 'Proof 05')
            assert (ROOT / row['Print file']).is_file()
        plates = PRINT / f'vol{v}.plates'
        if plates.is_file():  # proofs are built locally, not tracked
            with plates.open() as f:
                assert list(csv.reader(f)) == [[r['ID'], r['Folio']] for r in chosen]


def test_collage_credits_and_packages():
    credits = (ROOT / 'manuscript/assets/ATTRIBUTIONS.md').read_text()
    for v in (1, 2, 3):
        layout = ART / ('I' * v + '.svg')
        for asset in (layout, layout.with_suffix('.pdf')):
            assert asset.is_file() and f'(plates/interior-05/{asset.name})' in credits
        drawing = ET.parse(layout)
        fragments = drawing.findall('.//{*}image')
        assert len(fragments) >= 2
        for img in fragments:
            assert (ART / img.get('{http://www.w3.org/1999/xlink}href')).is_file()
        prev = EPUB.with_name('interior-04')
        if v == 3:
            prev /= 'more-art'
        name = f'vol{v}.epub'
        if not (EPUB / name).is_file():
            continue
        with ZipFile(prev / name) as old, ZipFile(EPUB / name) as new:
            assert new.getinfo('mimetype').compress_type == 0 and new.namelist()[0] == 'mimetype'
            opf = 'EPUB/content.opf'
            page = 'EPUB/text/collage.xhtml'
            assert set(new.namelist()) == set(old.namelist()) | {page, 'EPUB/media/collage.jpg'}
            for entry in old.namelist():
                if entry != opf:
                    assert old.read(entry) == new.read(entry)
            def spine(book):
                return [i.get('idref') for i in ET.fromstring(book.read(opf)).find('{*}spine')]
            prior = spine(old)
            assert spine(new) == prior[:-1] + ['collage', prior[-1]]
            img = ET.fromstring(new.read(page)).find('.//{*}img')
            assert img.get('src') == '../media/collage.jpg'
            assert img.get('alt') and img.get('alt') == drawing.findtext('{*}desc')
