---
description: The first 10 minutes if an AI key may have leaked
---

Use the ai-spend-circuit-breaker skill and `playbook/key-rotation-playbook.md`. Ask which vendor and whether money may be leaving right now. Walk me through the first 10 minutes in order: stop the spending, note the time in `templates/incident-log.md`, create a new key, check usage, search for the old key with `tools/scan_for_ai_keys.py`, tell the vendor. Never ask me for the key itself.
