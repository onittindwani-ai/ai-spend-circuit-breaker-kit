# Start here

This kit puts a hard stop in front of every AI key your business uses, so a stolen key cannot spend without limit. It is for any business owner. You do not need to know anything about AI to use it.

An **AI key** (also called an API key) is a long password that lets a computer program use an AI service, such as ChatGPT's maker OpenAI, Anthropic's Claude or Google's Gemini. The service bills whoever the key belongs to. Anyone who holds a copy of the key spends your money.

## Why this exists

In October 2026 an attacker got into Railway, a company that hosts other businesses' apps, and searched for AI keys its customers had stored there. Railway estimates about $740,000 of unauthorized charges on the stolen keys. Read the plain account in `docs/the-railway-incident.md`.

The lesson: an alert is not a stop. Only a hard stop stops spending.

## The 3 minute start

1. Read the first three checks. They are the ones that matter most:
   - `checks/01-turn-on-the-hard-stops-openai-and-anthropic.md`
   - `checks/02-give-every-app-its-own-project-key-and-limit.md`
   - `checks/03-create-a-spend-cap-enforcement-budget-on-google-gemini.md`
2. Use `tools/budget_math.py` to work out your numbers: `python3 tools/budget_math.py --monthly 200 --apps "app1:50,app2:30"`.
3. Open each vendor screen the check names and set the limit yourself. Nobody else needs your password.

Or hand it to your AI assistant: see `docs/01-HOW-TO-USE-WITH-CLAUDE-OR-CODEX.md`.

## Which checks apply to you

| If you use | Do these checks |
| --- | --- |
| OpenAI (including ChatGPT's API) | 01, 02, 06, 07, 08, 09, 10 |
| Anthropic (Claude API) | 01, 02, 06, 07, 08, 10 |
| Google Gemini | 03, 05, 09, 10 |
| Amazon Bedrock | 11, 07, 08 |
| Azure OpenAI | 12 |
| Anything else (Groq, Mistral and so on) | the limit templates 06, 07, 08 |
| Everyone | 04 and 05 (find your keys, keep them out of public places) and `playbook/key-rotation-playbook.md` |

## What you will have at the end

- A hard limit at every vendor you use, with one project or workspace per app.
- A list of every key, who owns it and when it expires (`templates/key-register.csv`).
- A weekly 10 minute review.
- A rotation playbook you have read once, before you need it.

## What this kit is not

It is independent. It is not made or endorsed by OpenAI, Anthropic, Google, Amazon, Microsoft, Groq, Mistral, OpenRouter or Railway. It is not legal or financial advice. Read `docs/04-HONEST-LIMITS.md`.
