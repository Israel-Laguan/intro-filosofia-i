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
    assert record['after'].split('#')[0] == path
    lines = Path(path).read_text().splitlines()
    if record['after'].endswith('#question'):
        assert line == art.question_line(lines)
    else:
        assert record['paragraph'] == lines[line-1]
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


def test_third_proofs(monkeypatch):
    root = Path(__file__).resolve().parents[2]
    monkeypatch.chdir(root)
    monkeypatch.syspath_prepend(str(root / 'tools/local'))
    import interior_03 as third

    assert set(third.CHANGES) == {15, 24, 37, 43}
    assert [case[1] for case in third.CASES] == [24, 15, 43, 37]
    credits = (art.ASSETS / 'ATTRIBUTIONS.md').read_text()
    for entry in art.placements():
        prior = third.second.revise(entry)
        n, path, line, width, asset, row = updated = third.revise(entry)
        if n not in third.CHANGES:
            assert updated == prior
            continue
        record = third.CHANGES[n]
        assert record['previous'] == str(prior[4])
        assert record['source'] == row[2]
        assert record['after'] == f'{path}#L{line}'
        assert line >= prior[2] and not Path(path).read_text().splitlines()[line]
        assert record['alt'] and record['caption'] and width <= 4.5
        assert record['references'] == json.loads(Path(record['prompt']).read_text())['referenced_image_paths']
        assert all(Path(ref).is_file() for ref in record['references'])
        assert asset.exists() and f'({asset.relative_to(art.ASSETS)})' in credits
        if n in (37, 43):
            svg = ET.parse(record['overlay'])
            linked = svg.find('.//{*}image').get('{http://www.w3.org/1999/xlink}href')
            assert asset.with_name(linked) == Path(record['master']) == asset.with_suffix('.png')
            assert asset.read_bytes().startswith(b'%PDF')
            groups = {node.get('id') for node in svg.findall('.//{*}g')}
            assert ({'chalk-steps'} if n == 37 else {'sentences', 'right-margin'}) <= groups


def test_fourth_proof_and_extra_art(monkeypatch):
    root = Path(__file__).resolve().parents[2]
    monkeypatch.chdir(root)
    monkeypatch.syspath_prepend(str(root / 'tools/local'))
    import interior_04 as fourth

    regular = fourth.placements()
    trial = fourth.placements(trial=True)
    assert [e[0] for e in regular] == list(range(28, 46))
    assert [e for e in trial if e[0] < 46] == regular
    assert [e[0] for e in trial if e[0] >= 46] == [46, 47, 48]
    assert set(fourth.CHANGES) == {37, 43}
    assert fourth.CHANGES[43]['master'] == fourth.reflow.META[43]['master']
    assert fourth.CHANGES[43]['print_file'] == fourth.reflow.META[43]['print_file']
    credits = (art.ASSETS / 'ATTRIBUTIONS.md').read_text()
    register = fourth.CHANGES | fourth.ADDITIONS
    for n, path, line, width, asset, _ in trial:
        if n not in register:
            continue
        row = register[n]
        assert f'{path}#L{line}' == row['after']
        assert row['alt'] and row['caption'] and 0 < width <= 4.5
        assert asset.with_suffix('.svg') == Path(row['master'])
        assert asset.read_bytes().startswith(b'%PDF')
        assert f'({asset.relative_to(art.ASSETS)})' in credits
        drawing = ET.parse(row['master'])
        assert not drawing.findall('.//{*}image')
        if n == 37:
            assert len(drawing.findall('.//{*}g[@id="five-sheets"]/{*}path')) == 5
            assert drawing.find('.//{*}g[@id="three-folds"]') is not None
