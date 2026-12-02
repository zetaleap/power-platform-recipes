---
title: "Check External Approval Status in Power Automate — Magic Link Decision, No Code"
description: "Read the live decision of an external approval magic link — APPROVED or REJECTED, approver, comment, timestamp — with an immutable audit trail, and continue your ERP or Teams flow, using one Zetaleap action. No code."
recipe: 57
category: Links & Portals
duration: 1:23
publish_at: 2026-12-06T16:00:00+03:00
youtube_id: OQXUwq-F-9w
---

# Check External Approval Status in Power Automate — Magic Link Decision, No Code

Read the live decision of an external approval magic link — APPROVED or REJECTED, approver, comment, timestamp — with an immutable audit trail, and continue your ERP or Teams flow, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/OQXUwq-F-9w/maxresdefault.jpg)](https://www.youtube.com/watch?v=OQXUwq-F-9w)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/57-check-magic-link-status/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with MagicToken input
- Add the Zetaleap Get Magic Link Status action and map the inputs
- Wire the button, Decision Badge & Approver Note formulas in Power Apps
- Retrieve the live APPROVED external decision

## Chapters

- [00:00](https://www.youtube.com/watch?v=OQXUwq-F-9w&t=0s) Intro
- [00:11](https://www.youtube.com/watch?v=OQXUwq-F-9w&t=11s) Create the flow & add Zetaleap Get Magic Link Status action
- [00:26](https://www.youtube.com/watch?v=OQXUwq-F-9w&t=26s) Return status JSON via fx expression and save
- [00:38](https://www.youtube.com/watch?v=OQXUwq-F-9w&t=38s) Wire button, Decision Badge & Approver Note formulas
- [00:51](https://www.youtube.com/watch?v=OQXUwq-F-9w&t=51s) Run it — retrieve the live APPROVED external decision
- [01:01](https://www.youtube.com/watch?v=OQXUwq-F-9w&t=61s) Verify Zetaleap output & Respond payload in Run details
- [01:12](https://www.youtube.com/watch?v=OQXUwq-F-9w&t=72s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapMagicStatus` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `MagicToken` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap link status** and pick **Get External Approval or Secret Link Status**. Map the fields:

| Field | Value |
|---|---|
| Magic Link Token * | `MagicToken` (dynamic content) |

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Get_External_Approval_or_Secret_Link_Status')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapMagicStatus`), then set these properties:

**btnCheckStatus.OnSelect**

```powerapps
Set(varSt, ParseJSON(ZetaleapMagicStatus.Run(txtToken.Text).result))
```

**lblDecision.Text**

```powerapps
Upper(Text(varSt.data.status))
```

**lblApproverNote.Text**

```powerapps
Text(varSt.data.decisionComment)
```

### 5. Run it

Sample input used in the video:

`MagicToken`

```text
ml_94c8e2b7a1f30d84e921b7a4
```

### Sample response

```json
{
  "success": true,
  "data": {
    "token": "ml_94c8e2b7a1f30d84e921b7a4",
    "status": "approved",
    "decisionComment": "Approved for Q4 release — proceed with PO.",
    "decidedAt": "2026-11-23T11:42:18Z"
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
