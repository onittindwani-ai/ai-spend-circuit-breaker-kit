# Limit template 02: Anthropic workspace limit (hard stop)

Vendor: Anthropic API (Claude)
Where: Claude Console, Spend limits page
Source IDs: S04, S05, S06
Last verified: 2026-11-30

## Fill in these fields

| Field on the screen | What to enter | My value |
| --- | --- | --- |
| Spend limits page | `platform.claude.com/settings/spend-limits` | |
| Organization Monthly spend limit (Adjust limit or Set limit) | Your whole account ceiling. It cannot exceed your tier cap | $ |
| Workspace limits, select the workspace, Monthly spend limit (Set limit or Adjust limit) | This app's ceiling | $ |
| Workspaces page, Create workspace | One per app, named after the app | |
| API keys page, Create key | Name after the app, choose a single workspace, pick an expiration | |

## Suggested starting number

A suggestion, not a vendor figure: $25 for a small app, $5 for a test workspace, organization ceiling about 1.5 times the sum. The tier caps on the page are Start $500, Build $1,000 and Scale $200,000 per month, and your own limit must be at or below your tier cap.

## What happens at the limit

- Your own limit: HTTP `400`, error type `invalid_request_error`, message starting `You have reached your specified API usage limits` (or `...specified workspace API usage limits` for a workspace limit). It states when access resumes. Raise or remove the limit to restore access sooner.
- The tier cap: HTTP `429`, `enforced_spend_limit_reached`, no retry-after header, access returns at 00:00 UTC on the first day of the next month unless you ask for a higher limit.
- Claude Code requests over a Claude Code workspace limit can get a `429` with a retry-after header instead.

## How to test it

Create a test workspace, set a very small limit (the smallest value the screen accepts; the minimum was not on the pages this kit read, UNVERIFIED), run small requests from a key scoped to that workspace until you see the `400`, then disable the test key.

## Honest limits

- Keys not scoped to a workspace choose the workspace per request with the `anthropic-workspace-id` header. Scope each key to one workspace.
- A spend limit on the Default Workspace might not count or stop Console playground use, Managed Agents sessions, or Claude Code or Claude Desktop use through a Console login. Your organization limit covers those.
- Workspace limits cannot raise your organization limit.
