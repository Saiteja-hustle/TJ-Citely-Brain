---
title: Adding schema markup on its own did not move AI citations in a controlled before/after test
summary: R073 · Technical AEO · direction no effect (causal) · confidence High
updated: 2026-12-19
written_by: Claude
approved_by:
---

# Adding schema markup on its own did not move AI citations in a controlled before/after test

Reason R073 in the source of truth, category Technical AEO. [R073 in v3.md](../../raw/rules/v3.md#r073-adding-schema-markup-on-its-own-did-not-move-ai-citations-in-a-controlled-beforeafter-test)

- Check on page: application/ld+json script present — presence alone is not expected to move citation rate per this test. [R073 in v3.md](../../raw/rules/v3.md#r073-adding-schema-markup-on-its-own-did-not-move-ai-citations-in-a-controlled-beforeafter-test)
- Explanation: Comparing 1,885 pages that newly added JSON-LD against roughly 4,000 matched controls over 30 days before and after: AI Overviews changed -4.6% (both groups were already falling, so not attributed to schema), AI Mode +2.4% (not significant — the raw +43% was matched by controls), ChatGPT +2.2% (not significant). All schema types (Article, FAQ, Product, HowTo, Organization) were pooled together. No mechanism found for an effect; the authors point to the live-fetch finding above as a likely explanation. [R073 in v3.md](../../raw/rules/v3.md#r073-adding-schema-markup-on-its-own-did-not-move-ai-citations-in-a-controlled-beforeafter-test)
- Evidence: Ahrefs (Louise Linehan, Xibeijia Guan), "We Tracked 1,885 Pages Adding Schema. AI Citations Barely Moved.", May 11 2026 mod. Nov 18 2026, https://ahrefs.com/blog/schema-ai-citations/ (n=1,885 pages, difference-in-differences design) [R073 in v3.md](../../raw/rules/v3.md#r073-adding-schema-markup-on-its-own-did-not-move-ai-citations-in-a-controlled-beforeafter-test)
- Direction: no effect (causal). Confidence: High. Origin: new research. [R073 in v3.md](../../raw/rules/v3.md#r073-adding-schema-markup-on-its-own-did-not-move-ai-citations-in-a-controlled-beforeafter-test)
