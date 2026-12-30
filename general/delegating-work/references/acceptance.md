# Acceptance checks by task

Apply these on top of the [checks for every result](../SKILL.md#accept-the-result).

- **Bug fix.** Confirm the intended failure on the old version and its correction on the new one.
- **Refactor.** Compare behavior on the same inputs, then trace which code owns the decision. Both versions should pass.
- **Investigation.** Follow a claim back to the source or rerun the distinguishing probe. For a sweep, ask which units were actually inspected. Check that a real caller can reach the proposed path.

For example, a worker reports that two vendor API clients now share one host HTTP adapter that allows only granted destinations. Run both real clients against test peers, then change the grants without changing host code and check that ungranted destinations stay denied. Hardcoding both vendors in the host would pass both happy paths, so check that each client owns its vendor-specific requests.
