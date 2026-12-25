# The research prompt ◆

◆ A proposal. One prompt for every [unit](README.md). The tool can't see this repository, so the prompt has to stand alone.

## Before you paste

1. Open the unit and copy its parts into the brackets.
2. **Leave the story out:** no student's name, no plot, no “Gabriel”. Write “a student” or “an engineer”.
3. Write out in full anything that is only a link to another unit.
4. If a unit has more than about eight texts, run it in two halves and save them as `S-05-RU-NN-raw-a.md` and `S-05-RU-NN-raw-b.md`.

| Bracket | Taken from |
| --- | --- |
| `[TITLE]` | the title |
| `[QUESTIONS]` | Core questions and status |
| `[TEXTS]` | Primary texts to check, without the tags |
| `[OPPOSING VIEW]` | Strongest opposing view |
| `[EXAMPLE]` | Engineering hook |
| `[MYTHS]` | Myths to avoid |
| `[SPECIAL CHECKS]` | Verification flags about facts. Leave out story rules |

## The prompt

```text
You are a philosophy researcher and historian of ideas. I am checking the facts
for an introduction to philosophy for general readers. Research ONE topic, in
depth. I already have a list of leads written from memory. Some are wrong. Your
job is to test them, not to agree with them.

TOPIC: [TITLE]

QUESTIONS, each with the status I would give it today
[QUESTIONS]

TEXTS TO CHECK
[TEXTS]

THE STRONGEST OPPOSING VIEW, as I understand it
[OPPOSING VIEW]

AN EXAMPLE I WANT TO USE
[EXAMPLE]

MISTAKES I WANT TO AVOID
[MYTHS]

SPECIAL CHECKS
[SPECIAL CHECKS]

RULES
- Open the source. Say for each work whether you opened the text itself, only an
  abstract or catalogue record, or nothing.
- "Not found" is a good answer. A guess is not.
- Never invent a work, an edition, a date, a study, a page or a quotation.
- Quote only words you can see in a source you have opened: at most one short
  sentence per work, with the link and the translator. Otherwise paraphrase.
- Give chapter and section numbers. Give a page number only if you saw the page,
  and name the edition.
- Dates and figures need one primary source or two independent ones. For ancient
  and non-Western texts give a range and say who defends it.
- Do not use Wikipedia, blogs, quotation sites or AI-written pages as sources.
  You may follow them to a real source.
- For empirical claims, prefer reviews and meta-analyses. Give the sample size
  and say whether the finding has been replicated.
- In a dispute, give each side and name who holds it. Mark your own view as yours.
- Use nothing published after 2026.
- Say if a claim holds only in one country or one legal system.
- Write in British English, plainly, without filler.

RETURN, in this order
1. SUMMARY. At most 150 words: what changed compared with my leads.
2. FINDINGS. A table: number | claim | verdict (confirmed, corrected, disputed,
   not found) | source, with DOI or stable link | what you opened | confidence
   (high, medium, low) and why.
3. TEXTS. A table with every work above: correct title, author, year, venue or
   publisher | exact chapter or section | best modern edition or translation |
   DOI or stable link | what you opened. Correct my mistakes openly.
4. MISSING. Up to five works or traditions I should have listed, with the reason
   for each. Include views from outside Europe and North America if they are
   really about this question.
5. OPPOSING VIEW. Its best form in 200 words, which its defenders would accept.
   Then the best reply, and the best answer to that reply.
6. STATUS. For each question choose one label and defend it in two sentences:
   demonstrated under stated assumptions; well established; refuted; partly
   resolved; reformulated; transferred to another discipline; open.
   Never write "most philosophers" without a figure and its source.
7. MYTHS. For each: true, false or half true, and the source that shows it.
   Add any that I missed.
8. THE EXAMPLE. Is it technically right? What would a specialist object to?
9. EXPLAIN IT. The central idea in 120 words for somebody who has never read
   philosophy, starting from a concrete case and not from a definition.
10. NOT RESOLVED. What you couldn't open, what sources disagree about, and what
    a human specialist should check.
```

## If the answer is weak

Under 80% of the citations held up, or the table says “opened” for texts that were not. Run it again in a new conversation, and put this first:

