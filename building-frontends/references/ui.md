# Interface decisions

## Show the user's model, not the stored one
Database columns, internal IDs, raw enums, API concepts and workflow jargon leak easily into engineer-built screens. `PEND_VER` becomes "Pending verification", `usr_id 783291` becomes the customer's name, and a raw timestamp becomes a readable date, with the time and time zone where they matter.

## Wording
- A button says what it does: "Save changes" or "Delete project", not "Submit" or "Confirm".
- An error says what happened and what to do next. "This invoice can't be deleted because it has already been paid" beats "Operation failed: invalid state".
- Use one name for one thing across screens. Give ambiguous icons a visible label or tooltip and an accessible name.

## Hierarchy and navigation
- Make the most important thing and the primary action obvious. Don't give everything equal visual weight.
- Show where the user is. Keep back, home and URLs behaving conventionally.

## Forms
- Give every field a persistent label. A placeholder is not a label.
- Mark required or optional fields, default what can be defaulted and don't ask for what the system knows.
- Put validation next to the field and say how to fix it. Keep validation errors distinct from system failures.
- Match tab order to visual order.

## Feedback
- Every meaningful action answers "did it work?" with visible pending, success or failure. Long operations show status.
- A blocked or ignored action says why.
- Where the system can already reverse an action, offer undo instead of a confirmation. Otherwise confirm and name what will be lost. Don't add a restore feature unasked.

## Tables and dense views
- Put the columns people need first, with human names and formatted numbers.
- Keep active sort and filters visible. "No invoices yet" and "No invoices match this filter" are different states.

## Hard states
Try no data, one item, thousands of items, very long names, missing optional fields, a slow network, a backend error, an expired session and insufficient permissions.
