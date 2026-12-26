# Research units ◆

◆ Everything in this folder is a proposal. It splits the [reading leads](../../../research/leads/README.md) into units, each small enough to research in one run. **The first 18 were researched on 2026-12-24 and RU-19 to RU-22 on 2026-12-26**, by AI agents. Every passage was found in the place it claims, and another AI pass read at least 10 of each unit in context. No person has read them yet, nothing is in the registry, and spike S-05 on the [planning board](../../../editorial/plans/README.md) stays open.

This folder is full of spoilers.

## Queue

Run them in this order. The number is the place in the queue.

| Unit | Students | Feeds | Risk | Status |
| --- | --- | --- | --- | --- |
| [RU-01 Meaning, a wasted life and despair](RU-01-meaning-and-despair.md) | Bruno, Camila | I-20, I-18, II-7, II-10, II-12, III-1, III-6 | Clinical safety; Camus or Frankl as a cure | checked |
| [RU-02 Control, addiction and free will](RU-02-control-and-free-will.md) | Felipe | I-9, II-6, II-7, III-5 | The two Strawsons; what brain studies show | checked |
| [RU-03 Faces and beauty](RU-03-faces-and-beauty.md) | Sara | I-15, II-6, II-9, III-4 | Small, mixed studies; the superpower trope | checked |
| [RU-04 Identity, names and speech acts](RU-04-identity-names-speech-acts.md) | Samuel | I-10, II-4, II-5, II-7, III-3, III-1 | A respectful reader; law without a country | checked |
| [RU-05 Death, absence and grief](RU-05-death-absence-and-grief.md) | Mateo | I-19, II-5, II-8, II-10, III-1 | Bereavement by violence | checked |
| [RU-06 The world of c. 200–50 BC](RU-06-world-200-50-bc.md) | — | III-1 | Anachronism; Cicero misread | checked |
| [RU-07 Late antiquity to 1500: transmission](RU-07-transmission-to-1500.md) | Mariana, Tomás | III-2, III-3, I-2, I-4 | The rescue story; translations and dates | checked |
| [RU-08 Proof, Gödel and numbers](RU-08-proof-goedel-and-numbers.md) | Ricardo | I-11, II-1, II-11, III-5, III-6 | Gödel misused | checked |
| [RU-09 Other minds, AI and the borrowed voice](RU-09-other-minds-and-ai.md) | Joaquín | I-13, II-6, II-12, III-7 | Detector accuracy; the false Plato line | checked |
| [RU-10 Knowledge, luck and testimony](RU-10-knowledge-and-testimony.md) | Tomás, Esteban, Nicolás | I-4, II-2, III-3, III-7 | Who came before Gettier; the water case | checked |
| [RU-11 Science and its limits](RU-11-science-and-its-limits.md) | Esteban | I-3, II-3, III-4, III-7 | Positivism as a caricature | checked |
| [RU-12 Moral status and triage](RU-12-moral-status-and-triage.md) | Elena | I-14, II-7, II-8, III-2, III-5 | Vet practice; ranking humans | checked |
| [RU-13 Inherited belief and religion](RU-13-inherited-belief-and-religion.md) | Mariana | I-2, II-2, II-10, III-3 | The genetic fallacy, both ways | checked |
| [RU-14 Luck, property and fair shares](RU-14-luck-property-fair-shares.md) | Nicolás, Andrés, Valentina | I-5, I-6, I-7, II-7, II-8, III-4, III-5, III-6 | Cartoon versions of Rawls and Hayek; King's copyright | checked |
| [RU-15 Promises, forgiveness and the changing self](RU-15-promises-forgiveness-persistence.md) | Daniela, Isabel | I-8, I-17, II-5, II-7, III-1, III-2 | Fragment or later report? | checked |
| [RU-16 Why be moral, and debts nobody signed](RU-16-why-be-moral-and-family-duty.md) | Diego, Lucía | I-1, I-12, II-7, II-12, III-1 | The straw-man egoist | checked |
| [RU-17 Art, copies and forgeries](RU-17-art-copies-forgeries.md) | Renata | I-16, II-9, III-6 | Dickie misread; naming the copy | checked |
| [RU-18 1500–2026: the missing history, and progress](RU-18-modern-history-and-progress.md) | Ricardo, Gabriel | III-4, III-5, III-6, III-7, III-8, II-12 | Triumph or defeat; hinting at a country | checked |
| [RU-19 Philosophy of language](RU-19-language.md) | — | II-4 | Grice and Kripke known only through other works; Indian sources need a specialist | checked |
| [RU-20 Philosophy of mind](RU-20-mind.md) | — | II-6 | Mary as proof of a soul; most modern texts known only through other works | checked |
| [RU-21 Ethics and metaethics](RU-21-ethics.md) | — | II-7 | Sounding smug towards egoists, relativists or nihilists | checked |
| [RU-22 Arguments about God](RU-22-god.md) | Mariana, Bruno | II-10 | Clinical safety; believers must recognise their position; claims about the Big Bang | checked |

