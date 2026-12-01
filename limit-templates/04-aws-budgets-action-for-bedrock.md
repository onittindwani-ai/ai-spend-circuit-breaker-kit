# Limit template 04: AWS Budgets action and deny policy for Amazon Bedrock

Vendor: Amazon Web Services (Amazon Bedrock)
Where: AWS Budgets, Configure alerts, Attach actions; IAM for the policy
Source IDs: S10, S11, S12, S13, S14
Last verified: 2026-11-30

## Fill in these fields

| Field on the screen | What to enter | My value |
| --- | --- | --- |
| Budget type | Cost budget | Cost budget |
| Threshold | Absolute dollars or percent, set to **Actual** | |
| Email recipients | Up to 10 addresses | |
| Attach actions, Select IAM role | A role that lets AWS Budgets act for you (use the managed policy the page recommends) | |
| Action type | Apply an IAM policy, or attach an SCP (management account only) | IAM policy |
| Run automatically | Yes or No (No means you approve it on the Alert details page) | |

## The deny policy (inference actions)

The AWS Bedrock page documents a deny on inference actions. This version also covers the Converse calls explicitly. `templates/aws-bedrock-deny-policy.json` holds the same text.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "DenyBedrockInference",
      "Effect": "Deny",
      "Action": [
        "bedrock:InvokeModel",
        "bedrock:InvokeModelWithResponseStream",
        "bedrock:CreateModelInvocationJob",
        "bedrock:Converse",
        "bedrock:ConverseStream"
      ],
      "Resource": "*"
    }
  ]
}
```

To stop key based access for an identity, the Bedrock API keys page shows this policy (also in `templates/aws-bedrock-deny-bearer-token.json`):

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Deny",
      "Action": [
        "bedrock:CallWithBearerToken",
        "bedrock-mantle:CallWithBearerToken"
      ],
      "Resource": "*"
    }
  ]
}
```

## Suggested starting number

A suggestion: the budget at 70 percent of your monthly ceiling as an email alert, and the action at 100 percent of your ceiling. Remember the delay below.

## What to know

"AWS Budgets information is updated up to three times a day. Updates typically occur 8 to 12 hours after the previous update." So the budget action can fire many hours after the money was spent. It is a slow backstop. Short term Bedrock keys (up to 12 hours) limit the damage faster than any budget does.

## How to test it

In a throwaway account or with an unused role, attach the deny policy by hand, make one Bedrock call that should now fail, and detach it. The exact error text was not on the pages this kit read (UNVERIFIED).

## Honest limits

Budget actions can apply IAM policies, SCPs, or target EC2 and RDS instances. Only a management account can apply an SCP. If the IAM role is not set up, AWS Budgets cannot run the action.
