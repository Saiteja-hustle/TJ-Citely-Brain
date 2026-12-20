---
title: Current AI crawler tokens and robots.txt behavior differ per engine
summary: R063 · Technical AEO · direction context / configuration gate · confidence High
updated: 2026-12-19
written_by: Claude
approved_by:
---

# Current AI crawler tokens and robots.txt behavior differ per engine

Reason R063 in the source of truth, category Technical AEO. [R063 in v3.md](../../raw/rules/v3.md#r063-current-ai-crawler-tokens-and-robotstxt-behavior-differ-per-engine)

- Check on page: Parse robots.txt per distinct bot token; a rule for one bot (e.g. ClaudeBot) does not cover a sibling bot (e.g. Claude-SearchBot). [R063 in v3.md](../../raw/rules/v3.md#r063-current-ai-crawler-tokens-and-robotstxt-behavior-differ-per-engine)
- Explanation: OpenAI uses GPTBot (training), OAI-SearchBot (ChatGPT search index) and ChatGPT-User (user-triggered; OpenAI itself warns robots.txt "may not" govern it), plus OAI-AdsBot. Anthropic uses ClaudeBot (training), Claude-SearchBot (search indexing — blocking it "may reduce your site's visibility and accuracy"), and Claude-User (user fetches); all honor robots.txt and Crawl-delay, per subdomain. Perplexity uses PerplexityBot (honors robots.txt) and Perplexity-User ("generally ignores robots.txt rules"). Google uses Googlebot (Search, including AIO/AI Mode) and Google-Extended (Gemini training/grounding) separately. [R063 in v3.md](../../raw/rules/v3.md#r063-current-ai-crawler-tokens-and-robotstxt-behavior-differ-per-engine)
- Evidence: Search Engine Journal, https://www.searchenginejournal.com/anthropics-claude-bots-make-robots-txt-decisions-more-granular/568253/; Perplexity Crawlers documentation (via secondary sources) [R063 in v3.md](../../raw/rules/v3.md#r063-current-ai-crawler-tokens-and-robotstxt-behavior-differ-per-engine)
- Direction: context / configuration gate. Confidence: High. Origin: new research. [R063 in v3.md](../../raw/rules/v3.md#r063-current-ai-crawler-tokens-and-robotstxt-behavior-differ-per-engine)
