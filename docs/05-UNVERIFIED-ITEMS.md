# Unverified items

These are the things this kit could not confirm on a page it read on 2026-11-30. Each is marked UNVERIFIED where it appears. Check them on your own screen.

| Item | Where it appears | What is missing |
| --- | --- | --- |
| The click path for Google AI Studio's own spend cap | check 03 | Google's FAQ says it exists; its screen was not opened |
| The exact button label to revoke an OpenAI key | playbook | The pages say to rotate from the API Keys page and revoke the old key, with no button name |
| Where OpenAI IP allowlisting is set | check 09 | The article lists it but gives no path |
| Where OpenAI "API Key Governance" lives | check 08 | The page says Platform settings only |
| Whether a Groq, Mistral or OpenRouter key belongs to exactly one project | limit templates 06 to 08 | Not read. OpenAI and Anthropic were confirmed (check 02) |
| The smallest value Anthropic's limit screen accepts | limit template 02 | Not on the pages read |
| How long Google's spend cap takes to trigger in practice | limit template 03 | The page only says enforcement is not instantaneous. (A Google blog post found in a search said minutes for AI services; it was not opened.) |
| The exact error text when an AWS deny policy blocks Bedrock | check 11, limit template 04 | Not on the pages read. The deny action list is sourced |
| Azure OpenAI quota and key regeneration steps | check 12, playbook | No Azure OpenAI page was read |
| Revoke paths for Groq, Mistral and OpenRouter keys | playbook | Not on the pages read |
| What OpenRouter does when a key reaches its `limit` | limit template 08 | The page shows the fields, not the behaviour |
| Key prefixes `AIza`, `gsk_`, `AKIA` and `sk-` | `tools/scan_for_ai_keys.py` | No page read shows them. They are reported as `prefix-guess` |
| Anthropic usage alerts | check 10 | No alert setting appeared on the pages read |
| Whether a key's refunds are possible for you | playbook | Vendor decision. Railway's report is about one incident |

If you confirm one of these, tell the maintainers so it can move into the sources.
