"""Build the private, illustrated print proof without editing manuscript files."""
import csv
import json
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys

PROOF = Path('materials/visuals/production-01')
REGISTER = PROOF.parent / 'interior-v1/register.csv'
OUTPUT = Path('build/proofs/pdf/interior-01')
ASSETS = Path('manuscript/assets')


QUESTION = '#question'

def question_line(lines):
    """The student's 3 February question sits directly beneath the case record table."""
    for i, line in enumerate(lines):
        if line.startswith('| **Note on file** |'):
            for j in range(i + 1, len(lines)):
                if lines[j]:
                    return j + 1
    raise ValueError('No question line beneath the case record table')


def locate(lines, link, paragraph):
    """Follow an unchanged passage across insertions. Never guess at revised text."""
    if link.endswith(QUESTION):
        return question_line(lines)
    old = int(link.split('#L')[1])
    if lines[old-1:old] == [paragraph]:
        return old
    hits = [i for i, text in enumerate(lines, 1) if text == paragraph]
    if len(hits) != 1:
        raise ValueError('Recheck passage at ' + link)
    return hits[0]


def placements(sources=None):
    with REGISTER.open(encoding='utf8') as stream:
        source = list(csv.reader(stream))[1:]
    rows = [r for r in source if r[4] not in ('Quiet', 'Keep')]
    ledger = json.loads((PROOF / 'series.json').read_text())
    for i, r in enumerate(rows, 1):
        path = r[2].split('#')[0]
        if sources is not None and path not in sources:
            continue
        lines = Path(path).read_text().splitlines()
        entry = ledger[i-1]
        assert entry['source'] == r[2] and entry['after'].split('#')[0] == path
        anchor = locate(lines, r[2], r[3])
        after = locate(lines, entry['after'], entry['paragraph'])
        assert anchor <= after
        if not lines[after-1] or lines[after:after+1] not in ([], ['']):
            raise ValueError(f'Check paragraph at {path}:{after}')
        width = float(r[11].split(' · ')[-1].split('×')[0])
        asset = ASSETS / f'plates/interior/{i:02}.png'
        vector = ASSETS / f'diagrams/interior/{i:02}.pdf'
        if asset.exists():
            with asset.open('rb') as png:
                px = struct.unpack('>I', png.read(24)[16:20])[0]
            assert px >= 300*width and not vector.exists(), asset
        else:
            asset = vector
            assert asset.exists() and asset.with_suffix('.svg').exists(), asset
        yield i, path, after, width, asset, r


STYLE = r"""
\newfontfamily\displayface[Path=materials/visuals/interior-v1/fonts/,ItalicFont=XCharter-Italic.otf]{XCharter-Roman.otf}
\newfontfamily\labelface[Path=materials/visuals/interior-v1/fonts/,Renderer=HarfBuzz,RawFeature={axis={wght=600}}]{Sans.ttf}
\definecolor{navy}{HTML}{152232}
\definecolor{brick}{HTML}{B5311D}
\usepackage{titlesec,xurl}
\usepackage[strict]{changepage}
\titleformat{\chapter}[display]{\displayface\huge\color{navy}}{}{0pt}{}
\titleformat{\section}{\displayface\Large\color{navy}}{}{0pt}{}
\titleformat{\subsection}{\displayface\itshape\large\color{navy}}{}{0pt}{}
\newwrite\artlog
\immediate\openout\artlog=\jobname.plates
\newcommand{\interiorart}[4]{%
  \par\addvspace{.75\baselineskip}%
  \noindent\checkoddpage\def\side{#4}%
  \ifoddpage\else\if r#4\def\side{l}\fi\fi
  \makebox[\linewidth][\side]{%
    \write\artlog{#1,\thepage}%
    \includegraphics[width=#2in,height=4.5in,keepaspectratio]{#3}}%
  \par\addvspace{.75\baselineskip}}
\raggedbottom
"""


