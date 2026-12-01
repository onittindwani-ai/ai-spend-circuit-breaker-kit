# Check 09: Restrict what each key can do and where it can be used from

Applies to: Google Gemini API keys, OpenAI keys
Time: 15 minutes
Source IDs: S03, S09
Last verified: 2026-11-30

## Why it matters

A restricted key is worth less to a thief. This is a second layer. It does not replace a spending stop: a Gemini key restricted to the Gemini API can still spend on the Gemini API.

## What to do

**Google Gemini key** (S09)

1. In Google AI Studio, find the key and use **Add restrictions**, then select **Restrict to Gemini API only**. You need the `apikeys.keys.update` permission.
2. For other services, use the Google Cloud console Credentials page. Under **API restrictions** select **Restrict key**.
3. Warning from the page: Gemini requests fail if you do not keep the Generative Language API selected.
4. Add the Google spend cap from check 03 on the same project.

**OpenAI key** (S03)

1. OpenAI's key safety article lists "Restrict access with IP allowlisting". It gives no screen path in the text this kit read, so open the article and your dashboard to find the setting. UNVERIFIED path, see `docs/05-UNVERIFIED-ITEMS.md`.
2. Only use an allowlist if your app always calls from known addresses. If you are unsure, skip it and rely on the limits in checks 01 and 02.

## How you know it passed

- The Gemini key shows an API restriction.
- Your register records which keys have restrictions and which do not.

## If it fails or you cannot do it

If a restriction breaks the app, remove it, note why in the register, and make sure that key has the lowest limit you can live with.

## Paste this to your AI assistant

`Read checks/09-restrict-what-each-key-can-do-and-where-it-can-be-used-from.md. For each Gemini key in templates/key-register.csv ask me whether it is restricted, and list the ones that are not. Do not ask for the key values.`

## Sources

- S03 OpenAI Help, API key safety, read 2026-11-30.
- S09 Google AI Studio, Using Gemini API keys, read 2026-11-30.
