# Limit template 01: OpenAI project limit (hard stop)

Vendor: OpenAI API
Where: Organization settings, select the project, then Limits (and the Organization limits page for the whole account)
Source IDs: S01, S02, S21
Last verified: 2026-11-30

## Fill in these fields

| Field on the screen | What to enter | My value |
| --- | --- | --- |
| Organization limits page | `platform.openai.com/settings/organization/limits` | |
| Spend, Edit spend limit, Monthly spend limit (organization) | Your whole account ceiling, in dollars | $ |
| Enforce a hard limit (organization) | ON | ON |
| Organization settings, select the project, Limits, Monthly spend limit (project) | This one app's ceiling, in dollars | $ |
| Same page, Alert when spend reaches | About 70 percent of the project limit | $ |
| Enforce a hard limit (project) | ON | ON |

## Suggested starting number

This is a suggestion for a small business, not a vendor figure.

- No history: $25 for each small app, $5 for a test project, and an organization ceiling of about 1.5 times the sum of your app limits.
- With history: take your highest normal month for the app, add 25 percent, then subtract 10 percent for the lag below. Or run `python3 tools/budget_math.py --monthly 200 --apps chatbot:50,summaries:30,internal:20`.

## How to choose yours

Ask: "What is the most I could lose to a stolen key before I find out, and still be fine?" That is your ceiling. Make the project limits add up to less than the organization limit.

## What happens at the limit

Requests fail with a `429` error: `project_spend_limit_exceeded` for a project, `organization_spend_limit_exceeded` for the organization. Requests are not delayed or queued. Raising or removing a reached limit restarts traffic after the change propagates. Otherwise the limit resets in the next monthly cycle.

## How to test it

Create a throwaway project, set a very small limit with the hard limit on, send small test requests from a test key until the error appears, then delete the test project's key. This can cost up to that tiny limit. OpenAI states "Enforcement is not instantaneous, so recorded spend can slightly exceed the configured amount", so expect a small overshoot.

## Honest limits

A hard limit can interrupt production traffic. Alerts stay active but "Spend alerts do not enforce a cap." The approved usage limit assigned by OpenAI is separate from limits you set.
