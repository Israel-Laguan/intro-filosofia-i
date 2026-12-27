"""Print, reflow and compare Proof 04. Keep the optional extra studies separate."""
import csv
import json
from pathlib import Path
import shutil
import subprocess
import sys

import illustrated as first
import interior_03 as third
import interior_02_epub as reflow

STUDIES = Path('materials/visuals/interior-v4')
PRINT = Path('build/proofs/pdf/interior-04')
EPUB = Path('build/proofs/epub/interior-04')
TRIAL = 'more-art'
CASES = [
    (3, 37, 'III-5', 'Nine pages', 'Follow the edge of the fifth sheet. Where does the paper become a staircase?'),
    (3, 43, 'III-8', 'End to end', 'The two seams and two weights return from Proof 02. The entries remain in the prose.'),
]


EXTRA_CASES = [
    (3, 46, 'III-3', 'Silver in a shell', 'Does the glint catch your eye before you recognise the shell?'),
    (3, 47, 'III-4', 'The sun tomorrow', 'The horizon runs on. What do you expect to see in the fourth panel?'),
    (3, 48, 'III-7', 'Seeing and seeming', 'One shape printed twice. Does anything in the picture tell you which is real?'),
]


def records(name):
    return {int(r['id']): r for r in json.loads((STUDIES / name).read_text())}


CHANGES = records('changes.json')
ADDITIONS = records('trial.json')


def placements(trial=False):
    sources = first.arguments('python3', 'tools/edition.py', 'arguments', 'vol3')
    base = {e[0]: e for e in first.placements(sources)}
    assert len(base) == 18
    entries = {n: third.revise(e) for n, e in base.items() if n not in CHANGES}
    for n, item in (CHANGES | (ADDITIONS if trial else {})).items():
        path = item['after'].split('#')[0]
        lines = Path(path).read_text().splitlines()
        after = first.locate(lines, item['after'], item['paragraph'])
        assert path in sources and lines[after-1] and not lines[after]
        if n in base:
            assert base[n][1] == path and after >= base[n][2]
            row = base[n][-1]
        else:
            # These small drawings share the centred placement of the chapter's first plate.
            row = next(e[-1] for e in base.values() if e[1] == path)
        assert row[0] == item['section'] and 'outer edge' not in row[11]
        entries[n] = (n, path, after, item['width_in'], Path(item['print_file']), row)
    return sorted(entries.values(), key=lambda e: (sources.index(e[1]), e[2]))


def build(trial=False):
    folder = TRIAL if trial else ''
    pdf, epub = PRINT / folder, EPUB / folder
    metadata = reflow.META | third.CHANGES | CHANGES
    if trial:
        metadata.update(ADDITIONS)
    plates = placements(trial)
    for n in [37, *(ADDITIONS if trial else ())]:
        item = metadata[n]
        subprocess.run(['rsvg-convert', '-f', 'pdf', '-o', item['print_file'], item['master']], check=True)
    first.build('vol3', plates=plates, output=pdf, finish_tex=third.finish_tex)
    reflow.build('vol3', plates=plates, dest=epub, metadata=metadata)
    with (pdf / 'vol3.plates').open() as stream:
        folios = dict(csv.reader(stream))
    with (STUDIES / ('trial.csv' if trial else 'placements.csv')).open('w', newline='') as stream:
        writer = csv.writer(stream, lineterminator='\n')
        writer.writerow(['ID', 'Section', 'Trial' if trial else 'Proof 04', 'After', 'Folio',
                         'Width (in)', 'EPUB width', 'Print file'])
        if not trial:
            with (third.STUDIES / 'placements.csv').open() as previous:
                for r in csv.reader(previous):
                    if r[0].isdigit() and int(r[0]) < 28:
                        r[2] = 'Retain'
                        writer.writerow(r)
        for n, path, line, width, asset, row in plates:
            status = {37: 'Revised', 43: 'Restored'}.get(n, 'Trial' if n in ADDITIONS else 'Retain')
            writer.writerow([n, row[0], status, f'{path}#L{line}', folios[str(n)], width,
                             f'{min(100, max(42, round(width * 28)))}%', asset])


def carry_forward():
    for src, dest, suffixes in [(third.PRINT, PRINT, ['pdf', 'plates']), (third.EPUB, EPUB, ['epub'])]:
        dest.mkdir(parents=True, exist_ok=True)
        for volume in ('vol1', 'vol2'):
            for ext in suffixes:
                name = f'{volume}.{ext}'
                shutil.copyfile(src / name, dest / name)


def review():
    from interior_02_review import build as compare
    compare(cases=CASES, previous=third.PRINT, current=PRINT, proof=4, write_register=False)
    compare(cases=EXTRA_CASES, previous=PRINT, current=PRINT / TRIAL, proof=4,
            write_register=False, trial=True)


if __name__ == '__main__':
    tasks = {'carry': carry_forward, 'vol3': build, 'trial': lambda: build(True), 'review': review}
    for name in sys.argv[1:] or tasks:
        tasks[name]()
