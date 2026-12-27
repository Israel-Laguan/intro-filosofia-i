"""Illustrated, reflowable proof. Uses the book's existing EPUB filters and source order."""
import json
from pathlib import Path
import posixpath
import subprocess
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from interior_02 import CHANGES, first, revise

sys.path.insert(0, 'tools/build')
import epub_images  # noqa: E402

DEST = Path('build/proofs/epub/interior-02')
META = {int(x['id']): x for x in json.loads((first.PROOF / 'series.json').read_text())}
META.update(CHANGES)


def verify(result, ids):
    with ZipFile(result) as z:
        assert z.testzip() is None and result.stat().st_size <= 40_000_000
        files = set(z.namelist())
        pictures, notes, refs = [], set(), set()
        for file in sorted(files):
            if not file.endswith('.xhtml'):
                continue
            root = ET.fromstring(z.read(file))
            for node in root.iter():
                tag = node.tag.split('}')[-1]
                if tag == 'img':
                    target = posixpath.normpath(posixpath.join(posixpath.dirname(file), node.attrib['src']))
                    assert target in files and node.get('alt'), (file, target)
                    if node.get('id', '').startswith('study-'):
                        pictures.append(int(node.get('id')[6:]))
                role = node.get('{http://www.idpf.org/2007/ops}type')
                if role == 'noteref':
                    refs.add(node.attrib['href'].split('#')[-1])
                if role == 'footnote':
                    notes.add(node.attrib['id'])
        assert refs and refs <= notes, refs - notes
        assert sorted(pictures) == sorted(ids), (pictures, ids)
        print(result, len(pictures), 'new pictures and', len(refs), 'linked Notes')


def build(volume, *, dest=DEST, revision=revise, metadata=META, plates=None):
    out = Path('build/illustrated') / dest.name / volume / 'reflow'
    out.mkdir(parents=True, exist_ok=True)
    dest.mkdir(parents=True, exist_ok=True)
    sources = first.arguments('python3', 'tools/edition.py', 'arguments', volume)
    if plates is None:
        plates = [revision(item) for item in first.placements(sources)]
    for i, path in enumerate(sources):
        if not path.endswith('.md'):
            continue
        lines = Path(path).read_text().splitlines()
        for number, src, after, width, _, _ in reversed(plates):
            if src != path:
                continue
            # Wrap the image in a span to keep it out of the numbered research figures.
            asset = Path(metadata[number]['master']).relative_to(first.ASSETS)
            alt = metadata[number]['alt'].replace('. ', ' — ')
            pct = min(100, max(42, round(width * 28)))
            image = f'![{alt}](../assets/{asset}){{#study-{number:02} width={pct}%}}'
            lines.insert(after, '\n[' + image + ']{.drawing}\n')
        if path.endswith('ch-08-last-audit.md'):
            # Reflow permits the device to choose its own page size.
            start = next(i for i, s in enumerate(lines) if s.startswith('The first morning of the new course'))
            end = next(i for i, s in enumerate(lines) if s.endswith('and leave room underneath.'))
            assert lines[start-2] == lines[end+2] == '---'
            lines[start-2], lines[end+2] = '::: lastclass', ':::'
        tmp = out / Path(path).name
        tmp.write_text('\n'.join(lines) + '\n')
        sources[i] = str(tmp)
    # Stage private study images alongside the standard e-book derivatives.
    assets = out / 'media'
    root = assets / 'vol'
    root.mkdir(parents=True, exist_ok=True)
    epub_images.build(assets, [s for s in sources if s.endswith('.md')], first.ASSETS)
    # Paintings with vector overlays must include their ink in the JPEG too.
    for number, _, _, _, composite, _ in plates:
        if composite.suffix != '.pdf' or Path(metadata[number]['master']).suffix != '.png':
            continue
        assert composite.with_suffix('.png') == Path(metadata[number]['master'])
        dst = assets / 'assets' / composite.relative_to(first.ASSETS).with_suffix('')
        subprocess.run(['pdftoppm', '-singlefile', '-scale-to', '1600', '-jpeg', '-jpegopt',
                        'quality=92', composite, dst], check=True)
    credits = out / 'credits.md'
    text = '\n'.join(first.arguments('python3', 'tools/build/credits.py', volume))
    if '# Image credits' not in text:
        text += '\n\n# Image credits'
    credits.write_text(text + '\n\nIllustrations made with OpenAI Image Generation. '
                       'Vector drawings and additional lettering by OpenAI Codex.\n')
    css = out / 'proof.css'
    css.write_text(Path('tools/build/epub.css').read_text() +
                   '\n.drawing {display:block;text-align:center;break-inside:avoid;margin:1em auto}\n'
                   '.lastclass {break-before:page;break-after:page;page-break-before:always;'
                   'page-break-after:always;padding-bottom:3em}\n'
                   '.drawing img {height:auto;max-width:100%;max-height:86vh;object-fit:contain}\n')
    result = dest / (volume + '.epub')
    cmd = ['pandoc', *sources, credits, '-f', 'markdown-subscript-superscript', '--lua-filter',
           'tools/build/map-links.lua', '--bibliography', 'manuscript/bibliography.bib', '-s', '--toc',
           f'--resource-path={root}', '--lua-filter', 'tools/build/preview.lua',
           '-M', 'reference-section-title=Works cited', '--css', css, '--toc-depth=2',
           '--lua-filter', 'tools/build/epub.lua', '-t', 'epub', '-o', result]
    subprocess.run(cmd, check=True)
    verify(result, [plate[0] for plate in plates])


if __name__ == '__main__':
    for volume in sys.argv[1:] or ('vol1', 'vol2', 'vol3'):
        build(volume)
