---
title: "Merge JSON into Word DOCX & Text Templates in Power Automate — Mail Merge, No Code"
description: "Fill Word DOCX or Mustache text templates with JSON data — customer letters, approvals, contracts — and get the merged document back, without premium Word Online connectors, using one Zetaleap action. No code."
recipe: 38
category: Documents & PDF
duration: 1:26
publish_at: 2026-12-02T18:00:00+03:00
youtube_id: 1MbKHPmLcHY
---

# Merge JSON into Word DOCX & Text Templates in Power Automate — Mail Merge, No Code

Fill Word DOCX or Mustache text templates with JSON data — customer letters, approvals, contracts — and get the merged document back, without premium Word Online connectors, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/1MbKHPmLcHY/maxresdefault.jpg)](https://www.youtube.com/watch?v=1MbKHPmLcHY)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/38-document-template-merge/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Document Template Merge action and map the inputs
- Wire the button, Rendered Output & Token Count formulas in Power Apps
- Merge 5 JSON tokens into an approval letter

## Chapters

- [00:00](https://www.youtube.com/watch?v=1MbKHPmLcHY&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=1MbKHPmLcHY&t=12s) Create the flow & add Zetaleap Document Template Merge action
- [00:31](https://www.youtube.com/watch?v=1MbKHPmLcHY&t=31s) Return the merged document JSON and save
- [00:42](https://www.youtube.com/watch?v=1MbKHPmLcHY&t=42s) Wire button, Rendered Output & Token Count formulas
- [00:55](https://www.youtube.com/watch?v=1MbKHPmLcHY&t=55s) Run it — merge 5 JSON tokens into an approval letter & verify the Respond payload
- [01:16](https://www.youtube.com/watch?v=1MbKHPmLcHY&t=76s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapTemplateMerge` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `TemplateText` | Text |
| `ValuesJson` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap mustache** and pick **Merge DOCX Document or Mustache Text Template with JSON**. Map the fields:

| Field | Value |
|---|---|
| Merge Mode | mustache |
| Mustache Text or HTML Template | `TemplateText` (dynamic content) |
| JSON Key-Value Data * | `json(triggerBody()?['text_1'])` (expression) |

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

the Zetaleap action's **Body** (dynamic content).

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapTemplateMerge`), then set these properties:

**btnMergeTpl.OnSelect**

```powerapps
Set(varMrg, ParseJSON(ZetaleapTemplateMerge.Run(txtTpl.Text, txtJson.Text).result))
```

**lblRenderedDoc.Text**

```powerapps
Text(varMrg.renderedText)
```

**lblReplacedCnt.Text**

```powerapps
Text(varMrg.replacementsCount) & " Tokens Replaced"
```

### 5. Run it

Sample input used in the video:

`TemplateText`

```text
Dear {{customer}}, your Order {{orderNo}} totaling {{total}} {{currency}} has been approved for delivery on {{deliveryDate}}.
```

`ValuesJson`

```text
{"customer":"Northwind GmbH","orderNo":"PO-2026-441","total":"42,500.00","currency":"EUR","deliveryDate":"2026-12-01"}
```

### Sample response

```json
{
  "success": true,
  "replacementsCount": 5,
  "renderedText": "Dear Northwind GmbH, your Order PO-2026-441 totaling 42,500.00 EUR has been approved for delivery on 2026-12-01."
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