def template():
    base = Path('tools/build/book.latex').read_text()
    changes = [
        (r'\begin{document}', STYLE + r'\begin{document}'),
        (r'\centering\scshape Chapter #1', r'\centering\labelface\small\color{brick} CHAPTER #1'),
        (r'\centering\LARGE #2', r'\centering\displayface\LARGE\color{navy} #2'),
        (r'\centering\Large $series$', r'\centering\displayface\Large\color{navy} $series$'),
        (r'{\LARGE $series$', r'{\displayface\LARGE\color{navy} $series$'),
        (r'\scshape $volume$', r'\labelface\color{brick} $volume$'),
        (r'\Large\itshape $title$', r'\displayface\Large\itshape\color{navy} $title$'),
    ]
    for old, new in changes:
        assert base.count(old) == 1, old
        base = base.replace(old, new)
    return base


def arguments(*cmd):
    return subprocess.check_output(cmd, text=True).splitlines()


def build(volume, *, revision=None, output=OUTPUT, finish_tex=None, plates=None):
    out = Path('build/illustrated') / (output.name if revision or plates is not None else '') / volume
    out.mkdir(parents=True, exist_ok=True)
    output.mkdir(parents=True, exist_ok=True)
    args = arguments('python3', 'tools/edition.py', 'arguments', volume)
    if plates is None:
        entries = list(placements(args))
        assert len(entries) == {'vol1': 10, 'vol2': 17, 'vol3': 18}[volume]
        if revision:
            entries = [revision(item) for item in entries]
    else:
        assert revision is None and all(item[1] in args for item in plates)
        entries = plates
    for idx, path in enumerate(args):
        matches = [p for p in entries if p[1] == path]
        if not matches:
            continue
        lines = Path(path).read_text().splitlines()
        for number, _, after, width, asset, row in reversed(matches):
            align = 'r' if 'outer edge' in row[11] else 'c'
            block = rf'\interiorart{{{number:02}}}{{{width}}}{{{asset}}}{{{align}}}'
            lines.insert(after, '\n```{=latex}\n' + block + '\n```\n')
        dest = out / Path(path).name
        dest.write_text('\n'.join(lines) + '\n')
        args[idx] = str(dest)
    credit = out / 'credits.md'
    text = '\n'.join(arguments('python3', 'tools/build/credits.py', volume))
    if '# Image credits' not in text:
        text += '\n\n# Image credits'
    credit.write_text(text + '\n\nThe new illustrations in this proof were made with OpenAI Image Generation. '
                      'The vector drawings were made with OpenAI Codex.\n')
    layout = out / 'proof.latex'
    layout.write_text(template())
    tex = out / (volume + '.tex')
    subprocess.run(['pandoc', *args, credit, '-f', 'markdown-subscript-superscript',
                    '--lua-filter', 'tools/build/map-links.lua', '--bibliography', 'manuscript/bibliography.bib',
                    '-t', 'latex', '--template', layout, '--lua-filter', 'tools/build/book.lua',
                    '--top-level-division=chapter', '--biblatex', '-o', tex], check=True)
    # Pandoc rounds the two sign-key columns to 10% + 91.67%. Keep the key within the measure.
    generated = tex.read_text()
    if generated.count(r'\real{0.9167}') == 1 and r'\real{0.1000}' in generated:
        generated = generated.replace(r'\real{0.9167}', r'\real{0.9000}')
    if finish_tex:
        generated = finish_tex(generated, volume)
    tex.write_text(generated)
    with (out / 'compile.log').open('w') as log:
        subprocess.run(['latexmk', '-lualatex', '-interaction=nonstopmode', '-halt-on-error', '-recorder',
                        f'-outdir={out}', tex], stdout=log, stderr=subprocess.STDOUT, check=True)
    log = tex.with_suffix('.log').read_text()
    problems = re.findall(r'^.*(?:Missing character|undefined references|undefined citations|could not be found in the database|Overfull .+box \(\d{2,}\.).*$', log, re.M)
    if problems:
        raise RuntimeError(problems)
    pages = tex.with_suffix('.plates').read_text().splitlines()
    assert [int(p.split(',')[0]) for p in pages] == [p[0] for p in entries], pages
    for suffix in ('.pdf', '.plates'):
        shutil.copyfile(tex.with_suffix(suffix), output / (volume + suffix))
    print(volume, len(pages), 'placements')


if __name__ == '__main__':
    for name in sys.argv[1:] or ['vol1', 'vol2', 'vol3']:
        build(name)
