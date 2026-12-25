# S-05 · RU-09: Other minds, AI and the borrowed voice (raw answer)

- **Tool:** Claude Code, one agent, web search and `tools/local/passages.py`
- **Model:** Claude Opus 5.6
- **Date:** 2026-12-24
- **Passages:** [`research/refs/RU-09.json`](../../refs/RU-09.json), 31 entries, all found where they say on that date. `[01]` below means entry RU-09-01.

AI output is a lead, not a source. “Opened” means that the text itself was read, not a search result. Product names appear here as background only.

## 1. Summary

Mill's argument from analogy is in chapter XII, as the lead said: page 208 of the 1865 edition. What changed: (1) Searle says in his abstract that *only* a machine could think. His target is the program. (2) Turing replaces “Can machines think?” with a question about a game, and says that he doesn't deny the mystery of consciousness. (3) The detector claim needs new sources. Liang's 61.3% is about English, 2023 and 91 essays. A 2025 test on texts *written in Spanish* had three detectors falsely accuse 1, 3 and 7 of 30. A 2026 study in Czech found no systematic bias against second-language writers, but still 23.1% false alarms on Liang's essays. No study was found of people writing Spanish as a second language. (4) “Refuted” is too strong for the chat test. (5) Dharmakīrti and Zhuangzi were missing.

## 2. Findings

