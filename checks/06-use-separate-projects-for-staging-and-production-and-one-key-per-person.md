# Check 06: Separate staging from production, and give each person their own key

Applies to: OpenAI projects, Anthropic workspaces, any team that tests before going live
Time: 15 minutes
Source IDs: S02, S03, S05
Last verified: 2026-11-30

## Why it matters

Test setups get less care than live ones, and test keys get pasted into chats and shared with helpers. If testing and live use share a key, a leak in the test setup spends the live budget. If several people share one key, you cannot tell who leaked it, and you must replace it for everyone.

## What to do

1. OpenAI: "Create separate projects for staging and production to isolate development and testing from your live application." Limit who can use the production project, and set custom rate and spend limits per project (S02).
2. Anthropic: workspaces exist to "separate different projects, environments, or teams" (S05). Make one for testing and one for live use, each with its own key and its own limit (check 02 has the clicks).
3. Give the testing project or workspace a small limit. Test traffic should never need a big number.
4. OpenAI says: "Always use a unique API key for each team member on your account." Do the same on every vendor: one key per person or per app, never a shared one.
5. Put each key into `templates/key-register.csv` with its environment (test or live) and its owner.

## How you know it passed

Your register shows a test key and a live key for each app, in different projects or workspaces, and no key with two owners.

## If it fails or you cannot do it

If only one person builds things, you still need a test key and a live key. It costs nothing to create both.

## Paste this to your AI assistant

`Read checks/06-use-separate-projects-for-staging-and-production-and-one-key-per-person.md. Review templates/key-register.csv and tell me which rows share a key between test and live, or between people. Give me the smallest set of new keys to create.`

## Sources

- S02 OpenAI Production best practices, read 2026-11-30.
- S03 OpenAI Help, API key safety, read 2026-11-30.
- S05 Anthropic Workspaces, read 2026-11-30.
