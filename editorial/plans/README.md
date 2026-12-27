# Planning board

The one place to see what is decided, what is open, and what is ready to work on.

```mermaid
flowchart LR
  I[Idea] --> P[Plan]
  P -->|open questions| S[Spikes]
  S -->|dated decision| F[Feedback:<br/>update the plan]
  F --> T[Tasks]
  T -->|lint + human read| D[Done]
  T -.new questions.-> S
```

1. **Idea.** [`idea.md`](idea.md): what the book is, for whom, and its outline.
2. **Plan.** Strategy documents in this folder say what we want and why.
3. **Spikes.** Each question the plan can't answer by assumption gets a short investigation: a prototype, a measurement, some research or a decision. Write it from the [template](templates/spike.md) into `spikes/`.
4. **Feedback.** Closing a spike updates the plan and the decision log.
5. **Tasks.** Only then are tasks written, one file per chapter ([template](templates/chapter.md)) or per area that crosses chapters ([template](templates/cross.md)). Until then, those files hold a backlog.

## Spikes

◆ These come from what the notes themselves leave open.

| ID | Question | Status | Gates |
|---|---|---|---|
| S-01 | What does Gabriel sound like? Write one model chapter, then settle the [voice guide](../VOICE-GUIDE.md), which is all ◆. The model is I-19 (Mateo); the guide settles once a person has read it and II-1 for voice | in progress | every chapter |
| S-02 | Which ◆ in [`materials/`](../../materials/README.md) does the author approve, change or drop? All approved, 2026-12-26 | closed | every chapter |
| S-03 | Does Volume I follow the [course calendar](../../materials/world/course.md#calendar)? Yes, since 2026-12-26: see the decision log | closed | the numbering of Volume I |
| S-04 | How does the book show its evidence: Notes and marks as the tools have them, or something in Gabriel's own voice? Notes with five marks: see the decision log. The limits in [`rules.yaml`](../rules.yaml) stay as they are | closed | every chapter |
| S-05 | Which of the [reading leads](../../research/leads/README.md) hold up? An AI tool wrote them from memory, and the notes don't show that a person has opened any of them | open | any chapter that names a work |
| S-06 | Who reads the chapters that need somebody with first-hand knowledge? They are tagged `[specialist]` in the leads. The questions are in [`specialists/`](../../research/investigations/specialists/README.md) | open | those chapters |
| S-07 | Whose name goes on the title page, given that Gabriel's is already in the title? Which licence, and what does the copyright page say about AI? | open | the first release |
| S-08 | [Single-ciclo course (Feb–Jun), 38→20 consent framing, and Aug–Nov follow-ups](spikes/S-08-single-ciclo-and-consent.md): Variant B (33 sessions, Tue/Thu, Holy Week break), 38 enrolled / 20 consented / ~5 not meeting the minimum, and Valentina's aid-fund rollout moved to the Aug–Nov consent chase | closed | calendar and framing revisions across Vols I–III |
| S-08a | [Paired mornings, working examples and the two fortnights](spikes/S-08a-calendar-follow-up.md) | closed | S08.T1–T5 |
| S-09 | [Do the sources of the classroom report support its claims?](spikes/S-09-classroom-report-sources.md) Ten checked, seven works added, one replaced; Elliott limitation confirmed 2026-12-27 | closed | I-F2 |

## Tasks

| File | What | Status |
|---|---|---|
| [II-01](tasks/chapters/II-01-logic.md) | II-1, Logic: the pilot for Volume II | review |
| [II-02](tasks/chapters/II-02-epistemology.md) | II-2, Epistemology | review |
| [II-03](tasks/chapters/II-03-philosophy-of-science.md) | II-3, Philosophy of science | review |
| [II-04](tasks/chapters/II-04-philosophy-of-language.md) | II-4, Philosophy of language | review |
| [II-05](tasks/chapters/II-05-metaphysics.md) | II-5, Metaphysics | review |
| [II-06](tasks/chapters/II-06-philosophy-of-mind.md) | II-6, Philosophy of mind | review |
| [II-07](tasks/chapters/II-07-ethics.md) | II-7, Ethics and metaethics | review |
| [II-08](tasks/chapters/II-08-political-philosophy.md) | II-8, Political philosophy | review |
| [II-09](tasks/chapters/II-09-aesthetics.md) | II-9, Aesthetics | review |
| [II-10](tasks/chapters/II-10-philosophy-of-religion.md) | II-10, Philosophy of religion | review |
| [II-11](tasks/chapters/II-11-philosophy-of-mathematics.md) | II-11, Philosophy of mathematics | review |
| [II-12](tasks/chapters/II-12-metaphilosophy.md) | II-12, Metaphilosophy | review |
| [II-F, II-B](tasks/cross/II-front-and-back.md) | Volume II, front and back matter | review |
| [III-01](tasks/chapters/III-01-world-the-romans-found.md) | III-1, The World the Romans Found: the pilot for Volume III | review |
| [III-02](tasks/chapters/III-02-ancient-world-transformed.md) | III-2, The Transformation of the Ancient World | review |
| [III-03](tasks/chapters/III-03-thousand-years-of-argument.md) | III-3, A Thousand Years of Argument | review |
| [III-04](tasks/chapters/III-04-nature-began-to-answer.md) | III-4, When Nature Began to Answer | review |
| [III-05](tasks/chapters/III-05-philosophical-explosion.md) | III-5, The Philosophical Explosion | review |
| [III-06](tasks/chapters/III-06-philosophers-specialise.md) | III-6, The Philosophers Specialise | review |
| [III-07](tasks/chapters/III-07-problems-we-inherited.md) | III-7, The Problems We Inherited | review |
| [III-08](tasks/chapters/III-08-last-audit.md) | III-8, The Last Audit | review |
| [III-FB](tasks/cross/III-front-and-back.md) | Volume III: front and back matter | review |
| [S08](tasks/cross/S08-single-ciclo-migration.md) | Single-ciclo (Feb–Jun) calendar, 38→20 consent framing, and Aug–Nov chase migration | review |

## Conventions

- **IDs.** Spikes are `S-01`. Chapters are `I-07`, front matter `I-F1`, back matter `I-B1`. Tasks add a number: `I-07.T3`.
- **Status.** Spikes go `open → in progress → closed`. Files and tasks go `backlog → ready → in progress → review → done`.
- **Commits.** One task per commit where practical, with its ID first: `I-07.T3: rewrite the harbour chapter`.

**To close a spike:** write its findings and dated decision, update each plan it names, write the tasks it unblocks, then update this board.

## Decision log

| Date | Decision | From |
|---|---|---|
| 2026-12-24 | Three volumes about one course, *Introduction to Philosophy I*, in 2026. Each has its question as a title | the author, [conversation 6 to 8](../../research/investigations/results/conversation/08.md) |
| 2026-12-24 | English first. The conversation is in Spanish | the author |
| 2026-12-24 | A public university in an unnamed Latin American country, with a hard entrance exam. The students take engineering and need the credits | the author; [setting](../../materials/world/setting.md) |
| 2026-12-24 | Mateo's brother studied the same degree and was killed. Mateo failed the entrance exam twice | the author; [Mateo](../../materials/characters/mateo.md) |
| 2026-12-24 | Each character's notes say what every volume reveals and what is never told | the author; [disclosure](../../materials/story/disclosure.md) |
| 2026-12-24 | The book moves onto the template | the author |
| 2026-12-26 | Volume I follows the course calendar, with no new chapters: February 3 goes in I-F1 and June 9 in I-B4 | the author; S-03 |
| 2026-12-26 | In Volume II, August 4 opens II-1; November 24 and December go in II-B5. Front and back matter may run to 4,000 words | the author |
| 2026-12-26 | Chapters of Volumes II and III run 2,500 to 4,000 words | the author |
| 2026-12-26 | Notes correct plain slips of fact. Gabriel's errors of judgement or interpretation wait for *Corrections* or Volume III | the author; part of S-04 |
| 2026-12-26 | Every ◆ in `materials/` is approved as it stood that day. New proposals are marked “◆ new” with a date | the author; S-02 |
| 2026-12-26 | The model chapter is I-19, Mateo | the author; S-01 |
| 2026-12-26 | Notes keep the marks ✓ ~ ✗ ◇ ?. ✗ now means that Gabriel got it wrong and the Note puts it right | the author; S-04 |
| 2026-12-26 | Drafting goes on from II-1 to II-2, II-3 and II-4. This is a go-ahead, not a finished voice read of II-1 | the author |
| 2026-12-26 | Drafting goes on to II-5 and II-6, on the same terms | the author |
| 2026-12-26 | Drafting goes on to II-7 and II-8, on the same terms | the author |
| 2026-12-26 | Drafting goes on to II-9, on the same terms | the author |
| 2026-12-26 | Questions for specialists are kept in one place as prompts for deep research. A checked answer unblocks drafting, II-10 included. A person still reads those chapters before publication | the author; S-06; [the prompts](../../research/investigations/specialists/README.md) |
| 2026-12-26 | SP-01 applied: in II-10 Gabriel asks Bruno directly in private, keeps football under the six guardrails, hands over at the desk to a named person, and never undermines religious belief; ongoing help is shown alongside no diagnosis/cause/cure; Camus's refusal sits beside his question; an international helpline note goes in back matter | the author; S-06; [SP-01](../../research/investigations/specialists/SP-01-clinical-psychologist.prompt.md) |
| 2026-12-26 | SP-05 applied: after Mateo's in-class disclosure on May 26 (I-19), Gabriel follows up privately — realistically, with one false start and then a semi-hurried private meeting where he offers a few reading recommendations and contact details for a professional, without acting as therapist or pressing Mateo | the author; S-06; [SP-05](../../research/investigations/specialists/SP-05-bereaved-by-violence.prompt.md) |
| 2026-12-26 | SP-06 applied: Tomás recognises his own old pattern in the forums Nicolás reads — signs of recognition of pain and promises to continue down the path toward an external enemy — rather than a literal "flattery first" script; keep Nicolás's self-contempt beneath the anger, exits gradual and incomplete, Tomás's printed page clumsy and only a small opening alongside existing doubt, zero real forum/creator names or scales/glossaries/slogans, and Laura's dignity visible | the author; S-06; [SP-06](../../research/investigations/specialists/SP-06-grievance-forums.prompt.md) |
| 2026-12-26 | SP-14 applied: in II-3 Renata's workshop place is a year's trial as a studio assistant (after portfolio review and two interviews, starting on stretchers and notes, kept off original paint until chemistry and conservation school) and Note 12 distinguishes Italian visible-close-up retouching from naked-eye-invisible practice and AIC examination-detectability; in II-9 the canvases arrive in a padded rigid box with wooden spacers clear of the paint; in I-16 and II-9 Lessing's separation of aesthetic value from artistic originality/integrity and Dutton's misrepresentation-of-achievement point are stated cleanly | the author; S-06; [SP-14](../../research/investigations/specialists/SP-14-conservator-and-philosopher-of-art.prompt.md) |
| 2026-12-26 | SP-15 applied: in II-3 Renata's withdrawal form is filed at the registry and Gabriel signs only a lecturer acknowledgement line; Diego's November disciplinary outcome is a written reprimand and closing the notes business (no cash fine); Samuel's November contract uses a registered limited-liability form in his own name (self-ID continuity, no former name); the 12 November hearing stays a country-neutral academic-committee review with written notice and minutes | the author; S-06; [SP-15](../../research/investigations/specialists/SP-15-university-procedure-and-law.prompt.md) |
| 2026-12-26 | SP-16 applied: tightened philological Notes in I-12 (disputed closing clause of *Analects* 4.18 and Warring States *Ru* emphasis on obedience/respect), I-16 (Goldin 2018 on Xie He's sixth criterion and Liu Shaozu; Zhang Yanyuan's both halves across chs. 1–2), II-2 (Dharmottara's *Nyāyabinduṭīkā* mirage vs. *Laghuprāmāṇyaparīkṣā* insects-for-smoke classed as doubt, plus Stoltz on factive *pramāṇa*), and II-5 (*Milindapañha* `mil3.1.1` *paramatthato* / "in the absolute sense" and separate `mil3.2.1` time-identity passage); I-2, I-4, I-17, and II-4 held up cleanly; Volume III guardrails (Yang Zhu, *Mozi* 25, Han-era school categories, Arabic *falsafa*) recorded in `facts.md` (`SP16-01` to `SP16-08`) | the author; S-06; [SP-16](../../research/investigations/specialists/SP-16-classical-languages.prompt.md) |
| 2026-12-26 | SP-11 applied: Lucía's returned grant goes to number 38 and the other 36 stand; an independent second reader rescores her corrected form, which comes 39th. Valentina publishes the criteria, cut-off and totals, sends each applicant their own breakdown, and posts no scores by number | proposed from the research, logged 2026-12-27 when the author asked for best effort; S-06; [SP-11](../../research/investigations/specialists/SP-11-student-aid-fund.prompt.md) |
| 2026-12-27 | In II-3 Renata keeps her line “which part is me”, along with the year's trial | as above; [SP-14](../../research/investigations/specialists/SP-14-conservator-and-philosopher-of-art.prompt.md) |
| 2026-12-27 | Drafting goes on to II-10, on the same terms | the author |
| 2026-12-27 | Drafting goes on to II-11, on the same terms | the author |
| 2026-12-27 | Drafting goes on to II-12, on the same terms | the author |
| 2026-12-27 | Drafting goes on to the front and back matter of Volume II, with a new last page, *Finding Help* (II-B6), on the same terms | the author |
| 2026-12-27 | Volume I gets its own *Finding Help* (I-B5), named in the syllabus and in the Note on Camus in I-20, and a revision of the chapters: repeated openings and gestures, slips of continuity, Gabriel's longest sentences in class. No change to the story | the author |
| 2026-12-27 | S-08 decided: *Introduction to Philosophy I* runs as a single 4-month *ciclo* (Feb 3 – Jun 2, 2026, Tue/Thu, 33 sessions) with Holy Week (30 Mar – 5 Apr) between Vol I (16 sessions) and Vol II (17 sessions). 38 students enrolled, 20 consented to appear in the book, and ~5 missed the minimum credits despite Gabriel's leniency. In the second *ciclo* (Aug–Nov), Gabriel chases former students around campus (via lecturers and intermediaries) for page review and consent; those extra conversations carry the slower second-semester arcs, including Valentina's aid-fund rollout and protest | the author; [S-08](spikes/S-08-single-ciclo-and-consent.md) |
| 2026-12-27 | S-08a approved. Group all questions, pair I-8/9 and I-17/18, use the bus and Gabriel’s instructions, debate draft criteria, preserve both fortnights and keep one II-B5. | the author, [S-08a](spikes/S-08a-calendar-follow-up.md) |
| 2026-12-27 | Refactored Volume I front matter into three pieces: I-F1 (*Before We Begin*, merging 2025 feedback, article origin, 38→20 consent/student table, and 3 February); I-F2 (*Starting from the Students' Questions: A Classroom Action-Research Report*, formatted in APA 7th with hanging indents, Figures 1–2, working hypothesis, curriculum design, and 2025 vs. 2026 supporting indicators); and I-F3 (*From the Article to the Notes, and the Working Syllabus*, framing the three volumes as expanded accessible notes/annexes plus syllabus, *Finding Help*, and reading marks). Added a teacher's *Case record* profile table at the start of all 20 Volume I chapters | the author |
| 2026-12-27 | S-09 closed: confirmed the Elliott limitation in I-F2 (leaving out surrounding curriculum structures) and accepted the audited source revisions (13/13 opened citations verified; 18 APA 7th references; ready for human voice read) | the author; [S-09](spikes/S-09-classroom-report-sources.md) |
