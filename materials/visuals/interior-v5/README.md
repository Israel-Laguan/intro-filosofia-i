# Interior proof 05 · A second look at the studies

[See all three collages and open the spreads](../../../output/pdf/interior-05/collages.pdf) · [Visual identity](../interior-visual-identity.md) · [Credits and source artwork](../../../manuscript/assets/ATTRIBUTIONS.md) · [Previous proof](../interior-v4/README.md)

| Volume | Print | Reflowable | Illustrations | ◆ Collage facing Works cited |
| --- | --- | --- | ---: | --- |
| I · Assignment | [197 pages](../../../output/pdf/interior-05/vol1.pdf) | [EPUB](../../../output/epub/interior-05/vol1.epub) | 10 | [In the margin](../../../manuscript/assets/plates/interior-05/I.svg) · p. 154 · PDF page 184 |
| II · Discussion | [209 pages](../../../output/pdf/interior-05/vol2.pdf) | [EPUB](../../../output/epub/interior-05/vol2.epub) | 17 | [Three interruptions](../../../manuscript/assets/plates/interior-05/II.svg) · p. 186 · PDF page 196 |
| III · Final Paper | [117 pages](../../../output/pdf/interior-05/vol3.pdf) | [EPUB](../../../output/epub/interior-05/vol3.epub) | 21 | [After the lecture](../../../manuscript/assets/plates/interior-05/III.svg) · p. 96 · PDF page 106 |

## The selected sequence

Volume III now includes the shell on p. 28, tomorrow’s sun on p. 38 and the pair of lemons on p. 66. [Compare those pages](../../../output/pdf/interior-04/more-art/compare.pdf). The five sheets in 37 and Camila’s list in 43 keep their spare graphic treatment. Plates 15 and 24 retain the scenes from Proof 03.

The [48 illustrations](placements.csv) keep their positions. Volume I uses the manuscript in Proof 04, before the separate prose revisions. Its line numbers refer to that earlier text.

## ◆ Returning to the studies

Each collage sits on an existing unnumbered left page between *Image credits* and *Works cited*. In the EPUB it has its own screen in the same reading order, with a description. These ornaments are separate from the illustration count.

- **I** · A pen from [the second row](../../../manuscript/vol-1/ch-01-diego.md) sits below Gabriel’s portrait from an unused [margin study](../../../manuscript/vol-1/ch-20-bruno.md). The circle and square come from an earlier cover. The portrait crop leaves Bruno’s drawing to the chapter.
- **II** · Follow the hands from [Ricardo’s objection](../../../manuscript/vol-2/ch-11-philosophy-of-mathematics.md#L121) to [Esteban’s ticket](../../../manuscript/vol-2/ch-02-epistemology.md#L6) and [the knock](../../../manuscript/vol-2/ch-12-metaphilosophy.md#L6). The breaks between fragments keep the three occasions distinct.
- **III** · The [lecture](../../../manuscript/vol-3/ch-05-philosophical-explosion.md#L8-L10) and [the list](../../../manuscript/vol-3/ch-08-last-audit.md#L6) share a sheet of gold. Both paintings were set aside for the chapters. Here the diagonal of the fold leads down to the edge of the paper on the kitchen table.

## Rebuild and checks

Run `python3 tools/local/interior_05.py` from the project root with PyMuPDF, fontTools, rsvg-convert and pdftoppm. Keep the [Proof 04 outputs](../interior-v4/README.md) in place, including the more-art directory. The script reads the linked SVGs, checks the blank versos and writes a new set of books. The print and EPUB folders for Proof 04 stay intact.

All three PDFs retain page labels, text, links and the original page count. The 520 pages outside the collages match the selected Proof 04 renders. All original EPUB chapter files remain byte-identical. EPUBCheck and browser layout checks cover the digital proofs. Physical colour, binding and device review remain open.
