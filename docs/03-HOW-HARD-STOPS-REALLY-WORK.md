# How hard stops really work (and where they lag)

"Hard stop" does not mean "instant". Every vendor reads your usage with a delay, so spending can pass the limit before the stop lands. Set your numbers below what you can really afford to lose, and use `tools/budget_math.py --reserve`.

All rows were read on 2026-11-30.

| Vendor | Feature | Does it stop spending | Delay or catch (from the page) | What you see at the limit | Source |
| --- | --- | --- | --- | --- | --- |
| OpenAI | Monthly spend limit with **Enforce a hard limit** | Yes | "Enforcement is not instantaneous, so recorded spend can slightly exceed the configured amount" | HTTP 429, `organization_spend_limit_exceeded` or `project_spend_limit_exceeded` | S01 |
| OpenAI | Spend alerts | No | "Spend alerts do not enforce a cap" | Email only | S01 |
| Anthropic | Monthly spend limit (organization or workspace) | Yes | The page gives no delay figure | HTTP 400 for your own limit, HTTP 429 `enforced_spend_limit_reached` for the tier cap | S04, S05 |
| Google Cloud | **Spend cap enforcement** budget | Yes, pauses the service | "spend cap enforcement isn't instantaneous"; one project and one service per budget | The service is paused for the rest of the month | S07 |
| Google Cloud | Alerts only budget | No | Alerts only | Email only | S08 |
| AWS | Budgets action (apply IAM policy or SCP) | Yes, if you set it up | "AWS Budgets information is updated up to three times a day", 8 to 12 hours apart | Your deny policy takes effect | S10, S11, S12 |
| Azure | Budget | No | Evaluated every 24 hours on data 8 to 24 hours old | Email, and an action group if you build one | S15 |
| Groq | Spend limit (Settings, Billing, Limits) | Yes | "There's a 10-15 minute delay in spend tracking" | HTTP 400 `blocked_api_access` | S16 |
| Mistral | Limits (organization, workspace, user, key) | Yes | The page gives no delay figure | HTTP 402 | S17 |
| OpenRouter | A key's `limit` and `limit_reset` fields | Described as a spending limit; behaviour at the limit not on the page read (UNVERIFIED) | | | S19 |

## What to do with this

- Pick limits with room: use `--reserve 10` or more.
- Never rely on AWS Budgets or Azure budgets as a fast stop. Use short lived keys and a deny policy you can attach in a minute (check 11).
- Test each limit once in a throwaway project, before you need it.
- An alert is still worth setting. It is early warning on top of a stop.
