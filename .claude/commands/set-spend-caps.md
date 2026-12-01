---
description: Set the spending limits for one vendor, step by step
---

Use the ai-spend-circuit-breaker skill. Ask which vendor I mean (OpenAI, Anthropic, Google Gemini, AWS Bedrock, Azure OpenAI, Groq, Mistral or another). Open the matching file in `limit-templates/` and the matching check. Ask for my monthly ceiling and app names, run `tools/budget_math.py`, and guide me through the screen one step at a time. I do every click. Remind me that a hard stop is not instant and tell me how to test it.
