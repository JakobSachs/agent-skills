# Quoted examples

The blockquotes are verbatim. Labels and editorial notes are ours. Some sources give only a phrase or a passage to flag; those have no quoted rewrite. The examples illustrate wording, not verified claims.

## Before and after

From [Humanizer, v4.0.0](https://github.com/blader/humanizer/blob/main/SKILL.md), under the [MIT license](quotation-licenses.md).

### Contrast split across sentences

Before:
> This does not mean every choice is equal. It means there is no external system that confirms which choice is right.

After:
> The choices differ, but no outside system will tell you which one is right.

### A closer that repeats the paragraph

Before:
> Caching cuts repeat work.
>
> That is the real win.
>
> Retries hide brief outages.
>
> That is the real win.

After:
> Caching cuts repeat work.
>
> Retries hide brief outages.

### Announcing the explanation

Before:
> Let's dive into how caching works in Next.js. Here's what you need to know.

After:
> Next.js caches data at multiple layers, including request memoization, the data cache, and the router cache.

Only add specifics like these when the draft or its sources support them.

### Rejecting an option nobody raised

Before:
> Session tokens are rotated every 24 hours. A tempting approach would be to rotate them by restarting the auth service on a cron job, but that would drop every active session. Rotation happens in place, and clients refresh transparently.

After:
> Session tokens rotate in place every 24 hours, and clients refresh transparently.

### A list padded to three

Before:
> The event features keynote sessions, panel discussions, and networking opportunities. Attendees can expect innovation, inspiration, and industry insights.

After:
> The event includes talks and panels, with time for informal networking between sessions.

Keep distinctions such as keynote vs. other talks if the reader needs them.

### Repeated sentence openings

Before:
> She noted the door. She noted the lock on it. She filed both away.

After:
> She noted the door and its lock, then filed both away.

### Stacked qualifiers

Before:
> It could potentially possibly be argued that the policy might have some effect on outcomes.

After:
> The policy may affect outcomes.

### A vague relationship the sentence already explains

Before:
> He is associated with the Rajhans Orchestra, which he founded and conducts. The concerts were organised in connection with the celebrations of Pakistan's 50th anniversary.

After:
> He founded and conducts the Rajhans Orchestra. The concerts were part of the celebrations of Pakistan's 50th anniversary.

### Verbs that make a description sound like a pitch

Before:
> Gallery 825 serves as LAAA's exhibition space for contemporary art. The gallery features four separate spaces and boasts over 3,000 square feet.

After:
> Gallery 825 is LAAA's exhibition space for contemporary art. It has four separate spaces and more than 3,000 square feet.

### Labels that repeat each line

Before:
> - **User Experience:** The user experience has been significantly improved with a new interface.
> - **Performance:** Performance has been enhanced through optimized algorithms.
> - **Security:** Security has been strengthened with end-to-end encryption.

After:
> The update adds a new interface, faster algorithms, and end-to-end encryption.

### Chat residue in a standalone answer

Before:
> Great question! Here is an overview of the French Revolution. It began in 1789 when a financial crisis and food shortages led to widespread unrest. I hope this helps! Let me know if you'd like me to expand on any section.

After:
> The French Revolution began in 1789 when a financial crisis and food shortages led to widespread unrest.

### A gap in the evidence followed by a guess

Before:
> While specific details about the company's founding are not extensively documented in readily available sources, it appears to have been established sometime in the 1990s.

After:
> The sources do not give the company's founding date. (Or cut the sentence.)

## Plain-language rewrites

From the [Bro skill README](https://github.com/luchasarie/bro-skill/blob/main/README.md), under the [MIT license](quotation-licenses.md). Use these when the reader wants a simpler explanation. The casual voice is specific to `/bro`. In the first example, the rewrite drops idempotence; keep it if repeat execution is part of the contract the reader needs.

### Explaining a migration

Before:
> The refactor introduces an idempotent reconciliation layer atop the event-sourced aggregate, thereby mitigating dual-write anomalies during the migration window while preserving backward compatibility with the legacy projection contract.

After:
> Ok so basically: we added a safety layer that makes sure old and new data don't get out of sync while we're switching systems. Nothing breaks for anything still using the old system. That's it.

### Keeping the input's language

Before:
> A otimização do funil de conversão demanda a implementação de uma estratégia omnichannel de nurturing, visando a maximização do LTV através da redução do churn…

After:
> Mano, traduzindo: a gente quer que o cliente compre mais e fique mais tempo. Menos cliente indo embora + cada um gastando mais = mais dinheiro. Era isso que aquela sopa de sigla queria dizer.

## What to flag

### Staged reflection

Phrases quoted from [Claudisms](https://claudisms.ai/). Check whether the setup says anything beyond what follows it.

> the question I keep coming back to

> the one that surprised me most

> Here's where it gets interesting

### Giving a fact more significance than the source does

From [WikiProject AI Cleanup](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), quoting a [Wikipedia revision](https://en.wikipedia.org/wiki/Special:Diff/1252053288). The founding date and the claim about its significance need different evidence. The wording alone says nothing conclusive about authorship.

> The Statistical Institute of Catalonia was officially established in 1989, marking a pivotal moment in the evolution of regional statistics in Spain.

## What to keep

Prompt excerpts from [OpenAI's GPT-6.2 Astra writing guide](https://developers.openai.com/api/docs/guides/latest-model#writing-style). The source offers instructions, not before-and-after pairs.

> Write using terminology the user and sources use. Keep technical details and use domain-specific language when they make the explanation more precise.

> When reviewing or editing existing content, preserve the author’s content and wording, and follow the user's instruction carefully for what edits they want.

> Do not carry over working shorthand, jargon, or abbreviations from your reasoning, tool calls, or instructions to subagents and automations.
