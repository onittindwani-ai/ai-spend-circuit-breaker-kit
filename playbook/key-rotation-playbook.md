# Key rotation playbook: what to do the minute you suspect a leaked AI key

Source IDs: S02, S03, S06, S09, S13, S20, S21
Last verified: 2026-11-30
Not legal or financial advice. Refund outcomes depend on each vendor and your agreement.

Two situations, two orders:

- **Money may be leaving right now:** stop it first, replace it second. Accept some downtime.
- **Routine rotation (nothing is wrong):** replace first, revoke second, so nothing breaks. The vendors' own pages describe this order (OpenAI: create a replacement, update your applications, "revoke the old key after confirming the replacement works"; Google: "Don't delete the old key until the new one is fully active, to avoid downtime").

## The first 10 minutes (suspected leak)

1. **Stop the spending.** Do the fastest of these:
   - Disable or revoke the suspect key (vendor paths below). On Anthropic, **Disable** is reversible and **Delete** is permanent, so Disable first if you are unsure which key it is.
   - Or drop the hard limit to a tiny number (checks 01 to 03). A limit stops spending even for a key you cannot identify.
2. **Write the time.** Note the date, the time and what made you suspect it, in `templates/incident-log.md`.
3. **Create a new key** in the right project or workspace (check 02). Name it after the app.
4. **Put the new key where the app reads it** (not in the code, not in a chat). Confirm the app works.
5. **Check what was spent** on the vendor's usage page (next section).
6. **Search for the old key** everywhere it may be (section 5).
7. **Tell the vendor** if there were charges you did not make (section 6).
8. **Set or lower the limits** on the new key's project so the next leak is small (limit templates 01 to 08).

## Revoke paths by vendor

| Vendor | How to revoke or disable | Source | Status |
| --- | --- | --- | --- |
| Anthropic | API keys page (`platform.claude.com/settings/keys`). **Disable** is reversible (the key shows as inactive and **Re-enable** brings it back). **Delete** is permanent. Archiving a workspace archives every key created for it within seconds and cannot be undone | S05, S06 | Sourced |
| OpenAI | "Rotate your key immediately from the API Keys page" (`platform.openai.com/api-keys`, also listed as `platform.openai.com/settings/organization/api-keys`). Then revoke the old key. In OpenAI's project view: organization settings, select the project, open **API Keys** (S21). The exact button label to revoke was not on the pages read | S02, S03, S21 | Path sourced, button label UNVERIFIED |
| Google Gemini | Generate a new key, deploy it, verify, "Then disable or delete the old key". Also audit usage in the Cloud console. In Google AI Studio use the API Keys page | S09 | Sourced |
| Amazon Bedrock, long term key | Console: API keys, select the key, **Actions**, then **Deactivate**, **Reset key** or **Delete**. API: `UpdateServiceSpecificCredential` with status Inactive, `ResetServiceSpecificCredential`, `DeleteServiceSpecificCredential` | S13 | Sourced |
| Amazon Bedrock, short term key | Invalidate the session used to generate it, or attach an IAM policy that denies `CallWithBearerToken` (`templates/aws-bedrock-deny-bearer-token.json`) | S13 | Sourced |
| Azure OpenAI | Regenerate the resource's keys in the portal. Not on a page read for this kit | none | UNVERIFIED |
| Groq, Mistral, OpenRouter | Revoke paths were not on the pages read. Use the vendor's key page and its help | none | UNVERIFIED |

If you cannot tell which key leaked: in a project or workspace you made for one app (check 02), revoke that app's key only. If every app shared one key, revoke it and create one per app.

## Check what was spent

- OpenAI: `platform.openai.com/usage`. Keys created before 20 December 2023 are not tracked unless you enable tracking, and older usage may show as `Untracked`.
- Anthropic: the Usage page in the Claude Console, or the Usage and Cost Analytics API (cost by workspace).
- Google: Cloud Billing reports for the project; the spend cap budget banner if it triggered.
- AWS: Cost Explorer and the Budgets page. Remember Budgets data updates up to three times a day.
- Compare with `templates/key-register.csv`. Anything not matching an app of yours is the suspect usage. Railway's report says the stolen key use it saw "ranges from coding agents to AI training pipelines", so it can look like normal work.

## Search code, chats and tools for the old key

1. Run the scanner on every folder: `python3 tools/scan_for_ai_keys.py PATH`. It prints masked results.
2. Search by hand the places the scanner cannot read: chat tools, documents, tickets, hosting platform variables, no-code tools (check 04).
3. Replace every copy. A key that appears in a repository or chat stays on the incident list until revoked.
4. If the old key was in a public repository, revoking it is the fix. Deleting the file does not remove it from the repository's history.

## Tell the vendor

- OpenAI says to contact OpenAI through help.openai.com for investigation (S03).
- For other vendors, use their support page. Say: the key's name or last four characters (never the full key), the date range, and that the charges were not yours.
- Refunds are the vendor's decision. In the Railway incident, Railway's own report (S20) lists what each vendor did for **that** incident: AWS and Google refunds under their existing fraud policies, OpenAI and one other vendor reviewing case by case through a shared bridge, Anthropic in discussion with Railway covering the costs in the interim, and OpenRouter keeping its no refund policy while Railway paid. That is a report about one event. It is not a promise about your account, so do not count on a refund.
- Filing a report or asking for a refund is not the same as revoking the key. Revoke it first.

## Document it

Fill in `templates/incident-log.md`: what, when, which key, what you did and when, the amount, and who you told. It helps with a vendor claim and with your insurance or accountant. This kit does not give legal or tax advice.

## If a platform you use was breached

If a service that stores your keys is breached (a hosting platform, an automation tool), assume every key stored there may be exposed, not only the ones that look used. In the Railway incident, Railway asked AI providers to revoke potentially compromised keys, and published remediation guides for customers (S20). So: revoke and replace every AI key that was stored on that platform, in the order of your biggest limits first, and follow the platform's own guide.

## Routine rotation (every key, on its date from check 07)

1. Create a new key in the same project or workspace with an expiry date.
2. Update the app's stored key. Redeploy if needed.
3. Confirm the app works with traffic.
4. Disable the old key (reversible where the vendor allows it), wait a day, then delete it.
5. Update `templates/key-register.csv`.

## Sources

S02, S03 OpenAI; S05, S06 Anthropic; S09 Google AI Studio; S13 Amazon Bedrock; S20 Railway. All read 2026-11-30.
