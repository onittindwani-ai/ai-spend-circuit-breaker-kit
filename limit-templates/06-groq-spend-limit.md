# Limit template 06: Groq spend limit (hard stop)

Vendor: Groq
Where: Groq console, Settings, Billing, Limits
Source IDs: S16
Last verified: 2026-11-30

## Fill in these fields

| Field on the screen | What to enter | My value |
| --- | --- | --- |
| Settings, Billing, Limits | Open it | |
| Add Limit, monthly budget in USD | Your ceiling | $ |
| Alert thresholds | 50, 75 and 90 percent of the limit (the page's quick start) | 50 / 75 / 90 |

## Suggested starting number

A suggestion: $25 for a small app. Groq's limit is one limit for the whole organization, shared across all keys, so set it from your total ceiling for Groq and not per app.

## What happens at the limit

Calls from any key in your organization return HTTP `400` with the code `blocked_api_access`. Requests already running finish; new ones are rejected. The limit resets on the 1st of each month. Only monthly limits are supported.

## How to test it

Set a tiny limit on a throwaway organization if you have one, or read the page and confirm the setting appears on the Limits page. Do not set a tiny limit on the account you use for real work.

## Honest limits

Groq tracks spend with a delay of about 10 to 15 minutes: "There's a 10-15 minute delay in spend tracking", so you can pass the limit during heavy traffic. It is a limit for the organization, not per key. Revoke paths for Groq keys were not on the pages this kit read (UNVERIFIED).
