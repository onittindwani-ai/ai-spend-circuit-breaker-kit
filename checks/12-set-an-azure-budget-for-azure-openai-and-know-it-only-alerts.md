# Check 12: Set an Azure budget for Azure OpenAI, and know that it only alerts

Applies to: businesses that run OpenAI models through Microsoft Azure
Time: 20 minutes
Source IDs: S15
Last verified: 2026-11-30

## Why it matters

An Azure budget warns you. It does not stop anything. Microsoft says: "Notifications are triggered when the budget thresholds are exceeded. Resources aren't affected, and your consumption isn't stopped." So this check gives you an early warning, and tells you what else to do for a stop.

## What to do

1. In the Azure portal open the scope you want (a subscription, a resource group or a management group). For one AI app, a resource group that holds only that app is the cleanest.
2. Choose **Budgets** in the menu, then **Add**.
3. In **Create budget**, confirm the scope, add any filters, type a name, pick a reset period (monthly is the simplest), and an expiration date.
4. Enter the budget amount, then **Next** for alerts.
5. Add at least one cost threshold (percent of budget) and an email address. You may add up to five thresholds and five email addresses. Add one **Actual** alert and one **Forecasted** alert.
6. To trigger automation, select or create an **action group** (**Manage action group**). Action groups work for subscription and resource group scopes. The tutorial notes action groups "can also be used to trigger automation such as Azure Functions or Webhooks".

## The delay, in plain words

Cost data is "typically available within 8 to 24 hours and budgets are evaluated against these costs every 24 hours", and the notification email normally arrives within an hour of the evaluation. So this is a daily warning, not a circuit breaker. A new subscription may need up to 48 hours before you can create a budget.

## What makes it stop

A budget alone does not stop spending. The ways to stop are your own: remove or disable the key or the access (see `playbook/key-rotation-playbook.md`), or build your own automation behind an action group. This kit does not build that automation. Azure OpenAI's own quota settings were not read for this kit: UNVERIFIED, check your Azure OpenAI resource screen for any quota or rate limit setting.

## How you know it passed

The budget is listed, shows your spending against it, and its alert thresholds and email addresses are visible on the budget.

## If it fails or you cannot do it

If you do not have permission, the page says you need Contributor to create and manage budgets, and Owner to create, modify or delete budgets for a subscription. Ask the owner.

## Paste this to your AI assistant

`Read checks/12-set-an-azure-budget-for-azure-openai-and-know-it-only-alerts.md and limit-templates/05-azure-budget-for-azure-openai.md. Ask me which subscription or resource group holds my Azure OpenAI resource and what monthly amount I want, then guide me through the budget. Be clear that it only alerts.`

## Sources

- S15 Microsoft, Tutorial: Create and manage budgets, read 2026-11-30.
