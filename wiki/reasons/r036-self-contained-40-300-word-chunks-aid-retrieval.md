---
title: Self-contained 40-300 word chunks aid retrieval (chunking benchmark)
summary: R036 · Content structure · direction helps (mechanism stated for RAG generally, not confirmed as a live AI-search pipeline) · confidence Low-Medium
updated: 2026-12-19
written_by: Claude
approved_by:
---

# Self-contained 40-300 word chunks aid retrieval (chunking benchmark)

Reason R036 in the source of truth, category Content structure. [R036 in v3.md](../../raw/rules/v3.md#r036-self-contained-40-300-word-chunks-aid-retrieval-chunking-benchmark)

- Check on page: Each H2/H3 section's opening answer runs roughly 40-300 words and reads correctly in isolation. [R036 in v3.md](../../raw/rules/v3.md#r036-self-contained-40-300-word-chunks-aid-retrieval-chunking-benchmark)
- Explanation: A Feb 2026 RAG chunking benchmark found chunk-strategy materially affects what a retrieval pipeline surfaces, supporting the practice of writing each subquestion's answer as one self-contained 40-300 word block rather than stretching one block past 300 words. Mechanism stated (retrieval-chunk boundaries determine what a model can extract whole). [R036 in v3.md](../../raw/rules/v3.md#r036-self-contained-40-300-word-chunks-aid-retrieval-chunking-benchmark)
- Evidence: FloTorch benchmark, reported via Fast.io, "7 Best Chunking Strategies for RAG Pipelines in 2026", https://www.fast.io/resources/best-chunking-strategies-for-rag.md [R036 in v3.md](../../raw/rules/v3.md#r036-self-contained-40-300-word-chunks-aid-retrieval-chunking-benchmark)
- Direction: helps (mechanism stated for RAG generally, not confirmed as a live AI-search pipeline). Confidence: Low-Medium. Origin: my project references. [R036 in v3.md](../../raw/rules/v3.md#r036-self-contained-40-300-word-chunks-aid-retrieval-chunking-benchmark)
