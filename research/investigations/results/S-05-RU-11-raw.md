# S-05 · RU-11: Science and its limits (raw answer)

- **Tool:** Claude Code, one agent, web search and `tools/local/passages.py`
- **Model:** Claude Opus 5.6
- **Date:** 2026-12-24
- **Passages:** [`research/refs/RU-11.json`](../../refs/RU-11.json), 31 entries, all `ok` on that date. `[01]` below means entry RU-11-01.

AI output is a lead, not a source. “Opened” means that the text itself was read, not a search result. “Through the SEP” means that the author's words were read as quoted in the *Stanford Encyclopedia of Philosophy*, not in the author's book.

## 1. Summary

“Believe only what science can prove” fails its own test. That refutes the sentence, not every form of scientism: Ladyman defends a stance based on science's record, and says openly that it is one. The positivists saw the difficulty themselves. Carnap offered the criterion of meaning as a proposal, and their own group loosened it several times. Ayer's 1946 repair failed too. Popper was no positivist, and his test was never about meaning. Hume never uses the word “induction” in the two sections cited, and doesn't tell anybody to distrust experience. Duhem wrote about physics; Quine widened the claim to all knowledge. Kuhn denied that rival theories can't be compared, but also denied that science gets closer to the truth. The 2015 replication figures are right and their meaning is disputed. A retraction isn't a verdict of fraud, and papers go on being cited after it.

## 2. Findings

