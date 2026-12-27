# S08: Single-ciclo calendar, 38→20 consent framing, and Aug–Nov chase migration

**Status:** review · **Owner:** — · **Plan:** [S-08](../../spikes/S-08-single-ciclo-and-consent.md)

## Scope

Migrating the planning documents (`materials/`) and drafted manuscripts (Volumes I, II, and III) from the old full-year (Feb–Dec, 1×/week) course model to the decided single-*ciclo* model (Feb 3 – Jun 2, 2026, Tue/Thu, 33 sessions, Holy Week break), with **38 enrolled / 20 consented / ~5 not meeting the minimum**, and Gabriel's **Aug–Nov** campus consent chase carrying Valentina's aid-fund rollout and slower second-semester follow-ups.

## Follow-up

[Author decisions, 2026-12-27](../../spikes/S-08a-calendar-follow-up.md). Both proposed pairs confirmed. The [calendar](../../../../materials/world/course.md#calendar) and [timeline](../../../../materials/story/timeline.md) include the off-campus and between-class intervals.

## Review

- **T1–T2.** Six shared mornings. Thirty-eight questions grouped for teaching, twenty cleared for print. Check the paired transitions aloud.
- **T3.** The bus, the instructions and the draft rubric precede the campaign win. Read Apr 28–May 12 and May 7–21 against the diary.
- **T4.** One II-B5. Read the June close and later visits together, including the material moved from II-1, II-4, II-5 and II-8–12.
- **T5.** Check 2026 callbacks separately from the 2029 course, the research cutoff and source dates. Human voice and specialist reviews remain outstanding.

## Checks on 27 December 2026

- The dated classroom headings match all 33 meetings in order, including the six shared mornings. Both intervals are fourteen days. Teaching ends on 2 June, with marks on 11 June and a recovery test on 16 June.
- The shared syllabus is in I-F3. The reader advisories and Note keys for II and III are in II-F1 and III-F1. II-B5 is 3,875 words.
- All 61 files passed lint. The twelve prompts concern repeated openings, two possible recaps and three short reading-list Notes. Keep them for the human read.
- All 68 fast tests and 13 toolchain tests passed. All three volumes built as PDFs. The twenty-three *open* labels in II-1 through II-11 match the count in II-12.

## Tasks

- `S08.T1`: Update `materials/world/setting.md`, `materials/world/course.md`, `materials/story/timeline.md`, `materials/story/threads.md`, and `materials/story/disclosure.md` to reflect Variant B (33 sessions, Feb 3 – Jun 2, Holy Week break), 38 enrolled / 20 consented / ~5 non-passers, and the Aug–Nov consent chase + aid-fund rollout. **Done when:** all five `materials/` files agree on dates, session pairings, class size, and which arcs belong to Feb–Jun vs. Aug–Nov.
- `S08.T2`: Update Volume I front and back matter (`I-F1`, `I-F2`, `I-F3`, `I-B4`) and chapter dates (`I-01`–`I-20`) to the Feb 3 – Mar 26 Tue/Thu calendar and the 38→20 consent framing. **Done when:** every Vol I file passes `python3 tools/lint.py -v` with zero errors and no lingering "full year" / "credits in December" / "first semester" contradictions.
- `S08.T3`: Update Volume II front matter (`II-F1`, with the shared syllabus in `I-F3`) and chapters (`II-01`–`II-12`) to the Apr 7 – Jun 2 Tue/Thu calendar, single-*ciclo* credits/points, and adjusted classroom arcs (with Valentina's aid-fund rollout moved out of Apr–Jun). **Done when:** every Vol II chapter passes `python3 tools/lint.py -v` with zero errors and consistent dates/arcs.
- `S08.T4`: Revise `II-B5` (*Final Evaluation*) to cover the June 2 closing (~5 of 38 missing the minimum despite leniency) plus the **Aug–Nov campus consent chase** (Gabriel tracking students down via other lecturers and intermediaries, Valentina's aid-fund rollout and protest, Martín's October anniversary, and slower follow-ups). **Done when:** `II-B5` passes `python3 tools/lint.py -v` and stays within the 4,000-word front/back limit (or splits cleanly if approved).
- `S08.T5`: Continuity sweep of Volume III (`III-F*`, `III-01`–`III-08`, `III-B*`) for any references to 2026 semesters, dates, or the 20-vs-38 class size. **Done when:** `make lint` and `make test` pass with zero errors and no date/semester contradictions remain across the trilogy.
