<!-- Tool: not recorded (imported from research/investigations/specialists/results/logic-and-philosophy-of-maths-verification.md) · Model: not recorded · Date: 2026-12-26 -->

# Logic and philosophy of mathematics: verification notes for an introductory book

Checked on 26 December 2026. Prepared by an AI research assistant, not by a logician or a philosopher of mathematics.

**How to read this file**

- **[Source]** means the claim is in the linked work. The link comes first and the claim second.
- **[My inference]** means I worked it out, or it is my own suggestion. Treat it as unreviewed.
- **[Specialist]** means only a logician or a philosopher of mathematics can settle it. Section 7 gathers those points into questions.
- Quotation marks enclose words I could see in the source. Where I could read a source only through a text extraction tool, I paraphrase and section 6 says so.
- SEP is the *Stanford Encyclopedia of Philosophy*. IEP is the *Internet Encyclopedia of Philosophy*. Both are open access, and their entries are signed by named scholars.
- Much of what follows rests on such encyclopaedia entries. They are good guides to the standard view, but each is one scholar's summary.

---

## 1. RISK OVERVIEW

- **Gödel, the hypotheses:** leaving out any one of "consistent", "mechanically recognisable axioms", "enough arithmetic" or "in that system" turns a true theorem into a false or unsupported claim.
- **Gödel, two theorems treated as one:** the second theorem's standard proofs need a little more arithmetic than the first, and it depends on how "this system is consistent" is written down.
- **Rosser:** his 1936 result strengthens the first theorem only, and it uses a different sentence from Gödel's.
- **Popular summaries:** "every consistent system is incomplete" is false, whereas "some truths can never be proved by anybody" is not shown false but is not what Gödel proved.
- **Minds and machines:** presenting the Lucas–Penrose argument as a result of logic misreports a view that most specialists reject.
- **Platonism:** Gödel was a platonist, but his theorems do not establish platonism.
- **A false menu of rivals:** nominalism, fictionalism and structuralism overlap, so they should not be laid out as mutually exclusive options.
- **Benacerraf:** his two "problems" are challenges, not positions, and they come from two different papers (1965 and 1973).
- **Analogies:** most engineering analogies quietly bring in physical causes, which is exactly what abstract objects are said to lack.
- **Nonconformity reports:** the analogy confuses "breaks a rule" with "does not follow from the axioms", and these are very different failures.
- **What mathematicians believe:** I found no large representative survey, so "most mathematicians are Platonists" should not be stated as a finding.
- **Plato's *Meno*:** the slave-boy passage is about how we come to know, not about whether truths would hold without minds.
- **Primes:** Euclid did not write "there are infinitely many primes", and his proof is not a proof by contradiction overall.

---

## 2. ANSWERS

### Question 1. A plain statement of Gödel's theorems

**Verdict: confirmed, with three small corrections.** Your list of hypotheses is right for the first theorem. The corrections are these: (a) the second theorem needs a little more arithmetic in its standard proofs; (b) it also needs consistency to be expressed in the standard way; (c) Rosser's improvement concerns the first theorem only.

**Statement (116 words). Words in bold cannot be dropped or loosened.**

> *First theorem (Gödel 1931, strengthened by Rosser 1936).* Take any **formal system** that is **consistent**, whose **axioms a mechanical procedure can recognise**, and which **proves**, directly or in translation, **a modest amount of whole-number arithmetic, with both addition and multiplication**. Then **some** sentence in the system's own language can be neither proved nor disproved **in that system**.
>
> *Second theorem (Gödel 1931).* If such a system is **consistent** and proves **slightly more arithmetic**, then it cannot prove, **in that system**, the sentence that expresses its own consistency **in the standard way**.
>
> *Rosser's improvement.* Gödel's original proof of the first theorem assumed something stronger than consistency, called ω-consistency. Rosser used a different sentence and needed only consistency instead.

**What goes wrong if a marked condition is dropped**

| Condition | What happens without it | Basis |
|---|---|---|
| Consistent | The claim is false: an inconsistent system proves every statement, so it leaves nothing undecided. | [Source] SEP, Gödel |
| Axioms mechanically recognisable | The claim is false: take every true sentence of arithmetic as an axiom. That collection decides everything, but no mechanical procedure can recognise it. | [Source] for the second half, Cheng 2020b; [My inference] for spelling out the first half |
| Enough arithmetic, with both operations | The claim is false: Presburger arithmetic (addition only) is complete. | [Source] SEP, Gödel; Cheng 2020b |
| "In that system" | The claim becomes a different one, about absolute unprovability, which the theorem does not address. | [Source] SEP, Gödel |
| "Some" sentence | "Most" or "all important" sentences would be unsupported. | [My inference] |
| Slightly more arithmetic (second theorem) | The standard proofs no longer go through. Some very weak systems do prove their own consistency. | [Source] SEP, Gödel; Cheng 2020a |
| "In the standard way" (second theorem) | The claim is false: with an unusual (Rosser-style) definition of "provable", a system can prove its own "consistency". | [Source] SEP, Gödel; Cheng 2020a |

**Sources**

- https://plato.stanford.edu/entries/goedel-incompleteness/ [Source] First theorem: "Any consistent formal system F within which a certain amount of elementary arithmetic can be carried out is incomplete; i.e., there are statements of the language of F which can neither be proved nor disproved in F."
- Same link. [Source] On the axioms: "there must be an algorithm (an effective method) which enables one to mechanically decide whether a given statement is an axiom or not."
- Same link. [Source] On the difference between the two: "In the case of the second theorem, F must contain a little bit more arithmetic than in the case of the first theorem, which holds under very weak conditions."
- Same link. [Source] On exact strength: a very weak theory called Robinson arithmetic (Q) is enough for the first theorem, while "for the standard proofs of the second theorem, something like PRA, at a minimum, is needed." The system may contain this arithmetic directly or in translation, which is how set theory is covered. SEP adds that there is a version of the second theorem for Q itself, but it is debated whether the sentence used there really expresses consistency.
- https://arxiv.org/abs/1902.05902 [Source] Cheng (2020a), p. 6 of the arXiv version, confirms this from a second author: consistency is enough to show that Gödel's sentence cannot be proved, a stronger condition is needed to show that it cannot be disproved, and Rosser's sentence needs consistency only. Page 16 says that whether the second theorem holds for a theory "depends on how we formulate the consistency statement."

**Where sources differ.** Gödel assumed ω-consistency. Modern statements often say that the weaker "1-consistency" is enough for his sentence. SEP and Cheng both give that refinement. It does not affect the plain statement above.

**If you write "true but unprovable".** [Source] SEP says that Gödel's sentence "is true, provided that F is indeed consistent". Keep that condition in the text. "True" is not needed to state the theorem at all.

**[Specialist]** Whether the statement above is acceptable to a logician word for word, especially "a modest amount" and "slightly more".

