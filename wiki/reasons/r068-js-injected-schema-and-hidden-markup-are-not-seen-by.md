---
title: JS-injected schema and hidden markup are not seen by any engine at live fetch except Gemini
summary: R068 · Technical AEO · direction no effect (for live-fetch, schema-only facts) · confidence Low (n=1)
updated: 2026-12-19
written_by: Claude
approved_by:
---

# JS-injected schema and hidden markup are not seen by any engine at live fetch except Gemini

Reason R068 in the source of truth, category Technical AEO. [R068 in v3.md](../../raw/rules/v3.md#r068-js-injected-schema-and-hidden-markup-are-not-seen-by-any-engine-at-live-fetch-except-gemini)

- Check on page: Every key fact present in JSON-LD is also present in visible rendered text. [R068 in v3.md](../../raw/rules/v3.md#r068-js-injected-schema-and-hidden-markup-are-not-seen-by-any-engine-at-live-fetch-except-gemini)
- Explanation: In a controlled test embedding one product price 8 different ways, no engine extracted a value that existed only in JSON-LD, hidden Microdata or hidden RDFa — only visible HTML was extracted. Gemini (4 of 8 methods) was the only system that ran JS. Mechanism stated (no render step = no access to JS-injected content). [R068 in v3.md](../../raw/rules/v3.md#r068-js-injected-schema-and-hidden-markup-are-not-seen-by-any-engine-at-live-fetch-except-gemini)
- Evidence: searchVIU, test dated Oct 30 2025, https://www.searchviu.com/en/schema-markup-and-ai-in-2025-what-chatgpt-claude-perplexity-gemini-really-see/ (n=1 page, single test) [R068 in v3.md](../../raw/rules/v3.md#r068-js-injected-schema-and-hidden-markup-are-not-seen-by-any-engine-at-live-fetch-except-gemini)
- Direction: no effect (for live-fetch, schema-only facts). Confidence: Low (n=1). Origin: new research. [R068 in v3.md](../../raw/rules/v3.md#r068-js-injected-schema-and-hidden-markup-are-not-seen-by-any-engine-at-live-fetch-except-gemini)
