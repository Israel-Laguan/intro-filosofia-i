# ◆ Interior proofs 04 · Five sheets, three steps

[Proof 03 beside Proof 04](../../../output/pdf/interior-04/compare.pdf) · [Volume III with 18 and 21 illustrations](../../../output/pdf/interior-04/more-art/compare.pdf) · [Visual identity](../interior-visual-identity.md) · [Credits](../../../manuscript/assets/ATTRIBUTIONS.md)

[Proof 05](../interior-v5/README.md) adopts the 21-illustration version of Volume III. Both Proof 04 versions remain here for comparison.

The first comparison shows the two revised pages. The second tests three additional drawings in Volume III. In both files the link below each pair opens the corresponding spread. Use the return link to compare the pages again.

| Interior | Print | Reflowable | Pages to compare |
| --- | --- | --- | --- |
| I · Assignment | [PDF](../../../output/pdf/interior-04/vol1.pdf) | [EPUB](../../../output/epub/interior-04/vol1.epub) | Carried forward from Proof 03 |
| II · Discussion | [PDF](../../../output/pdf/interior-04/vol2.pdf) | [EPUB](../../../output/epub/interior-04/vol2.epub) | 13 and 127 |
| III · Final Paper | [PDF](../../../output/pdf/interior-04/vol3.pdf) | [EPUB](../../../output/epub/interior-04/vol3.epub) | 43 and 73 |
| III · Trial with three more drawings | [PDF](../../../output/pdf/interior-04/more-art/vol3.pdf) | [EPUB](../../../output/epub/interior-04/more-art/vol3.epub) | 28, 38 and 66 |

## What changed

[15](../../../manuscript/assets/plates/interior-03/15b.png) and [24](../../../manuscript/assets/plates/interior-03/24.png) keep the faces, hands and glances of Proof 03. Both volumes I and II are exact copies of the preceding proof. Volume I reflects the earlier manuscript. Its placement references belong to that text.

**37 · [Nine pages](../../../manuscript/assets/diagrams/interior-04/37.svg).** The five sheets stand for the nine pages printed on both sides. Follow the bottom edge of the paper up the three risers. The drawing follows [the lecturer’s staircase](../../../manuscript/vol-3/ch-05-philosophical-explosion.md#L10). The strip ends with a fold, leaving the direction of travel open.

**43 · [End to end](../../../manuscript/assets/diagrams/interior/43.svg).** The mug, salt and tape return in the original Proof 02 artwork. The [opening paragraph](../../../manuscript/vol-3/ch-08-last-audit.md#L6) supplies the kitchen. Keep the words on the sheets in the prose and the audit in its live table.

[45 placements](placements.csv) · [Two changes from Proof 03](changes.json)

## ◆ Trial with three more drawings

| Plate | Passage | What to look for |
| --- | --- | --- |
| [46 · Silver in a shell](../../../manuscript/assets/diagrams/interior-04/46.svg) | [III-3 · p. 28](../../../manuscript/vol-3/ch-03-thousand-years-of-argument.md#L92) | A streak of silver cuts across the ribs. The eye can catch the glint before it recognises the shell. |
| [47 · The sun tomorrow](../../../manuscript/assets/diagrams/interior-04/47.svg) | [III-4 · p. 38](../../../manuscript/vol-3/ch-04-nature-began-to-answer.md#L98-L106) | Three suns establish a rhythm. Only the horizon crosses the fourth panel. |
| [48 · Seeing and seeming](../../../manuscript/assets/diagrams/interior-04/48.svg) | [III-7 · p. 66](../../../manuscript/vol-3/ch-07-problems-we-inherited.md#L60-L64) | One lemon shape appears on two grounds. The picture gives neither side a verdict. |

The numbers identify studies and keep earlier references stable. See the [21 placements in reading order](trial.csv) and [three study records](trial.json). All four new drawings are editable SVGs with matching print PDFs.

## Checks and rebuild

Both versions of Volume III run to 117 pages. All existing illustration folios are unchanged. Page 73 renders identically to Proof 02 and p. 81 to Proof 03, with the Notes overleaf. The EPUB body text matches Proof 03. EPUBCheck 5.2.1 passed all four files. In Chrome, the illustrations in the extracted chapters fitted at 320, 390 and 768 CSS pixels. Physical print, device zoom and human review remain open.

From the repository root with the [Proof 03 toolchain](../interior-v3/README.md#rebuild) and its PDF and EPUB outputs available, run `python3 tools/local/interior_04.py`. The tasks `carry`, `vol3`, `trial` and `review` can also run individually. The Volume III builds check their own passage anchors independently of any new Volume I work.