**Confidence: high** on the hypotheses; **medium** on my exact wording.

---

### Question 2. False popular versions, and complete consistent theories

**Verdict: corrected.** The two popular sentences fail in different ways.

**"Every consistent system contains truths it cannot prove": false.** There are consistent systems that decide every sentence in their own language.

- https://arxiv.org/abs/2009.04887 [Source] Cheng (2020b), p. 14: the first theorem "does *not* tell us that any consistent theory is incomplete. In fact, there are many consistent complete first-order theories."
- https://plato.stanford.edu/entries/goedel-incompleteness/ [Source] "Thus, one should keep in mind that there are some non-trivial and interesting theories to which Gödel's theorems do not apply."

**"There are truths that can never be proved by anybody": not shown by Gödel's theorems.** I would not write that this sentence is *false*. It is unsupported, and whether it is true is an open philosophical question.

- https://plato.stanford.edu/entries/goedel-incompleteness/ [Source] "A common misunderstanding is to interpret Gödel's first theorem as showing that there are truths that cannot be proved. This is, however, incorrect, for the incompleteness theorem does not deal with provability in any absolute sense, but only concerns derivability in some particular formal system or another."
- Same link. [Source] The reason is almost trivial: for any sentence A that a system cannot prove, there are other systems that can, "(take A as an axiom)". Such a proof need not be convincing. SEP adds that some arithmetical truths are out of reach even of standard set theory (ZFC), so there is "a sense in which such truths are not provable using today's "ordinary" mathematical methods and axioms".
- https://arxiv.org/abs/1902.05902 [Source] Cheng (2020a), p. 9, note 13, reports, citing Horsten and Welch, that there is so far no compelling evidence either for or against absolutely undecidable statements.

**Standard examples of consistent, complete theories. Name each one exactly.**

| Theory | What it covers | Why Gödel's first theorem does not reach it | Source |
|---|---|---|---|
| Presburger arithmetic | Whole numbers with addition, without multiplication | It lacks multiplication | SEP, Gödel; Cheng 2020b, p. 15 |
| Skolem arithmetic | Positive whole numbers with multiplication, without addition | It lacks addition | SEP, Gödel |
| Theory of real closed fields (RCF) | The real numbers with addition and multiplication, in first-order logic | It cannot pick out the whole numbers among the reals | SEP, Gödel; Cheng 2020b, p. 15 |
| Tarski's *first-order* ("elementary") Euclidean geometry | Points and their relations, in first-order logic | It cannot express enough whole-number arithmetic | SEP, Gödel; SEP, Tarski |

- https://arxiv.org/abs/2009.04887 [Source] Cheng (2020b), p. 15, explains the surprising case, RCF: its completeness does not contradict the first theorem "since none of" the natural numbers, the integers and the rationals "is definable in" the real numbers with addition and multiplication.
- https://plato.stanford.edu/entries/tarski/ [Source] Lists among Tarski's results "the completeness and decidability of elementary algebra and geometry".

**Correction to the wording of the question.** "Tarski's axiomatisation of Euclidean geometry" should read "Tarski's *first-order* axiomatisation". [My inference] The system leaves out part of what a reader would call Euclid's geometry. For example, a general statement about polygons with *any whole number* of sides is not a single sentence of the system. **[Specialist]** Please have that example checked.

**A second trap.** "Complete" has two meanings in logic. [My inference] Gödel's *completeness* theorem (1929–30) says that first-order logic proves everything that follows from the axioms in every interpretation. It does not conflict with the incompleteness theorems. A sentence of warning will save readers from a web search that seems to contradict you.

**Confidence: high** on the examples and on the first popular sentence; **high** that the second does not follow from the theorem.

---

### Question 3. What the theorems show about minds, truth and platonism

**Verdict: minds versus machines, not established (disputed by a minority). Truth and proof, partly confirmed. Platonism, not established.**

**(a) Human minds and machines (Lucas–Penrose)**

- https://plato.stanford.edu/entries/goedel-incompleteness/ [Source] "These Gödelian anti-mechanist arguments are, however, problematic, and there is wide consensus that they fail."
- Same link. [Source] The main objection goes back to Hilary Putnam (1960). Gödel's sentence is known to be true only *if* the system is consistent. The argument therefore "requires that the human mind can always see whether or not a given formalized theory is consistent. However, this is highly implausible".
- https://arxiv.org/abs/1902.05902 [Source] Cheng (2020a), p. 5, is more guarded: "Most philosophers and logicians believe that variants of the arguments of Lucas and Penrose are not fully convincing. However, they do not agree so well on what is wrong with arguments of Lucas and Penrose."
- https://iep.utm.edu/lp-argue/ [Source] Sets out the objections and Lucas's replies. Paul Benacerraf (1967) argued that we might be machines whose program is too complex for us to write out our own Gödel sentence.

*Who disagrees, and why*

- **J. R. Lucas** (1961 onwards). https://iep.utm.edu/lp-argue/ [Source] He said that he offered no "simple knock-down proof that minds are inherently better than machines, but a schema for constructing a *dis*proof of any plausible mechanist thesis that might be proposed" (Lucas 1990, as quoted in IEP). He held that human inconsistencies "are mistakes rather than set policies".
- **Roger Penrose** (1989, 1994). https://iep.utm.edu/lp-argue/ [Source] He gave a revised argument and linked it to consciousness and physics.
- **Crispin Wright** (1994, 1995) and **John Searle** (1997). https://plato.stanford.edu/entries/goedel-incompleteness/ [Source] Wright endorsed related ideas from an intuitionist standpoint, and Searle partly defended Penrose against his critics.
- **Gödel himself** claimed only a disjunction. https://iep.utm.edu/lp-argue/ [Source] Either "the human mind (even within the realm of pure mathematics) infinitely surpasses the powers of any finite machine, or else there exist absolutely unsolvable diophantine problems". https://arxiv.org/abs/1902.05902 [Source] Cheng (2020a), p. 9: Gödel believed the first half, but admitted that he could not prove it.

*How strong is "consensus"?* Both statements of consensus are expert judgements. I found no poll of logicians on this point.

**(b) Truth "outside" proof**

- **Supported:** https://plato.stanford.edu/entries/goedel-incompleteness/ [Source] For any one suitable consistent system, some arithmetical truths are not provable in it. SEP: "there are, by Gödel's first theorem, arithmetical truths that are not provable even in ZFC."
- **Not supported:** that some truths lie beyond all possible proof. See question 2.
- **Still open to anti-platonists:** https://plato.stanford.edu/entries/philosophy-mathematics/ [Source] "Even in the face of the incompleteness theorems, it is coherent to maintain that mathematics is the science of formal systems." Horsten then gives the standard objection to that view.
- **Do not blur two cases.** https://plato.stanford.edu/entries/goedel-incompleteness/ [Source] Gödel's sentence is true if the system is consistent. With the continuum hypothesis, by contrast, its independence gives "absolutely no indication whether CH should be considered true, false, or perhaps lacking a truth-value."

