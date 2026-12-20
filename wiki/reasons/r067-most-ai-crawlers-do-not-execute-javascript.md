---
title: Most AI crawlers do not execute JavaScript
summary: R067 · Technical AEO · direction hurts (JS-only content invisible to these crawlers) · confidence High
updated: 2026-12-19
written_by: Claude
approved_by:
---

# Most AI crawlers do not execute JavaScript

Reason R067 in the source of truth, category Technical AEO. [R067 in v3.md](../../raw/rules/v3.md#r067-most-ai-crawlers-do-not-execute-javascript)

- Check on page: Compare raw HTML (no JS) with the rendered DOM — main content, headings and JSON-LD must be present in the server response itself. [R067 in v3.md](../../raw/rules/v3.md#r067-most-ai-crawlers-do-not-execute-javascript)
- Explanation: Vercel's own log data: GPTBot generated 569 million requests and Claude's crawler 370 million across Vercel's network in one month; JS files were only 11.5% (ChatGPT) and 23.84% (Claude) of requests, downloaded but not executed. GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot, PerplexityBot, Bytespider and Meta showed no rendering; Googlebot and Applebot do render. Data is roughly two years old; a referenced "independent re-test" could not be located. [R067 in v3.md](../../raw/rules/v3.md#r067-most-ai-crawlers-do-not-execute-javascript)
- Evidence: Vercel with MERJ, "The rise of the AI crawler", vercel.com/blog/the-rise-of-the-ai-crawler [R067 in v3.md](../../raw/rules/v3.md#r067-most-ai-crawlers-do-not-execute-javascript)
- Direction: hurts (JS-only content invisible to these crawlers). Confidence: High. Origin: new research. [R067 in v3.md](../../raw/rules/v3.md#r067-most-ai-crawlers-do-not-execute-javascript)
