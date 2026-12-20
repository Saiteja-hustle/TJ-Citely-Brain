# eval/

The eval is how we check the brain. Every draft the brain writes for a client is judged against Tj's golden pairs. A golden pair is an input and the output Tj would call good. Tj writes the pairs. Claude never writes them.

## Where the pairs go

`eval/pairs/`, one file per pair, named `kind-short-name.md`. Each file has:

- **Kind:** `write a new article` or `fix an existing page`.
- **Input:** Tj's demand or brief, word for word, with any facts, sources and numbers he supplied.
- **Tj's corrections:** the feedback he gave while it was drafted, word for word.
- **Output:** the final version Tj accepted, exactly as it stands.
- **What makes it good:** Tj's own points. If Claude infers one, it says "inferred".

The pairs start with Tj's own blog posts. A client draft that Tj approves can be added later as a new pair.

## How a draft is judged

1. **Rules, checked by code.** The draft says `drafted`, names `wiki/` pages, does not contain the words "the reason it was cited", contains no rule or reason id, and anything it quotes is in the supplied material.
2. **Pick the pairs.** Take the one to three golden pairs closest to this draft in kind and subject.
3. **Judgment, by a second chat.** Yes means good: is every claim, price and number found in the client material; is every missing fact marked "needs from client"; are findings stated as "a pattern seen on cited pages"; does the draft match the pair's structure and voice; could it be sent as-is.
4. **Tj reads the draft next to the pair** and says which is closer to his standard. Tj sets the pass mark. The model never scores itself.
5. **What was missing goes into `gaps.md`**, or becomes a new rule or a new pair.

## With and without the brain

To test the brain itself, run the same input twice, once with the brain and once without, and compare each with the golden output. If the brain's draft is not closer, the brain is not helping yet.

## Cases so far

Three pairs from Tj's blog posts are in [eval/pairs/](pairs/README.md) (batches 1 and 2 of 4, six pairs). Tj has not yet marked which pairs he approves.
