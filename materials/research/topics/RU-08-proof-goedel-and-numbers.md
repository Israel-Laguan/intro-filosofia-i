# RU-08: Proof, Gödel and numbers ◆

◆ Everything in this file is a proposal, and a list of things to check. It is not evidence.

**Status:** checked · **Queue:** 8 of 18 · **Depends on:** nothing

[Index](README.md) · [Prompt](PROMPT.md) · [Ricardo](../../characters/ricardo.md)

## Where it feeds the book

| Chapter | What | When | Used for |
| --- | --- | --- | --- |
| **I-11** | `ch-11-ricardo` | session of Apr 14 | Ricardo's session; Gabriel's glowing note |
| **II-1** | Logic | Aug 11 | validity, soundness and what proof can't do; “How many?” |
| **II-11** | Philosophy of mathematics | Nov 10 | Ricardo is the only one who can answer |
| **III-5** | Volume III | 1800–1900 | Frege: *Begriffsschrift* (1879) and *Grundlagen* (1884) fall here |
| **III-6** | Volume III | 1900–2000 | Russell, Hilbert, Gödel; Ricardo corrects the bibliography |

## Core questions and status

Proposed labels, from the [seven](../../world/course.md#where-an-answer-can-stand).

| Question | Status | Note |
| --- | --- | --- |
| Can a result be proved once and for all? | *demonstrated under stated assumptions* | Within given axioms and rules |
| Can one consistent system of arithmetic prove every arithmetical truth? | *refuted* | With the conditions stated: effectively axiomatised, consistent, enough arithmetic |
| Was seven prime before anyone counted? | *open* | The truth and the existence of numbers are two questions |
| Is there one correct logic? | *open* |  |

## Primary texts to check

| Text | Where to look | Tag |
| --- | --- | --- |
| Plato, *Meno* 82–86; *Republic* VI–VII | the slave boy; the divided line | `[verify]` |
| Frege, *The Foundations of Arithmetic* (1884) | numbers as objects | `[verify]` |
| Russell's letter to Frege (1902) | the paradox; printed in van Heijenoort | `[verify]` |
| Gödel, “On Formally Undecidable Propositions” (1931) | both theorems as stated, then Rosser's 1936 improvement | `[verify]` |
| Franzén, *Gödel's Theorem: An Incomplete Guide to Its Use and Abuse* (2005) | the best guard against the myths | `[verify]` |
| Benacerraf, “What Numbers Could Not Be” (1965) | **not** the dilemma: this is the structuralist puzzle | `[verify]` record found: 10.2307/2183530 |
| Benacerraf, “Mathematical Truth” (1973) | **the dilemma** that the dossier means | `[verify]` record found: 10.1017/cbo9781139171519.022 (1984 reprint) |
| Field, *Science Without Numbers* (1980) | fictionalism, and its cost | `[verify]` |
| Quine and Putnam on indispensability | the best argument for numbers from science | `[verify]` |
| Aristotle, *Prior Analytics*; the Stoics on conditionals | the start of formal logic | `[verify]` |

## Strongest opposing view

**Platonism from the engineer's side:** the bridge stands because the mathematics is true, so numbers aren't a story. **Against it, Field:** a tool can be useful without being true. Diego's version goes further: “And who's asking, if nobody exists?”

## Engineering hook

A nonconformity report: what the standard says, what was found, evidence attached. It is close to a proof, since each line cites the rule that allows it. It can't say whether the standard is right.

## Myths to avoid

- “Gödel proved that truth is relative”, that maths is broken, or that no machine can think.
- Incompleteness applies to every system. Some are complete: check Presburger arithmetic, and Tarski on real closed fields.
- Gödel's *completeness* theorem (1929–30) confused with *incompleteness*.
- Logic settles facts.
- “Is one a prime?” The convention changed, which is a good question about discovery and invention.

## Verification and specialist flags

- `[specialist]` A logician reads the Gödel paragraph word for word. Ricardo would.
- Gabriel's own mistakes in II-1 are deliberate and must stay. Mark each in the chapter's task file so that nobody corrects it by accident.
- Every “most philosophers” in II-1 is a trap that Ricardo springs. The figures are in [RU-18](RU-18-modern-history-and-progress.md).

## *Ricardo's Dictionary* terms

valid / sound · a priori · axiom · platonism · fictionalism · complete / consistent

## Done when

- [ ] The raw answer is saved, and at least 10 of its citations were opened (80% or more held up).
- [ ] Every text above is opened, or marked `unconfirmed` and not used.
- [ ] The opposing view is written so that somebody who holds it would accept it.
- [ ] In this unit: one paragraph states the first incompleteness theorem correctly, in plain words, and a logician has passed it.

## Findings

Run on 2026-12-24 by an AI agent. [Raw answer](../../../research/investigations/results/S-05-RU-08-raw.md) · [passages](../../../research/refs/RU-08.json), 28 of 28 found where they say. Numbers are passage IDs (01 = RU-08-01). Leads, not yet in the registry. **Quoted in another work:** 14. **Only reported:** 15, 21, 23.

**What changed**

- **Gödel's first theorem:** his version needs more than consistency (15). Rosser showed in 1936 that consistency is enough (16). Saying “every consistent system” and “1931” together is the slip a logician would catch.
- **Second theorem:** announced in an abstract of October 1930 (17). Gentzen later proved arithmetic consistent by stronger means, so “nobody can prove it” is false.
- **Completeness (1929 thesis, 1930 paper)** is about logic (14); incompleteness is about theories of arithmetic. Presburger arithmetic and real closed fields are complete (18).
- **Add a myth:** “some truths can never be proved”. Unprovable always means *in a given system* (19).
- **Benacerraf:** the unit is right. 1973 has the dilemma, in his own words (20); 1965 is the puzzle about sets (21).
- **Frege:** numbers are objects (09) without a place (10), found and not made (12), yet not independent of reason (08). He says only that he has made his thesis *probable* (11). Russell's letter: 16 June 1902 (13).
- **Plato:** the claim is at *Meno* 85d (01), but at 86b Socrates won't vouch for most of the argument (02). *Republic* 510c (03) is the best text on axioms; 527b (04) on what always is.
- **Logic:** Aristotle's definition is wider than the school syllogism (05, 06). Stoic conditional: 07. Valid and sound: 28.
- **Is one a prime?** Half true: never everybody, and no single change (26). Euclid: 27. Hardy still listed 1 in 1921 (24), and in 1940 wrote that a prime is prime because reality is built that way (25).
- **Quine** (22). **Field** has done it only for part of Newtonian physics (23).
- **Hook:** good for *valid / sound* and for axioms. It is not a picture of Gödel's theorem.

**Status labels:** all four hold. Keep *effectively axiomatised* in the second.

**First theorem in plain words, for a logician to pass:** “Take any axioms and rules that a machine could check, strong enough for basic arithmetic with adding and multiplying. If it never contradicts itself, some sentence about whole numbers can be neither proved nor disproved in it. So it leaves an arithmetical question unsettled. Adding that sentence as a new axiom doesn't cure this: the larger system, if consistent, has its own gap. The sentence isn't unprovable everywhere, only there. Nothing here makes truth relative, and the result is itself proved. Gödel published it in 1931 under a stronger condition than consistency. In 1936 Rosser showed that consistency is enough.”

**Not accessible online:** Gödel 1930 and 1931, Franzén, Field, Putnam, Benacerraf 1965, and 1973 after its opening.

**For a person to decide:** the paragraph above; Frege's §26; whether Hardy's *Apology* may be quoted (check the wording in print).