| # | Claim | Verdict | Source | Opened | Confidence and why |
| --- | --- | --- | --- | --- | --- |
| 1 | Hume sets out the problem of induction in *Treatise* 1.3.6 and *Enquiry* 4 | confirmed. The clearest statements are T 1.3.6.11 and E 4.19 | [01] [02] | both sections | high |
| 2 | He calls it “induction” | no. The word isn't in either section | [01] [02] | both sections, searched | high |
| 3 | Hume says that we shouldn't trust experience | false. Only “a fool or madman” would dispute its authority; he asks what gives it that authority. His answer is custom | [03]; [SEP, Induction](https://plato.stanford.edu/entries/induction-problem/) | text; article | high on the text. Whether his conclusion is sceptical or only descriptive is disputed |
| 4 | Nobody raised the doubt before Hume | false. A 14th-century Sanskrit survey reports that the Cārvākas attacked inference from smoke to fire with a regress | [04] | chapter 1 in English | high that the text says so; medium on what the Cārvākas held, because the reporter is an opponent |
| 5 | The positivists told believers that they were wrong | corrected. Their manifesto says that they don't answer “that is false” but ask what is meant. By the same rule “there is no God” is meaningless too | [07] | parts II and IV in German | high |
| 6 | They despised art, feeling and mysticism | corrected. The manifesto says that metaphysics can express a feeling for life, and that art, poetry and music are the right means for it | [07] | same | high |
| 7 | They were political | half true. The manifesto links the scientific outlook with school reform and with the reorganisation of society. The Circle wasn't of one mind | [07]; [SEP, Vienna Circle](https://plato.stanford.edu/entries/vienna-circle/) | same; article | high |
| 8 | They never noticed that their principle fails its own test | false. The criterion was offered as a proposal about language, not as an empirical claim. The SEP adds that some members may have understood it in a way open to the objection | [09] | article | high for Carnap, medium for the others |
| 9 | An outsider's refutation ended verificationism | corrected. Much of the damage was done from inside: Hahn, Carnap and Neurath had dropped conclusive verification by about 1931, and Hempel later gave up the search for a test sentence by sentence | [SEP, Vienna Circle](https://plato.stanford.edu/entries/vienna-circle/) § 3.1; Carnap's opening [08] | article; extract | high |
| 10 | Ayer's new introduction (1946) “gives up” the principle | corrected. He amended it. Church showed in 1949 that the new version also lets in almost anything. Ayer went on linking meaning to evidence | [11] | article, not the book | high through the SEP |
| 11 | Popper was a positivist | false. The SEP says so directly, and quotes him setting himself apart from “the positivist” | [13] | article | high |
| 12 | For Popper, what can't be falsified is meaningless | false. He complained of being read that way in a note to the English edition | [12] | his words through Kragh, who gives p. 50 | high |
| 13 | Popper thought that one contrary result kills a theory | false. The same note rejects “conclusive” falsifiability | [12] | same | medium: the note wasn't seen in his book |
| 14 | Duhem and Quine say the same thing | corrected. Duhem speaks of experiments in physics, and lets “good sense” end the dispute. Quine extends the point to all knowledge, logic included | [05] [06] [14] | Duhem in French; Quine through the SEP | high |
| 15 | So any theory can be kept, whatever happens | doesn't follow. Duhem says that a day comes when good sense decides, though logic doesn't forbid going on | [06] | text | high |
| 16 | There is no agreed definition of science | confirmed for the general criterion. On particular cases, such as astrology and homeopathy, agreement is wide | [17] | article | high as Hansson's judgement; it isn't a survey |
| 17 | Kuhn said that rival theories can't be compared | false. “Incommensurable” means without a common measure | [16] | article | high |
| 18 | Kuhn said that science is just opinion | false, and he complained about it. But he did deny that later theories are closer to the truth, so the critics weren't only misreading | [15] [16] | opening of his essay; article | high |
| 19 | Realism and anti-realism are a live dispute | confirmed. Putnam: the success of science would be a miracle. Van Fraassen: a theory need only be right about what can be observed, and successful theories are the survivors | [18] [19] | both through the SEP | high |
| 20 | Haack's essay dates from 2012 | corrected. A Spanish translation came first (2010); the English text appeared in 2012 | [22] | the Spanish printing, with her English abstract | high |
| 21 | Nobody defends scientism | false. Rosenberg accepts the name. Ladyman defends a “humane” form that values the arts | [20] [21] | both texts | high |
| 22 | Only a minority of psychology studies replicated | confirmed, with its measures: 100 studies from three journals; 97% of the originals and 36% of the replications were significant; 39% were judged to have replicated; the effects were about half as large | [23] | authors' manuscript | high. The authors call the sample “quasi-random”, from three journals, so it doesn't speak for all psychology |
| 23 | The study shows that psychology is unreliable | disputed. Gilbert and others blame differences between the studies, low power and the handling of error. The authors answer that neither optimism nor pessimism is yet warranted | [24]; [Anderson et al. 2016](https://doi.org/10.1126/science.aad9163) | Gilbert's reply; abstract of the authors' response | high that it is disputed |
| 24 | A retraction means fraud | false. It may be honest error, a naive mistake or misconduct. Its purpose is to correct the record, not to punish | [25] | COPE 2019 | high |
| 25 | Only the authors can ask for one | false. Authors, institutions, readers and editors can. The editor may retract although the authors object | [26] [27] | COPE 2019 | high for journals that follow COPE. It is guidance, not law |
| 26 | A retracted paper disappears | false. It normally stays online, marked as retracted, with a notice that says who retracted it and why | COPE 2019, same file as [25] | text | high on the rule, medium on practice |
| 27 | A paper retracted in May could go unnoticed until late August | very plausible. In one field, 19 of 478 citing articles (4%) mentioned the retraction. In another study, of one retracted paper, 96% of 112 later citations didn't | [29]; [University of Illinois on Schneider et al. 2020](https://news.illinois.edu/retracted-scientific-paper-persists-in-new-citations-study-finds/) | full text; press release | high |
| 28 | COPE's 2019 guidelines are the current ones | no. A new version came out in 2025. It still sets no deadline | [28] | news report, not the guidelines | high |
| 29 | Every engineering model is false in some detail and the bridges stand | half true. See part 8 | [30] | text | high on safety factors |

## 3. Texts

| Text | Where | Access | Passages |
| --- | --- | --- | --- |
| Hume, *Treatise* 1.3.6 | [davidhume.org](https://davidhume.org/texts/t/1/3/6), §§1–16; the argument is in 4–11 | free, public domain | [01] |
| Hume, *Enquiry* 4 | [davidhume.org](https://davidhume.org/texts/e/4), Part 2, 4.14–23 | free, public domain | [02] [03] |
| Popper, *The Logic of Scientific Discovery* | German 1934 (imprint 1935), English 1959 | **not accessible online** in a lawful copy. Read through [Kragh](https://arxiv.org/pdf/1208.5215) § 5 and the [SEP](https://plato.stanford.edu/entries/popper/) | [12] [13] |
| Ayer, *Language, Truth and Logic* | 1936; 2nd ed. 1946 | **not accessible online**. Read through the [SEP](https://plato.stanford.edu/entries/ayer/) § 3.1 | [11] |
| Vienna Circle manifesto (1929) | [German text](https://www.phil.cmu.edu/projects/carnap/editorial/latex_pdf/1929-5.pdf), Carnap edition project, Carnegie Mellon; part II | free to read; no licence printed | [07] |
| Carnap, “Testability and Meaning” (1936–37) | [Cambridge](https://www.cambridge.org/core/journals/philosophy-of-science/article/testability-and-meaning/F6478589237D87CCB4B88FA81357DC25) | opening only | [08] |
| Neurath, “Protokollsätze” (1932) | *Erkenntnis* 3 | **not opened**. Read through the [SEP](https://plato.stanford.edu/entries/neurath/) § 3.3 | [10] |
| Duhem, *La Théorie physique* (1906) | French Wikisource, part 2, ch. 6, [§ 2](https://fr.wikisource.org/wiki/La_Th%C3%A9orie_physique/SECONDE_PARTIE/Chapitre_VI/II) and [§ 10](https://fr.wikisource.org/wiki/La_Th%C3%A9orie_physique/SECONDE_PARTIE/Chapitre_VI/X) | free, public domain, French | [05] [06] |
| Quine, “Two Dogmas of Empiricism” | *Philosophical Review* 60.1 (1951), 20–43 | **not accessible online** in a lawful copy. Read through the [SEP](https://plato.stanford.edu/entries/scientific-underdetermination/) § 2.1 | [14] |
| Kuhn, *The Structure of Scientific Revolutions* (1962) | book | **not accessible online**. Read through the [SEP](https://plato.stanford.edu/entries/thomas-kuhn/) § 4 | [16] |
| Kuhn, “Reflections on my Critics” (1970) | [Cambridge](https://www.cambridge.org/core/product/identifier/CBO9781139171434A016/type/BOOK_PART), pp. 231–278 | opening only | [15] |
| Laudan, “The Demise of the Demarcation Problem” (1983) | [doi](https://doi.org/10.1007/978-94-009-7055-7_6), pp. 111–127 | record only. **Not opened**; use Hansson's [SEP article](https://plato.stanford.edu/entries/pseudo-science/) | [17] |
| Putnam (1975) and van Fraassen (1980) | books | **not accessible online**. Read through the SEP on [realism](https://plato.stanford.edu/entries/scientific-realism/) § 2.1 and [constructive empiricism](https://plato.stanford.edu/entries/constructive-empiricism/) § 1.5 | [18] [19] |
| Haack, “Six Signs of Scientism” | [*Discusiones Filosóficas* 11.16 (2010), 13–40](https://revistasojs.ucaldas.edu.co/index.php/discusionesfilosoficas/article/download/544/469), Spanish; *Logos & Episteme* 3.1 (2012), 75–95, [English](https://doi.org/10.5840/logos-episteme20123151) | Spanish free. The English site refused this tool: a reader should try it | [22] |
| Open Science Collaboration (2015) | [manuscript](https://osf.io/447b3/download); [doi](https://doi.org/10.1126/science.aac4716) | manuscript free | [23] |
| Gilbert et al. (2016) | [reply on King's page](https://gking.harvard.edu/files/gkpw_response_to_osc_rebutal.pdf); [comment](https://doi.org/10.1126/science.aad7243) | reply free; abstract of the comment | [24] |
| COPE, *Retraction Guidelines* | [version 2, 2019](https://assets.contenthub.wolterskluwer.com/api/public/content/62352ace106b479f9983524c9efd6746), hosted by Wolters Kluwer; 2025 version through [Retraction Watch](https://retractionwatch.com/2025/09/04/new-cope-retraction-guidelines-address-paper-mills-third-parties-and-more/) | 2019 free. The 2025 text **wasn't opened**: COPE's site refused | [25]–[28] |
| Ladyman, “Scientism with a Humane Face” (2018) | [author's manuscript](https://research-information.bris.ac.uk/ws/files/155086970/Scientism_with_an_humane_face.pdf), § 3 | free | [20] |
| Rosenberg, “The Disenchanted Naturalist's Guide to Reality” (2009) | [National Humanities Center](https://nationalhumanitiescenter.org/on-the-human/2009/11/the-disenchanted-naturalists-guide-to-reality) | free | [21] |
| Hansson, “Safe Design” (2006) | [*Techné* 10.1](https://scholar.lib.vt.edu/ejournals/SPT/v10n1/hansson.html), § 4 | free | [30] |

Ladyman and Ross, *Every Thing Must Go* (2007), wasn't opened. Ladyman's own chapter says that it is compatible with that book and that Ross may not agree with all of it, so don't quote it as the view of both.

## 4. Missing

1. **The Cārvāka argument against inference**, in Mādhava's *Sarva-Darśana-Saṃgraha*, ch. 1 [04]. It is close to Hume and much older, and it is free to read. Two warnings: an opponent reports it, and no influence on Hume is known to me. The 14th-century date is from general knowledge, not from the file.
2. **Neurath's ship** [10]: sailors who rebuild their vessel at sea. It is the best short picture of knowledge without foundations, and it comes from inside the Vienna Circle.
3. **Kuhn's “Reflections on my Critics”** [15]. It opens with his complaint that there seem to be two Kuhns.
4. **Melogno, “Verificacionismo y autorrefutación”**, [*Signos Filosóficos* 16.32 (2014)](https://signosfilosoficos.izt.uam.mx/index.php/SF/article/download/534/509), in Spanish with an English abstract. It argues that verificationism can resist the charge of refuting itself. It is a useful check on a refutation that looks too easy. Opened.
5. **Hansson on safety factors** [30]. He links the limits of a theory with what an engineer does about them.

## 5. The opposing view

**The careful naturalist.** Nobody sensible says that only laboratory results may be believed. The claim is about authority. When science and tradition, intuition or common sense disagree about how the world is, science has the better title, because of its record. It finds its own mistakes. People in every country use the same physics. Attempts to fence off a region from it have a poor record. So no question about what exists should be declared closed to it beforehand. That isn't a scientific result and doesn't pretend to be: it is a stance, a decision about what to rely on, and it can be judged by how well it serves. Nor does it despise history, law or the arts. Where they establish facts, they weigh evidence as science does. Philosophy should work with the sciences and not lay down rules for them from outside. As for induction, no other method has a justification either, so its lack is no reason to prefer one of them. (Built from Ladyman [20], with Quine's holism [14] behind it. The last sentence is mine.)

**The best reply.** Calling it a stance avoids self-refutation and pays for it: a person who declines the stance has made no mistake. And the argument from the record needs a judgement that “success” is prediction and control. Haack's question returns: when is deference right, and when is it too much [22]? No experiment answers that.

**The best answer to the reply.** Every way of forming beliefs starts from something that it can't prove. The naturalist asks only to compare the records, and the critic trusts that record too, every time he crosses a bridge or takes a medicine. That a choice isn't forced doesn't make it arbitrary.

## 6. Status

| Question | Label | Defence |
| --- | --- | --- |
| Should I believe only what science can prove? | **refuted**, for the sentence as written | No science proves that sentence, so by its own rule nobody should believe it. Science doesn't strictly prove its laws either, as Hume [02] and Duhem [05] show; weaker forms, offered as a stance or a proposal, survive and are *open* |
| Can induction be justified without assuming it? | **open** | Hume's circle still stands against the direct route [02]. The replies (Bayesian, pragmatic, meta-inductive, or denying that there is a general rule) each have defenders, and the [SEP](https://plato.stanford.edu/entries/induction-problem/) reports none as settled |
| Is there one test that separates science from the rest? | **partly resolved** | No single criterion has won. Judgements on particular cases agree widely, and lists of several signs do useful work [17] |
| Do our best theories describe what is really there? | **open** | Putnam's argument from success [18] and van Fraassen's empirical adequacy [19] both have able defenders. The history of abandoned theories counts against simple realism, and successful new predictions count for some form of it |

All four labels of the unit hold. The first needs its limit stated each time.

## 7. Myths

| Myth | Verdict | Source |
| --- | --- | --- |
| The positivists were fools | false. They asked a good question, “what do you mean by that?”, and were among the first to criticise their own answers | [07] [09] |
| The positivists said that religion is false | false. They called its metaphysical claims empty of factual content, and atheism's too | [07] |
| Popper was a positivist, or believed in verification | false | [12] [13] |
| Popper said that untestable ideas are worthless | false. He allowed that they may be enlightening | [13] |
| “It's only a theory” | false for science, where the word means a powerful, well-supported explanation. In everyday speech it does mean a guess | [31] |
| A theory becomes a law when it is proved | false. They are different kinds of thing | [the same page](https://undsci.berkeley.edu/understanding-science-101/how-science-works/science-at-multiple-levels/) as [31] |
| The replication crisis proves that science doesn't work | false as stated. Scientists did the checking, and what the figures mean is disputed. It does show that one published result is weak evidence | [23] [24]; the last point is mine |
| Kuhn said that science is just opinion | false. But he did reject progress towards the truth | [15] [16] |
| Hume proved that we shouldn't trust experience | false | [03] |
| A retracted paper is a fraudulent one | false | [25] |
| Peer review guarantees that a result is true | false. Every retracted paper in a reviewed journal had passed it. General point, not sourced here | — |

## 8. The example

“Every model in the textbooks is false in some detail, and the bridges stand.” Half right, and better when it is corrected.

- **What holds.** Models simplify. A safety factor is there partly for that reason. Hansson lists what it covers: loads higher than foreseen, worse material than foreseen, a mistaken theory of how the thing fails, ways of failing that nobody knows about, and human error [30]. Only the first two are the sort of thing that statistics handle well. For the rest, the theory makes allowance for its own possible error.
- **Who decides the tolerance.** Usually not the engineer alone. Values are laid down in codes and standards, and so by committees and public authorities. How safe is safe enough is partly a question of value.
- **What a specialist would object to.** (a) Modern structural codes generally use several partial factors calibrated by reliability methods, not one overall factor. (b) Some bridges do fall. (c) That a bridge stands shows that the model is good enough for that use, not that it is true: this is van Fraassen's point [19], and a realist would answer with Putnam's [18]. Points (a) and (b) are general knowledge, not checked here.
- **Why it is useful.** Hume's problem is inside it: the factor rests on past failures, and assumes that future ones will be like them. The part for unknown failures admits that they may not be. This link is mine.
- **Don't use** “all models are wrong, but some are useful” with a name and date: the attribution wasn't checked.

## 9. Explain it

You put water on the stove. It has boiled every time so far, and you're sure that it will boil today. Why? Because it always has. And why should today be like the other days? Because so far they always have been. That is the same answer again: Hume saw that it goes round in a circle. He didn't stop cooking, and he thought that only a fool would. His point is about proof. Science is the most careful way we have of learning from what has happened, and even science takes this step without proving it. So if somebody says “believe only what science can prove”, ask which experiment proved that sentence. There isn't one. You can still trust the water.

## 10. Not resolved

- **Books not seen:** Popper, Ayer, Quine, Kuhn's *Structure*, Laudan, Putnam and van Fraassen. Everything said here about them comes through reference works or an opening page. Somebody with the books should check page numbers before any is printed.
- **The manifesto's rights.** It dates from 1929 and one author, Carnap, died in 1970. It is out of copyright in the United States and probably not in Europe. The page that hosts it prints no licence. A person should decide whether to link to it.
- **Hume's conclusion.** Scholars disagree on whether he is a sceptic about induction or is describing how the mind works. A specialist should choose the wording.
- **COPE 2025.** Read the current text before describing the procedure in detail.
- **An invented study.** No wording was given, so nothing was compared with a retraction database. That has to be done once the title, topic and authors are fixed.
- **Partial factors.** A structural engineer should read part 8.
- **Self-defeat.** Whether a proposal can escape the charge entirely is still argued. See Melogno (part 4) and [Hietanen and others 2020](https://doi.org/10.1111/meta.12443), of which only the abstract was read.
