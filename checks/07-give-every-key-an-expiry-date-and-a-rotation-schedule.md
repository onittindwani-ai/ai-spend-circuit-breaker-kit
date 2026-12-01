# Check 07: Give every key an expiry date and a rotation schedule

Applies to: OpenAI, Anthropic, Amazon Bedrock keys
Time: 15 minutes
Source IDs: S02, S06, S13
Last verified: 2026-11-30

## Why it matters

A key that expires on its own limits how long a stolen copy works. Anthropic says: "Expiration limits the lifetime of a leaked credential, but it is not a substitute for secret hygiene."

## What to do

**OpenAI** (S02)

1. When you create a project API key, set an expiration date. OpenAI "strongly recommend[s] setting an expiration date when you create a project API key" and running a regular rotation process.
2. Admins can enforce a maximum key lifetime at the organization or project level in Platform settings (`platform.openai.com/settings/organization/general`). Project limits cannot exceed the organization limit.

**Anthropic** (S06)

1. On the API keys page (`platform.claude.com/settings/keys`), choose **Create key**, name it, and pick an expiration: a preset (3 hours, 1 day, 7 days or 30 days), a custom duration, or **Never**.
2. Use **Never** only for keys you store in a secrets manager and rotate yourself. If your organization has a maximum expiration policy, the Console limits the choices.
3. The keys table shows each key's expiration, so you can rotate before it ends.

**Amazon Bedrock** (S13)

1. Short term keys last up to 12 hours and are recommended for production. Long term keys last until the date you set and are described as recommended only for exploration.
2. When you generate a long term key you "choose an expiration time". An AWS policy can cap the age of long term keys (the page shows a 90 day example).

**Your schedule**

1. Pick a rotation interval you will really keep (for example every 90 days; that number is a suggestion, not a vendor rule).
2. Write the next rotation date next to every key in `templates/key-register.csv`.
3. When the date comes, follow the "routine rotation" section of `playbook/key-rotation-playbook.md`.

## How you know it passed

Every key in your register has an expiry or a next rotation date, and none says "never" without a reason written beside it.

## If it fails or you cannot do it

Keys without an expiry option on a vendor screen (check the screen) go on a calendar reminder instead.

## Paste this to your AI assistant

`Read checks/07-give-every-key-an-expiry-date-and-a-rotation-schedule.md. Open templates/key-register.csv, add a next_rotation date to each row using a 90 day interval unless I say otherwise, and list the keys that have no expiry.`

## Sources

- S02 OpenAI Production best practices, read 2026-11-30.
- S06 Anthropic Authentication, read 2026-11-30.
- S13 Amazon Bedrock API keys, read 2026-11-30.
