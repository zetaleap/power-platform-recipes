---
title: "Track Record Changes in Power Apps — Before/After JSON Audit Diff Table, No Code"
description: "Compare the before and after version of any record — vendor, customer, price list — and get a field-level audit table of what changed, with secrets auto-masked, using one Zetaleap action. Ready for HtmlText or Outlook. No code."
recipe: 25
publish_at: 2026-11-30T12:00:00+03:00
youtube_id: nt-wrMsVrzU
---

# Track Record Changes in Power Apps — Before/After JSON Audit Diff Table, No Code

Compare the before and after version of any record — vendor, customer, price list — and get a field-level audit table of what changed, with secrets auto-masked, using one Zetaleap action. Ready for HtmlText or Outlook. No code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/nt-wrMsVrzU" title="Track Record Changes in Power Apps — Before/After JSON Audit Diff Table, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 JSON inputs
- Add the Zetaleap JSON Record Audit Diff action and map the inputs
- Wire the button, HTML Audit Table & Change Count formulas in Power Apps
- Detect vendor credit limit & tier changes

## Chapters

- [00:00](https://www.youtube.com/watch?v=nt-wrMsVrzU&t=0s) Intro
- [00:11](https://www.youtube.com/watch?v=nt-wrMsVrzU&t=11s) Create the flow & add Zetaleap JSON Record Audit Diff action
- [00:32](https://www.youtube.com/watch?v=nt-wrMsVrzU&t=32s) Return the audit diff JSON and save
- [00:43](https://www.youtube.com/watch?v=nt-wrMsVrzU&t=43s) Wire button, HTML Audit Table & Change Count formulas
- [00:56](https://www.youtube.com/watch?v=nt-wrMsVrzU&t=56s) Run it — detect vendor credit limit & tier changes & verify the Respond payload
- [01:17](https://www.youtube.com/watch?v=nt-wrMsVrzU&t=77s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapJsonAuditDiff` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `BeforeJson` | Text |
| `AfterJson` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap audit table** and pick **Compare Before and After JSON Records into Audit Table**. Map the fields:

| Field | Value |
|---|---|
| Before JSON Snapshot * | `json(triggerBody()?['text'])` (expression) |
| After JSON Snapshot * | `json(triggerBody()?['text_1'])` (expression) |

Optional (advanced parameters): **Mask Sensitive Keys** = `Yes`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

the Zetaleap action's **Body** (dynamic content).

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapJsonAuditDiff`), then set these properties:

**btnCompare.OnSelect**

```powerapps
Set(varDiff, ParseJSON(ZetaleapJsonAuditDiff.Run(txtBefore.Text, txtAfter.Text).result))
```

**htmlAuditTbl.HtmlText**

```powerapps
Text(varDiff.data.htmlAuditTable)
```

**lblChangedCnt.Text**

```powerapps
Text(varDiff.data.changedCount) & " Fields Changed"
```

### 5. Run it

Sample input used in the video:

`BeforeJson`

```text
{"vendor":"Northwind GmbH","creditLimit":50000,"tier":"Silver","status":"Active"}
```

`AfterJson`

```text
{"vendor":"Northwind GmbH","creditLimit":125000,"tier":"Platinum","status":"Active"}
```

### Sample response

```json
{
  "success": true,
  "data": {
    "hasChanges": true,
    "changedCount": 2,
    "unchangedCount": 2,
    "changes": [{"field":"creditLimit","before":50000,"after":125000},{"field":"tier","before":"Silver","after":"Platinum"}],
    "htmlAuditTable": "<table>...</table>"
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