**(c) Mathematical platonism**

- https://plato.stanford.edu/entries/goedel-incompleteness/ [Source] Gödel believed in platonism, but he "did not maintain that the incompleteness theorems alone establish Platonism." SEP adds: "It is not a necessary consequence of incompleteness theorems."

**[Specialist]** Whether "wide consensus" is a fair word today, and whether any recent form of the argument deserves a mention.

**Confidence: high** that none of the three conclusions follows from the theorems alone; **medium** on the exact degree of consensus.

---

### Question 4. The major positions

**Verdict: corrected framing, then confirmed.** Two corrections to the plan for this section:

1. **The positions overlap.** Fictionalism is a kind of nominalism. Some structuralism is platonist in spirit and some is nominalist. A diagram with separate boxes would mislead.
2. **Benacerraf's problems have no "defenders" in the sense that a theory has.** I give a summary that people who press the problem would accept.

The summaries are my wording, built from the cited entries.

#### 4.1 Mathematical platonism

- **(a) Summary.** There are mathematical objects, such as numbers and sets; they are abstract, meaning not in space or time and without causal powers. They exist independently of us and our language, thought and practices, so mathematical truths are discovered, not invented.
- **(b) Strongest standard objection.** The access problem. If mathematical objects cannot affect us, it is hard to explain why mathematicians' beliefs about them are reliably true.
- **(c) Source.** https://plato.stanford.edu/entries/platonism-mathematics/ [Source] "Platonism about mathematics (or mathematical platonism) is the metaphysical view that there are abstract mathematical objects whose existence is independent of us and our language, thought, and practices." It calls the objection inspired by Benacerraf (1973) probably the "most influential" one.
- **Do not confuse it with** Plato's own view. [Source] Same link: "Platonism must be distinguished from the view of the historical Plato." Nor with *truth-value realism*, the claim that mathematical statements have objective truth values. Many nominalists accept that claim, at least for arithmetic.

#### 4.2 Nominalism

- **(a) Summary.** Either mathematical objects do not exist at all, or they do not exist as abstract objects. We can make sense of mathematics and its usefulness without being committed to such things.
- **(b) Strongest standard objection.** The indispensability problem. Our best science seems to need mathematics, so the nominalist has to explain that success without mathematical objects.
- **(c) Source.** https://plato.stanford.edu/entries/nominalism-mathematics/ [Source] "Nominalism, in turn, faces the difficulty of having to explain the successful use of mathematics in scientific theorizing."
- **Several kinds.** [Source] The same entry treats fictionalism and modal structuralism as varieties of nominalism.

#### 4.3 Fictionalism

- **(a) Summary.** Mathematical statements, read at face value, do claim to be about abstract objects, just as platonists say. There are no such objects, so taken literally those statements are not true, although they can still be useful and can be correct within "the story of mathematics".
- **(b) Strongest standard objection.** The Quine–Putnam indispensability argument: if mathematics is not true, why should we trust the science that rests on it?
- **(c) Source.** https://plato.stanford.edu/entries/fictionalism-mathematics/ [Source] "By far the most important and widely discussed argument against fictionalism is what's known as the Quine-Putnam indispensability argument".
- **Do not say** that fictionalists think mathematics is a kind of novel. [Source] Same entry: "there is no claim here that mathematical discourse is a kind of fictional discourse."

#### 4.4 Structuralism

- **(a) Summary.** Mathematics describes structures, that is, patterns of relations, and not the inner nature of particular objects. What matters about the number 3 is its place in the number structure.
- **(b) Strongest standard objection.** It depends on the version. For the realist (*ante rem*) version it is the *identity problem*: if positions have only structural properties, two positions that are structurally alike, such as *i* and −*i*, should be one and the same. Realist versions also inherit the access problem.
- **(c) Source.** https://plato.stanford.edu/entries/structuralism-mathematics/ [Source] "The core idea of structuralism concerning mathematics is that modern mathematical theories, always or in most cases, characterize abstract structures". It warns that it is "wrong" to see structuralism "as a unique position or a unified perspective".
- **Two main forms.** [Source] Same entry: Stewart Shapiro's version treats structures as real. Geoffrey Hellman's modal version is "structuralism without structures" and is a form of nominalism.

#### 4.5 Benacerraf's identification problem (1965)

- **(a) Summary.** The whole numbers can be modelled as sets in more than one equally good way, and the models disagree about questions such as whether 1 is a member of 3. Since nothing in arithmetic favours one model, numbers cannot simply *be* any of those sets.
- **(b) Strongest standard objection.** Benacerraf's further step, that numbers are not objects at all, does not follow. Some reply that one reduction is privileged. Structuralists reply that numbers can be objects whose nature is purely structural.
- **(c) Source.** https://plato.stanford.edu/entries/platonism-mathematics/ [Source] Section 3.2 says that both steps of the argument are controversial. https://plato.stanford.edu/entries/philosophy-mathematics/ [Source] Section 4.1 shows competing set-theoretic versions side by side.

#### 4.6 Benacerraf's epistemic access problem (1973)

- **(a) Summary.** The most natural account of mathematical truth makes it a matter of facts about abstract objects. The most natural account of knowledge then leaves it unexplained how we could ever know such facts.
- **(b) Strongest standard objection.** Benacerraf's version relied on a causal theory of knowledge that few now accept. Defenders of the problem reply with Hartry Field's version, which asks only for an explanation of mathematicians' reliability.
- **(c) Source.** https://iep.utm.edu/benacerraf-problem-of-mathematical-truth-and-knowledge/ [Source] "plausible accounts of mathematical truth and plausible accounts of mathematical knowledge appear to be incompatible with each other". https://plato.stanford.edu/entries/philosophy-mathematics/ [Source] "Today few epistemologists hold that the causal theory of knowledge is our best theory of knowledge. But it turns out that Benacerraf's problem is remarkably robust under variation of epistemological theory."
- **It is a dilemma, not simply an attack on platonism.** [Source] IEP presents it as a tension between truth and knowledge. Views that make knowledge easy tend to make truth hard to explain.

**[Specialist]** Whether a defender of each view would sign the two sentences, and whether "strongest objection" is fair for structuralism, where the literature is divided.

**Confidence: high** on the definitions; **medium** on calling any single objection "the strongest".

---

### Question 5. Analogies for each position

**Verdict: not found in the literature as a set; the pairings below are mostly my own suggestions.** SEP itself offers the few marked [Source]. **[Specialist]** A philosopher should approve any that you print.