**Why this order.** RU-01 to RU-05 could hurt a reader or misrepresent real people. RU-06 to RU-08 hold the most dates and technical claims. RU-09 to RU-17 mostly check known texts. RU-19 to RU-22 were added later, for gaps in Volume II. RU-18 gathers the others, though its survey part (“How many is most?”) can be run whenever a chapter needs a figure.

**Status** goes `not started → raw saved → checked → in registry`. Change it here and in the unit.

## How to run one

1. Copy the prompt from [PROMPT.md](PROMPT.md) and fill it from the unit.
2. Save the answer untouched as `research/investigations/results/S-05-RU-NN-raw.md`, headed with the tool, the model and the date.
3. Open at least 10 of its citations, or all of them if there are fewer. Under 80%, run it again.
4. Move what held up into [`facts.md`](../../../research/registry/facts.md) and [`bibliography.bib`](../../../manuscript/bibliography.bib). Write a short summary under **Findings** in the unit.

An agent that works in this repository follows [the last part of the prompt](PROMPT.md#run-by-an-agent-in-this-repository) instead. It keeps every passage it relies on in `research/refs/RU-NN.json`, with the URL of the full text. To see that each one is really in the chapter it claims:

```sh
python3 tools/local/passages.py check
```

Some works were seen only through another work. [PRINT-CHECKS.md](PRINT-CHECKS.md) lists what a person has to compare with the printed books.

The [research rules](../../../research/investigations/README.md) win if this page disagrees.

## Tags

| Tag | Means here |
| --- | --- |
| `[verified]` | Somebody opened the text and found the passage. The citation still goes through the registry before it reaches the manuscript |
| `[verify]` | Written from memory, or seen only in a search result |
| `[verify]` record found | A catalogue record with that DOI exists. Nobody has read the work, and some records are reprints |
| `[specialist]` | A person with first-hand or professional knowledge has to read the chapter (spike S-06) |

## Who owns a shared source

Research it once, in the owner's unit. The others link to it.

| Source or topic | Owner | Also used in |
| --- | --- | --- |
| Mill: *On Liberty* · the crisis · other minds | RU-13 · RU-01 · RU-09 | RU-14, RU-18 |
| Hume: taste · testimony · induction · promises | RU-03 · RU-10 · RU-11 · RU-15 | RU-13, RU-18 |
| Kant: taste · animals · the moral law | RU-03 · RU-12 · RU-16 | RU-18 |
| Aristotle: flourishing · the voluntary · logic | RU-01 · RU-02 · RU-08 | RU-06, RU-16 |
| P. F. Strawson (Galen Strawson is only in RU-02) | RU-02 | RU-15 |
| Rawls, Nozick on property, Young | RU-14 | RU-01 (experience machine), RU-18 |
| Arendt; Scanlon on promises | RU-15 | RU-16 |
| Epicurus, Lucretius on death | RU-05 | RU-06 |
| Lucretius and Cicero on language | RU-06 | RU-04 |
| al-Ghazālī: text and life · the argument | RU-07 · RU-13 | RU-10 |
| *Isnād* | RU-07 | RU-10 |
| Porphyry; Darwin on animals | RU-12 | RU-07, RU-18 |
| Frege: numbers · sense and reference | RU-08 · RU-04 | RU-18 |
| Survey of philosophers; progress | RU-18 | RU-02, RU-08, RU-10 |
| Grice, Kripke, speech acts beyond signatures | RU-19 | RU-04 |
| Descartes on mind and body; Mary; perception | RU-20 | RU-09, RU-18 |
| Consequentialism, virtue, care; realism and anti-realism | RU-21 | RU-16 |
| Arguments for and against God, except Anselm and evil (RU-13) | RU-22 | RU-07, RU-13 |

## Audit of the leads

Made on 2026-12-24. Line numbers are those of the files **before** the corrections of that day. All of these were corrected in the leads.

### Errors

| Where | Problem | How sure |
| --- | --- | --- |
| `vol-1.md:10` | Mill's Churchman in London is in *On Liberty* ch. II, not ch. I. It was the only `[verified]` tag in the dossier | Text opened |
| `vol-3.md:25` | Cicero doesn't just “complain” about Latin. He says that it is richer than Greek (*De Finibus* 1.10) and not beaten in vocabulary (3.5). The poverty of the language is in Lucretius | Latin opened. *Academica* not opened |
| `vol-2.md:30` | Teleology “rather than its cause”. For Aristotle the end is one kind of cause | From memory |
| `vol-2.md:32` | “Contingent” covered only truths. The planning conversation (`05.md:47`) also covers things that might not have existed, which II-10 needs | Compared with the conversation |
| `vol-2.md:36` | “First-person authority” ran together knowing your own mind and having the say over who you are | From memory |
| `vol-3.md:14` | Frege appeared only in 1900–2000. His main works begin in 1879 | From memory |
| `vol-3.md:9` | Nyāya was listed under 200–50 BC. Dates for the *sūtras* run from the 6th c. BC to the 2nd c. AD. Mohism in these years is doubtful | Search result only |
| `vol-1.md:9` | Steel left out of concrete can be found with cover meters or radar | Search result only |

### Conflicts between files

- **Samuel in Volume III.** His sheet says III-3 (`samuel.md:20`); `vol-3.md:9` said III-1; `ideas.md:20` gives both.
- **Threads missing from `vol-3.md`:** Diego, Camila and Lucía in III-1, and Andrés in III-5, according to their sheets.
- **Topics mixed with people.** `vol-3.md` listed “student returns”, but some of them never come back in person. The [timeline](../../story/timeline.md#volume-iii-final-paper) decides who does.
- **Labels outside the seven:** *poor inference* (`ideas.md:28`, `bruno.md:18`), *rejected* (`ideas.md:26`, `andres.md:18`, `renata.md:18`). Left as they are.
- **What `[verified]` allows.** The leads said “safe to cite”. `AGENTS.md` says that a tag doesn't replace opening the source.

### Gaps

| Gap | Now in |
| --- | --- |
| Free will | RU-02 |
| Survey figures for “most philosophers” | RU-18 |
| The error rate of AI detectors | RU-09 |
| Darwin; Hegel; women before 1900; Latin American philosophy | RU-12, RU-18 |
| Aquinas, Maimonides; India and China after III-1 | RU-07 |
| Unnamed works: Epicurus, Mill on other minds, Benacerraf's two papers, Frankfurt, Hume on testimony | RU-05, RU-09, RU-08, RU-02, RU-10 |
| Strongest opposing views: most rows of `vol-1.md` named only allies | every unit |
| Copyright in long quotations, King's above all | RU-14 |

## Readers to find

For spike S-06. **New** means that the leads had no flag.

| Reader | Chapters | Unit |
| --- | --- | --- |
| Clinical psychologist | I-20, II-10, every scene with Bruno | RU-01 |
| Adult child of a parent with an addiction; addiction clinician | I-9, II-7 | RU-02 |
| Person with prosopagnosia | I-15, II-6, II-7 | RU-03 |
| Trans man | every chapter with Samuel | RU-04 |
| Somebody bereaved by violence, or a clinician who works with them. **New** | I-19, I-9, II-5 | RU-05 |
| Specialists in early Indian, early Chinese and Arabic philosophy. **New** | III-1, III-3 | RU-06, RU-07 |
| Logician. **New** | I-11, II-1, II-11 | RU-08 |
| Somebody who knows online grievance forums; water engineer. **New** | II-6 to II-9 | RU-10 |
| Shelter vet; reader from disability ethics. **New** | I-14, II-7, II-8 | RU-12 |
| Practising Catholic woman | I-2, II-10 | RU-13 |
| Somebody who has run a student aid fund. **New** | II-8 | RU-14 |
| Carer since their teens | I-12, II-7 | RU-16 |
| Painting conservator. **New** | II-9 | RU-17 |
| Reader of Sanskrit; reader of classical Chinese; reader of Arabic. **New** | II-4, II-6, II-7, II-10 | RU-19 to RU-22 |
| Metaethicist. **New** | II-7 | RU-21 |
| Cosmologist. **New** | II-10 | RU-22 |
| Engineer, for every hook. **New** | all | all |

## Dictionary terms by unit

For *Ricardo's Dictionary*. Each unit checks the glosses of its own terms.

| Unit | Terms |
| --- | --- |
| RU-01 | telic / atelic · absurd · nihilism · hedonism · eudaimonia |
| RU-02 | determinism · compatibilism · reactive attitudes · akrasia (weakness of will) |
| RU-03 | aesthetic judgement · disinterested · norm |
| RU-04 | first-person authority (two senses) · social construction · performative · sense and reference · pragmatics |
| RU-05 | deprivation account · symmetry argument · reference to the non-existent |
| RU-06 | Stoa, Academy, Peripatos · scepticism (ancient) · atomism |
| RU-07 | falsafa and kalām · isnād · scholasticism · universals |
| RU-08 | valid / sound · a priori · axiom · platonism · fictionalism · complete / consistent |
| RU-09 | qualia · functionalism · physicalism / dualism · hard problem |
| RU-10 | epistemology · JTB · testimony · epistemic injustice · echo chamber |
| RU-11 | falsifiable · induction · scientism · underdetermination · scientific realism |
| RU-12 | moral status · sentience · speciesism · indirect duty |
| RU-13 | genetic fallacy · contingent · ontology · theodicy · properly basic belief |
| RU-14 | luck egalitarianism · entitlement · structural injustice · supererogatory |
| RU-15 | numerical / qualitative identity · persistence · excuse / justification · anattā |
| RU-16 | egoism (two kinds) · moral realism · universalise · filial piety |
| RU-17 | institutional theory · open concept · autographic / allographic · aura |
| RU-18 | teleology · analytic / continental · metaphilosophy · historicism |
| RU-19 | definite description · rigid designator · implicature · illocution · language-game · derivative meaning · jargon |
| RU-20 | identity theory · behaviourism · multiple realisability · causal closure · epiphenomenon · panpsychism · sense-data |
| RU-21 | consequentialism · deontology · *prima facie* duty · virtue · care ethics · metaethics · expressivism · error theory · constructivism · moral relativism |
| RU-22 | contingent / necessary · sufficient reason · kalām · natural theology · fideism · fine-tuning |

## For the author to decide

1. Is Samuel's thread in III-3, III-1 or both?
2. Do *rejected*, *poor inference* and *widely criticised* become one of the seven labels, or does the list grow?
3. Does Latin American philosophy go in? If so, use several countries so that none is hinted at. See [RU-18](RU-18-modern-history-and-progress.md).
