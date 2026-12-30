# Writing examples

Patterns beyond the table in the [main skill](../SKILL.md#what-to-check). Keep any detail the reader still needs.

## Get to the point

Cut openings such as “the one that surprised me most” if they add nothing.

### Stage an objection

Before:
> Session tokens are rotated every 24 hours. A tempting approach would be to rotate them by restarting the auth service on a cron job, but that would drop every active session. Rotation happens in place, and clients refresh transparently.

After:
> Session tokens rotate in place every 24 hours, and clients refresh transparently.

Keep the warning about losing active sessions if the reader might try restarting the service.

### Repeat the point for emphasis

Before:
> Caching cuts repeat work. That is the real win. Retries hide brief outages. That is the real win.

After:
> Caching cuts repeat work. Retries hide brief outages.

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

"In connection with" stays because the source doesn't say how the concerts relate to the celebrations.

## Use the structure the content needs

### Repeat the same opening

Before:
> She noted the door. She noted the lock on it. She filed both away.

After:
> She noted the door and its lock, then filed both away.

## Write for this reader

Keep technical terms that make the claim more precise, and explain them if the reader needs help. Leave internal shorthand out of a handover. Preserve the author's wording when it already works.

### Simplify without dropping the guarantee

Before:
> The refactor introduces an idempotent reconciliation layer atop the event-sourced aggregate, thereby mitigating dual-write anomalies during the migration window while preserving backward compatibility with the legacy projection contract.

Plainer, but loses meaning:
> Ok so basically: we added a safety layer that makes sure old and new data don't get out of sync while we're switching systems. Nothing breaks for anything still using the old system. That's it.

After:
> The refactor adds a reconciliation layer that can safely run more than once, so old and new data stay consistent during the migration. Readers of the legacy projection keep working.

The plainer rewrite drops the guarantee that a rerun is safe (idempotence) and forces a casual voice.
