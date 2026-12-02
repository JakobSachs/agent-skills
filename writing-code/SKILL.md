---
name: writing-code
description: Use when implementing or refactoring code and project-specific conventions do not fully settle a design choice.
---

# Writing code

Follow the repository's established patterns first. Use this skill only for decisions those conventions leave open; Python and Rust house styles take precedence for those languages.

Reuse existing helpers before adding abstractions. Use types to prevent states the program can't handle, and parse external input where it enters. Keep decisions separate from I/O when that makes them easier to test. Change contracts with their consumers; keep the old path if compatibility requires it. Keep formatting-only edits separate.

For TypeScript-specific decisions, see [TypeScript](references/typescript.md).
