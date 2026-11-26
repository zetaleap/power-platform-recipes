---
title: "Send External Approval Links from Power Apps — No Guest Accounts, Bot-Safe, No Code"
description: "Let vendors, clients and partners approve or reject a request in one click — no Microsoft 365 guest account, no license — using a bot-safe Zetaleap magic link generated from Power Apps and Power Automate. No code."
recipe: 21
publish_at: 2026-11-29T14:00:00+03:00
youtube_id: 67JBbkV5PwE
---

# Send External Approval Links from Power Apps — No Guest Accounts, Bot-Safe, No Code

Let vendors, clients and partners approve or reject a request in one click — no Microsoft 365 guest account, no license — using a bot-safe Zetaleap magic link generated from Power Apps and Power Automate. No code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/67JBbkV5PwE" title="Send External Approval Links from Power Apps — No Guest Accounts, Bot-Safe, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap External Approval Magic Link action and map the inputs
- Wire the button, Share URL label & Launch formulas in Power Apps
- Generate a live bot-safe approval portal link

## Chapters

- [00:00](https://www.youtube.com/watch?v=67JBbkV5PwE&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=67JBbkV5PwE&t=12s) Create the flow & add Zetaleap External Approval Magic Link action
- [00:30](https://www.youtube.com/watch?v=67JBbkV5PwE&t=30s) Return the Magic Link JSON via fx expression and save
- [00:42](https://www.youtube.com/watch?v=67JBbkV5PwE&t=42s) Wire button, Share URL label & Launch formulas
- [00:55](https://www.youtube.com/watch?v=67JBbkV5PwE&t=55s) Run it — generate a live bot-safe approval portal link
- [01:06](https://www.youtube.com/watch?v=67JBbkV5PwE&t=66s) Verify Zetaleap output & Respond payload in Run details
- [01:17](https://www.youtube.com/watch?v=67JBbkV5PwE&t=77s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapApprovalMagicLink` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `SubjectTitle` | Text |
| `SummaryText` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap magic link** and pick **Create External Approval or One-Time Secret Link**. Map the fields:

| Field | Value |
|---|---|
| Mode | approval |
| Portal Heading or Subject | `SubjectTitle` (dynamic content) |
| Description or Instructions | `SummaryText` (dynamic content) |

Optional (advanced parameters): **Expires In Hours** = `48`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Create_External_Approval_or_One-Time_Secret_Link')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapApprovalMagicLink`), then set these properties:

**btnCreateLink.OnSelect**

```powerapps
Set(varMagic, ParseJSON(ZetaleapApprovalMagicLink.Run(txtSubject.Text, txtSummary.Text).result))
```

**lblShareUrl.Text**

```powerapps
Text(varMagic.data.shareUrl)
```

**btnOpenApproval.OnSelect**

```powerapps
Launch(Text(varMagic.data.shareUrl))
```

### 5. Run it

Sample input used in the video:

`SubjectTitle`

```text
PO-2026-4812 Vendor Contract Approval
```

`SummaryText`

```text
Approve annual cloud platform renewal ($48,000) for Q4 budget. Click Approve or Reject directly from any browser.
```

### Sample response

```json
{
  "success": true,
  "executionMs": 44,
  "data": {
    "token": "ml_94c8e2b7a1f30d84e921b7a4",
    "mode": "approval",
    "status": "pending",
    "shareUrl": "https://zetaleap.com/m/ml_94c8e2b7a1f30d84e921b7a4",
    "botUnfurlProtected": true
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
