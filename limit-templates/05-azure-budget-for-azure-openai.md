# Limit template 05: Azure budget for Azure OpenAI (alert only)

Vendor: Microsoft Azure (Azure OpenAI)
Where: Azure portal, the scope (subscription or resource group), Budgets, Add
Source IDs: S15
Last verified: 2026-11-30

## Fill in these fields

| Field on the screen | What to enter | My value |
| --- | --- | --- |
| Scope | The resource group that holds only your Azure OpenAI resource, or the subscription | |
| Filters | Optional: filter to the service or resource group | |
| Name | `azure-openai-<app>-monthly` | |
| Reset period | Monthly (a Billing month option exists for some subscription types) | Monthly |
| Expiration date | Far enough ahead that it does not lapse by surprise | |
| Budget amount | Your monthly ceiling | $ |
| Alert 1 | Actual, 50 percent, email | |
| Alert 2 | Actual, 90 percent, email | |
| Alert 3 | Forecasted, 100 percent, email | |
| Action group | Optional: for subscription or resource group scopes | |

Alert limits support 0.01 to 1000 percent of the budget. Up to five thresholds and five email addresses per budget.

## Suggested starting number

A suggestion: the same monthly ceiling you use at the other vendors, with alerts at 50 and 90 percent. Because Azure only alerts, choose an amount you would act on within a day.

## What happens at the threshold

Emails go out, normally within an hour of the evaluation. "Resources aren't affected, and your consumption isn't stopped." Budgets are evaluated every 24 hours against cost data that is typically available within 8 to 24 hours.

## How to make it stop

Not with the budget itself. Use an action group that calls your own automation (the page names Azure Functions or Webhooks as examples), or disable the key or access by hand (`playbook/key-rotation-playbook.md`). This kit does not build that automation.

## How to test it

Create a budget with a tiny amount and a 1 percent alert, wait for the next evaluation (daily), and confirm the email arrives, then delete the test budget. Add the Azure sender shown on the Microsoft page to your approved senders so the email is not in junk.

## Honest limits

New subscriptions can take up to 48 hours before budgets can be created. All subscriptions in one scope must use one currency. Azure OpenAI quota settings were not read for this kit (UNVERIFIED).
