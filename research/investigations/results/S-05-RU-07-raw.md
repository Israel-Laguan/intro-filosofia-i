# S-05, RU-07: late antiquity to 1500, transmission. Raw answer

Tool: Claude Code (agent with web access) · Model: Claude Opus 5.6 · Date: 2026-12-24

Every passage marked 01 to 30 is in `research/refs/RU-07.json` (ID `RU-07-NN`), with its URL, and was found there by `tools/local/passages.py check`. "Opened" means that the text itself was read around the passage. "Search only" means that a search result said it and the text wasn't opened. "Memory" means that no source was opened for it. AI output is a lead, not a source.

## 1. Summary

- In 529, one chronicler (Malalas) reports a ban on teaching philosophy at Athens. Agathias tells of seven philosophers going to Persia because of the official religion and new laws; he names no closed school. The school wasn't Plato's.
- Field's 1909 *Munqidh* isn't a safe text to quote for the opening. Al-Ghazālī names Christian, Jewish and Muslim children; Field drops the Jewish ones. He also drops a whole school of thought later.
- Al-Ghazālī defended mathematics and warned people about it. Whether science declined after him is disputed, and nobody opened here blames him alone.
- A "sound" *ḥadīth* isn't a certain one. Ibn al-Ṣalāḥ says so himself. A bare chain-of-custody comparison misses that he also tests the people and the content.
- Aquinas saw that a famous "Aristotle" was an Arabic reworking of Proclus: the best example of change.
- Not legally open: Gutas's book, the *Incoherence of the Incoherence*, the *City of Ladies*.

## 2. Findings

