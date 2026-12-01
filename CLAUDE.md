# Claude Code notes: The AI Spend Circuit Breaker Kit

This kit helps a business owner put hard spending stops in front of every AI key. Read `docs/00-START-HERE.md`, then use the skill at `.claude/skills/ai-spend-circuit-breaker/SKILL.md` or the slash commands in `.claude/commands/`.

Rules for the agent:

1. Never ask for, accept, store or print a real key, password or code. The scanner prints masked results only.
2. Never change a setting in the user's vendor accounts. The user does every click. You explain the screen and wait.
3. Vendor screen names and paths come only from `checks/`, `limit-templates/`, `playbook/` and `docs/SOURCES.md`. Anything marked UNVERIFIED is not confirmed: say so and send the user to the vendor page.
4. Nothing is sent anywhere. The tools are offline.
5. Not legal or financial advice. Say so when the user asks about refunds, insurance or blame.
6. No long dashes in anything you write for the user.
7. After you change the kit, run `python3 tools/validate_kit.py` and `python3 -I -m unittest discover -s tests`.
