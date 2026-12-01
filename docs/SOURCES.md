# Sources

Every vendor screen name, path, limit and incident fact in this kit comes from a page that was opened and read on **2026-11-30**. Each check and template names the source IDs it relies on. Vendor screens change, so each check also says "Last verified: 2026-11-30". If a button is not where a check says, open the source page first.

Anything without a source here is listed in `docs/05-UNVERIFIED-ITEMS.md` and is marked UNVERIFIED where it appears.

| ID | Page | What it supports |
| --- | --- | --- |
| S01 | OpenAI, Spend limits guide: https://developers.openai.com/api/docs/guides/spend-limits | Spend alerts versus the Monthly spend limit with Enforce a hard limit, where to set it for an organization and for a project, the 429 error, "not instantaneous" |
| S02 | OpenAI, Production best practices: https://developers.openai.com/api/docs/guides/production-best-practices | Separate projects for staging and production, key expiry, maximum key lifetime, API Key Governance, service accounts, usage page |
| S03 | OpenAI Help, Best practices for API key safety: https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety | One key per team member, keys never in browsers, apps or repositories, rotate from the API Keys page, IP allowlisting, contact help.openai.com |
| S04 | Anthropic, Rate limits and spend limits: https://platform.claude.com/docs/en/api/rate-limits | Organization Monthly spend limit, tier caps, HTTP 400 and 429 behaviour, workspace limits, Usage page |
| S05 | Anthropic, Workspaces: https://platform.claude.com/docs/en/manage-claude/workspaces | Create a workspace, workspace Monthly spend limit path, Default Workspace caveats, roles, archive, key scoping and the workspace ID header |
| S06 | Anthropic, Authentication and API keys: https://platform.claude.com/docs/en/manage-claude/authentication | Create a key, expiration presets, Disable (reversible) and Delete (permanent), rotation steps |
| S07 | Google Cloud, Manage spend cap budgets: https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps | Spend cap enforcement, eligible services including the Gemini API, scope, permissions, enforcement and lift behaviour |
| S08 | Google Cloud, Create budgets and alerts: https://docs.cloud.google.com/billing/docs/how-to/budgets | An alerts-only budget does not cap spending, spend caps apply only if supported for the service |
| S09 | Google AI Studio, Using Gemini API keys: https://aistudio.google.com/docs/api-key | Keys belong to a Google Cloud project, Restrict to Gemini API only, rotate then disable or delete the old key |
| S10 | AWS, Configuring budget actions: https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-controls.html | Budget actions apply an IAM policy or SCP, or target EC2 or RDS |
| S11 | AWS, Configuring a budget action: https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-action-configure.html | The console steps, IAM role, automatic or manual run |
| S12 | AWS, Managing your costs with AWS Budgets: https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-managing-costs.html | "AWS Budgets information is updated up to three times a day" |
| S13 | AWS, Amazon Bedrock API keys: https://docs.aws.amazon.com/bedrock/latest/userguide/api-keys.html | Short-term and long-term keys, expiry, deactivate, reset or delete a compromised key, CallWithBearerToken deny policy |
| S14 | AWS, Bedrock identity-based policy examples: https://docs.aws.amazon.com/bedrock/latest/userguide/security_iam_id-based-policy-examples.html | The deny policy for inference actions and the InvokeModel wildcard |
| S15 | Microsoft, Tutorial: Create and manage budgets: https://learn.microsoft.com/en-us/azure/cost-management-billing/costs/tutorial-acm-create-budgets | Azure budgets alert but do not stop consumption, evaluated every 24 hours, action groups |
| S16 | Groq, Spend limits: https://console.groq.com/docs/spend-limits | Settings, Billing, Limits, Add Limit, blocked_api_access, 10 to 15 minute tracking delay |
| S17 | Mistral, Limits: https://docs.mistral.ai/admin/billing-usage/limits | Spending limits per organization, workspace, user, group and API key, HTTP 402 at the limit |
| S18 | Mistral, Subscriptions: https://docs.mistral.ai/admin/billing-usage/subscriptions | Monthly overage spending cap, where to set it |
| S19 | OpenRouter, Create an API key (API reference): https://openrouter.ai/docs/api/api-reference/api-keys/create-keys | The limit and limit_reset fields of a key |
| S20 | Railway, Incident report: October security incident (last updated 10 November 2026): https://blog.railway.com/p/incident-report-october-security-incident | The incident facts, the $740,000 estimate, what is and is not established, the refund notes for this incident |
| S21 | OpenAI Help, Managing projects in the API platform: https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform | Create a project, each project has its own API keys, a key created in a project is scoped to it, project spend limits and Enforce a hard limit, who can create projects |
| S22 | OpenAI, API keys and service accounts guide: https://developers.openai.com/api/docs/guides/api-keys | User-owned project keys versus service accounts, a service account belongs to a project |

## Pages seen only in search results and not used for any fact

Press and security blog pages about the Railway incident (for example BleepingComputer, CSO Online, eSecurityPlanet, OECD.AI) appeared in search results on 2026-11-30. They were not opened, so nothing in this kit is based on them.

## How to add a source

Open the page, read it, add a row with the next ID, the URL, and the sentence it supports. Then cite the ID in the check or template. Run `python3 tools/validate_kit.py` to confirm every cited ID exists.
