# S-05 · RU-08: Proof, Gödel and numbers (raw answer)

- **Tool:** Claude Code, one agent, web search and `tools/local/passages.py`
- **Model:** Claude Opus 5.6
- **Date:** 2026-12-24
- **Passages:** [`research/refs/RU-08.json`](../../refs/RU-08.json), 28 entries, all `ok` on that date. `[01]` below means entry RU-08-01.

AI output is a lead, not a source. “Opened” means that the text itself was read, not a search result. Glosses of German and Greek are the agent's own.

## 1. Summary

Most leads hold. What changed: (1) Gödel's own first theorem needs more than consistency. It needs ω-consistency, and Rosser (1936) brought that down to plain consistency. (2) The second theorem was announced in an abstract of October 1930, before the 1931 paper, where its proof is only sketched. (3) Incompleteness doesn't show that some truths “can never be proved”: a sentence is unprovable *in a given system*. (4) The dilemma is in Benacerraf's 1973 paper, confirmed in his own words; the 1965 paper is the puzzle about sets. (5) Frege's numbers are objects without a place, but not independent of reason, and he says that he has made his thesis *probable*. (6) One was never counted as a prime by everybody, or excluded by everybody. (7) In the *Meno*, Socrates doesn't claim to have proved recollection. No lawful open copy was found of Gödel 1931, Franzén, Field or Putnam.

## 2. Findings

