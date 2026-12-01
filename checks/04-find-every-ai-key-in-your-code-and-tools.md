# Check 04: Find every AI key in your code and tools

Applies to: any folder of code, notes or settings; any tool where you pasted a key
Time: 20 minutes
Source IDs: S03, S20
Last verified: 2026-11-30

## Why it matters

You cannot lock down a key you forgot you made. In the Railway incident the attacker did not guess: Railway wrote: "We determined this by parsing the attacker's queries, which were specifically for AI credentials." It also wrote that "The attacker queried variable names for AI provider keys". Your key's variable name (such as a name ending in `API_KEY`) is how it gets found, so it is also how you find it first.

## What to do

1. Make a list of every place your business keeps settings: code folders, hosting platforms, automation tools, no-code tools, shared documents, chat messages.
2. For each code or text folder, run the scanner. It reads files, never sends anything, and prints only a masked version of what it finds:

```text
python3 tools/scan_for_ai_keys.py PATH_TO_YOUR_FOLDER
```

3. Practice first on the made up folder: `python3 tools/scan_for_ai_keys.py sample-data/sample-project`.
4. For each finding, write one row in `templates/key-register.csv`: where, which vendor, which app, who owns it.
5. For places the scanner cannot read (a hosting platform's settings page, a no-code tool, a chat), open each one yourself and look for a stored key. Ask your assistant to wait while you check.
6. A key that sits in a file in a shared folder, a repository or a chat counts as exposed. Put it on the rotation list (`playbook/key-rotation-playbook.md`).

## What the scanner reports

- `name`: a setting name that usually holds an AI key (for example `ANTHROPIC_API_KEY`, `AWS_BEARER_TOKEN_BEDROCK`) assigned a real looking value in the file.
- `prefix-documented`: a value that begins with a key prefix shown in a vendor's own documentation.
- `prefix-guess`: a value that begins with a prefix that is only a common pattern. Not confirmed by a vendor page this kit read, so treat it as a lead and check it.

The scanner misses keys it does not know about. A clean scan does not prove you are safe.

## How you know it passed

You have a written list of every place a key lives, and the scan of each folder reports nothing you have not already listed.

## If it fails or you cannot do it

If you find a key in a public place, do not wait. Go straight to `playbook/key-rotation-playbook.md`.

## Paste this to your AI assistant

`Read checks/04-find-every-ai-key-in-your-code-and-tools.md. Run tools/scan_for_ai_keys.py on each folder I name, show me the masked results, and help me fill templates/key-register.csv. Never print or store a full key value.`

## Sources

- S03 OpenAI Help, API key safety, read 2026-11-30.
- S20 Railway incident report, read 2026-11-30.
