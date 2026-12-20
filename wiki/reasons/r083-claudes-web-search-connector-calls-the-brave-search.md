---
title: Claude's web-search connector calls the Brave Search API — a page unreachable to Brave is unreachable to Claude's live citations
summary: R083 · Technical AEO · direction helps (prerequisite) / gate · confidence Medium-High
updated: 2026-12-19
written_by: Claude
approved_by:
---

# Claude's web-search connector calls the Brave Search API — a page unreachable to Brave is unreachable to Claude's live citations

Reason R083 in the source of truth, category Technical AEO. [R083 in v3.md](../../raw/rules/v3.md#r083-claudes-web-search-connector-calls-the-brave-search-api--a-page-unreachable-to-brave-is-unreachable-to-claudes-live-citations)

- Check on page: Not independently checkable on-page; check the page's presence in Brave Search results directly as a proxy. [R083 in v3.md](../../raw/rules/v3.md#r083-claudes-web-search-connector-calls-the-brave-search-api--a-page-unreachable-to-brave-is-unreachable-to-claudes-live-citations)
- Explanation: Anthropic's own documentation confirms Claude's web-search connector calls the Brave Search API (support doc dated Apr 9 2026); this was independently verified in March 2025 by researcher Simon Willison, who matched Claude's citations to Brave Search results and found the underlying "BraveSearchParams." This means a page's visibility in Brave's own index is a prerequisite for Claude citing it live, separate from whether ClaudeBot itself has crawled the page for training. [R083 in v3.md](../../raw/rules/v3.md#r083-claudes-web-search-connector-calls-the-brave-search-api--a-page-unreachable-to-brave-is-unreachable-to-claudes-live-citations)
- Evidence: Anthropic, Claude for Government Help Center, https://support.claude.com/en/articles/14503775-mcp-web-search; Simon Willison, "Anthropic use Brave", Mar 21 2025, https://simonwillison.net/2025/mar/21/anthropic-use-brave/ [R083 in v3.md](../../raw/rules/v3.md#r083-claudes-web-search-connector-calls-the-brave-search-api--a-page-unreachable-to-brave-is-unreachable-to-claudes-live-citations)
- Direction: helps (prerequisite) / gate. Confidence: Medium-High. Origin: my project references. [R083 in v3.md](../../raw/rules/v3.md#r083-claudes-web-search-connector-calls-the-brave-search-api--a-page-unreachable-to-brave-is-unreachable-to-claudes-live-citations)
