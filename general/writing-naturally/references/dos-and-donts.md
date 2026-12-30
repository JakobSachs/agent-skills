# Writing examples

Use the before-and-after pairs to spot a problem in a draft. Keep any detail the reader still needs.

## Get to the point

Watch for openings such as “the question I keep coming back to,” “the one that surprised me most,” and “Here's where it gets interesting.” Cut the setup if it adds nothing.

### Contrast with a point nobody made

Before:
> This does not mean every choice is equal. It means there is no external system that confirms which choice is right.

After:
> No external system confirms which choice is right.

### Stage an objection

Before:
> Session tokens are rotated every 24 hours. A tempting approach would be to rotate them by restarting the auth service on a cron job, but that would drop every active session. Rotation happens in place, and clients refresh transparently.

After:
> Session tokens rotate in place every 24 hours, and clients refresh transparently.

Keep the warning about losing active sessions if the reader might try restarting the service.

### Repeat the point for emphasis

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

### Leave chat greetings in the draft

Before:
> Great question! Here is an overview of the French Revolution. It began in 1789 when a financial crisis and food shortages led to widespread unrest. I hope this helps! Let me know if you'd like me to expand on any section.

After:
> The French Revolution began in 1789 when a financial crisis and food shortages led to widespread unrest.

## Say what the evidence supports

### Pile on qualifiers

Before:
> It could potentially possibly be argued that the policy might have some effect on outcomes.

After:
> The policy may affect outcomes.

### Guess at a missing fact

Before:
> While specific details about the company's founding are not extensively documented in readily available sources, it appears to have been established sometime in the 1990s.

After:
> The sources don't give the company's founding date. (Or cut the sentence.)

If a source does give the decade, cite it.

### Leave a relationship vague

Before:
> He is associated with the Rajhans Orchestra, which he founded and conducts. The concerts were organised in connection with the celebrations of Pakistan's 50th anniversary.

After:
> He founded and conducts the Rajhans Orchestra. The concerts were organised in connection with the celebrations of Pakistan's 50th anniversary.

The source doesn't say how the concerts relate to the celebrations, so "in connection with" stays until another source settles it.

### Turn a description into a pitch

Before:
> Gallery 825 serves as LAAA's exhibition space for contemporary art. The gallery features four separate spaces and boasts over 3,000 square feet.

After:
> Gallery 825 is LAAA's exhibition space for contemporary art. It has four separate spaces and more than 3,000 square feet.

## Use the structure the content needs

### Pad a list

Before:
> The event features keynote sessions, panel discussions, and networking opportunities. Attendees can expect innovation, inspiration, and industry insights.

After:
> The event includes keynotes, panels and networking.

The source doesn't say when networking happens, so the After doesn't either.

### Repeat the same opening

Before:
> She noted the door. She noted the lock on it. She filed both away.

After:
> She noted the door and its lock, then filed both away.

### Add labels that repeat the text

Before:
> - **User Experience:** The user experience has been significantly improved with a new interface.
> - **Performance:** Performance has been enhanced through optimized algorithms.
> - **Security:** Security has been strengthened with end-to-end encryption.

After:
> The update adds a new interface, optimizes the algorithms and introduces end-to-end encryption.

The Before claims better performance without evidence, so the After names only the changes.

## Write for this reader

Keep technical terms when they make the claim more precise. Explain them if the reader needs help, and leave internal shorthand out of a handover. Preserve the author’s wording when it already works.

### Simplify without dropping the guarantee

Before:
> The refactor introduces an idempotent reconciliation layer atop the event-sourced aggregate, thereby mitigating dual-write anomalies during the migration window while preserving backward compatibility with the legacy projection contract.

Plainer, but loses meaning:
> Ok so basically: we added a safety layer that makes sure old and new data don't get out of sync while we're switching systems. Nothing breaks for anything still using the old system. That's it.

After:
> The refactor adds a reconciliation layer that can safely run more than once, so old and new data stay consistent during the migration. Readers of the legacy projection keep working.

The plainer rewrite drops idempotence, the guarantee that a rerun is safe, and forces a casual voice. The After keeps that guarantee and matches the author's register.