| No. | Claim | Verdict | Source | Opened | Confidence |
| --- | --- | --- | --- | --- | --- |
| 1 | Justinian banned philosophy teaching at Athens in 529 | confirmed, by one witness | Malalas 18.47 (01), dated by the consul Decius. The next words are "astronomy" in one reading and "laws" in another; the sentence goes on to dice. Watts 2004 calls it the only direct statement ([JRS 94](https://resolve.cambridge.org/core/journals/journal-of-roman-studies/article/justinian-malalas-and-the-end-of-athenian-philosophical-teaching-in-ad-529/29EE1A3509A5FE7B8A27EB4AB108C15D), DOI not checked) | Malalas in translation; Watts 2004, extract only | high for the report |
| 2 | The philosophers fled to Persia because their school was closed | half true | Agathias names seven (02). His reasons: they couldn't accept the official religion, they had heard good things of Persia, and new laws left them no peace. He names no school and no closing, though the laws may include the ban. The peace treaty let them go home and keep their beliefs | old French translation | high for what Agathias says |
| 3 | It was Plato's Academy | wrong | Watts 2005 (03). RU-06 found that the old Academy's teaching had ended by the first century BC | text | high |
| 4 | Philosophy stopped in 529 | wrong | Watts 2005: Simplicius wrote most of his works after the return; Priscian wrote too. Where they lived is disputed (Athens, Alexandria, Ḥarrān) | text | high |
| 5 | Augustine: evil isn't a thing | confirmed | *Confessions* 7.16 (04) | text | high |
| 6 | Augustine: the will is the first cause of sin | confirmed | *On Free Choice* 3.17 (06): asking for the cause of the will never ends | Latin | high |
| 7 | Augustine on time | confirmed | *Confessions* 11.14 (05). The question there is how past and future can exist at all | text | high |
| 8 | Boethius is the hinge | confirmed for the *Consolation* | V, prose 6 (07): eternity is having endless life all at once; God's seeing doesn't force what is seen. His translations of Aristotle's logic: memory only | text | high; medium for "hinge" |
| 9 | Greek texts reached Arabic mostly through Christians | confirmed for medicine and much of philosophy | Vagelpohl (09); [D'Ancona, SEP](https://plato.stanford.edu/entries/arabic-islamic-greek/): a Christian Syriac tradition before Islam, then Ḥunayn and his son Isḥāq | both | high |
| 10 | The translators changed the texts | confirmed | Vagelpohl (09): Ḥunayn added explanations, and turned Galen into summaries and textbooks | text | high |
| 11 | Al-Ghazālī's opening on children | corrected | Arabic (10): Christian, Jewish and Muslim children, then the *ḥadīth*. Field (11) leaves out the Jewish children. See [what Field changes](#what-field-changes) | both | high |
| 12 | Al-Ghazālī denied causes | half true | *Tahāfut* (13): the link between cause and effect isn't necessary; God makes the cotton burn, directly or through angels. [Griffel, SEP](https://plato.stanford.edu/entries/al-ghazali/): he also treated secondary causes as a real option | Arabic; SEP | high on the text; his final view is disputed |
| 13 | Averroes answered him on causes | confirmed; main text not opened | *al-Kashf* (14): deny causes and you deny the Maker. The *Incoherence of the Incoherence* is quoted in [Richardson, SEP](https://plato.stanford.edu/entries/arabic-islamic-causation/): fire may be stopped, as by talc, and keeps its power to burn | text (14); SEP | high for 14; medium for the rest |
| 14 | Avicenna's floating man | confirmed, meaning disputed | *al-Shifāʾ*, *On the Soul* I.1, end, translated in full by Adamson and Benevich (16). They say it shows that the body isn't part of what the soul is; [Kaukua](https://doi.org/10.1017/apa.2019.52) says it shows that the soul can exist without the body | both articles | high on the passage |
| 15 | *Isnād* judges a chain of witnesses | confirmed | Muslim's introduction (17); Ibn al-Ṣalāḥ, type 1 (18): unbroken chain, upright reporters, accurate reporters, no conflict with better reports, no hidden defect | Arabic, both | high |
| 16 | A "sound" *ḥadīth* is a certain one | wrong | Ibn al-Ṣalāḥ, same section, right after (18): "sound" doesn't mean certain in fact, and "not sound" doesn't mean proved false | Arabic | high |
| 17 | Modern scholars trust the chains | disputed | Schacht: hardly any legal *ḥadīth* is authentic (19, second-hand). Alajmi and El-Sharawy reply that he is wrong. Görke, Motzki and Schoeler (20) compare chains and wording and date some reports to the late 7th or early 8th century; Shoemaker thinks that the evidence is weaker | 19 and 20; not Schacht's book nor Shoemaker's article | high that it is disputed |
| 18 | Al-Ghazālī ended science in Islam | wrong as said | See part 5. He calls it a great injury to religion to condemn the exact sciences (12), and in the same pages wants students of mathematics held back | texts | high that no source opened blames him alone |
| 19 | The Arabic philosophers changed Greek thought | confirmed, with an example | Aquinas (22): the *Liber de causis* exists in Arabic, not in Greek, and seems drawn from Proclus by an Arabic philosopher. It had passed as Aristotle's. [Hasse, SEP](https://plato.stanford.edu/entries/arabic-islamic-influence/): he could see it once Moerbeke had put Proclus into Latin, in 1268 | Latin; SEP | high |
| 20 | Averroes: reason and revelation can't conflict | confirmed | *Faṣl al-maqāl* (15): truth doesn't oppose truth. If a proof and the plain words differ, the words are interpreted | Arabic | high |
| 21 | Maimonides | confirmed | *Guide* II.25 (23): what a proof refutes must be read another way; but the eternity of the world hasn't been proved, and would undo the Law | text | high |
| 22 | Aquinas | confirmed | *ST* I, 1, 8 (24): arguments against the faith can't be demonstrations. I, 2, 2 (25): God's existence is a preamble, open to reason | text | high |
| 23 | Hypatia | confirmed | Socrates 7.15 (08): she surpassed the philosophers of her time; killed in Lent, March 415 by the years he gives; he blames political jealousy and calls it a disgrace to the church | text | high |
| 24 | Hildegard | confirmed | Letter to Bernard, 1146–47 (29): no formal training; she can read only simply. Her claim to know comes through vision | Latin and English | high |
| 25 | Christine de Pizan | confirmed for an earlier work | *Epistre au dieu d'Amours*, 1399 (30): if women had written the books, they would say something else | Old French | high |
| 26 | Dharmakīrti | confirmed through his commentator | Dharmottara on *Nyāyabindu* I.1 (27): right knowledge isn't contradicted by experience. Dates: Frauwallner 600–660; others argue for about half a century earlier ([Tillemans, SEP](https://plato.stanford.edu/entries/dharmakiirti/)) | translation, scan | high on the text; dates disputed |
| 27 | Zhu Xi | confirmed | Supplement to *Daxue* 5 (28). He says that the original chapter is lost and that he supplies it. My gloss: to extend knowledge, go to things and follow their pattern (*li*) to the end | Chinese | high |

### Table of translations

Sources: **ALC** = Hasse and others, [Arabic and Latin Corpus](https://www.arabic-latin-corpus.philosophie.uni-wuerzburg.de/textlist/all_by-a.xhtml), for the translator; **SEP** = [Hasse, Influence](https://plato.stanford.edu/entries/arabic-islamic-influence/), section 1, for place and period; **Th.** = [Thorndike, vol. 2](https://www.gutenberg.org/cache/epub/67330/pg67330.txt), 1923; **DSB** = [Lemay, "Gerard of Cremona"](https://mathshistory.st-andrews.ac.uk/DSB/Gherard.pdf). "Inferred" marks a place or period that I took from the translator's career, not from a statement about that work.

| Work | Translator into Latin | Place | Date | Source |
| --- | --- | --- | --- | --- |
| ʿAlī ibn al-ʿAbbās, *The Royal Book* (*Pantegni*) | Constantine the African | southern Italy | late 11th c. | ALC; SEP. SEP: he tried to hide that his texts came from Arabic |
| Abū Maʿshar, *Great Introduction* | John of Seville | Spain | 1133 | ALC; DSB for the date |
| the same | Hermann of Carinthia | Spain | first half of the 12th c. | ALC; SEP for the period |
| Avicenna, *On the Soul* | Avendauth, a Jewish scholar, with Dominicus Gundisalvi | Toledo | 1152–1166, if the archbishop addressed is John | ALC; Th. (21); Vegas González 2000 for the archbishop (misprinted there as 1552) |
| Avicenna, *Metaphysics* | Gundisalvi | Toledo | second half of the 12th c. (inferred) | ALC; SEP |
| al-Ghazālī, *Aims of the Philosophers* | Gundisalvi and "Magister Iohannes" | Toledo | second half of the 12th c. (inferred) | ALC; Griffel, SEP |
| al-Fārābī, *On the Intellect* | unnamed; Gundisalvi, by style | Toledo (inferred) | second half of the 12th c. (inferred) | ALC ("surely") |
| al-Fārābī, *Enumeration of the Sciences* | Gerard of Cremona; another version probably by Gundisalvi | Toledo | before 1187 for Gerard | ALC; Th. for his death |
| *Liber de causis* | Gerard of Cremona | Toledo | before 1187 | ALC |
| Avicenna, *Canon of Medicine* | Gerard of Cremona | Toledo | before 1187 | ALC |
| Ptolemy, *Almagest* | Gerard of Cremona, helped by Galippus, a Mozarab | Toledo | by 1175. That is the date of a copy, not of the end of the work | DSB, correcting Th. |
| Ptolemy, *Almagest*, **from Greek** | unnamed | Sicily | soon after 1160, probably | Th. |
| al-Biṭrūjī, *On Astronomy* | Michael Scot, with Abuteus Levites | Toledo | Friday 18 August 1217 | ALC; Th. ("seems") |
| Aristotle, *Book of Animals* | Michael Scot | Toledo (memory) | before 1220 (memory) | ALC for the translator only |
| Averroes, Long Commentaries on *On the Soul* and *Metaphysics* | unnamed; Michael Scot, by style | Sicily or southern Italy | c. 1220s–1230s | ALC ("surely"); SEP: about thirty years after Averroes died in 1198 |
| Averroes, middle commentaries on *On Interpretation* and the *Analytics* | unnamed; William of Luna, by style | southern Italy | 13th c. | ALC ("surely"); SEP |
| Averroes, middle commentary on the *Poetics* | Hermannus Alemannus | Toledo | 1256 (memory) | ALC; SEP for Toledo |

What the table shows: teams; Christian, Jewish and Mozarab translators; many works without a name; some versions straight from Greek; and one author, al-Ghazālī, known in Latin mainly for a report of views that he attacked.

### What Field changes

Read against the Arabic (10):

1. **The children.** Arabic, my gloss: "I saw that Christian children grew up only into Christianity, Jewish children only into Judaism, and Muslim children only into Islam." Field: "how easily the children of Christians become Christians, and the children of Moslems embrace Islam" (11). The Jewish children are gone, and "only" becomes "easily".
2. **The *ḥadīth*.** *Fiṭra*, the nature that a child is born with, becomes "the germ of Islam". That is one interpretation, not the word.
3. **The seekers.** The Arabic has four groups. Field has three. He leaves out the Bāṭinīs, who follow an infallible teacher, and their later section.
4. **The title.** *Confessions* is Field's. The Arabic means "the deliverer from error".

## 3. Texts

| Work | Place | Best modern edition or translation | Link | Opened |
| --- | --- | --- | --- | --- |
| Malalas, *Chronicle* | 18.47 (Bonn p. 451); 14 for Hypatia | Thurn 2000; Jeffreys, Jeffreys and Scott 1986 (both named by the site) | [ToposText](https://topostext.org/work/793) | translation. The site calls it "pseudo-literal" and sends scholars to those two |
| Agathias, *Histories* | 2.30–31 | Keydell 1967; Frendo 1975 (memory) | [Remacle](https://remacle.org/bloodwolf/historiens/agathias/livre2.htm) | French, 17th c. **No open English version found** |
| Watts, "Where to Live the Philosophical Life in the Sixth Century?" | GRBS 45 (2005), 285–315 | the article | [Duke](https://grbs.library.duke.edu/index.php/grbs/article/download/321/401/1331) | yes |
| Augustine, *Confessions* | 7.16; 11.14 | O'Donnell 1992; Chadwick 1991 (memory) | [7](https://www.newadvent.org/fathers/110107.htm), [11](https://www.newadvent.org/fathers/110111.htm) | yes |
| Augustine, *On Free Choice of the Will* | 3.17.48–49 | CCSL 29 (1970) | [Latin](https://la.wikisource.org/wiki/De_libero_arbitrio_(ed._Migne)) | Latin. No open English version found |
| Boethius, *Consolation* | V, prose 6 | Moreschini; Relihan (memory) | [Gutenberg](https://www.gutenberg.org/cache/epub/14328/pg14328.txt) | yes |
| al-Ghazālī, *al-Munqidh* | opening; section on the philosophers | Jabre 1959; McCarthy, *Deliverance from Error*, Fons Vitae 2000 (both listed by Griffel) | [Arabic](https://ar.wikisource.org/wiki/المنقذ_من_الضلال), [Field](https://www.gutenberg.org/cache/epub/58977/pg58977.txt) | both. The Arabic page names no edition |
| al-Ghazālī, *Tahāfut* | the discussion on causes, usually numbered 17 | Marmura, Brigham Young 2000 (memory) | [Arabic](https://ar.wikisource.org/wiki/تهافت_الفلاسفة_(الغزالي)) | Arabic; no edition named |
| Averroes, *Incoherence of the Incoherence* (1180/81) | the discussion on causes, pp. 318–19 of Van den Bergh, as cited in SEP | Bouyges 1930; Van den Bergh 1954 | none | **not accessible online**: the one copy found states no permission |
| Averroes, *Faṣl al-maqāl* (1178/9) and *al-Kashf* (1179/80?) | the passage on truth; Problem First | Butterworth 2001 | [Arabic](https://ar.wikisource.org/wiki/فصل_المقال_فيما_بين_الحكمة_والشريعة_من_الاتصال), [Fordham](https://sourcebooks.fordham.edu/source/1190averroes.asp) | both |
| Avicenna, *al-Shifāʾ*, *On the Soul* | I.1, end | Rahman 1959 (Arabic) | [Adamson and Benevich 2018](https://doi.org/10.1017/apa.2018.2) | their translation. Rahman **not accessible online** |
| Gutas, *Greek Thought, Arabic Culture* (Routledge, 1998) | whole book | the book | [publisher](https://www.routledge.com/Greek-Thought-Arabic-Culture-The-Graeco-Arabic-Translation-Movement-in-Baghdad-and-Early-Abbasaid-Society-2nd-4th5th-10th-c/Gutas/p/book/9780415061339) | **publisher's description only** |
| Ibn al-Ṣalāḥ, *Muqaddima* | types 1, 5, 23, 29 | Dickinson 2006 (memory) | [Arabic](https://ar.wikisource.org/wiki/مقدمة_ابن_الصلاح/النوع_الأول) | Arabic; no edition named |
| Brown, *Hadith* (2009) | – | Oneworld (memory) | none | **not opened** |
| Schacht, *Introduction to Islamic Law* (Oxford 1964) | p. 34, as cited | the book | [article that quotes it](https://revistas.ucm.es/index.php/ANQE/article/download/ANQE1010110007A/3520/4447) | second-hand |
| Görke, Motzki and Schoeler, *Der Islam* 89 (2012) | conclusion to part II | the article | [DOI](https://doi.org/10.1515/islam-2012-0002) | yes |
| Maimonides, *Guide* | II.25 | Pines 1963 (memory) | [Friedländer](https://www.gutenberg.org/cache/epub/73584/pg73584.txt) | yes |
| Aquinas, *Summa Theologiae* | I, 1, 8; I, 2, 2–3; I, 52, 3 | Leonine edition | [New Advent](https://www.newadvent.org/summa/1002.htm) | English |
| Aquinas on the *Liber de causis* | preface | Saffrey 1954 (memory) | [Corpus Thomisticum](https://www.corpusthomisticum.org/cdc00.html) | Latin |
| Dharmakīrti, *Nyāyabindu* | I.1, with Dharmottara | Stcherbatsky 1930 is still the open one | [Institute of Oriental Manuscripts](https://www.orientalstudies.ru/eng/images/pdf/bibliotheca_buddhica_26_2_1930_stcherbatsky.pdf) | scan. Dharmakīrti's own sentence is garbled in the text layer |
| Zhu Xi, *Daxue zhangju* | supplement to chapter 5 | Zhonghua (memory) | [Chinese](https://zh.wikisource.org/wiki/四書章句集註_(維基文庫點校本)/大學章句) | Chinese |
| Socrates Scholasticus, *Church History* | 7.15 | Hansen 1995 (memory) | [New Advent](https://www.newadvent.org/fathers/26017.htm) | yes |
| Hildegard, letter to Bernard | whole | Van Acker 1991; Baird and Ehrman 1994 | [Epistolae](https://epistolae.ctl.columbia.edu/letter/1188.html) | Latin and English |
| Christine de Pizan, *Epistre au dieu d'Amours* | vv. 417–420 | Roy, *Œuvres poétiques* 2 | [Gutenberg](https://www.gutenberg.org/cache/epub/12812/pg12812.txt) | yes |
| Christine de Pizan, *Cité des dames* (1405) | – | Curnow 1975 (memory) | none | **no open text found**. Gutenberg 26608 is another work |

## 4. Missing

Suggestions from general knowledge; none was opened.

1. **Ḥunayn's *Epistle* on the Galen translations** (ed. Lamoreaux, 2016; print). A translator says who paid, from what copies, and how he corrected them: the best primary source for III-3.
2. **Proclus, *Elements of Theology*.** Without it the *Liber de causis* example has only one half.
3. **The Hebrew stage.** Averroes was put into Hebrew, and after 1480 Jewish scholars in Italy put him into Latin again (Hasse, SEP). The unit has no row for it.
4. **Byzantium.** Greek books also survived in Greek, copied by Greeks. A story with only Baghdad and Toledo leaves that out.
5. **Gaṅgeśa and the new Nyāya** (14th c.). India didn't stop with Dharmakīrti; this school worked on what makes testimony a source of knowledge.

## 5. Opposing view

**A. Science did decline, and religion had a part.** Its best form isn't about one man. Chaney ([paper of March 2023](https://conference.nber.org/conf_papers/f180765/f180765.pdf)) counts authors and finds that the share who wrote on science fell from the 11th century, region by region from east to west, as religious schools grew. He links it to the political power of religious leaders and to weaker secular offices. He says that his data don't fit Saliba (2007) and Brentjes (2018), who deny a medieval decline, nor explanations by Mongol or Crusader attack. He names Huff (2003) as a forerunner. Al-Ghazālī belongs here as a sign: he defended mathematics, yet wanted most people kept from it, and declared three doctrines of the philosophers to be unbelief, with death as the penalty (Griffel). A defender can say: "not the man, but the institutions that taught what he taught."

**Reply.** Griffel, following Sabra, says that Greek logic and metaphysics moved into theology and flourished there. Counting authors "in science" can miss work done inside other books.

**Answer to the reply.** Absorption into theology explains logic and metaphysics better than it explains astronomy or medicine, and a count of authors was meant to test exactly the claim that nothing fell. My view: the decline is an open question about numbers and definitions; the one-man story isn't.

**B. Against the rescue story.** Gutas, by his publisher's description, puts the translations down to the needs of Abbasid society and politics. Vagelpohl shows it in one workshop (09). The reply: some translators did also want to save and correct old texts, as Ḥunayn's care over manuscripts suggests (memory). The answer: a wish to keep a text isn't the same as leaving it alone.

**C. On *isnād*.** Schacht and those who follow him: the chains were made to support legal views, and grew backwards. Reply by Görke, Motzki and Schoeler: compare all the versions, and some reports can be traced to a teacher earlier than the books. Motzki grants that a "common link" may have named a likely source, or invented one.

## 6. Status

| Question | Label | Why |
| --- | --- | --- |
| What was lost, what was kept, and by whom? | **partly resolved** | Who translated many works is known, often by style alone. What was lost can be known only from mentions, and much of the reasons is still argued |
| Did the Arabic philosophers preserve Greek thought or change it? | **well established** | Both, and the change can be shown in texts: Proclus reworked and read as Aristotle (22), Galen expanded (09), a new thought experiment in Avicenna (16). How much of it was meant is argued case by case |
| How did scholars of *ḥadīth* judge a chain? | **well established** as a practice; the reliability of the results is **open** | Their rules are written down (17, 18). Whether the rules give true results is disputed between named scholars (19, 20). The unit should keep these as two questions |
| Can reason and revelation conflict? | **open** | Averroes, Maimonides and Aquinas agree that a real proof can't contradict revelation. They differ on who gives way when they seem to clash: for Averroes and Maimonides the plain words are reread; Aquinas adds that the proof must have a flaw; and all three assume that revelation is true, which is the point in question |

A finer point on the last row: the three don't simply "answer differently", as the unit says. They share the main answer.

## 7. Myths

| Myth | Verdict | Source |
| --- | --- | --- |
| The Arabs kept Greek books safe until Europe was ready | **false** in its two halves | Many translators were Syriac Christians (D'Ancona, Vagelpohl), and they reworked the texts (09, 22). Some Latin versions came straight from Greek (Thorndike) |
| The Dark Ages | **false** as a name for 500–1500 | This unit's own texts, from Boethius to Christine, answer it. Who coined the term and when: not opened |
| Al-Ghazālī ended Islamic science | **false** as said; a medieval decline is **disputed** | 12; Griffel; Chaney |
| Christians closed the Academy and philosophy stopped | **half true** | A Christian emperor did ban the teaching at Athens (01). It wasn't Plato's Academy (03), and Simplicius went on writing |
| Medieval philosophers argued about angels on a pin | **false** for the texts opened | Aquinas asks whether two angels can be in one place, and says no (26). There is no pin. The real subject is what "being in a place" means for something without a body. An early modern origin of the joke: search only |
| *Added:* Hypatia's death ended Greek philosophy in Alexandria | **false** | Socrates (08) gives a political murder in 415; philosophers from Alexandria are still named in the 6th century (Watts 2005) |
| *Added:* Latin Europe got its Aristotle only from Arabic | **false** | Moerbeke, Aristippus and the unnamed Sicilian worked from Greek (SEP; Thorndike) |
| *Added:* the floating man is Descartes's *cogito* | **misleading** | Avicenna isn't answering doubt. He asks what the soul is, apart from the body (16) |

## 8. The example

A chain of custody fits in one way: each hand-over needs a known person, and a gap spoils the proof. A specialist would object to four things.

1. **The chain isn't enough.** Ibn al-Ṣalāḥ's five conditions also test each person's character and accuracy, clashes with better reports, and hidden defects (18). A signed log doesn't ask whether the signer has a good memory.
2. **The timing.** A custody log is signed at each step. A chain of transmitters may have been written down, or completed, later. That is just what the critics claim (19, 20).
3. **What passes along.** A sample must stay the same. A report may be passed on in other words, so the wording is compared as well.
4. **Many chains.** Scholars compare parallel chains. A sample has only one.

"One unsigned hand-over spoils the result" is too strong on both sides. In *ḥadīth* a broken chain makes a report weak, not proved false (18). In a laboratory or a court the effect depends on the rules of the place: not checked here. The unit's comparison with a certificate wasn't examined, because it belongs to the story.

## 9. Explain it

Somebody tells you that your great-grandmother once refused to sign a contract. Who told you? Your aunt. Who told her? Her father. Was he there? Now you have a chain, and you can ask three things about each link: could these two have met, is this person honest, and is their memory good? You can also ask whether somebody else tells it differently. Scholars of *ḥadīth* made this into a discipline. They were careful about what it gives: a good chain makes a story worth accepting, not certain, and a bad chain doesn't prove it false. Books travel in the same way. Aristotle reached Paris through people who copied, translated, explained and improved him. The question is never only "what does it say?" but "through whose hands?"

## 10. Not resolved

**Not accessible online, or not opened:** Averroes, *Incoherence of the Incoherence*; Gutas; Brown; Schacht's own books; the *City of Ladies*; Avicenna's Arabic; Watts 2004 beyond the extract; Shoemaker's article; Burnett on the Toledo programme (DOI 10.1017/0269889701000096, paywalled). Archive.org couldn't be reached from this network, so texts held only there weren't tried.

**Weak points**

- The Arabic and Chinese pages are Wikisource copies, and the Arabic ones name no edition. Wording should be compared with a critical edition before anything is quoted.
- Glosses marked as mine, from Arabic, Latin, Old French and Chinese, aren't published translations.
- In the table of translations, "surely" in ALC means an attribution by style. Two rows rest partly on memory.
- The date of Dharmakīrti; the exact year of the trip to Persia (531 is usual, and Hadot doubts it).
- Chaney's text is a conference paper. Whether it has been published since wasn't checked.

**For a human specialist**

1. Which translation of the *Munqidh* to license. Field shouldn't be used for the opening. McCarthy is the one named here; his wording wasn't seen.
2. One system of transliteration for all names.
3. The fair wording of the *ḥadīth* dispute, read by somebody who works in the field.
4. The reading "astronomy" or "laws" in Malalas.
5. Whether al-Ghazālī in the end accepts secondary causes.
