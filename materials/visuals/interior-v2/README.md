# ◆ Room underneath · Interior proofs 02

*Introduction to Philosophy I* · Israel Antonio Rosales Laguan · Private editorial review · Contains spoilers

[Five Volume II corrections](../../../output/pdf/interior-02/volume-II-corrections.pdf) · [Compare the drawings and the ending](../../../output/pdf/interior-02/compare.pdf) · [Art direction](../interior-visual-identity.md) · [45 placements](placements.csv) · [Changes and reference paths](changes.json) · [First register](../interior-v1/register.html)

In the trilogy comparison, the first four sheets pair the earlier and revised pages. The next four show the revised pages with their actual neighbours. The link at the bottom right switches between the two views. The first proofs are preserved.

| Interior | Print | Reflowable | Start here |
|---|---|---|---|
| I · Assignment | [PDF](../../../output/pdf/interior-02/vol1.pdf) | [EPUB](../../../output/epub/interior-02/vol1.epub) | I-20 · 129 |
| II · Discussion | [PDF](../../../output/pdf/interior-02/vol2.pdf) | [EPUB](../../../output/epub/interior-02/vol2.epub) | II-3 · 25 |
| III · Final Paper | [PDF](../../../output/pdf/interior-02/vol3.pdf) | [EPUB](../../../output/epub/interior-02/vol3.epub) | III-2 · 17 and III-8 · 81 |

## Where to look

**10 · [Bruno’s drawing](../../../manuscript/vol-1/ch-20-bruno.md#L13).** Keep it in the lower right of the student's opening paragraph. The curls, glasses and a piece of chalk let Bruno imitate a whole lecture. The [first pencil pass](../../../manuscript/assets/plates/interior-02/10.png) lost the joke when reduced. The [darker version](../../../manuscript/assets/plates/interior-02/10b.png) uses thicker lines and an oversized head. Give it just 1.02 inches of the measure. Both [first](prompts/10.json) and [second](prompts/10b.json) briefs use Gabriel’s studies. No picture of the person drawing it. No suggestion of later events.

**16 · [Before seven](../../../manuscript/vol-2/ch-03-philosophy-of-science.md#L6).** In the [corrected scene](../../../manuscript/assets/plates/interior-02/16c.png) both of Tomás’s legs clear the desk. He holds the plug low beside his knee. The slack rests on the floor and the blue indicator is on the projector. Compare the [first seated pose](../../../manuscript/assets/plates/interior-02/16.png) with the [intermediate pose](../../../manuscript/assets/plates/interior-02/16b.png).

**19 · [An absent glass](../../../manuscript/vol-2/ch-06-philosophy-of-mind.md#L158).** [Esteban’s elbow](../../../manuscript/assets/plates/interior-02/19c.png) meets the tabletop with a contact shadow. The empty hand has four curved fingers opposite the thumb. Keep the [desk study](../../../manuscript/assets/plates/interior-02/19b.png) as an intermediate drawing only.

**20 · [On the knuckles](../../../manuscript/vol-2/ch-07-ethics.md#L118).** [Samuel’s coin](../../../manuscript/assets/plates/interior-02/20b.png) turns face towards the reader, supported across the backs of his fingers. The solid disc carries no legible currency.

**21 · [Last two](../../../manuscript/vol-2/ch-08-political-philosophy.md#L8).** [The first-person view](../../../manuscript/assets/plates/interior-02/21b.png) places the reader behind Valentina’s hands at Gabriel’s desk. Both hands enter from below. The two cards remain blank.

**25 · [A knock](../../../manuscript/vol-2/ch-12-metaphilosophy.md#L6).** The [wider view](../../../manuscript/assets/plates/interior-02/25b.png) shows a band of navy above Nicolás’s hood and both corners of a full-height door. The dark red lamp and blank plaque recall II-1. His face remains hidden.

**32 · [Seven days with a question](../../../manuscript/vol-3/ch-02-ancient-world-transformed.md#L80).** The pause during the reading on line 70 now belongs entirely to the prose. The drawing comes after Gabriel contrasts a week of waiting with the few seconds he allowed his students. The ink on the foreground page belongs to the unnamed student. Gabriel is small near the door. The empty desks and rising sheets compress time. They say nothing about attendance. Two painted leaves and a third translucent edge carry the eye through the picture. Seven short strokes measure the interval. The [editable SVG](../../../manuscript/assets/plates/interior-02/32b.svg) links to the [text-free painting](../../../manuscript/assets/plates/interior-02/32b.png) and contains the ink, paper and ticks in separate groups. Keep both files together. The [print composite](../../../manuscript/assets/plates/interior-02/32b.pdf) and EPUB rendering include all layers.

**[III-8 · The last classroom](../../../manuscript/vol-3/ch-08-last-audit.md#L127).** Gabriel has returned to the front. The text makes the turn. Preserve the open area below his last sentence and begin the Notes overleaf. In EPUB the reader controls the type size and page count. The breaks and lower space are requests to the reading software.

**[III-5 · The bus](../../../manuscript/vol-3/ch-05-philosophical-explosion.md#L74).** The writer’s added passage now supplies an anchor for the association of Nietzsche, Plato, Prometheus and Icarus. This is Gabriel’s own association. Keep it in prose in this proof. Illustrating the ascent as an established genealogy would misrepresent it. The Venus illustration follows the original Frege paragraph, now at line 86.

## Scope and checks

The existing 45 positions comprise 38 retained drawings and seven revisions. The table of [placements](placements.csv) supersedes earlier line numbers for these proofs. The first register retains complete decision histories and silences. The earlier reading audit used a programmatic pass and close reading of selected passages. Continuous close reading, further scene selection, artistic approval and a physical proof remain open.

The PDFs use the book’s 6 × 9 inch trim, 4.5 × 7.2 inch measure, 11 pt Noto Serif, XCharter Roman and Italic, and IBM Plex Sans Semibold. The EPUB interiors honour reader font preferences and use the existing popup Notes. The illustration widths range from 42% to 100% of the reader's measure. The smaller drawings get more room in reflow. The files omit the separate cover wraps. No edition identifiers, cover art, production defaults or manuscript prose were changed by the illustration build.

EPUBCheck 5.2.1 validated all three packages against EPUB 3.3. The picture checks used extracted EPUB image elements and CSS in Chrome at 320, 390 and 768 CSS pixels. No horizontal overflow or missing study images. The tests checked 492 distinct linked Notes across the three volumes. Reader-specific zoom, paginated behaviour and physical print colour remain untested. Retain colour masters pending the printer’s specification. Determine spine widths from final stock and bound counts.

## Rebuild

From the project root, use the existing book toolchain with titlesec, xurl, changepage and emptypage. The review script also uses PyMuPDF and fontTools. After any change to the question-mark layer, export the composite again before rebuilding.

```sh
rsvg-convert -f pdf -o manuscript/assets/plates/interior-02/32b.pdf manuscript/assets/plates/interior-02/32b.svg
python3 tools/local/interior_02.py
python3 tools/local/interior_02_epub.py
python3 tools/local/interior_02_review.py
```

[Credits](../../../manuscript/assets/ATTRIBUTIONS.md) · [Original pilots](../interior-v1/spreads.pdf) · [Cover and character comparison](../interior-v1/compare.pdf)
