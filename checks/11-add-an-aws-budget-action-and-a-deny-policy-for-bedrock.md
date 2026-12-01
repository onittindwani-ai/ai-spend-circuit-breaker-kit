# Check 11: Add an AWS budget action and a deny policy for Amazon Bedrock

Applies to: businesses that run AI models on Amazon Bedrock
Time: 30 minutes
Source IDs: S10, S11, S12, S13, S14
Last verified: 2026-11-30

## Why it matters

AWS can run an action for you when spending passes a number, for example attach a policy that blocks model calls. But read the next section first: it is slow.

## Be honest about the delay

AWS says: "AWS Budgets information is updated up to three times a day. Updates typically occur 8 to 12 hours after the previous update." That means a budget action is a **slow backstop**, not a circuit breaker. A fast problem can run for many hours before it triggers. Use these two things together:

1. Prefer short term Bedrock keys (up to 12 hours, recommended for production by the Bedrock page) over long term keys.
2. Keep an explicit deny policy ready (below) and know how to attach it yourself in a minute (`playbook/key-rotation-playbook.md`).

## What to do

1. Open AWS Budgets. Create a cost budget, or edit one.
2. At **Configure alerts**, add a threshold (an absolute dollar amount or a percentage), choose **Actual** (not only **Forecasted**), add email recipients, and choose **Next**.
3. Under **Attach actions**, choose **Add Action**, pick an **IAM role** that allows AWS Budgets to act for you, and choose the action type: apply an IAM policy, attach a service control policy (SCP, only from a management account), or target specific EC2 or RDS instances. For Bedrock, use the IAM policy or SCP.
4. For **Do you want to automatically run this action when this threshold is exceeded**, choose **Yes** to run it by itself, or **No** to approve it by hand on the Alert details page.
5. Review, then **Create budget**. The Actions column shows the action count and any waiting for approval.

## The deny policy to attach

The AWS Bedrock page documents a deny policy. Block all model calls, including the Converse calls. The page says Converse calls "are blocked automatically when InvokeModel is denied" and shows the wildcard `bedrock:InvokeModel*` or adding `bedrock:Converse` and `bedrock:ConverseStream`. A ready file is in `limit-templates/04-aws-budgets-action-for-bedrock.md`.

To also stop key based access for an identity, the Bedrock API keys page shows a deny on `bedrock:CallWithBearerToken` (and `bedrock-mantle:CallWithBearerToken`).

## Test it

Test in a throwaway AWS account or with a role that nothing else uses: attach the deny policy by hand, make one call that should fail, then detach it. UNVERIFIED by this kit: the exact error text. Do this before you need it.

## How you know it passed

A budget exists with an action on the Actual threshold, the IAM role works, and you have tested the deny policy once.

## If it fails or you cannot do it

If AWS Budgets cannot run the action, the usual reason is the IAM role: AWS says that without the right permissions "AWS Budgets can't run your configured actions". Use the managed policy the page recommends.

## Paste this to your AI assistant

`Read checks/11-add-an-aws-budget-action-and-a-deny-policy-for-bedrock.md and limit-templates/04-aws-budgets-action-for-bedrock.md. Ask me which AWS account and region run Bedrock, and walk me through the console steps. Do not ask for my AWS keys.`

## Sources

- S10, S11, S12 AWS Budgets pages, S13 Bedrock API keys, S14 Bedrock policy examples, all read 2026-11-30.
