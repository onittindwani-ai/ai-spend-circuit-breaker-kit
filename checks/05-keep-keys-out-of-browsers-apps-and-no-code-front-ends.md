# Check 05: Keep keys out of browsers, mobile apps and no-code front ends

Applies to: websites, mobile apps, no-code and low-code tools, chat widgets
Time: 20 minutes
Source IDs: S03, S09, S20
Last verified: 2026-11-30

## Why it matters

Anything that runs on a visitor's device can be read by the visitor. A key placed there is public. OpenAI's key safety article says: "Never place keys in browsers, mobile apps, or code repositories. Route requests through your own backend." The Gemini key page says the same: do not hardcode keys in web or mobile apps, and use a backend proxy for client side apps.

## What to do

1. List every public facing thing that talks to an AI service: a website chat box, a form that writes with AI, a mobile app, a no-code page.
2. For each, ask your builder (or open the tool's settings) where the key is. If the answer is "in the page", "in the app" or "in the front end block", it is exposed.
3. Fix it the safe way: the visitor's device talks to your own server or tool backend, and only that backend holds the key. Ask your builder to move it.
4. Keys that sit in the settings of a hosting platform, an automation tool or a no-code platform are better than keys in a page, but they are still stored by a third party. The Railway incident was exactly this: the attacker decrypted stored variables of customers. So every key stored in a third party platform gets its own project, its own limit (check 02), and a place on your rotation list.
5. Put a note in `templates/key-register.csv` for each key: "stored at" with the platform name.

## How you know it passed

No key appears in a page, an app or a front end block. Every stored key has its own limit.

## If it fails or you cannot do it

If you cannot move it today, lower that key's limit to the smallest number the app can live with, and put "move to backend" in your register with a date.

## Paste this to your AI assistant

`Read checks/05-keep-keys-out-of-browsers-apps-and-no-code-front-ends.md. Help me list every public facing tool that uses an AI service, and for each one tell me what to ask my builder so the key stays on a server. Do not ask me for a key.`

## Sources

- S03 OpenAI Help, API key safety, read 2026-11-30.
- S09 Google AI Studio, Using Gemini API keys, read 2026-11-30.
- S20 Railway incident report, read 2026-11-30.
