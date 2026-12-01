# How to use this kit with Claude Code or Codex

Claude Code and Codex are AI assistants that can read this folder and run its small programs on your computer. They are optional. You can do everything by hand.

## The easiest way

Give your assistant the repo link and say:

> Set this up for my business. Read CLAUDE.md first. I will do every click in my vendor accounts myself. Start with checks 01, 02 and 03.

The repo link:

```text
https://github.com/onittindwani-ai/ai-spend-circuit-breaker-kit
```

## What the assistant can do

- Work out your limits with `tools/budget_math.py`.
- Scan your code folders for keys with `tools/scan_for_ai_keys.py` (masked output, nothing sent anywhere).
- Fill in `templates/key-register.csv` from your answers.
- Read a check aloud and tell you exactly which screen to open next.
- Draft your weekly review list and your incident log.

## What the assistant must not do

- It must never ask you for a key, a password or a one time code. If it does, stop.
- It must never change a setting in your account for you without your clear yes. Limits are changed by you, on the vendor's page.
- It must never paste a full key into a chat. The scanner prints only a short masked start.

## If you find a key in the output

Treat that key as exposed. Do not paste it anywhere. Go to `playbook/key-rotation-playbook.md`.

## Slash commands (Claude Code)

- `/circuit-breaker-audit`: walk through all 12 checks and fill the register.
- `/set-spend-caps`: set the limits for one vendor, step by step.
- `/key-leak-response`: the first 10 minutes if a key may have leaked.

Codex users: ask in plain words for the same thing; `AGENTS.md` has the rules.
