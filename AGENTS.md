# Agent notes: The AI Spend Circuit Breaker Kit

What it is: 12 lockdown checks (`checks/`), 8 limit templates (`limit-templates/`), one key rotation playbook (`playbook/`), three small standard library Python tools (`tools/`) and plain guides (`docs/`).

How to run it with a user:

1. Ask which AI services and apps they use and the most they can afford to lose per month.
2. Run `python3 tools/budget_math.py --monthly <amount> --apps "<name:weight,...>"` to give them numbers.
3. Walk them through checks 01, 02 and 03 first, one screen at a time. They click; you wait.
4. Run `python3 tools/scan_for_ai_keys.py <folder>` on folders they name, and record results in `templates/key-register.csv`.
5. If a key may have leaked, switch to `playbook/key-rotation-playbook.md` at once.

Rules:

- Never ask for or store a key, password or one time code. Never print a full key.
- Never change a setting in the user's accounts. Explain it and let them do it.
- Use only the paths in the check, template and playbook files. UNVERIFIED means unconfirmed.
- Nothing is sent anywhere; the tools are offline.
- Not legal or financial advice.
- Tests: `python3 -I -m unittest discover -s tests`. Validation: `python3 tools/validate_kit.py`.
