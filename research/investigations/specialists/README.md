# Questions for specialists

Every question that needs professional or first-hand knowledge, in one place (spike S-06). Each `.prompt.md` stands on its own: paste it into a deep-research tool, or use its questions when you write to a person.

This folder is full of spoilers.

## Queue

Order 1 is for II-10: SP-01 is the only one it must wait for, and the other three make it better. Order 2 unblocks the rest of Volume II. Order 3 corrects chapters that are already drafted, or prepares Volume III.

| Order | Prompt | Stands in for | Unblocks | Chapters | Answer | Person |
|---|---|---|---|---|---|---|
| 1 | [SP-01](SP-01-clinical-psychologist.prompt.md) | A clinical psychologist who works with university students | **II-10**, and every scene with Bruno | I-18, I-20, II-6 to II-10 | applied | none yet |
| 1 | [SP-10](SP-10-catholic-religious-life.prompt.md) | A practising Catholic woman with experience of religious life | **II-10** (Mariana) and II-11 | I-2, II-8, II-10, II-11 | applied | none yet |
| 1 | [SP-11](SP-11-student-aid-fund.prompt.md) | Somebody who has run a student hardship fund | **II-10** (the protest) and II-12 | II-2, II-4, II-8 to II-12 | applied | none yet |
| 1 | [SP-17](SP-17-philosophers-and-cosmologist.prompt.md) | Specialists in metaethics, in philosophy of mind, language and science, in philosophy of religion, and a cosmologist | **II-10** (the class) | II-3, II-4, II-6, II-7, II-10 | applied | none yet |
| 2 | [SP-04](SP-04-trans-man.prompt.md) | A trans man, ideally one who works in a family business | **Samuel's contract** | I-10, I-12, II-4, II-7, II-11 or II-12, III | applied | none yet |
| 2 | [SP-05](SP-05-bereaved-by-violence.prompt.md) | Somebody bereaved by homicide, or a clinician who works with them | **II-B5** (Mateo's notebook) | I-9, I-18, I-19, I-20, II-5, II-8, II-B5 | applied | none yet |
| 2 | [SP-06](SP-06-grievance-forums.prompt.md) | A researcher who studies online grievance and misogynist forums and how people leave them | **II-11, II-12** (Nicolás and Tomás) | II-7 to II-12 | applied | none yet |
| 2 | [SP-12](SP-12-young-carer.prompt.md) | Somebody who has cared for a parent since their teens | **II-12** (Lucía) | I-12, II-6, II-9, II-12 | applied | none yet |
| 2 | [SP-13](SP-13-logician.prompt.md) | A logician and a philosopher of mathematics | **II-11**, and Gödel in II-B3 | I-11, II-1, II-11, II-B3 | applied | none yet |
| 2 | [SP-15](SP-15-university-procedure-and-law.prompt.md) | A university administrator and a lawyer | **II-11** (the hearing) and Samuel's contract | I-10, II-3, II-7, II-11, II-B5 | applied | none yet |
| 3 | [SP-02](SP-02-family-addiction.prompt.md) | An adult child of a parent with an addiction, and an addiction clinician | Corrections; Felipe in III | I-8, I-9, II-7 | applied | none yet |
| 3 | [SP-03](SP-03-prosopagnosia.prompt.md) | A person with lifelong prosopagnosia | Corrections | I-15, II-6, II-7, II-9 | applied | none yet |
| 3 | [SP-07](SP-07-water-and-epidemiology.prompt.md) | A drinking-water engineer and an epidemiologist | Corrections | I-3, I-4, II-2, II-6 | applied | none yet |
| 3 | [SP-08](SP-08-engineers.prompt.md) | A structural engineer, a mechanical engineer and a quality engineer | Corrections; the report in II-11 | I-1, I-3, I-5, I-9, I-11, I-13, I-15 to I-20, II-2, II-3, II-7, II-11 | applied | none yet |
| 3 | [SP-09](SP-09-shelter-and-disability-ethics.prompt.md) | A shelter vet or experienced volunteer, and a scholar of disability ethics | Corrections; Elena in III | I-14, II-5, III | applied | none yet |
| 3 | [SP-14](SP-14-conservator-and-philosopher-of-art.prompt.md) | A paintings conservator and a philosopher of art | Corrections | I-16, II-3, II-9, III-6 | applied | none yet |
| 3 | [SP-16](SP-16-classical-languages.prompt.md) | Readers of Sanskrit, Pali, classical Chinese and Arabic | III-1 and III-3 | I-2, I-4, I-12, I-16, I-17, II-2, II-4, II-5, II-7, III-1, III-3 | applied | none yet |

**Answer** goes `to ask → raw saved → checked → applied`. **Person** goes `none yet → asked → has read`. Change both here and nowhere else.

## How the answers were checked

On 2026-12-27 Claude Opus 5.6 fetched the pages cited in all 18 files and searched them for the words quoted. Of 709 quotations, 456 were found word for word, 184 sat on pages that a script can't read, and 69 weren't found. Those 69 were looked at: most weren't quotations, or the link led only to an abstract. Every answer has at least 16 confirmed. This shows that the words exist, not that they support every conclusion. The tool and model behind the answers aren't recorded.

## What an answer allows

| | A checked answer | A person who has read the chapter |
|---|---|---|
| Drafting or correcting a chapter | yes | yes |
| Publishing it | no | yes |

An answer is a lead, not a reader. It can't say how a scene feels to somebody who has lived it. For SP-01 this matters most: II-10 may be drafted from a checked answer, and a clinical psychologist still reads every scene with Bruno before the book is published.

## How to use one

1. Paste the box into an online research tool. Each prompt is self-contained (no local files or story spoilers).
2. Save the whole answer, untouched, as [`../results/`](../results/)`SP-NN-raw.md`, headed with the tool, the model and the date. A second answer is `SP-NN-raw-2.md`.
3. Check it by the [research rules](../README.md): open at least 10 citations, and ask again if fewer than 80% hold up.
4. Apply it. Passages go to `research/refs/`, works to the bibliography, and changes to the task file of each chapter, under *first-hand reads*. Anything that would change the story goes to the author first.
5. Its last part, *Only a person*, is the letter to send when you find that reader.

A new question for a specialist goes into the prompt that fits, or into a new `SP-NN`. The `[specialist]` tags on the character sheets point here.
