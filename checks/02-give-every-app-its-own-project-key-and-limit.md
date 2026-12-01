# Check 02: Give every app its own project (or workspace), key and limit

Applies to: OpenAI projects, Anthropic workspaces
Time: 20 minutes per app
Source IDs: S01, S02, S04, S05, S06, S21, S22
Last verified: 2026-11-30

## Why it matters

If every app shares one key and one limit, one stolen key can spend your whole budget, and you cannot tell which app leaked. One project or workspace per app means a thief gets one small limit, and you shut off one key.

## What to do

**OpenAI: one project per app**

1. Create a project for the app. Open the project selector and select **Create project** (S21). Only an organization owner can create a project.
2. Set the project's limit: go to organization settings, select the project, then open **Limits**. Set the **Monthly spend limit** and the **Alert when spend reaches** value, and turn on **Enforce a hard limit** (S21).
3. Create the app's key inside this project: go to organization settings, select the project, open **API Keys**, then **+ Create new secret key** (S21). Name it after the app. For an app that runs on a server, OpenAI's guide says to use a project service account and its key, not a developer's own key (S22).
4. Keys belong to the project: OpenAI's help page says "Each project has its own API keys" and "A personal API key created within a project is scoped to that project and its resources" (S21). A service account "belongs to a project" (S22). So a key made in the chatbot project cannot spend through another project's limit.
5. The page explains how the limits combine: an organization hard limit covers all projects, a project hard limit covers only that project's traffic, and both can apply to the same request (S01).
6. Keep apps out of the **Default project**. It "inherits the organization's full configuration" and you cannot add members or service accounts to it directly (S21). This is a recommendation of this kit.

**Anthropic: one workspace per app**

1. Open the Workspaces page: `platform.claude.com/settings/workspaces`, then **Create workspace**. Name it after the app.
2. Open Spend limits: `platform.claude.com/settings/spend-limits`. Under **Workspace limits**, pick the workspace, then **Set limit** (or **Adjust limit**) next to **Monthly spend limit**.
3. Create the key on the API keys page: `platform.claude.com/settings/keys`, **Create key**. Name it after the app and **choose a single workspace** when you create it.
4. Anthropic confirms a key can belong to one workspace: "API keys can be scoped to a single workspace. In this case, they can only access resources within that workspace." (S05) The page also lists key types: a workspace key (legacy) always runs in the workspace it was created in, and personal and service account keys can be single workspace or span the workspaces your role allows (S06). So "each app has its own key in its own workspace" is true only when you choose a single workspace when you create the key. Why that choice matters: a key that is not scoped to one workspace runs in whichever workspace each request names in its `anthropic-workspace-id` header. A key scoped to one workspace always runs there. Scope it, so a stolen key cannot pick a workspace with a bigger limit.
5. Workspace limits can keep a workspace below your organization limit, but they cannot raise it.

## Caveat: the Default Workspace

Every Anthropic organization has a Default Workspace that cannot be renamed, archived or deleted. A spend limit on it "might not count or stop some usage": Console playground use, Managed Agents sessions, and Claude Code or Claude Desktop use through a Console login. Do not run your apps in the Default Workspace. Use your organization limit (check 01) as the backstop.

## How you know it passed

- Each app appears once in `templates/key-register.csv` with its own project or workspace, key name and limit.
- No two apps share a key.
- The Anthropic key's scope shows one workspace (the keys page shows each key's details; if the screen does not show scope, create the key again and pick one workspace).

## If it fails or you cannot do it

If an app already uses a shared key, create the new key, change the app to use it, confirm the app works, then disable the old key. The order is in `playbook/key-rotation-playbook.md`.

## Paste this to your AI assistant

`Read checks/02-give-every-app-its-own-project-key-and-limit.md. List every app I run that uses OpenAI or Anthropic, ask me which key each one uses, fill templates/key-register.csv, and tell me which apps share a key. Run tools/budget_math.py to propose a limit per app. Do not ask for any key value.`

## Sources

- S01, S02 OpenAI, read 2026-11-30.
- S04, S05, S06 Anthropic, read 2026-11-30.
