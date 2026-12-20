# The rules

This folder is the Citely brain: how Citely decides why an AI answer cites a page, and how it turns that into a fix. Every LLM that works here follows these rules. So does every person.

## When you answer a question

1. Read `index.md` first. It has one line per wiki page.
2. Open only the pages you need. If a wiki page is not enough, open the source it links to in `raw/`.
3. Answer only from what you opened. After each fact, name the file and the section it came from.
4. If the pages do not hold the answer, say "not known". Do not guess. Add the question to `gaps.md` with today's date.
5. If two pages or two studies disagree, say so and show both.
6. This brain knows the method. It knows nothing about any client. For a client's page, use only what is supplied for that fix.

## When you fix

1. You are given one action item, the client's page and the client's facts. That is all you know about the client.
2. Read the reason page, the fix type page, the page type page and the judgment pages for that item.
3. Mark the item: already done, needs edit, or needs new page.
4. Write the draft fix. Every product claim, price and number in it must appear in the material you were given. If something is missing, write "needs from client". Do not fill it in.
5. Name the wiki pages the draft used.
6. The draft's status is `drafted`. Only a person changes it.
7. Never write anything about a client into this folder.

## When you write

1. Never change a file in `raw/`. Only `tools/ingest.py` writes there.
2. An LLM writes in `wiki/`, `index.md`, `gaps.md` and `log.md`. People write `decisions/`, `eval/`, `tools/` and this file.
3. Every paragraph and every list line ends with a link to its source: the file in `raw/` and the section. No source, no line.
4. Copy numbers, dates, names and sample sizes exactly as the source has them.
5. Copy a study's confidence label (High, Medium, Low) as the source gives it. Never raise it.
6. Say "pattern seen on cited pages", not "the reason it was cited", until the AI Overview text is captured.
7. A client name may appear only as a labelled example, never as the subject of a page or a rule.
8. Make small edits. Change the lines that need it. Keep a page to 600 words or fewer.
9. Replace, do not erase. When a line stops being true, keep it and mark it: `Replaced on 2026-12-19 by the line below.`
10. Date every page: `updated:` at the top, changed on every edit.
11. Give every page a `summary:` line. `tools/lint.py` builds `index.md` from those lines.
12. Add one dated line to `log.md` for every change: what changed, who wrote it, who approved it.
13. Run `python3 tools/lint.py` before you propose a change, once it exists. Fix what it finds.
14. Propose, do not publish. Leave your change as a commit for a person to read. A person pushes.

## The shape of a wiki page

```
---
title: Reason name
summary: One line, what it is and when it matters.
updated: 2026-12-19
written_by: the LLM's name
approved_by:
---

# Reason name

One or two sentences that answer "what is it?".

- One fact per line. [rubric part 1, section name](../../raw/rubric/part1.md#section)
- Evidence: study name, sample size, confidence: Medium. [synthesis, pillar 2](../../raw/studies/synthesis.md#pillar-2)

See also: [Fix type name](../fix-types/fix-type-name.md)
```

`approved_by` stays empty until a person has read the page.

## Where pages go

| Folder | One page per |
| --- | --- |
| `wiki/reasons/` | Reason or group of reasons from the source of truth |
| `wiki/fix-types/` | Kind of fix, such as H2 answers or a comparison table |
| `wiki/page-types/` | Kind of cited page, such as an article, a directory or a thread |
| `wiki/judgment/` | Bar the brain judges against, such as the why bar or the task bar |
