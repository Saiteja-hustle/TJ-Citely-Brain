# The Citely brain

How Citely decides why an AI answer cites a page, and how it turns that into a fix. One folder of plain files. An LLM can read it. A person can check it.

It holds the method, never a client. CursorClip, Nelax and every client after them live in their own workspaces. A client's page and action item are brought in on the day of a fix and are never stored here.

**Where it stands on 19 Dec 2026:** the skeleton, three sources in `raw/` (the 84 reasons, the evidence pack, the rubric) and `tools/lint.py`, plus all 84 reason pages (R001 to R084). plus 4 judgment pages (the Why bar, its examples, the Task bar and the confidence vocabulary). plus 3 fix types and 3 page types, all taken from the pass examples in the rubric. That is enough to run a first fix. The plan is in the Citely brain mini PRD.

## How it works

Four jobs, always in this order of trust: rules check first, a person checks last.

1. **Ingest.** A source goes into `raw/` untouched. An LLM writes or updates the wiki pages that source touches. Every line links to the source it came from.
2. **Fix.** Given one action item and the client's page, the LLM reads the reason, fix type and page type pages, and writes a draft fix. The draft stays `drafted` until a person reads it.
3. **Measure.** After a fix ships and later runs come in, the result is recorded. What reaches the brain is still an open decision.
4. **Lint.** A script checks every page against the rules, with no model, and rebuilds `index.md`.

To answer, the LLM does not read every page. It reads `index.md`, opens the few pages it needs, and answers from them. If the pages do not hold the answer, it says "not known" and the question goes into `gaps.md`.

## What is in the folder

| Path | What it is | Who writes it |
| --- | --- | --- |
| `AGENTS.md` | The rules. Any tool that opens this folder reads them first | A person |
| `index.md` | One line per wiki page. Read first, every time | An LLM, rebuilt by lint |
| `log.md` | One dated line per change | Whoever made the change |
| `gaps.md` | Questions the brain could not answer | Whoever asked |
| `raw/` | The sources: the 84 reasons, the rubric, the research studies | Only `tools/ingest.py` |
| `wiki/reasons/` | One page per reason or group: what it is, how to check it, the evidence and its strength, how to fix it | An LLM, approved by a person |
| `wiki/fix-types/` | One page per fix | An LLM, approved by a person |
| `wiki/page-types/` | What to do for an article, listicle, directory, discussion or backlink-only site | An LLM, approved by a person |
| `wiki/judgment/` | The why bar, the task bar and the confidence rule | An LLM, approved by a person |
| `decisions/` | Why the brain works the way it does. One dated file per decision | A person |
| `eval/` | Golden cases: an item in, a good fix out | A person writes the cases |
| `tools/` | `ingest.py` and `lint.py` | A person |

The wiki folders and `tools/` hold only a `.gitkeep` until their stage is built. The build order is in the mini PRD.

## How to use it

1. Add this folder to the Claude desktop project that holds the client's page and facts (the + menu, "Add folder").
2. Tell Claude: "Read CLAUDE.md. Then fix this action item: (paste the phase 4 reasoning and action). The client's page and facts are in this project."
3. Claude reads `index.md`, opens the reason, fix type, page type and judgment pages it needs, and writes a draft. The draft is marked `drafted`, names the wiki pages it used, and says "needs from client" where a fact is missing.
4. You read it. Only you mark it shipped.

## The rules, in short

The full list will be in `AGENTS.md`.

- Read `index.md` first.
- Never edit `raw/`.
- Every claim names its source. No source, no line.
- No client data in the brain. A client name appears only as a labelled example.
- Nothing ships by itself. A fix stays `drafted` until a person moves it.
- Weak or conflicting evidence is shown as weak. Until the AI Overview text is captured, say "pattern seen on cited pages", not "the reason it was cited".
- An LLM proposes. A person approves and pushes.

## Where the ideas come from

Andrej Karpathy's LLM wiki pattern: raw sources, a wiki an LLM writes, and a rules file. The 100x Learning Mind adds the parts that make it checkable: source links on every line, lint in code, a gaps file, golden questions written first, and a person who approves every change.
