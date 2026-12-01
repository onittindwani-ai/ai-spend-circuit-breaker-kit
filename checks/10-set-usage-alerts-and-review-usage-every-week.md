# Check 10: Set usage alerts and review usage every week

Applies to: OpenAI, Anthropic, Google Cloud, Groq
Time: 15 minutes to set up, 10 minutes each week
Source IDs: S01, S04, S05, S07, S16, S20
Last verified: 2026-11-30

## Why it matters

An alert is an early warning, not a stop. Set it on top of the hard stops in checks 01 to 03, never instead of them. A weekly look is how you notice spending that nobody on your team made.

## What to do

**Set alerts**

1. OpenAI: set spend alerts on the same limits page (`platform.openai.com/settings/organization/limits`). They notify you when usage passes a dollar amount, and traffic continues.
2. Google Cloud: a spend cap budget sends alerts at 50, 80 and 100 percent of the target (check 03).
3. Groq: when you add a limit at **Settings, Billing, Limits**, you can add alert thresholds at 50, 75 and 90 percent of the limit (S16).
4. Anthropic: this kit found no alert setting on the pages it read. Use the weekly review below, and the Usage page.
5. Send alerts to an address more than one person reads.

**Review every week**

1. OpenAI usage: `platform.openai.com/usage` (the page also notes that keys created before 20 December 2023 are not tracked unless you enable tracking, and earlier usage can appear as `Untracked`).
2. Anthropic: the **Usage** page in the Claude Console (`platform.claude.com/usage`). You can also read usage and cost by workspace with the Usage and Cost Analytics API (S05).
3. Compare with `templates/key-register.csv`. Ask for each unexplained line: which app, which key?
4. What to look for: a day that is far above the others, a key you do not recognise, a model you never use.
5. Railway's report warns that stolen key use can look like ordinary work: observed use "ranges from coding agents to AI training pipelines". So do not only look for something strange. Look for anything that does not match your own list of apps.

## How you know it passed

Alerts are on for every vendor that offers them, and you have a calendar slot for the weekly review.

## If it fails or you cannot do it

If you cannot do a weekly review, set the hard limits lower (checks 01 and 02), because you will learn about a problem later.

## Paste this to your AI assistant

`Read checks/10-set-usage-alerts-and-review-usage-every-week.md. Create a weekly review checklist from it, with the exact pages for my vendors, and remind me which usage lines I should match against templates/key-register.csv.`

## Sources

- S01 OpenAI spend limits, S04 and S05 Anthropic, S07 Google Cloud, S16 Groq, S20 Railway, all read 2026-11-30.
