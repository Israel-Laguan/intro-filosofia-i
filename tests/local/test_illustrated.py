"""Cross-check the private proofs against the approved reading order and the art ledger."""
import csv
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from tools.local import illustrated as art  # noqa: E402


def test_proof_sources(monkeypatch):
    monkeypatch.chdir(Path(__file__).resolve().parents[2])
    data = json.loads((art.PROOF / 'series.json').read_text())
    ledger = (art.ASSETS / 'ATTRIBUTIONS.md').read_text()
    entries = list(art.placements())
    assert len(data) == len(entries) == 45
    for (n, path, line, width, asset, row), record in zip(entries, data):
        assert record['id'] == f'{n:02}'
        assert record['section'] == row[0]
        assert record['source'] == row[2]
        assert record['after'].split('#L')[0] == path
        assert record['paragraph'] == Path(path).read_text().splitlines()[line-1]
        assert record['width_in'] == width
        assert record['alt'] and record['caption']
        assert record['print_file'] == str(asset)
        assert f'({asset.relative_to(art.ASSETS)})' in ledger
        if asset.suffix == '.png':
            prompt = json.loads(Path(record['prompt']).read_text())
            assert record['references'] == prompt['referenced_image_paths']
            assert all(Path(ref).is_file() for ref in record['references'])
        else:
            ET.parse(record['master'])
            assert asset.read_bytes().startswith(b'%PDF')
    with (art.REGISTER.parent / 'reading-order.csv').open() as stream:
        order = [r['Source'] for r in csv.DictReader(stream)]
    assert len(order) == 61
    assert len([f for f in order if '/ch-' in f]) == 40
    assert all(f in order for _, f, *_ in entries)


def test_passengers_and_seats():
    root = Path(__file__).resolve().parents[2]
    chart = ET.parse(root / art.ASSETS / 'diagrams/interior/13.svg')
    assert len(chart.findall('.//{*}circle')) == 60
    assert len(chart.findall('.//{*}rect[@fill="none"]')) == 40
    assert [node.text for node in chart.findall('.//{*}text')] == ['60 passengers', '40 passenger seats']


def test_only_unique_unchanged_passages_move():
    import pytest
    assert art.locate(['added', 'original'], 'chapter.md#L1', 'original') == 2
    for lines in (['changed'], ['added', 'original', 'original']):
        with pytest.raises(ValueError):
            art.locate(lines, 'chapter.md#L1', 'original')


def test_second_proofs(monkeypatch):
    root = Path(__file__).resolve().parents[2]
    monkeypatch.chdir(root)
    monkeypatch.syspath_prepend(str(root / 'tools/local'))
    from interior_02 import CHANGES, final_classroom, revise

    assert set(CHANGES) == {10, 16, 19, 20, 21, 25, 32}
    ledger = (art.ASSETS / 'ATTRIBUTIONS.md').read_text()
    for original in art.placements():
        n, path, line, width, asset, row = revise(original)
        if n not in CHANGES:
            assert original == revise(original)
            continue
        record = CHANGES[n]
        assert record['alt'] and record['caption']
        assert record['references'] == json.loads(Path(record['prompt']).read_text())['referenced_image_paths']
        assert all(Path(ref).exists() for ref in record['references'])
        assert f'({asset.relative_to(art.ASSETS)})' in ledger
        assert asset.exists()
        if n == 32:
            source = ET.parse(asset.with_suffix('.svg'))
            assert source.find('.//{*}image').get('{http://www.w3.org/1999/xlink}href') == '32b.png'
            assert source.find('.//{*}path[@id="handwritten-question"]') is not None
    coda = "\\scenebreak\n\nThe first morning of the new course … and leave room underneath.\n\n\\notesheading"
    assert final_classroom(coda, 'vol3').startswith('\\cleardoublepage')
    assert '\\clearpage\n\\notesheading' in final_classroom(coda, 'vol3')
    assert final_classroom(coda, 'vol2') == coda