```text
An earlier attempt at this gave citations that did not hold up. For every row,
give the link first and the claim second. Leave out any row without a link that
opens. Ten solid findings are better than forty doubtful ones.
```

Keep both answers. Never repair the first one by hand.

## Run by an agent in this repository

An agent that can read these files doesn't paste the prompt. It gets one unit number and follows this. The rules and the ten parts of the answer are the ones in the prompt above.

**Writes these three things and nothing else**

1. `research/investigations/results/S-05-RU-NN-raw.md`: the answer, in the ten parts, headed with the tool, the model and the date. No story: no student, no plot.
2. `research/refs/RU-NN.json`: the passages, in the form below.
3. In its own unit file: **Status** becomes `raw saved`, and **Findings** gets at most 25 lines: what changed, what each text really says (with passage IDs), what couldn't be opened. It leaves the rest of the unit alone.

**The original text, not a description of it**

- Find a copy that any reader can open without an account: Project Gutenberg, Wikisource, Perseus, the Internet Archive's full text, a university or publisher's open page, a journal's open access copy. No pirate copies, whatever they are called.
- Open it with `python3 tools/local/passages.py fetch URL`. It saves the page or PDF as plain text and prints the path. Search that file and **read the passage with the text around it**. A search result, a summary or a page that describes the work doesn't count as opened.
- If a site answers with a robot check, don't try to get past it: use another open copy. PubMed Central often does. For its papers use Europe PMC, `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC…/fullTextXML`, and give the PubMed Central page in `read_at`.
- The URL must lead to the text itself, not to a catalogue page. Prefer the page of the chapter if the site has one.
- Prefer the original language as well when the argument hangs on a word.

**One entry for each passage**

```json
[{"id": "RU-13-01",
  "work": "J. S. Mill, On Liberty (1859)",
  "edition": "Project Gutenberg no. 34901, from the Walter Scott edition",
  "url": "https://www.gutenberg.org/cache/epub/34901/pg34901.txt",
  "rights": "public domain",
  "heading": "CHAPTER II.",
  "next_heading": "CHAPTER III.",
  "quote": "the same causes which make him a Churchman in London, would have made him a Buddhist or a Confucian in Pekin",
  "supports": "The place of birth explains a belief without refuting it"}]
```

- `quote`: copied from the saved text, never from memory. Public domain or open licence: one to three sentences. **Copyright: at most 14 words, and one passage for each work.** A modern translation of an old text is usually in copyright.
- `rights`: `public domain`, `open licence` or `copyright`. When in doubt, `copyright`.
- `heading` and `next_heading`: the headings just before and just after the passage, **exactly as the saved text prints them**, long enough to be unique. This is what proves the chapter. `next_heading` is the first words that really follow the section: the next heading, “References”, “Notes” or the page footer. It is `null` only when nothing follows, and then `note` says so.
- `access` and `original`: only when the text behind the URL is **not** the work you are after. `"quoted in"` means that it prints the author's own words, in quotation marks or as a set-off quotation. `"reported in"` means that it describes the view. `original` is `{"author", "work", "year", "page_reported"}`; leave out `page_reported` if the text gives no page. `work`, `edition` and `url` always name what the link opens. An article cited for its own claim is not indirect.
- `print_url` (optional): `false` when the host states no permission. The link is then for checking only, and `publisher` gives the DOI or the publisher's page.
- `read_at` (optional): the page a person should open, when `url` is a feed or a raw file made for machines. `note` (optional): anything a person must know about the copy.
- **A copyright work posted without the owner's permission isn't an open copy**, even on a university's course page. If the host doesn't say that it may share the text, use the publisher's extract, the author's own page or an open article instead.
- `python3 tools/local/passages.py check research/refs/RU-NN.json` opens every URL and looks for the words between the two headings. **Every entry must say `ok`.** If one fails, correct the reference. Never bend the quotation or the heading to make it pass, and drop what you can't fix.

**When there is no open copy**, say so in the TEXTS table: `not accessible online`, with the DOI or the publisher's page, and what you did open instead (an open article by the same author, a review, the *Stanford Encyclopedia of Philosophy*). Nothing in the answer may then claim to know what the work says on a given page or chapter.

**Manners:** one request at a time to each site, with a pause. Search with the names of works and ideas only: nothing about this book.
