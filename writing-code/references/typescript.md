# TypeScript and frontend

Follow repository configuration and generated API types. Prefer `unknown` plus boundary parsing over `any`; use discriminated unions and exhaustive handling for closed state sets. Branded IDs and runtime schemas are useful when they enforce a real boundary contract.

In frontend work, use the project's design system and approved mockups rather than inventing visual patterns. Run the project's required UI audit. If none is defined, inspect the changed flow and its meaningful states in a browser.
