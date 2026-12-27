"""Private revision studies. Run from the project root with python3 tools/local/interior_02.py."""
import json
from pathlib import Path
import struct
import sys

import illustrated as first

STUDIES = Path('materials/visuals/interior-v2')
PRINT = Path('output/pdf/interior-02')
CHANGES = {int(x['id']): x for x in json.loads((STUDIES / 'changes.json').read_text())}


def revise(entry, changes=CHANGES):
    number, path, _, _, _, row = entry
    if number not in changes:
        return entry
    item = changes[number]
    anchor, line = item['after'].split('#L')
    assert path == anchor and row[0] == item['section']
    line = first.locate(Path(path).read_text().splitlines(), item['after'], item['paragraph'])
    with Path(item['master']).open('rb') as file:
        assert struct.unpack('>I', file.read(24)[16:20])[0] >= item['width_in'] * 300
    return number, path, int(line), item['width_in'], Path(item['print_file']), row


def final_classroom(text, volume):
    """Give the last question an uninterrupted recto, with the Notes overleaf."""
    text = text.replace(r'\usepackage{titlesec,xurl}', r'\usepackage{titlesec,xurl,emptypage}')
    if volume != 'vol3':
        return text
    start = "\\scenebreak\n\nThe first morning of the new course"
    end = "and leave room underneath.\n\n\\notesheading"
    assert text.count(start) == text.count(end) == 1
    text = text.replace(start, "\\cleardoublepage\n\nThe first morning of the new course")
    return text.replace(end, "and leave room underneath.\n\n\\clearpage\n\\notesheading")


if __name__ == '__main__':
    for volume in sys.argv[1:] or ('vol1', 'vol2', 'vol3'):
        first.build(volume, revision=revise, output=PRINT, finish_tex=final_classroom)
