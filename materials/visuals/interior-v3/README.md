# ◆ Interior proofs 03 · Four revised plates

[Compare Proof 02 and Proof 03](../../../output/pdf/interior-03/compare.pdf) · [All 45 placements](placements.csv) · [Revision records](changes.json) · [Image credits](../../../manuscript/assets/ATTRIBUTIONS.md) · [Art direction](../interior-visual-identity.md)

The first four sheets show Proof 02 on the left and Proof 03 on the right, at the same scale. Use the link at the foot of each sheet to see the revised page beside its facing page and to return. The blank page facing the opening of III-8 belongs to the book.

| Volume | Print | Reflowable | Where to look |
| --- | --- | --- | --- |
| I · Assignment | [PDF](../../../output/pdf/interior-03/vol1.pdf) | [EPUB](../../../output/epub/interior-03/vol1.epub) | All ten illustrations carried over |
| II · Discussion | [PDF](../../../output/pdf/interior-03/vol2.pdf) | [EPUB](../../../output/epub/interior-03/vol2.epub) | pp. 13 and 127 |
| III · Final Paper | [PDF](../../../output/pdf/interior-03/vol3.pdf) | [EPUB](../../../output/epub/interior-03/vol3.epub) | pp. 43 and 73, then p. 81 |

## Reading the changes

**24 · [Ear height](../../../manuscript/vol-2/ch-11-philosophy-of-mathematics.md#L121).** The raised hand ends p. 126 in the prose. Across the opening the [painting](../../../manuscript/assets/plates/interior-03/24.png) catches Gabriel turning. Ricardo gets the next line. The underline is all we see of the argument on the board. [Prompt](prompts/24.json)

**15 · [A ticket as a definition](../../../manuscript/vol-2/ch-02-epistemology.md#L6-L16).** The ticket stays on the desk. The reader gets the definition and Tomás’s reply before seeing [the room from the front](../../../manuscript/assets/plates/interior-03/15b.png). The [first study](../../../manuscript/assets/plates/interior-03/15.png) put a board on the back wall. [First prompt](prompts/15.json) · [Room correction](prompts/15b.json)

**43 · [End to end](../../../manuscript/vol-3/ch-08-last-audit.md#L6-L8).** On the [kitchen table](../../../manuscript/assets/plates/interior-03/43.pdf), the handwriting grows heavier towards the foot of the last sheet. Blue and red strokes suggest the entries without supplying words or verdicts. Keep the [two ink groups](../../../manuscript/assets/plates/interior-03/43.svg) beside the [painting](../../../manuscript/assets/plates/interior-03/43.png). When the sheets return in [the last classroom](../../../manuscript/vol-3/ch-08-last-audit.md#L127-L135), the space below the question stays empty. [Prompt](prompts/43.json)

**37 · [Nine pages](../../../manuscript/vol-3/ch-05-philosophical-explosion.md#L6-L10).** We look from Gabriel’s seat. The five sheets carry nine pages of Valentina’s proposal. The [fold](../../../manuscript/assets/plates/interior-03/37.pdf) takes the eye away from the unread pages just after the lecturer draws the staircase. Keep the [chalk layer](../../../manuscript/assets/plates/interior-03/37.svg) beside the [painting](../../../manuscript/assets/plates/interior-03/37.png). [Prompt](prompts/37.json)

The Volume II [reference pairs](references/) place the portrait on the left and the first pose on the right. Both come from the [cast studies](../scene-references.md). The [previous proofs](../interior-v2/README.md) retain their own art, registers and outputs.

## Production checks

All four plates use the full 4.5-inch measure in print and 100% of the available width in reflow. All four masters exceed 1,350 pixels across. The print proofs keep isolated lines together at the turns after II p. 127 and III pp. 44 and 73. All 45 folios and all three PDF page counts match Proof 02. The rendered classroom on III p. 81 matches the earlier page, with the Notes overleaf.

EPUBCheck 5.2.1 reported no errors or warnings on the three books. The builds checked 492 distinct linked Notes across the trilogy. In Chrome, all 45 illustrations in the extracted EPUB chapters loaded and fitted at 320, 390 and 768 CSS pixels. The chapter text matches Proof 02. Device zoom, paper, print colour and human artistic review remain open.

## Rebuild

From the project root, with the [Proof 02 toolchain](../interior-v2/README.md#rebuild) and rsvg-convert installed, run the following command.

```sh
python3 tools/local/interior_03.py
```

The script exports the two SVG composites for print, renders their ink into the EPUB copies, builds the three volumes, then prepares the comparison and placements. Keep the Proof 02 PDFs and their matching `.plates` files available. To rebuild only the changed volumes and the comparison with an existing Proof 03 Volume I, run `python3 tools/local/interior_03.py vol2 vol3 review`.
