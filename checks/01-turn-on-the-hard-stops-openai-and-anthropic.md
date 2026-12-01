# Check 01: Turn on the hard stops at OpenAI and Anthropic

Applies to: OpenAI API, Anthropic API (Claude)
Time: 10 minutes
Source IDs: S01, S04
Last verified: 2026-11-30

## Why it matters

An alert tells you money is leaving. Only a hard stop makes the spending stop, and OpenAI says it plainly: "Spend alerts do not enforce a cap."

## What to do

**OpenAI**

1. Open the Organization limits page: `platform.openai.com/settings/organization/limits`.
2. Under **Spend**, choose **Edit spend limit**.
3. Enter a **Monthly spend limit**. Use `limit-templates/01-openai-project-limit.md` to pick the number.
4. Turn on **Enforce a hard limit**. Without this toggle you only have an alert.
5. Choose **Save**.

**Anthropic (Claude)**

1. Open Spend limits in the Claude Console: `platform.claude.com/settings/spend-limits`.
2. Next to your organization's **Monthly spend limit**, click **Adjust limit** or **Set limit**.
3. Enter a value. It cannot be higher than your tier's cap (the page lists Start $500, Build $1,000 and Scale $200,000 per month).
4. Save it.

## What happens when the limit is hit

- OpenAI: affected requests fail with a `429` error. The error code is `organization_spend_limit_exceeded` (or `project_spend_limit_exceeded` for a project limit). Nothing is queued.
- Anthropic, a limit you set yourself: requests return HTTP `400` with the message starting `You have reached your specified API usage limits`.
- Anthropic, the tier cap: requests return HTTP `429` with `enforced_spend_limit_reached`, and there is no retry-after header.
- Your apps will break until the next month or until you raise the limit. That is the point. Tell the people who run those apps.

## Honest limit: a hard stop is not instant

OpenAI: "Enforcement is not instantaneous, so recorded spend can slightly exceed the configured amount." Set the number below the most you can really afford to lose. Check 03 and `docs/03-HOW-HARD-STOPS-REALLY-WORK.md` explain the lag for each vendor.

## How you know it passed

- OpenAI: reopen the limits page. You see your monthly number and the hard limit setting on.
- Anthropic: reopen Spend limits. Your Monthly spend limit shows your number.
- Write both in `templates/key-register.csv`.

## If it fails or you cannot do it

You may not have permission to manage limits. Ask the account owner. Do not share a password: ask them to make the change, or to give you the right role.

## Paste this to your AI assistant

`Read checks/01-turn-on-the-hard-stops-openai-and-anthropic.md. I will do the clicking myself. Tell me which numbers I need first, use tools/budget_math.py to work them out from my monthly AI budget, then wait while I set them. Do not ask for my password or any key.`

## Sources

- S01 OpenAI Spend limits guide, read 2026-11-30.
- S04 Anthropic Rate limits and spend limits, read 2026-11-30.
