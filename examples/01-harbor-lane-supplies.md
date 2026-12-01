# Worked example: Harbor Lane Supplies (made up)

Harbor Lane Supplies is an invented small shop with three apps that use AI: a website chat helper, an order email summariser and an internal helper. The owner can afford to lose at most $200 a month to AI charges. Everything here, including every key, is made up for practice.

## Step 1: work out the numbers (check 01 and 02)

```text
python3 tools/budget_math.py --monthly 200 --apps "chatbot:50,summaries:30,internal:20" --reserve 10
```

Real output:

```text
Monthly budget you can afford to lose: $200.00
Reserve for hard stop lag: 10 percent
Organization hard limit (enter this on the account level screen): $180.00

app                      share  hard limit/mo     alert at    watch/week    watch/day
-------------------------------------------------------------------------------------
chatbot                  50.0%          90.00        63.00         21.00         3.00
summaries                30.0%          54.00        37.80         12.60         1.80
internal                 20.0%          36.00        25.20          8.40         1.20

Sum of app limits: $180.00 (never above the organization limit).
Enter the monthly figures in the limit templates. The weekly and daily columns are for your review only,
unless a vendor screen offers a weekly or daily window (OpenRouter key limits and Mistral limits are examples).
```

The owner enters $180 as the organization hard limit and each app's figure as its project or workspace limit. The $20 reserve is there because hard stops lag.

## Step 2: find the keys (check 04)

```text
python3 tools/scan_for_ai_keys.py sample-data/sample-project
```

Real output:

```text
sample-data/sample-project/config/.env:2  name  convention-name  GEMINI_API_KEY  AIza... (length 32)
sample-data/sample-project/config/.env:3  name  documented-name  AWS_BEARER_TOKEN_BEDROCK  EXAM... (length 32)
sample-data/sample-project/config/settings.yaml:2  prefix-guess  generic  openrouter_api_key  sk-o... (length 28)
sample-data/sample-project/notes/handover-chat.txt:4  prefix-guess  generic  ANTHROPIC_API_KEY  sk-a... (length 29)
sample-data/sample-project/src/chatbot.py:5  prefix-guess  generic  OPENAI_API_KEY  sk-E... (length 25)
sample-data/sample-project/src/summarize.js:2  prefix-guess  generic  anthropicApiKey  sk-a... (length 29)
sample-data/sample-project/workflows/lead-flow.json:4  prefix-guess  groq  groq_api_key  gsk_... (length 30)

Scanned 7 files, skipped 0, found 7.
Next: put each one in templates/key-register.csv, then follow playbook/key-rotation-playbook.md for any you do not control.
```

## What went right

- It found the key pasted into `src/chatbot.py` and `src/summarize.js`.
- It found two keys in a settings copy (`config/.env`) that someone left in a shared folder.
- It found a key in a settings file (`config/settings.yaml`), a key pasted into a chat note (`notes/handover-chat.txt`) and a key inside an exported no-code workflow.
- It stayed quiet about `config/.env.example` (placeholders) and about the lines that read the key from the server's settings, which is the safe way.
- Every result is masked: only the first few characters and the length are shown.

## What went wrong, or was missed

- In `workflows/lead-flow.json` the line `"token": "d41d8cd9..."` was not reported. Its name does not mention an AI vendor and its value has no known prefix. A person has to read exported tool files. Check 04 says so: look in the places the scanner cannot read.
- Several results are `prefix-guess`: no vendor page this kit read confirms that prefix. They are leads, and each one needs a human to say "yes, that is a real key" or "no, that is a test value".
- The scanner cannot tell whether a key is still active. Only the vendor's usage page can.

## Step 3: what the owner does next

1. Writes the 7 findings into `templates/key-register.csv`.
2. Because the chat note and the shared settings copy are exposed places, treats those keys as exposed and follows `playbook/key-rotation-playbook.md`.
3. Moves each key out of the code into the server's settings, one project per app (check 02), with the limits above.
4. Adds a weekly 10 minute review (check 10).