| Position | Suggested analogy | What it gets right | Exactly where it breaks down |
|---|---|---|---|
| Platonism | Surveying a coastline that was there before the map [My inference] | The surveyor discovers and can be wrong; the map does not make the coast. | Surveying works because light and instruments connect the surveyor to the coast. Abstract objects have no such causal link. That gap is the access problem. |
| Nominalism (Hartry Field's kind) | Falsework under an arch: used during construction, then removed [My inference] | Mathematics may help us to reach physical conclusions without being part of what those conclusions are about. | Falsework is a real object. And in practice nobody has shown that *all* of science can stand with the mathematics removed; that is the disputed point. It does not fit other nominalists. |
| Fictionalism | "The average mum has 2.4 children" [Source: Stephen Yablo's example, reported in SEP, Fictionalism] | A sentence can be useful and informative without there being any such person. | We can translate it into plain facts about real mothers and children. There is no agreed translation of all mathematics into plain facts. It also suits only some fictionalists: others say that mathematicians mean their statements literally. |
| Structuralism | An interface specification: any part that meets it will do [My inference]; or an *office* as distinct from its holder [Source: SEP, Structuralism, on Shapiro] | What matters is the role and its relations, not what fills it. | Parts and office-holders have a nature of their own apart from the role. Pure positions are said to have none, which is what raises the identity problem. |
| Identification problem | The same whole number stored in two different byte orders [My inference] | Both encodings work, and asking which one *is* the number seems misplaced. | With encodings we already assume that there is a number being encoded. Whether there is such a thing is the question at issue. |
| Epistemic access problem | Asking for the signal path between a quantity and the gauge that claims to read it [My inference] | A gauge that is always right with no connection to the quantity needs explaining. | It suggests that the missing link must be causal. Field's version does not assume that; it asks for *some* explanation of reliability. |

**For "would it hold without minds?"** SEP uses an engineering example: https://plato.stanford.edu/entries/platonism-mathematics/ [Source] "Were we to build a bridge across this canyon, say, how strong would it have to be to withstand the powerful gusts of wind?" The point is that we use mathematics freely when reasoning about situations that are not actual, including ones without people.

**Confidence: medium.** The limits follow from the cited entries; the choice of analogies is mine.

---

### Question 6. Is a nonconformity report a fair analogy for axioms and proof?

**Verdict: corrected. It is fair for one point and misleading for the rest.**

**What a nonconformity is.** https://www.era.europa.eu/era-railway-terminology-collection/nonconformity/term_1/international_standard [Source] The European Union Agency for Railways reproduces the definition in ISO/IEC 17021-1:2015: "Non-fulfilment of a requirement". I did not open the ISO text.

**What is fair.** Both activities are relative to something taken as given. A finding against a standard does not show that the standard is good. A proof from axioms does not show that the axioms are true.

**Where it breaks down** [My inference, except where marked]

1. **The failures are different.** A nonconforming part breaks a requirement. A sentence that cannot be derived breaks nothing. It may be true, false or undecided. The nearer match to a nonconformity is an *invalid step* in a proof.
2. **Inspection is not deduction.** An auditor compares the world with a document. A proof checker compares one line with earlier lines. No observation is involved.
3. **"The system cannot prove its own axioms" is wrong as logic.** Every axiom has a one-line proof in its own system. The right point is that such a proof gives no *independent* reason to believe the axiom.
4. **Axioms need not be requirements or truths at all.** https://plato.stanford.edu/entries/frege-hilbert/ [Source] For Frege, axioms are true thoughts about a definite subject. For Hilbert they are reinterpretable: "every theory is only a scaffolding or schema of concepts together with their necessary relations to one another". This dispute deserves a mention, because the analogy silently takes a side.
5. **Two relations get merged.** A structure can *satisfy* axioms, as a part can meet a specification. A sentence can be *derivable* from axioms. The analogy fits the first better than the second, although the question was about the second.
6. **Axioms can be examined from outside.** https://plato.stanford.edu/entries/frege-hilbert/ [Source] Hilbert showed the *relative* consistency of geometry by reinterpreting it inside the theory of real numbers. The assurance is only as good as the background theory.

**Sharper analogies**

- **For derivability: a proof as a game record checked against the rules.** https://plato.stanford.edu/entries/formalism-mathematics/ [Source] The comparison with chess is a standard one, and SEP describes the "game" view of mathematics in those terms. *Its limit* is also standard. [Source] Frege objected: "it is applicability alone which elevates arithmetic from a game to the rank of a science." A chess rule also does not claim to be true.
- **For engineers: design calculations under a code** [My inference]. Given the code's formulas and the assumed loads, the result follows, and a checker can confirm every step without asking whether the code is wise. Whether the code suits this bridge is a separate question, settled by other evidence. This keeps apart *"does it follow?"* and *"are the starting points right?"*, which is the distinction you want. *Its limit:* codes are revised after failures in the world, whereas pure axioms are not normally tested that way.

**My view, marked as mine:** use the design-code version, and keep the nonconformity report as a one-line aside about "relative to a standard".

**[Specialist]** Points 3 and 5, and whether the design-code analogy is safe.

**Confidence: medium.** The philosophical points are sourced; the comparison is my own.

---

### Question 7. What practising mathematicians believe

**Verdict: not found, as far as a representative answer goes.** I found no large, representative survey that measures how many mathematicians are Platonists or formalists. Small studies exist, and they point to a widespread sense that mathematics is objective. That is not the same as platonism.

**Studies of mathematicians**

| Study | Who and where | What was found | Limits |
|---|---|---|---|
| https://doi.org/10.4000/philosophiascientiae.231 Müller-Hill (2009) | Web survey, August to October 2006, posted in internet newsgroups; 214 responses, 76 valid from the target group; mostly USA, Germany and the Netherlands | 61 of 74 (82.4%) said that mathematical knowledge is objective; 13 (17.6%) said that it is not | Self-selected and small; includes people without a doctorate; did not ask about platonism |
| https://doi.org/10.1023/A:1003697329618 Burton (1998); also https://www.exeter.ac.uk/research/groups/education/pmej/pome12/article1.htm | Interviews in 1997 with 70 research mathematicians; the texts that I read do not say where they were based | In the second text, only about one in ten did not take an objectivist stance | I read only the abstract of the journal article. The second text is marked as work in progress and asks not to be quoted, so ask for a published version before relying on it |
| https://openjournals.libs.uga.edu/tme/article/view/1868 Sriraman (2004) | Interviews with 5 mathematicians at one large university in the American Midwest | Four of the five leaned towards platonism | Five people, one university, chosen for their achievements; a side result of a study of creativity |
| https://doi.org/10.1515/krt-2024-0001 Kant (2025) | Interviews, 2017 to 2019, with 28 professional set theorists: 15 at European universities, 11 in the USA, 2 elsewhere | 11 expected one correct universe of sets with new axioms to be found, 11 were pluralists, 6 fitted neither group | One specialism only; the author does not label most interviewees platonist or not |
| https://sites.exeter.ac.uk/pmej/wp-content/uploads/sites/569/2026/03/Jim-Gleason-and-Sadie-Keller-Multifaceted-Conceptions-of-Mathematics-among-Mathematics-Engineering-and-Economics-Faculty.pdf Gleason and Keller (2026) | Ranking of statements about mathematics by 36 academics at one university in the south-eastern USA: 17 in mathematics, 12 in engineering, 7 in economics | Mathematics researchers ranked first a statement about logical systems developed to explain the world; engineers ranked first a statement about tools for practical problems | Very small, one university; not a measure of platonism |
| Same link, reporting Mura (1993) | 106 university teachers of mathematical sciences in Canada, open question | More than a dozen different themes in their definitions of mathematics | Read only through Gleason and Keller |

The Gleason and Keller study is the only one here that compares mathematicians with **engineers**, so it may interest your readers. It is far too small to generalise from.

**Fieldwork.** https://www.spektrum.de/rezension/buchkritik-zu-die-innenwelt-der-mathematik/570670 [Source] Klaus Volkert's review describes Bettina Heintz's *Die Innenwelt der Mathematik* (2000), based on interviews at the Max Planck Institute for Mathematics in Bonn, Germany. The book is a sociological field study, in German. The review does not say how many people were interviewed.

**Impressions, not data**

- https://plato.stanford.edu/entries/philosophy-mathematics/ [Source] Paul Bernays (1935) said that every working mathematician is a platonist. Horsten adds that when questioned by a philosopher off duty, the mathematician "is apt to shuffle her feet and withdraw to a vaguely non-platonistic position."
- https://plato.stanford.edu/entries/formalism-mathematics/ [Source] Alan Weir's impression points the other way: a game-like formalism is "often the position to which philosophically naïve respondents will gesture towards, when pestered by questions as to the nature of mathematics." Two experts, two impressions, no count.
- The well-known remark that the mathematician is a Platonist on weekdays and a formalist on Sundays comes from Davis and Hersh. It is a witticism from one book. I met it only through Burton's text.

**Philosophers are a different population.** Do not use these as figures for mathematicians.

- https://survey2020.philpeople.org/survey/results/4818 [Source] PhilPapers Survey 2020, 1,639 respondents on abstract objects: 38.4% accepted or leaned towards Platonism and 41.9% towards nominalism.
- https://survey2020.philpeople.org/survey/results/5030 [Source] The same survey on the foundations of mathematics, 600 respondents: structuralism 21.2%, constructivism or intuitionism 15.3%, set-theoretic 15.3%, logicism 11.8%, formalism 6.2%, undecided 23.3%.
- https://survey2020.philpeople.org/survey/design/population [Source] The target group was 7,685 philosophers, most of them in Australia, Canada, Ireland, New Zealand, the UK and the USA.

**Why the evidence is thin.** https://www.math.uni-hamburg.de/home/loewe/Publ/pmp2007.lmmh.published.pdf [Source] Löwe, Müller and Müller-Hill: "Empirical research in philosophy of mathematics is rare."

**Where I looked.** General web searches for surveys, questionnaires and interviews with mathematicians; SEP; the *Philosophy of Mathematics Education Journal*; OpenEdition; arXiv; the PhilPapers survey site; and the University of Konstanz repository. I did not search subscription databases such as MathSciNet or Scopus.

**What I could not open.** Grigutsch and Törner (1998), on the "world views" of mathematics held by university teachers, looks like the most relevant study that I did not read. The University of Duisburg-Essen repository stopped my browser with a security check, so I report nothing from it.

**Confidence: medium** that no large representative survey exists; **high** that the studies above cannot support a claim about "most mathematicians".

---

### Question 8. *Meno*, Frege and primes

**Verdict: confirmed as useful examples, with caveats that change how each may be used.** None of the three proves that mathematics would hold without minds.

**The question itself**

- https://plato.stanford.edu/entries/platonism-mathematics/ [Source] "Had intelligent life never existed, there would have been no laws, contracts, or marriages—yet the mathematical truths would have remained the same." Linnebo says that the matching claim about mathematical *objects* is "accepted by most analytic philosophers", but doubts that it captures everything platonists mean by independence.
- So agreeing that "7 would still be prime" does not make the reader a platonist. [My inference, from the same entry's distinction between objects and truth values]
- https://plato.stanford.edu/entries/psychologism/ [Source] There is an old dissent. Christoph Sigwart argued that only assertions or opinions can be true or false: "When no judgments have been made, then there is nothing of which "true" or "false" could be predicated." He granted that the planets moved as they do before Newton.
- Intuitionists such as Brouwer took numbers to be mental constructions. https://plato.stanford.edu/entries/philosophy-mathematics/ [Source] "The natural numbers are mental constructions".

**Plato's *Meno***

- **It is about learning.** https://iep.utm.edu/meno-2/ [Source] The lesson answers a puzzle about how inquiry is possible, and introduces the idea that learning is recollection. [My inference] It assumes that there is a right answer; it does not argue that the answer would exist without minds.
- **It is not a report of an event.** [Source] Same link: "The *Meno* is a philosophical fiction, based on real people who took part in important historical events."
- **Socrates leads the boy.** [Source] Same link: "Here, Socrates clearly asks "leading questions," and eventually even shows the slave the answer in the form of a question". Rawson adds that Socrates still helps him to work out the reasoning.
- **It does not show a previous life.** [Source] Same link: "But the geometry lesson with the slave clearly does not demonstrate the reminding of something that was learned in a previous life."
- **The boy is not a blank slate.** https://classics.mit.edu/Plato/meno.html [Source] Socrates first checks: "He is Greek, and speaks Greek, does he not?" (Jowett's translation).
- **He does not yet *know*.** [Source] Same link: the notions "have just been stirred up in him, as in a dream".
- **Socrates limits his claim.** [Source] Same link: "Some things I have said of which I am not altogether confident."
- **Say "enslaved boy" or "Meno's slave".** [My inference] "Slave boy" is standard in the literature, but a modern reader may deserve a word about the setting.

**Frege's anti-psychologism**

- **What he argued.** https://plato.stanford.edu/entries/psychologism/ [Source] Psychological logic confuses being true with being taken to be true. Frege's image, as translated there: the laws of truth "are boundary stones set in an eternal foundation, which our thought can overflow but never displace".
- **What he did not deny.** [Source] Same link: he granted that some experience may be needed to *learn* mathematics. His point was that it cannot *justify* mathematical truths.
- **It is contested.** [Source] Same link: "many recent re-evaluations of turn-of-the-century antipsychologism conclude that Frege's and Husserl's arguments are question-begging."
- **His own system failed.** https://plato.stanford.edu/entries/philosophy-mathematics/ [Source] Russell showed that Frege's Basic Law V leads to a contradiction. [My inference] That damages his attempt to derive arithmetic from logic; it does not by itself refute his case against psychologism.
- **He is not a neutral guide to his opponents.** https://plato.stanford.edu/entries/formalism-mathematics/ [Source] Alan Weir, citing recent scholarship, says that "the formalism Frege attacks is a straw man position".

**Prime numbers**

- **The definition is partly a choice.** https://arxiv.org/abs/1209.2007 [Source] Caldwell and Xiong, p. 1: whether 1 is prime "is a matter of definition, so a matter of choice, context and tradition, not a matter of proof. Yet definitions are not made at random". [My inference] Once the definition is fixed, what follows from it is not a matter of choice. That contrast is a good teaching point.
- **Euclid did not write "infinitely many".** https://mathcs.clarku.edu/~djoyce/elements/bookIX/propIX20.html [Source] *Elements* IX.20 reads: "Prime numbers are more than any assigned multitude of prime numbers."
- **The proof as a whole is not by contradiction.** https://arxiv.org/abs/1202.3670 [Source] Meštrović, p. 5: "Euclid's proof is often said to be "indirect" or "by contradiction", but this is unwarranted". It shows how to find a new prime from any finite list. One step inside it does use contradiction.
- **The new number need not be prime.** [My calculation] 2 × 3 × 5 × 7 × 11 × 13 + 1 = 30,031 = 59 × 509. The proof needs only a new prime *factor*.
- **"There are infinitely many primes" does not settle the philosophy.** https://plato.stanford.edu/entries/fictionalism-mathematics/ [Source] On Field's view, such a sentence can be "true in the story of mathematics" without there being any numbers.

**[Specialist]** The reading of the *Meno* (a historian of ancient philosophy would be the right person) and the status of Frege's argument today.

**Confidence: high** on the texts and the primes; **medium** on the balance of opinion about Frege.

---

## 3. DOS AND DON'TS

| Topic | Common mistake or risk | Why | Evidence-based practice |
|---|---|---|---|
| Statement of the first theorem | "Every consistent system is incomplete" | Presburger arithmetic and other systems are consistent and complete | Give all the conditions every time, or say "any consistent system of the relevant kind" after defining the kind |
| "True but unprovable" | Dropping "in that system" and "if the system is consistent" | The sentence is provable in other systems, and its truth depends on consistency | Write "true, if the system is consistent, but not provable in that system" |
| Second theorem | "Mathematics can never be shown to be consistent" | SEP says it does not rule out a conclusive argument for a theory's consistency by other means; Gentzen proved arithmetic consistent using a stronger principle | Say "cannot prove its own consistency, stated in the standard way" |
| Rosser | Crediting him with a new version of both theorems, or saying that he fixed Gödel's sentence | He built a different sentence, for the first theorem | One clause: "Rosser showed in 1936 that consistency alone is enough" |
| Complete theories | "Euclidean geometry is complete" with no qualification | The result is about Tarski's first-order system | Add "first-order" or "elementary", with one line of explanation |
| Minds and machines | "Gödel proved that the mind is not a computer" | Wide consensus that the argument fails; Gödel claimed only a disjunction | Present it as a disputed argument, name Lucas and Penrose, and give the consistency objection |
| Platonism | Using Gödel's theorems as proof of platonism | Not a consequence of the theorems, and Gödel did not say that it was | Separate what Gödel proved from what Gödel believed |
| Naming the views | Treating "Platonism" as Plato's doctrine | The modern label is a purely metaphysical claim | Use a lower-case "platonism" and say so once |
| Map of positions | Four boxes, choose one | The positions overlap | Ask two questions instead: do the objects exist, and are the statements literally true? |
| Fictionalism | "Maths is just a story" | Fictionalists make no such claim about the genre | Say "useful, but not literally true" |
| Benacerraf | Merging the two problems | Different papers and different targets | Give the date each time: 1965 (identification) and 1973 (access) |
| Analogies | Letting the picture carry the argument | Each one imports something physical | State the breaking point in the same paragraph |
| Nonconformity reports | "The system cannot prove its axioms" | Each axiom is trivially provable in its own system | Say "a proof from the axioms gives no independent support for the axioms" |
| Mathematicians' beliefs | "Most mathematicians are Platonists" | No representative survey found | Say "small studies suggest a strong sense that mathematics is objective", with the numbers |
| Survey figures | Quoting PhilPapers figures for mathematicians | They come from philosophers | Name the population in the same sentence as the figure |
| *Meno* | "Plato shows that maths exists without us" | The passage is about inquiry and learning | Use it to ask how the boy could come to see the answer |
| Frege | Presenting anti-psychologism as settled | Several recent critics call the arguments question-begging | Say that it was very influential and is still debated |
| Primes | "Multiply the primes, add one, and you get a new prime" | 30,031 = 59 × 509 | Say "a number whose prime factors are all new" |

---

## 4. DETAILS

1. https://plato.stanford.edu/entries/goedel-incompleteness/ Gödel came upon incompleteness in 1930 while trying to *contribute* to Hilbert's programme, not to destroy it.
2. Same link. The sentences produced by Gödel's method are, in ordinary terms, extremely complicated formulas with no intuitive meaning. Later mathematicians found more natural examples.
3. Same link. In July 1932 Alonzo Church suggested in a letter that Gödel's results might not apply to his own new system. That system was later shown to be inconsistent.
4. https://arxiv.org/abs/1902.05902 Some very weak systems *can* prove their own consistency. Dan Willard built examples that cannot prove that every number has a successor (p. 17).
5. Same link. According to Cheng in 2020, it was still an open problem whether Fermat's Last Theorem can be proved in ordinary (Peano) arithmetic (p. 10, note 14).
6. https://plato.stanford.edu/entries/frege-hilbert/ In a letter to Frege of 29 December 1899, Hilbert said that his geometrical axioms could just as well be about "love, law, chimney-sweep", so long as the relations held.
7. https://arxiv.org/abs/1209.2007 In the first six editions of his textbook, from 1908 to 1933, G. H. Hardy presented Euclid's proof with a list of primes that began with 1 (p. 7).
8. https://mathcs.clarku.edu/~djoyce/elements/bookIX/propIX20.html Euclid proves the result about primes with just three primes, A, B and C, standing for any number of them.
9. https://arxiv.org/abs/1202.3670 Start with 2 and keep taking the smallest prime factor of "the product so far, plus one": 2, 3, 7, 43, 13, 53, 5 and so on. Nobody knows whether every prime turns up (p. 5).
10. https://plato.stanford.edu/entries/formalism-mathematics/ Alan Weir's SEP entry openly corrects itself: he writes "*mea culpa*" for having repeated, in earlier versions, Frege's distorted account of the formalists.

---

## 5. NEVER

- **Never say that Gödel proved that all systems are incomplete.** Several well-known consistent systems are complete.
- **Never say that he found truths that nobody can ever prove.** The theorem concerns one system at a time.
- **Never state the first theorem without "consistent".** An inconsistent system proves everything.
- **Never say that the theorems make mathematics uncertain, or that "anything goes".** They are themselves proved theorems, and they leave ordinary proofs untouched. [My inference; SEP warns more generally against loose uses]
- **Never say that the second theorem shows that arithmetic may well be inconsistent.** It limits what a system can prove about itself. It is not evidence of a contradiction.
- **Never say that the theorems prove that human minds surpass computers, or that computers surpass minds.** Neither follows.
- **Never say that they prove platonism, God or the limits of reason.** https://plato.stanford.edu/entries/goedel-incompleteness/ SEP treats religious and mystical uses as resting on misunderstandings.
- **Never apply them by analogy to law, politics or organisations as though the theorem covered them.** These are not formal systems containing arithmetic. [My inference]
- **Never confuse the incompleteness theorems with Gödel's completeness theorem, or with the independence of the continuum hypothesis.** They are different results.
- **Never say that axioms are "self-evident truths" as if that were the only view.** On Hilbert's view they are conditions that many different structures can satisfy.
- **Never say that axioms are "arbitrary".** They can be chosen freely in principle, but they are assessed for consistency, fruitfulness and fit. https://plato.stanford.edu/entries/philosophy-mathematics/ describes Gödel's appeal to such "extrinsic evidence".
- **Never say that philosophers have settled whether numbers exist.** In the PhilPapers Survey 2020 they were close to evenly split.
- **Never let one mathematician's remark stand for the profession.** The evidence does not allow it.

---

## 6. SOURCES

"Read" means that I read the parts named. "Text tool" means that I saw the work only through a tool that extracts and summarises the text, so I do not quote it.

**Opened: encyclopaedia entries**

1. Raatikainen, Panu. "Gödel's Incompleteness Theorems." *Stanford Encyclopedia of Philosophy*, 2013, revised 8 October 2025. https://plato.stanford.edu/entries/goedel-incompleteness/ Read: introduction, sections 1 to 2, parts of 3 and 4, sections 5 and 6.
2. Linnebo, Øystein. "Platonism in the Philosophy of Mathematics." *SEP*, 2009, revised 28 March 2023. https://plato.stanford.edu/entries/platonism-mathematics/ Read: sections 1 to 4.
3. Bueno, Otávio. "Nominalism in the Philosophy of Mathematics." *SEP*, 2013. https://plato.stanford.edu/entries/nominalism-mathematics/ Read: sections 1 to 3.1.
4. Balaguer, Mark. "Fictionalism in the Philosophy of Mathematics." *SEP*, 2008, revised 23 July 2018. https://plato.stanford.edu/entries/fictionalism-mathematics/ Read: introduction to section 2.4.
5. Reck, Erich, and Georg Schiemer. "Structuralism in the Philosophy of Mathematics." *SEP*, 2019, revised 17 September 2025. https://plato.stanford.edu/entries/structuralism-mathematics/ Read: introduction to section 2.1.
6. Horsten, Leon. "Philosophy of Mathematics." *SEP*, 2007, revised 25 January 2022. https://plato.stanford.edu/entries/philosophy-mathematics/ Read: sections 1 to 4.1 (part).
7. Weir, Alan. "Formalism in the Philosophy of Mathematics." *SEP*, 2011, revised 20 February 2024. https://plato.stanford.edu/entries/formalism-mathematics/ Read: sections 1 to 3 (part).
8. Blanchette, Patricia. "The Frege-Hilbert Controversy." *SEP*, 2007, revised 7 March 2024. https://plato.stanford.edu/entries/frege-hilbert/ Read: sections 1 to 3.
9. Kusch, Martin. "Psychologism." *SEP*, 2007, revised 22 February 2024. https://plato.stanford.edu/entries/psychologism/ Read: sections 1 to 6 and the start of 7.
10. Gómez-Torrente, Mario. "Alfred Tarski." *SEP*, 2006, revised 28 January 2023. https://plato.stanford.edu/entries/tarski/ Read: introduction and part of section 2.
11. Megill, Jason. "The Lucas-Penrose Argument about Gödel's Theorem." *Internet Encyclopedia of Philosophy*, no date shown. https://iep.utm.edu/lp-argue/ Read in full.
12. Nutting, Eileen S. "The Benacerraf Problem of Mathematical Truth and Knowledge." *IEP*, no date shown. https://iep.utm.edu/benacerraf-problem-of-mathematical-truth-and-knowledge/ Read: sections 1 and 2.
13. Rawson, Glenn. "Plato: *Meno*." *IEP*, no date shown. https://iep.utm.edu/meno-2/ Read: sections 1 and 2.

**Opened: papers, books and texts**

14. Cheng, Yong (2020a). "Gödel's Incompleteness Theorem and the Anti-Mechanist Argument: Revisited." *Studia Semiotyczne* 34(1), 159–182. https://doi.org/10.26333/sts.xxxiv1.07 Read: arXiv version, https://arxiv.org/abs/1902.05902, pp. 1–10 and 16–18. Page numbers above are those of the arXiv version.
15. Cheng, Yong (2020b). "Current Research on Gödel's Incompleteness Theorems." arXiv:2009.04887, version 2, December 2020. https://arxiv.org/abs/2009.04887 Read: pp. 14–15; p. 23 by text tool.
16. Caldwell, Chris K., and Yeng Xiong (2012). "What Is the Smallest Prime?" *Journal of Integer Sequences* 15, Article 12.9.7. https://arxiv.org/abs/1209.2007 Read: arXiv version, pp. 1 and 7; the rest by text tool.
17. Meštrović, Romeo. "Euclid's Theorem on the Infinitude of Primes: A Historical Survey of Its Proofs (300 B.C.–2022) and Another New Proof." arXiv:1202.3670, version 4. https://arxiv.org/abs/1202.3670 Read: pp. 5–7; the rest by text tool.
18. Euclid. *Elements*, Book IX, Proposition 20. Online edition by David E. Joyce, Clark University. https://mathcs.clarku.edu/~djoyce/elements/bookIX/propIX20.html Read in full.
19. Plato. *Meno*. Translated by Benjamin Jowett. The Internet Classics Archive, MIT. https://classics.mit.edu/Plato/meno.html Read: the geometry lesson and what surrounds it, in the archive's plain-text version.
20. Müller-Hill, Eva (2009). "Formalizability and Knowledge Ascriptions in Mathematical Practice." *Philosophia Scientiæ* 13(2), 21–43. https://doi.org/10.4000/philosophiascientiae.231 Read: sections 1 to 4.4.
21. Burton, Leone (1998). "The Practices of Mathematicians: What Do They Tell Us about Coming to Know Mathematics?" *Educational Studies in Mathematics* 37, 121–143. https://doi.org/10.1023/A:1003697329618 **Abstract only**, by text tool.
22. Burton, Leone. "Epistemology, Philosophy and Pedagogy of Mathematics." *Philosophy of Mathematics Education Journal* 12, no date noted. https://www.exeter.ac.uk/research/groups/education/pmej/pome12/article1.htm Read in full. Marked as work in progress, not for quotation.
23. Sriraman, Bharath (2004). "The Characteristics of Mathematical Creativity." *The Mathematics Educator* 14(1). https://openjournals.libs.uga.edu/tme/article/view/1868 Text tool.
24. Kant, Deborah (2025). "The Multiverse View and Set-Theoretic Practice." *Kriterion – Journal of Philosophy* 39(1–2), 49–74. https://doi.org/10.1515/krt-2024-0001 Text tool, from the University of Konstanz repository. The same counts are in the author's 2024 conference slides, also by text tool: https://collog2024.conf.tuwien.ac.at/wp-content/uploads/2024/10/slides-kant.pdf
25. Gleason, Jim, and Sadie Keller (2026). "Multifaceted Conceptions of Mathematics among Mathematics, Engineering, and Economics Faculty." *Philosophy of Mathematics Education Journal* 43. Link in question 7. Read: pp. 1–12.
26. Löwe, Benedikt, Thomas Müller and Eva Müller-Hill. "Mathematical Knowledge as a Case Study in Empirical Philosophy of Mathematics." https://www.math.uni-hamburg.de/home/loewe/Publ/pmp2007.lmmh.published.pdf **First page only.**
27. Bourget, David, and David J. Chalmers. *The 2020 PhilPapers Survey.* https://survey2020.philpeople.org/survey/results/4818 and https://survey2020.philpeople.org/survey/results/5030 Read: both results pages; the target-population page by text tool.
28. Volkert, Klaus (2001). Review of Bettina Heintz, *Die Innenwelt der Mathematik*. *Spektrum der Wissenschaft*, January 2001. https://www.spektrum.de/rezension/buchkritik-zu-die-innenwelt-der-mathematik/570670 Text tool.
29. European Union Agency for Railways. Terminology entry "nonconformity", reproducing ISO/IEC 17021-1:2015. https://www.era.europa.eu/era-railway-terminology-collection/nonconformity/term_1/international_standard Read in full.

**Known only through the works above; I did not open them**

- Through SEP or IEP: Gödel 1931 and the 1951 Gibbs lecture; Rosser 1936; Putnam 1960; Lucas 1961 and 1990; Benacerraf 1965, 1967 and 1973; Field 1989; Penrose 1989 and 1994; Wright 1994 and 1995; Searle 1997; Bernays 1935; Frege 1884, 1893 and 1903; Sigwart 1921; Yablo's "average mum" example; the works of Shapiro and Hellman; Hilbert's letter to Frege of 1899; Gentzen's consistency proof; Church's letter of 1932.
- Through Cheng 2020a: Willard's systems; Horsten and Welch 2016.
- Through Burton: Davis and Hersh 1983. Through Gleason and Keller: Mura 1993.

**Tried and not opened**

- Grigutsch and Törner (1998), "World Views of Mathematics Held by University Teachers of Mathematics Science": the site's security check stopped me.
- Raatikainen (2005), "On the Philosophical Relevance of Gödel's Incompleteness Theorems", at cairn.info: access refused.
- Feferman (2006), in the *Notices of the American Mathematical Society*: access refused.
- Mura (1993), and the publisher's page for Heintz (2000), both at Springer: the pages did not open.
- Sriraman (2004), "The Influence of Platonism on Mathematics Research and Theological Beliefs", *Theology and Science* 2(1): access refused. The title suggests that it bears directly on question 7.
- Heintz (2000): a text tool returned part of the book from a copy on a University of Edinburgh web page. I could not tell whether that copy is authorised, so I have not used it. Pages 39–40 seem to be the relevant ones; please check them in the published edition.

**Set aside**

- "The Geometry in Plato's *Meno*", arXiv:2111.03946: withdrawn by its authors, so do not cite it.

---

## 7. ONLY A PERSON

*Ready to send. The first three are for a logician, the last three for a philosopher of mathematics.*

1. Is every sentence of the following statement for general readers true exactly as written, and are "a modest amount" and "slightly more" acceptable, or would you change them?

   > First theorem (Gödel 1931, strengthened by Rosser 1936). Take any formal system that is consistent, whose axioms a mechanical procedure can recognise, and which proves, directly or in translation, a modest amount of whole-number arithmetic, with both addition and multiplication. Then some sentence in the system's own language can be neither proved nor disproved in that system.
   >
   > Second theorem (Gödel 1931). If such a system is consistent and proves slightly more arithmetic, then it cannot prove, in that system, the sentence that expresses its own consistency in the standard way.
   >
   > Rosser's improvement. Gödel's original proof of the first theorem assumed something stronger than consistency, called ω-consistency. Rosser used a different sentence and needed only consistency instead.

2. In an introductory book I give Presburger arithmetic, the theory of real closed fields and Tarski's first-order geometry as consistent, complete theories. What is the shortest accurate explanation of why Gödel's first theorem does not apply to the last two, and is there an ordinary geometrical statement that Tarski's system cannot express?
3. For engineering students I compare a formal proof to design calculations checked against a code: the checker confirms that the result follows, not that the code is right. Does this mislead about axioms, derivability or models in any way that I should correct in the text?
4. Would you, or a colleague who defends the view, accept each of these short summaries, and have I named the objection that specialists now take most seriously?

   - *Platonism.* There are mathematical objects, such as numbers and sets; they are abstract, meaning not in space or time and without causal powers. They exist independently of us and our language, thought and practices, so mathematical truths are discovered, not invented. Main objection given: the access problem (how could we know about objects that cannot affect us?).
   - *Nominalism.* Either mathematical objects do not exist at all, or they do not exist as abstract objects. We can make sense of mathematics and its usefulness without being committed to such things. Main objection given: indispensability (science seems to need mathematics).
   - *Fictionalism.* Mathematical statements, read at face value, do claim to be about abstract objects, just as platonists say. There are no such objects, so taken literally those statements are not true, although they can still be useful and can be correct within "the story of mathematics". Main objection given: the Quine–Putnam indispensability argument.
   - *Structuralism.* Mathematics describes structures, that is, patterns of relations, and not the inner nature of particular objects. What matters about the number 3 is its place in the number structure. Main objection given: the identity problem for the realist version, such as i and −i.

5. How would you describe the present state of opinion on the Lucas–Penrose argument in one sentence, and is there a recent defence that a fair introduction should mention?
6. When an introductory book asks whether mathematical truths would hold if there were no minds, what is the most common mistake that you see in the use of Plato's *Meno*, of Frege, or of prime numbers, and which example would you use instead?
