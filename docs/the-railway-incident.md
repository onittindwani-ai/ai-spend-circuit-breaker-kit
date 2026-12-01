# The Railway incident, in plain words

Source: Railway's own incident report, last updated 10 November 2026 (S20). Everything below is from that report unless it says otherwise. Not legal or financial advice.

## What Railway is

Railway is an app hosting platform: a company that runs other people's apps and websites on its computers. Customers store settings for their apps there, called variables (a variable is a named setting, such as a password or an AI key, that an app reads when it starts).

## What happened

- On 20 October 2026 an attacker found a previously unknown weakness in Railway's build system (the part that turns customers' code into running apps). From a build machine they got a credential, then moved deeper into Railway's systems.
- On 21 October, between 04:07 and 05:21 UTC, the attacker connected to the database that stores customers' encrypted variables. Railway says the database logs "show that the attacker was specifically prioritizing AI provider keys in their queries by selecting rows where the variable name matched attacker-provided regular expressions" (a regular expression is a pattern for matching text, so the attacker was searching names that look like AI keys).
- The attacker then decrypted some of the variables (04:42 to 05:14 UTC and 06:36 to 07:15 UTC) and was fully removed from Railway's systems at 09:24 UTC on 21 October.

## How big

- Environment variables of "at most 1.85% (about 100,000) of workspaces" could have been decrypted. Railway calls this an upper bound: its logs identify environments, not individual variables.
- Linked account tokens for 1,852 users were also taken, and Railway reset them.
- "Unauthorized spend on the stolen keys was estimated to reach ~$740,000." This is Railway's estimate. The report gives no method for how the number was worked out. Railway adds: "We are working with the providers to refund it, as well as backstopping it from our own balances for those unwilling to do so." That is a statement of what Railway is working on, not a report that every charge has been refunded. The sentence sits right after one about linked account tokens (BYOK agent keys and GitHub tokens) for 1,852 users, and the report does not split the $740,000 between AI keys and any other kind of token.
- Railway says its investigation "suggests AI provider keys were the primary target of the attack", and believes the keys were passed to "distributed transfer stations" for distillation. (Distillation means training one AI by collecting the answers of another, bigger one.)
- What the keys were used for: Railway says the use it observed "ranges from coding agents to AI training pipelines".
- What is not established: "We have not established whether the original attacker operated those services or supplied credentials to other parties."
- Railway says other companies disclosed similar thefts between 6 and 23 October and that it assesses this "to be one of a series of attacks on platforms that hold AI keys".

## Who paid

Railway's report describes what each AI vendor did for **this** incident. It is not a general policy:

- AWS Bedrock and Google Gemini: refunds under existing fraud policies, started by their account teams.
- OpenAI: customers open a support request; refunds are reviewed case by case with Railway.
- Anthropic: Railway says it is in discussions and is covering Anthropic breached key costs in the meantime.
- OpenRouter: enforces its no refund policy; Railway says it will cover those costs.
- For vendors that will not refund, Railway says it will cover the token losses.

## Why it matters to a small business

The expensive thing was never the break in. It was that a stolen AI key spends money for whoever holds it, until something stops it. A key kept on a hosting platform is only as safe as that platform. And the use of a stolen key can look like ordinary work, so you may not notice by looking.

## What this kit takes from it

- Find every key (check 04) and keep keys out of places you cannot control (check 05).
- Put a hard stop in front of every key (checks 01 to 03), because an alert only tells you after the fact.
- Give each app its own key and limit (check 02), so a theft is small.
- Know the rotation steps before you need them (`playbook/key-rotation-playbook.md`).

## About the wording "attackers ran up $740,000"

Railway's report supports "about $740,000 of unauthorized spend on stolen AI keys". It does not say the original attacker personally ran up all of it, because it has "not established whether the original attacker operated those services or supplied credentials to other parties." A safe way to say it: "Railway estimates about $740,000 was charged on its customers' stolen AI keys."
