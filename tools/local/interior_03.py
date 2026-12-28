"""Build Proof 03 from the first two illustration registers and four revisions."""
import json
from pathlib import Path
import subprocess
import sys

import interior_02 as second
import interior_02_epub as reflow

STUDIES = Path('materials/visuals/interior-v3')
PRINT = Path('build/proofs/pdf/interior-03')
EPUB = Path('build/proofs/epub/interior-03')
CHANGES = {int(row['id']): row for row in json.loads((STUDIES / 'changes.json').read_text())}
CASES = [
    (2, 24, 'II-11', 'Ear height', 'The fingertips stop at his ear. Across the room, the chalk stops too.'),
    (2, 15, 'II-2', 'A ticket as a definition', 'Two people look down at the ticket. The third is already on his way to the back.'),
    (3, 43, 'III-8', 'End to end', 'Follow the second colour of ink along the right edge of each sheet.'),
    (3, 37, 'III-5', 'Nine pages', 'Five sheets under the desk. Three steps on the board. Where does the eye go first?'),
]


def revise(entry):
    return second.revise(second.revise(entry), CHANGES)


def finish_tex(text, volume):
    """Keep isolated lines off the turns affected by the larger illustrations."""
    text = second.final_classroom(text, volume)
    starts = {
        'vol2': ('I did Gödel in five minutes.',),
        'vol3': ('I think of the pages under the desk', 'I am supposed to bring something I got wrong.'),
    }
    for start in starts.get(volume, ()):
        assert text.count('\n' + start) == 1, start
        pos = text.index('\n' + start) + 1
        end = text.index('\n\n', pos)
        text = (text[:pos] + r'\begingroup\clubpenalty=10000\widowpenalty=10000 ' +
                text[pos:end] + r'\par\endgroup' + text[end:])
    return text


def build(volume):
    for row in CHANGES.values():
        asset = Path(row['print_file'])
        if 'overlay' in row and row['source'].startswith(f'manuscript/vol-{volume[-1]}/'):
            subprocess.run(['rsvg-convert', '-f', 'pdf', '-o', asset, row['overlay']], check=True)
    second.first.build(volume, revision=revise, output=PRINT, finish_tex=finish_tex)
    reflow.build(volume, dest=EPUB, revision=revise, metadata=reflow.META | CHANGES)


def review():
    from interior_02_review import build as compare
    compare(cases=CASES, previous=second.PRINT, current=PRINT, studies=STUDIES,
            changes=CHANGES, revision=revise, proof=3)


if __name__ == '__main__':
    for task in sys.argv[1:] or ('vol1', 'vol2', 'vol3', 'review'):
        if task == 'review':
            review()
        else:
            build(task)
