# Check 03: On Google, create a "Spend cap enforcement" budget for your Gemini project

Applies to: Google Cloud projects that use the Gemini API (and other eligible Google services)
Time: 15 minutes
Source IDs: S07, S08, S09
Last verified: 2026-11-30

## Why it matters

A normal Google Cloud budget only sends alerts. Google says it directly: "Setting an alerts-only budget doesn't automatically cap Google Cloud or Google Maps Platform usage or spending." The budget type called **Spend cap enforcement** is the one that pauses the service.

## What to do

1. Open **Budgets & alerts** in Google Cloud Billing for your billing account.
2. Choose **Create new budget**.
3. **Define**: select **Spend cap enforcement** (not **Alerts only**), type a **Name**, choose **Next**.
4. **Scope**: the time range is set to Monthly for you. Pick **one Project** and **one eligible Service**. For Gemini choose the Gemini API (`generativelanguage.googleapis.com`). Choose **Next**.
5. **Amount**: the budget type is Specified amount. Enter the **Target amount**. Choose **Next**.
6. **Actions**: notifications are preconfigured (alerts go out at 50, 80 and 100 percent). Choose **Finish**.

You need the permission `billing.budgets.configureSpendCap` on the billing account, or `billing.resourcebudgets.configureSpendCap` on the project. The Billing Account Administrator role has full access. If the option is missing, ask whoever owns billing.

## Which services it covers (page list, 2026-11-30)

Gemini API, Gemini Enterprise Agent Platform (formerly Vertex AI, `aiplatform.googleapis.com`), Cloud Run and Cloud Run functions.

## What to know before you rely on it

- **Monthly only.** The time range is fixed to Monthly, starting on the first day of each month. You cannot change it.
- **Based on estimates.** Google says spend cap budgets "use gross, estimated costs", calculated "based on the list price of services", and they "don't include savings and credits". The cap triggers on estimated cost, so it is quick but not exact, and your real bill can differ.
- **AI Studio has a version too.** Google's FAQ says a spend capped budget also exists in Google AI Studio, gives "the same spending protection", and that if a cap is triggered from either place Gemini API usage is blocked for the project across all platforms. This kit did not open the AI Studio screen, so the click path for it is UNVERIFIED. The steps above use the Cloud Billing page, which is fully documented.
- It covers **one project and one service**. One budget cannot cover several projects or services. Make one per Gemini project.
- Only **one budget per scope** is allowed.
- It is not instant. Google says: "Due to latency in usage and cost reporting, spend cap enforcement isn't instantaneous." Google suggests setting the target slightly below your absolute limit, and you are still responsible for any overage.
- Requests already in flight finish and are charged. Persistent resources (such as compute and storage) keep running.
- When it triggers, new use of that service in that project is paused for the rest of the month. Nothing is deleted.
- To resume early: **Budgets & alerts**, open the budget, **Lift spend cap** on the Edit page, then **Confirm**. Services can take up to one hour to recover. It lifts by itself at the start of the next budget period.
- You cannot turn an alerts-only budget into a spend cap. Create a new spend cap budget.
- While a cap is enforced you cannot delete it. Lift it first.
- Spend caps are for first party Google Cloud customers. Reseller accounts are out of scope.
- If you move the project to another billing account, the cap is deleted. Create it again.

## How you know it passed

On the **Budgets & alerts** list the new budget shows **Enforced** status when the cap triggers; before that it shows as a spend cap budget. Record the target amount in `templates/key-register.csv`.

## If it fails or you cannot do it

If your Gemini key is a Google AI Studio key, it still belongs to a Google Cloud project ("Every Gemini API key is associated with a Google Cloud project"), so you create the budget on that project. If you cannot find the project, ask who created the key.

## Paste this to your AI assistant

`Read checks/03-create-a-spend-cap-enforcement-budget-on-google-gemini.md and limit-templates/03-google-cloud-spend-cap-for-gemini.md. Ask me which Google Cloud project my Gemini key belongs to and what monthly number I want, use tools/budget_math.py to leave a safety margin below my real limit, and walk me through the clicks one at a time.`

## Sources

- S07 Google Cloud, Manage spend cap budgets, read 2026-11-30.
- S08 Google Cloud, Create budgets and alerts, read 2026-11-30.
- S09 Google AI Studio, Using Gemini API keys, read 2026-11-30.
