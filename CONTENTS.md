# Contents (the counted parts)

Check any number with `python3 tools/validate_kit.py`, or by hand: `ls checks/[0-9][0-9]-*.md | wc -l` (12), `ls limit-templates/[0-9][0-9]-*.md | wc -l` (8).

## 12 lockdown checks (`checks/`)

| No. | File | Topic |
| --- | --- | --- |
| 01 | `checks/01-turn-on-the-hard-stops-openai-and-anthropic.md` | OpenAI Enforce a hard limit, Anthropic monthly spend limit (Reel check 1) |
| 02 | `checks/02-give-every-app-its-own-project-key-and-limit.md` | One OpenAI project or Anthropic workspace per app (Reel check 2) |
| 03 | `checks/03-create-a-spend-cap-enforcement-budget-on-google-gemini.md` | Google Spend cap enforcement budget (Reel check 3) |
| 04 | `checks/04-find-every-ai-key-in-your-code-and-tools.md` | Find every key |
| 05 | `checks/05-keep-keys-out-of-browsers-apps-and-no-code-front-ends.md` | No keys in front ends |
| 06 | `checks/06-use-separate-projects-for-staging-and-production-and-one-key-per-person.md` | Test versus live, one key per person |
| 07 | `checks/07-give-every-key-an-expiry-date-and-a-rotation-schedule.md` | Expiry and rotation |
| 08 | `checks/08-limit-who-can-create-new-keys.md` | Who can create keys |
| 09 | `checks/09-restrict-what-each-key-can-do-and-where-it-can-be-used-from.md` | Key restrictions |
| 10 | `checks/10-set-usage-alerts-and-review-usage-every-week.md` | Alerts and weekly review |
| 11 | `checks/11-add-an-aws-budget-action-and-a-deny-policy-for-bedrock.md` | AWS Budgets action, Bedrock deny policy |
| 12 | `checks/12-set-an-azure-budget-for-azure-openai-and-know-it-only-alerts.md` | Azure budget (alert only) |

## 8 limit templates (`limit-templates/`)

| No. | File |
| --- | --- |
| 01 | `limit-templates/01-openai-project-limit.md` |
| 02 | `limit-templates/02-anthropic-workspace-limit.md` |
| 03 | `limit-templates/03-google-cloud-spend-cap-for-gemini.md` |
| 04 | `limit-templates/04-aws-budgets-action-for-bedrock.md` |
| 05 | `limit-templates/05-azure-budget-for-azure-openai.md` |
| 06 | `limit-templates/06-groq-spend-limit.md` |
| 07 | `limit-templates/07-mistral-spending-limits.md` |
| 08 | `limit-templates/08-generic-alert-plus-hard-stop.md` |

## The key rotation playbook (`playbook/`)

| File | What it covers |
| --- | --- |
| `playbook/key-rotation-playbook.md` | The first 10 minutes, revoke paths per vendor, checking spend, searching for the old key, telling the vendor, documenting, routine rotation |

## Tools (`tools/`)

`scan_for_ai_keys.py`, `budget_math.py`, `validate_kit.py`. Each has `--help`.
