# Limit template 07: Mistral spending limits (hard stop) and monthly overage cap

Vendor: Mistral AI
Where: Admin Panel, Limits page (and Admin Panel, Subscription for the overage cap)
Source IDs: S17, S18
Last verified: 2026-11-30

## Fill in these fields

| Field on the screen | What to enter | My value |
| --- | --- | --- |
| Admin Panel, Limits | Add a limit for the organization | $ per month |
| Workspace limit | Set when you create a Workspace, or on the Workspace's Limits tab (Admin Panel, Administration, Workspaces) | $ |
| API key limit | Set when you create an API key, or on the API keys tab of Limits (one key or every key) | $ |
| User and user group limits | Optional | |
| Subscription, Pay-as-you-go and spending limit, Monthly overage spending cap | Caps pay-as-you-go spend after included usage | $ |

You need the Admin or Billing organization role.

## Suggested starting number

A suggestion: an organization limit equal to your ceiling, a workspace limit per app, and one key limit per key. The limit that is reached first stops the request, so a small key limit protects you even when the organization limit is large.

## What happens at the limit

Requests under the limit fail with HTTP `402` until the limit resets or an admin raises it. The error message names the limit and when it resets. For the overage cap the status is `402` with code `2300`, until next month or until an admin raises it.

## Editing

To change a limit click **Edit**. Only its amount and emails can change. To change its window, add a new limit and remove the old one. The page's examples use monthly and daily windows; check which windows your screen offers.

## How to test it

Set a tiny limit on a new test API key, call the API with it until you get the `402`, then delete the test key.

## Honest limits

Credits are deducted including tax while spending limits apply before tax, so credits can run out before you reach a limit. Revoke paths for Mistral keys were not on the pages read (UNVERIFIED).
