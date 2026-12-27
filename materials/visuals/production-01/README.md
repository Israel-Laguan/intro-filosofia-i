# ◆ Illustrated interiors · Proof 01

*Introduction to Philosophy I* · Israel Antonio Rosales Laguan · Private editorial review · Contains spoilers

[Open the 45 illustrated spreads](../../../output/pdf/interior-01/spreads.pdf) · [Passage register](../interior-v1/register.html) · [Cast and references](../interior-v1/cast.md) · [Pilot comparison](../interior-v1/compare.pdf) · [Production records](series.json)

Select a title on the first page of the spread collection. The heading above each spread returns to the index. These are the actual facing pages from the three proofs. The captions in the index stay outside the books.

| Complete book | Pages | New pieces | First place to look |
|---|---:|---:|---|
| [I · Assignment](../../../output/pdf/interior-01/vol1.pdf) | 197 | 10 | p. 3, a pen, a piece of chalk and a laugh that belongs to Diego |
| [II · Discussion](../../../output/pdf/interior-01/vol2.pdf) | 209 | 17 | p. 9, the chalk has changed hands |
| [III · Final Paper](../../../output/pdf/interior-01/vol3.pdf) | 117 | 18 | p. 5, Gabriel reads past his stop |

## Reading the sequence

Start with the students. The case tables leave space for things a teacher could have kept, such as a folded paper or a drawing in a corner. Bruno gets the last drawing of Volume I. He has reduced his teacher to spectacles, chalk and bones. On the next encounter with those hands, Bruno has taken the chalk.

Look at the lamp over the laboratory on pp. 1 and 137 of Discussion. On the first morning Gabriel reads a rule. By the second visit someone must decide to knock. The two pictures have almost the same light. The difference is a raised hand.

The first time Gabriel fills a picture on his own, his attention is elsewhere. On the bus the window light folds into the reading. By the last illustration his face has gone again. The short pencils and a green form put the reader on his side of the desk. Keep the photograph, the closing classroom scene and the pages offering help free of added imagery.

The covers remain independent. Natural colour stays in faces and hands in every volume. The greyscale skin study is excluded. The books use 11 pt Noto Serif, XCharter Roman and Italic, and IBM Plex Sans at weight 600. The variable font can appear as Regular in PDF diagnostics. The embedded advance widths of CHAPTER match the 600 instance.

## Decisions made during drawing

The original [inventory](../interior-v1/register.md) records the proposals. The [series file](series.json) records what is on these pages, including the exact insertion paragraph, caption option, short alternative text, print path, width, evidence of reference use and credit. Captions and alternative text are supplied separately. The PDFs are print proofs and lack accessibility tagging.

* 21 colour illustrations use OpenAI Image Generation, including the three approved pilot images. 24 vector drawings have editable SVG originals and matching print PDFs. The two existing research diagrams and the table in III-8 remain in place.
* Four final pieces use original vector work after the image service reached its limit. The unused briefs for 10, 16, 22 and 23 stay in the prompt archive. The earlier [skeleton study](variants/10a.png) and [its prompt](variants/10a.json) are retained as development material. The wrong person was doing the drawing.
* **10 · Bruno’s drawing.** At less than an inch wide the raised chalk and large glasses must carry the likeness. The little double line is intentional.
* **16 · Before seven.** The projector, cable and blue light take the place of the proposed two-person scene. Esteban and Tomás remain in the dialogue. This is the first scene I would revisit if the physical comedy feels lost.
* **22 · Left or right.** The canvases share a ledge and occupy equal areas. Try choosing before reading the vote on the facing page. Neither image identifies the original. Check whether the low light gives the left one too much of an advantage.
* **23 · The hook.** Follow the load upwards from the shade. Give the later conversation its privacy.
* **20 · Samuel.** The coin is nearly edge-on and reads less clearly at trim size than the movement of the fingers. Inspect this detail on paper.
* The three approved compositions keep their right-hand pages. The full text determines the breaks around them. The two bus premises and the conclusion stay together before drawing 13. The demonstration in II-5 waits for the doughnut to touch the desk.

## Evidence and credits

[Attributions](../../../manuscript/assets/ATTRIBUTIONS.md) · [Source registry](../../../research/registry/sources.md) · [Original asset audit](../interior-v1/assets.csv)

The scenes are interpretations. No generated mark stands in for handwriting, a historical portrait or a primary document. The following checks concern the depicted details only. The keys resolve in the source registry. Cache identifiers below refer to local text extracts in `build/texts/`.

| Piece | Evidence opened | Limit of the drawing |
|---|---|---|
| 09 | Crisp, *Well-Being*, §4.1 · `crisp_wellbeing` · 94d61dfe5d038151 | The choice to plug in for life. The tank is Gabriel’s classroom example. |
| 13 | II-1, lines 135–137 | Six tens of passengers, four tens of passenger seats, no shared seat. No allocation is implied. |
| 31 | Porphyry, *Life of Plotinos*, §1, Guthrie · `porphyry_life_guthrie` · 24b132096152c76e | Two frames for the account of a likeness made without the sitter’s knowledge. Both remain empty. |
| 33–34 | III-3, lines 14–24 and Notes 1–5 | The circle holds the classroom chain. The saying is unspecified. A custody record is Gabriel’s incomplete analogy. |
| 35 | Bacon, *Novum Organum*, I.95 · `bacon_organum` · 15052fefc21c0b2d | The ant, spider and bee illustrate three ways of working. |
| 36 | Sor Juana, *Respuesta* · `sorjuana_respuesta` · 04d5c5cd6cdfbf4c | The top and the spiral in flour come from the account. The curve is illustrative. |
| 37 | III-5, lines 6–8 | Nine pages printed on both sides require five sheets. |
| 38 | Zalta, *Frege*, §3.2 · `zalta_frege` · 76c0e88269daf9d4 | A single Venus with two modes of presentation. The arc joins the two readings and has no orbital scale. |
| 40 | Wittgenstein, *Philosophische Untersuchungen*, §293 · `wittgenstein1953pu` · 7b2f93c27e93a400 | The private boxes belong to the argument. The matchbox and clip belong to the lecturer’s demonstration. |

## Rebuilding and checking

From the repository root, run `python3 tools/local/illustrated.py` with the standard book toolchain, titlesec, changepage and xurl. To build a single book append `vol1`, `vol2` or `vol3`. Re-export an edited vector with `rsvg-convert -f pdf -o NN.pdf NN.svg` in its folder first. The script writes temporary Markdown and TeX under `build/illustrated/`. It preserves the edition order and uses the book’s Lua filters. Only the proof template and temporary files receive layout changes. Each .plates file lists the drawing number and printed folio. For the indexed review copy run `python3 tools/local/illustrated_review.py` with PyMuPDF and fontTools installed. Only that copy uses compressed images.

The three print files have 6 × 9 inch pages and 4.5 × 7.2 inch type areas. The lowest measured raster density is 311 ppi. All 45 illustrated pages were inspected in reduced form. The full proofs and review collection rendered in greyscale without PDF errors. Bibliography lines have residual overflows of less than 0.15 pt. No missing glyphs or unresolved citations were reported. The 61 manuscript hashes match the [reading audit](../interior-v1/reading-order.csv). That audit combined a complete programmatic pass with close reading of selected passages and their context. A continuous editorial read and physical proof review remain outstanding. The ordinary build, manuscript, bibliography, covers and release settings are unchanged.
