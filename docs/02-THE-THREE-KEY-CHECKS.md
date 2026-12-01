# The three key checks, in full

These are the three settings from the Reel. Each is also a numbered check with full steps. Sources are in `docs/SOURCES.md`. Last verified 2026-11-30.

## 1. Turn on the hard stops (check 01)

- **OpenAI:** on the Organization limits page choose **Spend**, **Edit spend limit**, enter a **Monthly spend limit** and turn on **Enforce a hard limit**. OpenAI's alerts do not stop anything: "Spend alerts do not enforce a cap."
- **Anthropic:** on the Claude Console's Spend limits page, next to **Monthly spend limit** choose **Set limit** or **Adjust limit**.
- Both stop requests when the limit is reached. Neither is instant.

## 2. Give each app its own project or workspace (check 02)

- **OpenAI:** one project per app, each with its own key and its own **Monthly spend limit** with **Enforce a hard limit** on.
- **Anthropic:** one workspace per app, each with its own key (choose a single workspace when you create it) and its own **Monthly spend limit** under **Workspace limits**.
- Why: a thief gets one app's small limit, not your whole budget, and you know which key to turn off.

## 3. On Google, create a "Spend cap enforcement" budget (check 03)

- A normal Google Cloud budget only alerts. Google says it "doesn't automatically cap Google Cloud or Google Maps Platform usage or spending."
- In **Budgets & alerts**, **Create new budget**, choose **Spend cap enforcement**, pick your Gemini project and the Gemini API service, and enter a target amount.
- It covers one project and one service, pauses the service for the rest of the month when the cap is reached, and is not instant.

## Say it in one sentence

An alert tells you after the money is gone. A hard stop closes the tap.
