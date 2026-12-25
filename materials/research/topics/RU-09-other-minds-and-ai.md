# RU-09: Other minds, AI and the borrowed voice ◆

◆ Everything in this file is a proposal, and a list of things to check. It is not evidence.

**Status:** checked · **Queue:** 9 of 18 · **Depends on:** nothing

[Index](README.md) · [Prompt](PROMPT.md) · [Joaquín](../../characters/joaquin.md)

## Where it feeds the book

| Chapter | What | When | Used for |
| --- | --- | --- | --- |
| **I-11** | `ch-11-joaquin` | session of Apr 28 | Joaquín's session, shared with Elena |
| **II-6** | Philosophy of mind | Sep 22, 29 | he leaves on Sep 29 and his model stays |
| **II-12** | Metaphilosophy | Nov 17 | what makes words yours? |
| **III-7** | Volume III | 2000 to today | his dilemma at work |

## Core questions and status

Proposed labels, from the [seven](../../world/course.md#where-an-answer-can-stand).

| Question | Status | Note |
| --- | --- | --- |
| How do I know that other people are conscious? | *open* | Nobody seriously doubts it; the justification is what is disputed |
| Which brain activity goes with consciousness? | *transferred to another discipline* |  |
| Why is there experience at all? | *open* |  |
| Does passing for a person in chat show a mind? | *refuted* | As a sufficient test, for most writers. Say who disagrees |
| Can software tell whether a person wrote a page? | *partly resolved* | Error rates vary; see the flags |

## Primary texts to check

| Text | Where to look | Tag |
| --- | --- | --- |
| Mill, *An Examination of Sir William Hamilton's Philosophy* (1865) | ch. XII, the argument from analogy. **The dossier names no work** | `[verify]` |
| Wittgenstein, *Philosophical Investigations* (1953) | the beetle, §293; pain, §§243–315 | `[verify]` |
| Turing, “Computing Machinery and Intelligence” (1950) | what the game was meant to replace | `[verify]` |
| Searle, “Minds, Brains, and Programs” (1980) | the room, and the replies printed with it | `[verify]` record found: 10.1017/s0140525x00005756 |
| Nagel, “What Is It Like to Be a Bat?” (1974) |  | `[verify]` record found: 10.2307/2183914 |
| Chalmers, “Facing Up to the Problem of Consciousness” (1995) | easy problems and the hard one | `[verify]` |
| Dennett, *Consciousness Explained* (1991), or Frankish on illusionism | the best case that the hard problem is a mistake | `[verify]` |
| Elisabeth of Bohemia, letters to Descartes (1643) | how could a mind move a body? | `[verify]` |
| Liang and colleagues, “GPT detectors are biased against non-native English writers” (2023) | the false accusation of Felipe | `[verify]` record found: 10.1016/j.patter.2023.100779 |
| Recent work on whether current AI systems could be conscious | nothing after 2026: that is the reference year | `[verify]` |

## Strongest opposing view

**The illusionist** (Dennett, Frankish): there is no further fact, only our conviction that there is one. **The functionalist** on AI: if the organisation is right, the material doesn't matter. And Elena's, which changes the subject for good: “I get asked it about dogs, and nobody means it as a puzzle.”

## Engineering hook

A sensor reports pain-like signals. When does a reading stop being a reading? For the detector, the engineer's question is better still: what is the instrument's margin of error?

## Myths to avoid

- The Turing test measures consciousness.
- Searle showed that machines can't think. He argued that running a program isn't enough.
- “It only predicts the next word” as a full answer, or “it said it was afraid” as evidence.
- AI detectors as reliable, or as always useless.
- We use ten per cent of our brains.

## Verification and specialist flags

- No AI product is ever named: it is “the machine”.
- Check detector error rates for early 2026, for writers in a second language. Gabriel's class writes in Spanish, so English results don't simply carry over.
- Seven pages share one false line of Plato's (`assignments.md:27`). Invent it, then search Plato to make sure it isn't close to a real one. **Never print it without saying that it is false.**
- Is a chat model trained on one person's messages plausible for a student in 2026? Ask an engineer. The text needs no method.

## *Ricardo's Dictionary* terms

qualia · functionalism · physicalism / dualism · hard problem

## Done when

- [ ] The raw answer is saved, and at least 10 of its citations were opened (80% or more held up).
- [ ] Every text above is opened, or marked `unconfirmed` and not used.
- [ ] The opposing view is written so that somebody who holds it would accept it.
- [ ] In this unit: the detector claim in Ricardo's report rests on a source a reader could open.

## Findings

Run on 2026-12-24 by an AI agent. [Raw answer](../../../research/investigations/results/S-05-RU-09-raw.md) · [passages](../../../research/refs/RU-09.json), 33 of 33 found where they say. A second search on 2026-12-25 used Consensus: 32 and 33 come from checking it. Its text isn't in the repository, because its terms forbid sharing. Numbers are passage IDs (01 = RU-09-01). Leads, not yet in the registry. **Quoted in another work:** 29. **Only reported:** 11, 14.

**What changed**

- **Mill:** ch. XII is right, p. 208 in 1865 (01). He sees the gap himself: body and behaviour are observed, the feeling isn't (02).
- **Turing:** he replaces “Can machines think?” with a question about a game (08), and says that he doesn't deny the mystery of consciousness. The copy is now a 2026 reprint that TU Berlin marks as public domain.
- **Searle:** only a machine could think, brains included; no *program* is enough by itself (10). Abstract only.
- **Illusionist:** use Frankish's essay (13). He denies a private quality, not that anything happens when it hurts.
- **Elisabeth:** 6/16 May 1643 (05). Descartes does answer (06), and she isn't persuaded (07). Read in French.
- **Detectors:** Liang holds, but for English, 2023 and 91 essays: 61.3% (20). In **Spanish**, three detectors falsely accused 1, 3 and 7 of 30 (21): this is the source for the report. In Czech, no systematic bias (23), though one later detector still flags 23.1% of Liang's essays (22). Asking several makes a false accusation likelier (24). The best case for them is 25. For people writing Spanish as a *second* language: nothing found, in either search.
- **Are detectors unfair to second-language writers?** Disputed for English. Sixteen detectors mostly flag learners more, but the effect is “typically small” (32). On matched essays, 7 of 9 flag learners *less* (33): a preprint by a high-school student, written with an AI assistant's help. In it, short texts and texts polished by AI are flagged more. Don't write that detectors are simply biased against them.
- **AI and consciousness:** a 2023 report suggests that no current system is conscious (16); Chalmers gave under about 10% (17); a late 2025 paper offers a method, not a verdict (18); Seth ties consciousness to life (19).
- **False Plato:** seven lines in the raw answer. Two are loose versions of real passages (31 is one): check the invented line for that.
- **Added:** Dharmakīrti (14), Zhuangzi's fish (03), Descartes's talking machine (04).

**Status labels:** change the chat test from *refuted* to *reformulated*, and drop “for most writers”: no figure was found. The other four hold.

**Not accessible online:** Nagel (see 11), Dennett, Searle's full text, Wittgenstein in English (German: 09), Frankish 2016.

**For a person to decide:** the label for the chat test; the two Mill quotations against the page image; a fresh translation of Elisabeth; whether the trained chat model and the pain sensor are plausible (engineer).
