# Limit template 03: Google Cloud spend cap for the Gemini API

Vendor: Google Cloud (Gemini API)
Where: Cloud Billing, Budgets & alerts, Create new budget
Source IDs: S07, S08, S09
Last verified: 2026-11-30

## Fill in these fields

| Field on the screen | What to enter | My value |
| --- | --- | --- |
| Define, budget type | **Spend cap enforcement** (not Alerts only) | Spend cap enforcement |
| Name | `gemini-<app>-spend-cap` | |
| Scope, Project | The one Google Cloud project your Gemini key belongs to | |
| Scope, Service | Gemini API (`generativelanguage.googleapis.com`) | |
| Scope, time range | Monthly (set for you) | Monthly |
| Amount, Target amount | Your cap, a little below your real limit | $ |
| Actions | Notifications are preconfigured (50, 80, 100 percent) | |

## Suggested starting number

A suggestion: take the most you can afford to lose and set the target about 10 to 15 percent below it. Google says: "Consider setting your budget slightly below your absolute limit." Enforcement is not instant. `python3 tools/budget_math.py --monthly 100 --reserve 15` shows the arithmetic.

## What happens at the cap

New usage of that service in that project pauses for the rest of the month. In-flight requests finish and are charged. Persistent resources keep running. Nothing is deleted. The cap lifts at the start of the next month, or you choose **Lift spend cap** on the Edit budget page and **Confirm**; services can take up to one hour to recover.

## How to test it

Do not test on your real project. Create a second small project with its own Gemini key and a very small cap, make a few small requests, and read the budget banner. Because enforcement lags, give it time. UNVERIFIED by this kit: how long it takes to trigger in practice.

## Honest limits

Monthly only (you cannot change the time range). It is based on gross, estimated costs at list price, without savings and credits, so it triggers on an estimate, not on your final bill.

One project, one service, one budget per scope. No folder, organization, label or reseller scope. Subscription costs are out of scope. Moving a project to another billing account deletes its caps. You cannot convert an alerts only budget, and you cannot delete a cap while it is enforced.
