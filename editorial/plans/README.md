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
