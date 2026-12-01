# The AI Spend Circuit Breaker Kit

**12 lockdown checks, 8 limit templates and a key rotation playbook that put a hard stop in front of every AI key your business uses.**

Free and open (MIT licence). Made by Onit Tindwani, Sendora. An independent kit. It is not made or endorsed by OpenAI, Anthropic, Google, Amazon, Microsoft, Groq, Mistral, OpenRouter or Railway. It is not legal or financial advice.

## Why it exists

An AI key is a long password that lets a program use an AI service and bills you for it. If someone copies the key, they spend your money until something stops them. In October 2026 an attacker got into Railway, a company that hosts other businesses' apps, and went looking for AI keys its customers had stored there. Railway estimates about $740,000 of unauthorized charges on the stolen keys (its report, read 2026-11-30: `docs/the-railway-incident.md`).

An alert only tells you after the money is gone. A hard stop closes the tap. This kit shows you, vendor by vendor, where the hard stop is, how to set it and how to test it.

## The easiest first step

Give your AI assistant (Claude Code or Codex) this repo link and say:

> Set this up for my business. I will do every click in my vendor accounts myself.

The repo link:

```text
https://github.com/onittindwani-ai/ai-spend-circuit-breaker-kit
```

Or paste the prompt in `prompts/00-QUICK-START.md`.

## Start here in 3 minutes

1. Read `docs/00-START-HERE.md`.
2. Work out your numbers: `python3 tools/budget_math.py --monthly 200 --apps "chatbot:50,summaries:30,internal:20"`.
3. Do checks 01, 02 and 03. They are the three settings that matter most.

## What you get (the counts, checkable)

| Folder | What is in it | Count |
| --- | --- | --- |
| `checks/` | Lockdown checks, numbered 01 to 12. Each has why it matters, exact steps with the real screen names, how you know it passed, what to do if it fails, a line to paste to your assistant, and sources | 12 |
| `limit-templates/` | Copy ready settings sheets, numbered 01 to 08: OpenAI, Anthropic, Google Cloud (Gemini), AWS (Bedrock), Azure (Azure OpenAI), Groq, Mistral and a generic alert plus hard stop sheet. Each has the fields, a starting number and how to test it | 8 |
| `playbook/` | The key rotation playbook: what to do the minute you suspect a leaked key, with revoke paths per vendor | 1 |
| `tools/` | `scan_for_ai_keys.py` (finds keys, prints masked results), `budget_math.py` (monthly budget to per app limits), `validate_kit.py` (checks the counts above) | 3 |
| `docs/` | Start here, how to use with Claude or Codex, the three key checks, how hard stops really work, honest limits, unverified items, the Railway incident, glossary, sources | 9 |
| `templates/` | Key register (CSV), incident log, two AWS policy files | 4 |
| `sample-data/`, `examples/` | A made up shop with fake keys, and a worked example with real output | |
| `.claude/` | A Claude Code skill and 3 slash commands | |
| `tests/` | Standard library unit tests (offline) | |

`CONTENTS.md` lists every counted file by name.

## The three checks from the Reel

1. **Turn on the hard stops**: OpenAI's **Enforce a hard limit** and Anthropic's monthly spend limit stop spending. OpenAI's alerts do not. (check 01)
2. **One project or workspace per app**, each with its own key and limit. (check 02)
3. **On Google, a normal budget only alerts**, so create a **Spend cap enforcement** budget on your Gemini project. (check 03)

## Check it works

```text
python3 -I -m unittest discover -s tests
python3 tools/validate_kit.py
python3 tools/scan_for_ai_keys.py sample-data/sample-project
```

Requires Python 3.9 or newer, standard library only. Nothing here uses the internet or any paid service.

## What it cannot do

- No hard stop is instant. See `docs/03-HOW-HARD-STOPS-REALLY-WORK.md`.
- It does not change your accounts. You set every limit yourself.
- Vendor screens change. Every check carries "Last verified: 2026-11-30" and its sources are in `docs/SOURCES.md`.
- Some steps could not be confirmed on a vendor page. They are listed in `docs/05-UNVERIFIED-ITEMS.md` and marked UNVERIFIED where they appear.
- A clean key scan does not prove you are safe.

More in `docs/04-HONEST-LIMITS.md`.

## Not legal or financial advice

This kit is general information. Refunds, insurance and liability depend on your contracts and on each vendor. Talk to a professional for your situation.

## Licence

MIT. Copyright 2026 Onit Tindwani. See `LICENSE`.