| # | Claim | Verdict | Source | Opened | Confidence |
| --- | --- | --- | --- | --- | --- |
| 1 | Gödel's first theorem says that every consistent system with enough arithmetic is incomplete | corrected. Gödel (Theorem VI) assumed ω-consistency, an effective proof procedure and basic arithmetic. The version with plain consistency is Rosser's | [15] [16]; [Zach's full chapter](https://richardzach.org/wp-content/uploads/2022/01/godel1931.pdf), section 3 | chapter and publisher's extract; Gödel's paper not opened | high |
| 2 | Half of Gödel's result already needs only consistency | confirmed: “the sentence isn't provable” needs consistency; “its negation isn't provable” needs the stronger assumption | [SEP, Gödel's Incompleteness Theorems](https://plato.stanford.edu/entries/goedel-incompleteness/) §2.5; Zach, section 3 | articles | high |
| 3 | Rosser's improvement is from 1936 | confirmed. *Journal of Symbolic Logic* 1(3), 87–91. He names Gödel's Satz VI and Satz XI | [16], [10.2307/2269028](https://doi.org/10.2307/2269028) | extract | high |
| 4 | The second theorem: such a system can't prove its own consistency | confirmed, with a slightly stronger condition on the arithmetic (SEP §1.1). It is Theorem XI, and its proof is only sketched; Gödel announced a second part that never appeared | SEP §§1.1, 3; SEP, Kurt Gödel §2.2; Zach, section 3 | articles | high |
| 5 | Both theorems date from 1931 | corrected. First theorem announced at Königsberg on 7 September 1930; second in an abstract published in October 1930; full paper submitted 17 November 1930, published January 1931 | [17]; SEP §5; Zach, section 1 | articles | high |
| 6 | The second theorem means that nobody can ever prove arithmetic consistent | false. Gentzen did it for Peano arithmetic in 1936, by means that go beyond that system | SEP, Hilbert's Program, historical section | article | high |
| 7 | The completeness theorem dates from 1929–30 | confirmed: thesis 1929, paper 1930 (*Monatshefte* 37, 349–360) | [14], [10.1007/BF01696781](https://doi.org/10.1007/BF01696781) | article; catalogue record | high |
| 8 | Presburger arithmetic is complete | confirmed: whole numbers with addition and no multiplication (Presburger 1929) | [18] | article | high |
| 9 | Real closed fields are complete (Tarski) | confirmed: the first-order theory of the real numbers with addition *and* multiplication, and elementary geometry. Tarski's report is from 1948, revised 1951. An AMS review seen only in a search result dates the discovery to 1930 | [18]; [RAND R-109](https://www.rand.org/pubs/reports/R109.html) (record, not opened) | article | high on the result, medium on 1930 |
| 10 | Gödel's theorem shows absolute limits to what can be known | false. Feferman lists it among misuses | [19] | review on the author's page | high |
| 11 | It proves that minds aren't machines | not shown. Argued by Lucas (1961) and Penrose; the SEP reports a wide consensus that the argument fails, because it assumes that we can always see whether a system is consistent. Gödel himself claimed only an either–or | SEP §§6.3, 6.4; [19] | articles | high |
| 12 | *Meno* 82–86 is the slave boy | confirmed: 82b–85b is the questioning, 85c–86b the conclusion | [01] [02] | text, by section | high |
| 13 | The boy shows that mathematics needs no teaching | that is Socrates' claim at 85d. At 86b he won't affirm most of his argument with confidence | [01] [02] | text | high |
| 14 | Divided line: *Republic* VI, end | confirmed: 509d–511e. Mathematicians take their starting points for granted, 510c; that isn't yet knowledge, 533c | [03]; [533c](http://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A1999.01.0168%3Abook%3D7%3Asection%3D533c) | text | high |
| 15 | Plato holds that mathematics is about what always is | confirmed, 527b. Modern “platonism” is defined without him ([SEP](https://plato.stanford.edu/entries/platonism-mathematics/) §1.1) | [04] | text and article | high |
| 16 | Frege: numbers are objects | confirmed, §57. They have no place, and that is no objection, §61 | [09] [10] | German | high |
| 17 | Frege proved that arithmetic is logic | false. In 1884 he hopes to have made it *probable*, §87. The full system fell to Russell's letter of 1902 | [11] [13] | German | high |
| 18 | For Frege we discover numbers | confirmed, §96, the geographer. But “objective” means independent of feeling and picturing, *not of reason*, §26 | [12] [08] | German | high |
| 19 | Russell wrote to Frege in 1902 about the paradox | confirmed: 16 June 1902, in German. It speaks first of the predicate that can't be predicated of itself, then of classes. Frege's appendix came out in *Grundgesetze* II (1903) | [13]; SEP, Frege | letter, German and English | high |
| 20 | Benacerraf 1965 isn't the dilemma | confirmed. It argues that numbers aren't any particular sets, since many choices work equally well | [21], [10.2307/2183530](https://doi.org/10.2307/2183530) | article about it; paper not opened | high |
| 21 | Benacerraf 1973 is the dilemma | confirmed from its opening. If mathematical sentences mean what others do, knowledge of them is a mystery; if knowledge is explained, their truth isn't. Many writers use “Benacerraf's dilemma” for the first half alone | [20], [10.2307/2025075](https://doi.org/10.2307/2025075); [IEP](https://iep.utm.edu/benacerraf-problem-of-mathematical-truth-and-knowledge/) §1 | opening paragraph | high |
| 22 | Quine: talk of primes commits us to numbers | confirmed. But the same essay calls the ontology of classes a useful “myth” from a strictly physical point of view | [22] | text | high |
| 23 | Putnam gave the same argument | partly. The SEP names his *Philosophy of Logic* as the standard source. The [IEP](https://iep.utm.edu/indimath/) §3 separates a different, success-based argument | SEP and IEP | articles; Putnam not opened | medium |
| 24 | Field: useful without being true | confirmed as reported. Mathematics need only be *conservative*: it adds no new conclusions about the physical world. He carried this out for a large part of Newtonian gravitation, not for all of science | [23]; [SEP, Fictionalism](https://plato.stanford.edu/entries/fictionalism-mathematics/) | articles; book not opened | high |
| 25 | One used to be a prime | half true. For the ancients it usually wasn't even a number. From about the 17th to the early 20th century many counted it, and many didn't | [24] [26] [27] | texts and article | high |
| 26 | Aristotle's “syllogism” is the three-line kind | corrected. His definition covers any argument whose conclusion follows of necessity (24b18–20); the theory he then builds is narrower | [05] [06]; [SEP](https://plato.stanford.edu/entries/logic-ancient/) | text, English and Greek | high |
| 27 | The Stoics worked on conditionals | confirmed. True if the denial of the second part conflicts with the first. Philo had a different test, close to today's truth table | [07]; [SEP, Dialectical School](https://plato.stanford.edu/entries/dialectical-school/) §3.1 | text and article | high |

### Plain statement of the first theorem, for a logician to approve

> Take any axioms and rules that a machine could check, strong enough for basic arithmetic with adding and multiplying. If it never contradicts itself, some sentence about whole numbers can be neither proved nor disproved in it. So it leaves an arithmetical question unsettled. Adding that sentence as a new axiom doesn't cure this: the larger system, if consistent, has its own gap. The sentence isn't unprovable everywhere, only there. Nothing here makes truth relative, and the result is itself proved. Gödel published it in 1931 under a stronger condition than consistency. In 1936 Rosser showed that consistency is enough.

Points for the logician: “a machine could check” stands for *effectively axiomatised*; “basic arithmetic” for *contains Robinson's Q*; “never contradicts itself” for *consistent*. The statement never says “true but unprovable”. That needs a further step: of a sentence and its denial, one holds of the whole numbers.

## 3. Texts

| Work | Where exactly | Edition or link | Opened |
| --- | --- | --- | --- |
| Plato, *Meno* | 82b–86b; claim 85d, caution 86b | Lamb, on [Perseus](http://www.perseus.tufts.edu/hopper/text?doc=Perseus%3Atext%3A1999.01.0178%3Atext%3DMeno%3Asection%3D85d) (CC BY-SA) | text |
| Plato, *Republic* | VI 509d–511e; VII 525d, 527a–b, 533c | Shorey, on Perseus (CC BY-SA) | text |
| Aristotle, *Prior Analytics* | I.1, 24b18–20 | Jenkinson 1928, [MIT](https://classics.mit.edu/Aristotle/prior.1.i.html); with Bekker numbers on [Wikisource](https://en.wikisource.org/wiki/The_Works_of_Aristotle/Prior_Analytics/Book_I); Greek, Bekker 1837 | text |
| Stoics, in Diogenes Laertius | VII.71–81; conditional 71 and 73 | Hicks 1925, [Wikisource](https://en.wikisource.org/wiki/Lives_of_the_Eminent_Philosophers/Book_VII) | text |
| Frege, *Die Grundlagen der Arithmetik*, Breslau: Koebner, 1884 | §§3, 26, 46, 57–62, 68, 87, 96 | German, [Gutenberg 48312](https://www.gutenberg.org/cache/epub/48312/pg48312.txt). Austin's English translation is in copyright | text |
| Russell to Frege, 16 June 1902 | whole letter | [BRACERS 53946](https://bracers.mcmaster.ca/53946), German and English. Also van Heijenoort, *From Frege to Gödel* (not opened) | text |
| Gödel, “Über formal unentscheidbare Sätze der *Principia Mathematica* und verwandter Systeme I”, *Monatshefte für Mathematik und Physik* **38** (1931), 173–198 | Satz VI and Satz XI | [10.1007/BF01700692](https://doi.org/10.1007/BF01700692). **No lawful open copy found.** The publisher's page returned an error. A scan on Wikimedia Commons is labelled CC BY by the person who uploaded it, with no sign of the owner's consent, so it wasn't used | not opened; Zach, SEP and Rosser instead |
| Gödel, “Die Vollständigkeit der Axiome des logischen Funktionenkalküls”, *Monatshefte* **37** (1930), 349–360 | — | [10.1007/BF01696781](https://doi.org/10.1007/BF01696781). Not accessible online | not opened; SEP instead |
| Rosser, “Extensions of some theorems of Gödel and Church” (1936) | opening | Cambridge extract | extract |
| Franzén, *Gödel's Theorem: An Incomplete Guide to Its Use and Abuse*, A K Peters, 2005 | — | [10.1201/b10700](https://doi.org/10.1201/b10700). Not accessible online. His own free article, [*Notices of the AMS* 53(4), 2006](https://www.ams.org/notices/200604/fea-franzen.pdf), refused the tool; a person's browser should open it | not opened; Feferman's review instead |
| Benacerraf, “What Numbers Could Not Be”, *Philosophical Review* 74(1), 1965, 47–73 | — | [10.2307/2183530](https://doi.org/10.2307/2183530). Not accessible online | not opened; SEP, Structuralism |
| Benacerraf, “Mathematical Truth”, *Journal of Philosophy* 70(19), 1973, 661–679 | opening | [10.2307/2025075](https://doi.org/10.2307/2025075); opening at [Cambridge](https://doi.org/10.1017/CBO9781139171519.022) | opening only |
| Field, *Science Without Numbers*, 1980; 2nd ed. Oxford, 2016 | — | [record](https://doi.org/10.1093/acprof:oso/9780198777915.001.0001). Not accessible online | not opened; SEP |
| Quine, “On What There Is”, 1948 | the paragraph on commitment; the last pages on “myth” | [Wikisource](https://en.wikisource.org/wiki/On_What_There_Is), public domain in the United States only | text |
| Putnam, *Philosophy of Logic*, 1971 | — | Not accessible online | not opened; SEP and IEP |
| Hardy, *A Course of Pure Mathematics*, 3rd ed. 1921 | ch. IV, Examples XXIII, example 2, printed p. 144 | [Gutenberg 38769](https://www.gutenberg.org/files/38769/38769-pdf.pdf) | text |

**Traps in the references.** Zach's chapter gives volume 37 for the 1931 paper; the publisher's record and the SEP give 38. The IEP dates “What Numbers Could Not Be” to 1968; the journal's record says 1965.

## 4. Missing

1. **Brouwer and intuitionism.** The middle road between discovery and fiction: mathematics is made by the mind, and “true or false” isn't guaranteed for every sentence. It bears on both open questions. Not researched here.
2. **Indian theories of inference.** The [SEP](https://plato.stanford.edu/entries/logic-india/) traces a deductively valid form through Vasubandhu to Dignāga (c. 5th–6th century CE). It asks when one fact is a good reason for another, so logic isn't only Greek.
3. **Tarski on truth.** Arithmetical truth can't be defined inside arithmetic. Gödel seems to have seen this first (SEP §5). It explains why truth and provability come apart.
4. **Logical pluralism.** The [SEP entry](https://plato.stanford.edu/entries/logical-pluralism/) is the direct source for “Is there one correct logic?”, with monism and even nihilism as rivals.
5. **Hardy, *A Mathematician's Apology* (1940), §§22 and 24.** The clearest popular statement of discovery, and about a prime number [25]. The same man printed 1 among the primes in 1921 [24]. By 1940 his list began with 2 (§12).

## 5. The opposing view

**Platonism from science (written so that a defender would accept it).** We don't choose what exists by taste. We look at our best theories of the world and ask what they say there is. Physics speaks of electrons, and we believe in electrons although nobody has held one. The same theories speak of numbers, functions and sets on every page, and it is hard to see how to state them without these. It would be a double standard to accept one half of a theory and call the other half a story. Nor is mathematics only a convenient language. Engineers don't get to pick the answer: a wrong calculation is wrong whoever signs it, and it was wrong before anyone checked. Mathematicians agree across centuries and languages, and correct one another by proof. The simplest account is that they are describing something. That it has no place or weight is no objection: as Frege says, not every object is somewhere. If somebody asks how we could know such things, we can answer that our confidence that seven is prime is far stronger than our confidence in any theory of knowledge that would rule it out. When a philosophical theory and simple arithmetic conflict, it is the theory that should give way.

**The best reply (Field, as reported in [23]).** A tool can be useful without being true. Mathematics may work as a short cut: whatever it lets us conclude about bridges already follows, by a longer route, from what we believe about bridges. That explains the success without the objects.

**The best answer to the reply.** The longer route has been written out for one large piece of physics, Newtonian gravitation. Whether it can be done for quantum mechanics is disputed (Malament 1982 against, Balaguer for). And in some cases the mathematics seems to *explain*: some cicadas come out every 13 or 17 years, and the explanation offered is that these numbers are prime (SEP, Fictionalism). This too is disputed.

## 6. Status

| Question | Label | Defence |
| --- | --- | --- |
| Can a result be proved once and for all? | demonstrated under stated assumptions | Once the axioms and rules are fixed, a correct proof doesn't expire. Whether the axioms are true, or a long proof was checked properly, is another question. |
| Can one consistent system of arithmetic prove every arithmetical truth? | refuted | Hilbert expected a yes, and the theorem says no. Keep the condition *effectively axiomatised*: the set of all arithmetical truths is itself consistent and complete, but no machine could list its axioms. |
| Was seven prime before anyone counted? | open | Whether the *truth* depends on us and whether *numbers exist* are separate questions, and one can say yes to the first without the second (SEP, Platonism §1.4). Platonists, fictionalists and intuitionists still disagree. |
| Is there one correct logic? | open | Monists, pluralists and nihilists all have current defenders (SEP, Logical Pluralism). Note that they mostly argue about validity, not about whether Gödel's theorem holds: it covers intuitionistic systems too (SEP §1.2). |

## 7. Myths

| Myth | Verdict | Source |
| --- | --- | --- |
| Gödel proved that truth is relative | false. Unprovability is relative to a system; truth isn't touched | [19]; SEP §1.1 |
| Gödel proved that mathematics is broken | false. Feferman reports Gödel's own view that 99.9% of mathematics follows from a small settled part of set theory | Feferman's review, last pages |
| Gödel proved that no machine can think | false as stated; the argument has defenders | SEP §6.3 |
| Every system is incomplete | false | [18] |
| Completeness and incompleteness contradict each other | false. The first is about logic: every sentence true in *all* interpretations is provable. The second is about arithmetic theories: some sentences are left undecided | [14]; SEP |
| Logic settles facts | false. It tests whether the conclusion follows; it can't check the premises | [28] |
| One was a prime until the definition was changed | half true. No single change, and never everybody | [26] |
| *Added:* there are truths that can never be proved | false. Any unprovable sentence can be proved in some other system | [19]; SEP §1.1 |
| *Added:* a proof of consistency is worthless or impossible | false. See Gentzen, finding 6 | SEP, Hilbert's Program |
| *Added:* Frege's numbers live in a heaven apart from reason | half true. Objects, yes; independent of reason, no | [08] |

**On one as a prime.** Euclid defines a prime as measured by a unit alone [27], and a number as a multitude of units, so for him one isn't a number at all. In 1921 Hardy's proof about primes starts the list 1, 2, 3, 5, 7, 11 [24]; from the 7th edition (1938) it starts at 2 (Caldwell and Xiong). They call it a matter of choice, not of proof [26], and yet not arbitrary. That is the point for a class: *what “prime” means* was settled by us; *that seven has no other divisors* wasn't. Goldbach's letter of 7 June 1742 also counts 1, according to Caldwell and Xiong's [collection of sources](https://cs.uwaterloo.ca/journals/JIS/VOL15/Caldwell2/cald6.pdf). The scan of the letter has no searchable text, so it wasn't checked.

## 8. The example

A nonconformity report resembles a proof in one way: each step names the rule that licenses it, and a stranger can check it. It fits *valid* and *sound* well: the reasoning can be faultless and the measurement wrong. A specialist would object to two things. First, the finding rests on evidence, so a new measurement can overturn it; no new measurement overturns a proof. Second, matching a case to a clause takes judgement, and in a formal proof nothing does. “It can't say whether the standard is right” is a good picture of *axioms*. It is **not** a picture of Gödel's theorem and mustn't be used as one: the theorem isn't about doubtful axioms but about questions that good axioms leave open. No engineering standard was opened for this, so an engineer should check the wording.

## 9. Explain it

You buy a board game. The rules fit on one page, and anybody can check whether a move is legal. One evening a position comes up, and the page doesn't say who wins. So you write a new rule. A week later another position comes up, and the new page doesn't settle that one either. With most games you could go on until every case was covered. In 1931 Kurt Gödel published a proof that arithmetic isn't like that. Write down any rules for whole numbers that a machine could check, and that never contradict one another. Some question about whole numbers will be left open, and it will happen again after every repair. The rules aren't wrong, only never finished.

(Limits of the picture: a game's rules decide who wins, while many people think that the facts about numbers don't wait for our rules.)

## 10. Not resolved

- **Not opened:** Gödel 1930 and 1931, Franzén, Field, Putnam, Benacerraf 1965, and Benacerraf 1973 after its opening. Nothing here says what they contain on any page.
- **Gödel's rights.** Gödel died in 1978. By the usual rules, as the agent understands them, the 1931 paper leaves copyright in the United States on 1 January 2027 and stays protected until the end of 2048 where the term is life plus 70 years. A person should check.
- **Hardy's *Apology*.** The copy says that it is in the public domain in Canada. It is hosted elsewhere, and in the United States it is probably still protected. Compare the sentence with a printed copy before quoting it: other versions may read “because it is so”.
- **Presburger.** The SEP says 1929; other works may give 1930 for the printed proceedings. Not checked.
- **For a logician:** the plain statement in part 2, word for word; the sentence on condition and Rosser; the label *refuted*; the board game.
- **For a philosopher of mathematics:** whether “independent of reason” is the right gloss of Frege's §26, and how far Putnam shares Quine's argument.