| # | Claim | Verdict | Source | Opened | Confidence |
| --- | --- | --- | --- | --- | --- |
| 1 | Mill's argument from analogy is in ch. XII of the *Examination of Hamilton* | confirmed. Ch. XII, “The Psychological Theory of the Belief in Matter, how far applicable to Mind”, begins on p. 204; the argument is on pp. 208–209 of the first edition | [01] [02] | scan with machine-read text | high |
| 2 | Mill just assumes that others are like him | corrected. He says that he observes the body and the behaviour and not the feeling between them, and that the only alternative is to take people for automatons. He compares the step to Newton's on gravity | [02] | text | high |
| 3 | The argument generalises from one case | confirmed as the standard objection. The *SEP* lists three: the conclusion can't be checked, it rests on a single case, and the first premise (“I know in my own case”) is disputed | [SEP, Other Minds §1.1](https://plato.stanford.edu/entries/other-minds/) | article | high |
| 4 | Mill was the first | false. The *SEP* finds a similar argument in Dharmakīrti (7th century) and an answer in Ratnakīrti (11th) who holds that other minds don't exist ultimately, only conventionally | [14] | article, not the Sanskrit or Tibetan texts | medium |
| 5 | Wittgenstein's beetle is §293 | confirmed. He says that the thing in the box isn't part of the language-game | [09] | German text | high |
| 6 | So Wittgenstein denies that pain exists | false. In §304 of the same page he says that the sensation is not a something, but not a nothing either | [German text](https://www.wittgensteinproject.org/w/index.php/Philosophische_Untersuchungen) | German text | high |
| 7 | Turing replaces “Can machines think?” | confirmed, §1. The new question is whether an interrogator would go wrong as often when a machine plays the man's part as when a man and a woman play. In §6 he calls the old question too meaningless to discuss | [08] | text | high |
| 8 | Turing proposed a test of consciousness | false. In §6 (4) he says that he doesn't want to suggest that there is no mystery about consciousness, and that it needn't be solved to answer his question | same page as [08] | text | high |
| 9 | Turing's forecast | about fifty years on, an average interrogator would have no more than a 70% chance of a right answer after five minutes. It is a forecast, not a pass mark | same page as [08] | text | high |
| 10 | Searle showed that machines can't think | false. The abstract says that only a machine could think, and only special kinds, namely brains and machines with the same causal powers. No program is enough *by itself* | [10] | abstract | high |
| 11 | The replies were printed with the article | confirmed in part. Searle states and answers several, among them the *other minds reply*, which is exactly this unit's question. Peer commentaries were not opened | [SEP, Chinese Room §4](https://plato.stanford.edu/entries/chinese-room/) | article | high |
| 12 | Nagel: an organism is conscious if there is something it is like to be it | confirmed at second hand, by the *SEP* and by Chalmers | [11] | *SEP* only | high |
| 13 | Chalmers: easy problems and the hard one | confirmed. §2 separates them; §3 asks why the functions are accompanied by experience. He says that “easy” is relative | [12] | text | high |
| 14 | Illusionists say that nobody feels anything | false. Frankish denies *phenomenal* properties, as a fiction that introspection produces. He keeps access consciousness and says that the process behind the illusion is real and does important work | [13] | essay in full | high |
| 15 | Elisabeth asks in 1643 how a soul can move a body | confirmed. 6/16 May 1643 (6 May in the old calendar). How can the soul, being only a thinking substance, determine the spirits of the body to voluntary actions? Pushing needs contact, and contact needs extension | [05] | French text | high |
| 16 | Descartes had no answer | corrected. On 21 May he answers that the union of soul and body is a basic notion of its own, not to be explained by how one body pushes another. On 10/20 June she says that she would sooner grant matter and extension to the soul | [06] [07] | French texts | high |
| 17 | Descartes had already asked whether a machine could pass for a person | confirmed. In 1637 he said that one could be built to cry out that it is hurt, but not to answer whatever is said to it | [04] | English translation | high |
| 18 | A program has passed Turing's test | reported in 2025. In 5-minute three-party chats, one system told to play a persona was picked as the human 73% of the time. A 1960s program was picked 23% of the time. The authors call it a test of humanlikeness | [15] | preprint in full | medium: a journal version was reported but not opened |
| 19 | Seven detectors flagged 61.3% of learners' essays on average | confirmed. 91 TOEFL essays from a Chinese forum, 88 essays by US eighth-grade pupils. All seven flagged 19.8% of the TOEFL essays; at least one flagged 97.8% | [20] | text | high |
| 20 | The US essays had almost no false alarms | confirmed with a figure: 5.1% on average, as reported by Al Ali and others | same paper as [22] | text | high |
| 21 | English results carry over to Spanish | not shown. For Czech they didn't: second-language texts weren't more predictable, and three kinds of detector showed no systematic bias. The authors say that the bias depends on the language | [23] | text | high |
| 22 | Error rates in Spanish | found. 30 texts written by people before these systems existed: false accusations 1 (3.3%), 3 (10%) and 7 (23.3%). With 30 texts the 95% ranges are wide: about 1–17%, 4–26% and 12–41% (my arithmetic, Wilson intervals) | [21] | text | medium: small sample, one kind of letter |
| 23 | Detectors for people writing Spanish as a second language | **not found** | — | — | — |
| 24 | Detectors improved after 2023 | confirmed, unevenly. On Liang's 91 essays one later detector gave 23.1% | [22] | text | high |
| 25 | The best detectors make almost no false accusations | disputed. A 2025 working paper on 1,992 English texts finds 1% or less on medium and long texts and under 3% on short ones for three commercial tools. It tests neither Spanish nor second-language writers | [25] | text | medium |
| 26 | Checking with several detectors is safer | false if *any* flag counts. With three tools, 44.44% of 72 real abstracts were flagged by at least one, and 4.17% by most of them | [24] | text | high |
| 27 | Later in 2026 | 13 detectors on manuscripts by non-native writers of English gave false alarm rates from 0% to 100%. Another test found 0, 0 and 19 false alarms in 495 texts by established writers | [26]; [Epoch AI](https://epoch.ai/data-insights/ai-detectors-false-negatives) | abstract; article | medium. After early 2026 |
| 28 | Detectors can recognise a page that a person wrote and a machine polished | mostly not. In the Spanish test none was acceptably reliable on mixed texts | same paper as [21] | text | high |
| 29 | Current AI systems are not conscious | the 2023 report by 19 authors *suggests* so, on the assumption that the right computation is enough, and sees no obvious technical barrier to meeting its indicators | [16] | abstract and method | high on what it says |
| 30 | Chalmers on language models | under about 10% for the systems of 2022–23, and he says not to take the numbers too seriously. He gives a significant chance to their successors within a decade | [17] | text | high |
| 31 | The question at the end of 2025 | the same group, enlarged, offers a method for adjusting confidence, not a verdict. Seth argues that consciousness depends on life, and that real artificial consciousness is unlikely on current paths | [18] [19] | abstracts | high on what they say |

## 3. Texts

| Work | Where | Edition or translation | Link | Opened |
| --- | --- | --- | --- | --- |
| J. S. Mill, *An Examination of Sir William Hamilton's Philosophy*, London: Longman, Green, Longman, Roberts & Green, 1865 | ch. XII, pp. 208–209 | *Collected Works* IX (Toronto, 1979) is the scholarly edition | [scan](https://commons.wikimedia.org/wiki/File:An_examination_of_Sir_William_Hamilton%27s_philosophy,_and_of_the_principal_philosophical_questions_discussed_in_his_writings_(IA_cu31924029012206).pdf) | the scan's text. Page numbers seen in it |
| L. Wittgenstein, *Philosophische Untersuchungen*, 1953 | §§293, 304 | Hacker and Schulte's revision of Anscombe (2009), from memory | [German](https://www.wittgensteinproject.org/w/index.php/Philosophische_Untersuchungen) | German. English: **not accessible online** legally |
| A. M. Turing, “Computing Machinery and Intelligence”, *Mind* 59 (236), 433–460, 1950 | §1, §6 | *Mind* | [doi](https://doi.org/10.1093/mind/LIX.236.433); [Oxford copy](https://www.cs.ox.ac.uk/activities/ieg/e-library/sources/t_article.pdf) | the Oxford transcription |
| J. R. Searle, “Minds, Brains, and Programs”, *Behavioral and Brain Sciences* 3 (3), 417–424, 1980 | abstract | the journal | [10.1017/S0140525X00005756](https://doi.org/10.1017/S0140525X00005756) | abstract only. Full text: **not accessible online** without access |
| T. Nagel, “What Is It Like to Be a Bat?”, *Philosophical Review* 83 (4), 1974 | — | *Mortal Questions* (1979) | [10.2307/2183914](https://doi.org/10.2307/2183914) | nothing. **Not accessible online**. Read the *SEP* instead [11] |
| D. J. Chalmers, “Facing Up to the Problem of Consciousness”, *Journal of Consciousness Studies* 2 (3), 1995 | §§2–3 | the author's page | [text](https://consc.net/papers/facing.html) | the sections cited |
| D. C. Dennett, *Consciousness Explained*, 1991 | — | Little, Brown | — | nothing. **Not accessible online** |
| K. Frankish, “Illusionism as a Theory of Consciousness”, *Journal of Consciousness Studies* 23 (11–12), 2016 | — | — | — | not opened: the only copy found was on a course page with no permission |
| K. Frankish, “The consciousness illusion”, *Aeon*, 26 September 2019 | whole | publisher | [text](https://aeon.co/essays/what-if-your-consciousness-is-an-illusion-created-by-your-brain) | yes |
| Elisabeth and Descartes, letters of 16 May, 21 May and 20 June 1643 | Adam and Tannery III, 660–668, 683–685 | L. Shapiro's translation (Chicago, 2007), in copyright | [French](https://fr.wikisource.org/wiki/Correspondance_avec_%C3%89lisabeth) | three letters in French. No public-domain English translation was found |
| W. Liang and others, “GPT detectors are biased against non-native English writers”, *Patterns* 4 (7), 100779, 2023 | second section | open access | [10.1016/j.patter.2023.100779](https://doi.org/10.1016/j.patter.2023.100779) | yes |
| S. Queralt and others, “AI, Human, or Hybrid?”, *Intelética* 2 (4), 135–149, 2025 | §4.1 | open access | [article](https://diposit.ub.edu/bitstreams/dfd0c1b3-0689-4c55-8238-41ece4d36147/download) | yes |
| A. Al Ali, J. Helcl, J. Libovický, “Different Time, Different Language”, EACL Student Research Workshop, 2026 | §5.3, conclusion | open access | [article](https://aclanthology.org/2026.eacl-srw.20.pdf) | yes |
| A. R. Pratama, *PeerJ Computer Science* 11, e2953, 2025 | Scenario 1 | open access | [10.7717/peerj-cs.2953](https://doi.org/10.7717/peerj-cs.2953) | results |
| B. Jabarian and A. Imas, “Artificial Writing and Automated Detection”, BFI Working Paper 2025-116 | Tables 2 and 4 | working paper | [PDF](https://bfi.uchicago.edu/wp-content/uploads/2025/09/BFI_WP_2025-116.pdf) | method and results |
| P. Butlin, R. Long and others, *Consciousness in Artificial Intelligence*, 2023 | abstract | arXiv | [2308.08708](https://arxiv.org/abs/2308.08708) | abstract and parts |
| D. J. Chalmers, “Could a Large Language Model Be Conscious?”, *Boston Review*, 2023 | §4 | arXiv | [2303.07103](https://arxiv.org/abs/2303.07103) | yes |
| P. Butlin and others, *Trends in Cognitive Sciences*, 2025 | — | — | [10.1016/j.tics.2025.10.011](https://doi.org/10.1016/j.tics.2025.10.011) | abstract |
| A. K. Seth, *Behavioral and Brain Sciences* 49, e315 (2026; circulated in 2025) | — | — | [10.1017/S0140525X25000032](https://doi.org/10.1017/S0140525X25000032) | abstract |

**Corrections to the leads.** Nagel, Dennett and Wittgenstein in English can't be opened by an ordinary reader. For the illusionist, use Frankish's essay. For the detector, Liang alone isn't enough.

## 4. Missing

1. **Dharmakīrti**, *Proof of Other Mindstreams* (7th century), and Ratnakīrti's reply. The same question, argued about a thousand years before Mill [14]. Not anonymous “Eastern wisdom”: it has an author, an argument and an opponent.
2. **Zhuangzi ch. 17**, the happiness of fish [03]. It asks about animals, so it belongs with the reply about dogs. Zhuangzi turns the objection round: if you can't know a fish because you aren't one, how do you know what I know?
3. **Descartes, *Discourse* V** [04]. The chat test, turned the other way, in 1637.
4. **Direct perception.** Many recent analytic and phenomenological writers deny the starting point: we often *see* that somebody is in pain and infer nothing. The *SEP* (§1.4) traces it to Nathalie Duddington in 1919. It is a better answer to Mill than the usual one.
5. **Seth on life and consciousness** [19]. Without it the AI question looks like a choice between functionalism and mystery.

## 5. Opposing view

**The illusionist (about 200 words).** I don't say that you feel nothing. When you burn your hand something happens in you that matters, that you can report, and that makes you pull away. I say that when you look inwards, your brain shows you a simplified picture of all that, as a film shows still photographs as movement. The picture says: here is a private, simple quality that no physics could explain. Because you trust the picture, you ask why such a quality exists. That is the hard problem, and it is a question about something that the picture put there. Look at what the believer has to accept. Everything that you say and believe about your inner light has causes in your brain. Those causes would produce the same words and the same conviction if the light weren't there. So your conviction is no evidence for it. The real task is hard, but it is science's kind of hard: explain why brains like ours represent themselves in this way. As for the machine, stop asking whether there is a light on inside. Ask which of these systems it has.

**Best reply.** With other illusions, the seeming and the thing come apart: the stick looks bent and isn't. With pain, seeming to hurt already hurts. An illusion of pain is a pain.

**Best answer.** Frankish says that this uses “seem” in two ways. He doesn't claim that you have a painful feeling that is false. He claims that you have a representation that says “painful feeling”, and that a representation can be wrong. He admits that how a brain state manages to represent such a quality is still a hard question, and says that his opponents owe an answer too.

**The functionalist on AI.** If each nerve cell were replaced by a part that did the same job, at which part would you stop feeling? Butlin and others adopt this view openly as a working assumption. Seth denies it. Nobody in the works read here claims to have proved either.

**The reply about dogs.** It isn't an argument that dogs feel. It shows that the question is lived as a doubt only when nothing depends on the answer. The passage in Zhuangzi makes the same move with fish.

## 6. Status

| Question | Label | Why |
| --- | --- | --- |
| How do I know that other people are conscious? | *open* | Keep it. The arguments from analogy, best explanation and direct perception all have living defenders. Say plainly that what is open is the justification, not whether your friends feel |
| Which brain activity goes with consciousness? | *transferred to another discipline* | Keep it, with a warning: rival scientific theories still disagree. The 2023 report has to draw on five or more |
| Why is there experience at all? | *open* | Keep it. Illusionists would say *reformulated*: the question to answer is why we believe it. Give them that word |
| Does passing for a person in chat show a mind? | change *refuted* to *reformulated* | Turing offered the test as a replacement for a question, not as proof of consciousness. As a guarantee, the *SEP* reports standing objections; as probable evidence, or under strict enough conditions, it still has defenders |
| Can software tell whether a person wrote a page? | *partly resolved* | Keep it. Some tools do well on long unmixed English texts. For one page, in another language, by somebody whose text was polished, a flag isn't proof |

No figure was found for “most writers” on the chat test, so that phrase can't be used. A figure exists on a nearby question. Chalmers reports from the 2020 PhilPapers survey that about 3% accepted or leaned towards consciousness in the AI systems of that time and 82% against (same page as [17]). The survey itself couldn't be opened.

## 7. Myths

| Myth | Verdict | Source |
| --- | --- | --- |
| The Turing test measures consciousness | false | Turing §6 (4), same page as [08]; [15] |
| Searle showed that machines can't think | false | [10] |
| “It only predicts the next word” settles it | half true. It is a fair description of how such systems are trained and says little about what goes on inside, which is where the theories look. It isn't a full answer in either direction | [16] [17] |
| “It said that it was afraid” is evidence | weak. The systems learn from human talk about fear. Descartes made the point in 1637: a machine could be built to cry out that it is hurt | [04] |
| Detectors are reliable, or always useless | both false | [21] to [26] |
| We use ten per cent of our brains | false; listed as a neuromyth. In 2012, 48% of 137 British and 46% of 105 Dutch teachers surveyed believed it | [27] |
| Added: second-language writers are always flagged more | half true. English 2023: yes. Czech 2025: no | [20] [23] |
| Added: asking more detectors is safer | false if one flag is enough to accuse | [24] |
| Added: Descartes ignored Elisabeth's question | false | [06] |

**Lines commonly passed off as Plato's.** For the invented false line: none of these should be used as a real quotation, and the new one shouldn't resemble them.

| Line | What was shown | Source |
| --- | --- | --- |
| “Only the dead have seen the end of war” | Santayana, *Soliloquies in England* (1922), “Tipperary”. He names no Plato. A general's speech of 1962 and a museum wall helped the mistake along; nobody has found it in the dialogues | [28]; [Suzanne](https://plato-dialogues.org/faq/faq008.htm) |
| “Be kind, for everyone you meet is fighting a hard battle” | Traced to “Ian Maclaren” (John Watson), a Christmas message of 1897, with “pitiful” for “kind” | [29] |
| “You can discover more about a person in an hour of play than in a year of conversation” | No evidence for Plato. Forerunner by Richard Lingard, 1670; Portuguese proverb printed in 1857; Plato's name by 1958 | [30] |
| “What is happening to our young people? They disrespect their elders…” | No evidence for Plato. Not traced before 1967 | [QI](https://quoteinvestigator.com/2014/12/13/riot/) |
| The man who tells the truth is called a lunatic and a fool | No evidence for Plato. Credited to George Francis Train in 1871 | [QI](https://quoteinvestigator.com/2016/10/01/lunatic/) |
| The most effective education is that a child should play among lovely things | Half true: a loose modern version of a passage in the *Republic* | [QI](https://quoteinvestigator.com/2014/06/26/play/) |
| The penalty for staying out of politics is to be ruled by worse people | Half true: a loose version of *Republic* 347c, where the subject is refusing to *rule* | [31] |

How it is shown: a dated text by somebody else, a search of the dialogues, and the first date at which Plato's name appears. “Nobody has found it” isn't proof that it doesn't exist, but Plato's works survive and can be searched. The Quote Investigator pages are leads with dated references; only Santayana and the *Republic* were opened as originals. The last two rows are the trap for an invented line: it may turn out to be close to a real one.

## 8. The example

**The sensor.** Right in spirit, with one correction. An engineer trusts a sensor because it was calibrated against something else that measures the same quantity. For pain there is no second instrument: we calibrate against what people say, and that is the very thing in doubt. So the question “when does a reading stop being a reading?” becomes “what was this calibrated against?”. A specialist would add that a signal of tissue damage and a felt pain are different things, and that one can happen without the other. That distinction is from memory: the pain association's page couldn't be opened.

**The detector.** The engineer's question isn't one number. It is: how many honest pages does it accuse, how many false ones does it miss, on which kind of text, and how many honest pages are there? In a class of twenty honest writers, a tool that wrongly flags 3.3% has about an even chance (49%) of accusing at least one. At 1% it is 18%; at 10%, 88%. These are my calculations and treat the pages as independent.

**A sentence that a report can support.** “In a test published in 2025, three detectors read thirty texts in Spanish that people had written before these programs existed. They accused one, three and seven of them.” Source [21]. The sample is small, the texts are all letters about the same quarrel, the writers were asked to write as a young graduate, and the paper doesn't separate first- and second-language writers.

**A chat model trained on one person's messages.** Not researched beyond this: no source was opened, so it stays a question for an engineer.

## 9. Explain it

You're on the telephone with a friend. She says that her tooth hurts, and her voice shakes. You believe her at once. But what did you get? Sounds. The pain didn't come down the line. You know one pain from the inside, your own, and you know that when you have it your voice shakes too. So you supply the missing part. Nearly everybody does this, and nobody sensible stops caring about a friend until it has been proved. But it is a strange kind of knowledge: you can never look behind the voice to check. Now suppose that the voice belongs to a machine that learned to speak from millions of people with toothache. The sounds are the same. What was it, exactly, that made you so sure the first time?

## 10. Not resolved

- **Not opened:** Nagel, Dennett, Searle's full article and the commentaries, Wittgenstein in English, Frankish 2016, Dharmakīrti. The Liberty Fund edition of Mill, the PhilPapers survey, the detector makers' own pages and the pain association refused automatic access. The Internet Archive couldn't be reached from this network, so it wasn't searched.
- **Mill's text** is a machine-read scan. A person should compare the two quotations with the page image.
- **Turing's copy** is a transcription with typing errors and no permission line. The text left copyright in the United Kingdom at the end of 2024. In the United States it is still protected.
- **Sources disagree** on detectors: [25] against [21], [22] and [26]. They test different tools, languages and years. Versions change every few months, so every figure needs its date.
- **Interests:** one author of [26] works for the company that supplied the texts; [21] comes from a forensic linguistics laboratory.
- **Dates:** [26] and the Epoch test are from after early 2026.
- **For a human specialist:** the label for the chat test (philosopher of mind); the reading of Dharmakīrti (specialist in Buddhist philosophy); whether to translate Elisabeth afresh or ask permission for Shapiro's; the trained chat model and the sensor (engineer); how a detector's flag may be used against a student (somebody who handles academic misconduct).
