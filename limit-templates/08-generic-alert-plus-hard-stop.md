# Limit template 08: Alert plus hard stop for a vendor with no hard cap

Vendor: any AI vendor whose pages you read do not offer a hard spending limit
Where: your own setup, plus the vendor's usage page
Source IDs: S19 (the one key limit example)
Last verified: 2026-11-30

Use this when a vendor offers alerts but no stop. It builds a stop out of things you control. Parts marked "my recommendation" are not vendor documentation.

## Fill in these fields

| Part | What to set | My value |
| --- | --- | --- |
| 1. Vendor limit if it exists | Look for a per key or per project limit first. Example: OpenRouter's key API has a `limit` field (spending limit in USD) and `limit_reset` (daily, weekly, monthly or none) | |
| 2. One key per app | Never share a key between apps (check 02) | |
| 3. Prepaid balance (my recommendation) | If the vendor sells prepaid credit, keep only a small balance. When it hits zero the vendor stops serving you | $ |
| 4. Payment card limit (my recommendation) | A card or virtual card with its own monthly limit, used only for this vendor. Ask your bank or card provider what limits they offer | $ |
| 5. Alert | The vendor's usage alert if there is one, otherwise a weekly review (check 10) | |
| 6. The person who switches it off | Name one person who can disable the key within 15 minutes, and where the instructions are (`playbook/key-rotation-playbook.md`) | |

## Suggested starting number

My recommendation: make the prepaid balance or the card limit the number you can afford to lose in a month. A stolen key cannot spend more than you let the vendor collect.

## What happens at the limit

It depends on the part. A vendor key limit is the vendor's behaviour, and for OpenRouter the page read for this kit shows the fields but not what happens when the limit is reached (UNVERIFIED, test it). A prepaid balance running out or a card decline stops service in the vendor's own way, which this kit has not read for any vendor.

## How to test it

For a vendor key limit: create a test key with a tiny limit and watch what happens. For a card limit, read the card provider's page. Do not test by running a real shortfall on production.

## Honest limits

A card limit stops the payment, not the usage: the vendor may still bill you later or suspend the account. Read the vendor's terms.
