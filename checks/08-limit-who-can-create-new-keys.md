# Check 08: Limit who can create new keys

Applies to: OpenAI, Anthropic, Amazon Bedrock
Time: 15 minutes
Source IDs: S02, S05, S13
Last verified: 2026-11-30

## Why it matters

Every extra key is another copy that can leak. If anyone on the team can mint keys, you will not know how many exist.

## What to do

**OpenAI** (S02)

1. Open Platform settings and find **API Key Governance** (the source page says it is in Platform settings; the maximum key lifetime from check 07 is on `platform.openai.com/settings/organization/general`, so look there first. Exact page UNVERIFIED).
2. It lets an administrator allow only service account keys, only user owned project keys, or no new key creation.
3. Organization level restrictions take precedence. Project settings can add restrictions but cannot loosen them. The controls apply only to **new** keys: existing keys are not affected.
4. Review who is on the team: `platform.openai.com/settings/organization/team`. Remove anyone who no longer needs access.

**Anthropic** (S05)

1. Roles: a **Workspace Developer** and a **Workspace Limited Developer** can create and manage API keys; a **Workspace Admin** has full control over the workspace and its members.
2. Open Members: `platform.claude.com/settings/members`, and give people the lowest role that does their job. Only developers who really build things need a role that creates keys.

**Amazon Bedrock** (S13)

1. `iam:CreateServiceSpecificCredential` controls who can generate long term Bedrock keys. The page shows a policy that allows it only with a maximum key age (90 days in the example).
2. `bedrock:CallWithBearerToken` controls who can use a Bedrock key. The page shows a policy that denies it entirely for an identity. Use that on people who should never use key based access.

## How you know it passed

You can name every person who is allowed to create a key, and the settings above match that list.

## If it fails or you cannot do it

If you are not an admin, send the list of changes to the admin. Do not share your own login.

## Paste this to your AI assistant

`Read checks/08-limit-who-can-create-new-keys.md. I will tell you who is on my team and what each person does. Tell me the lowest role each person needs and write the list of changes I should ask my admin to make. Do not ask for logins.`

## Sources

- S02 OpenAI Production best practices, read 2026-11-30.
- S05 Anthropic Workspaces, read 2026-11-30.
- S13 Amazon Bedrock API keys, read 2026-11-30.
