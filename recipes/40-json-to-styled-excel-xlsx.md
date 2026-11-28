---
title: "Export JSON to a Styled Excel XLSX in Power Automate — No Excel Connector, No Code"
description: "Generate a styled Excel workbook — headers, formats, typed numbers — from JSON rows in memory and save it to SharePoint or attach it to Outlook, with no Excel table and no Excel connector, using one Zetaleap action. No code."
recipe: 40
category: Documents & PDF
duration: 1:28
publish_at: 2026-12-03T12:00:00+03:00
youtube_id: LBxK8bN5l6w
---

# Export JSON to a Styled Excel XLSX in Power Automate — No Excel Connector, No Code

Generate a styled Excel workbook — headers, formats, typed numbers — from JSON rows in memory and save it to SharePoint or attach it to Outlook, with no Excel table and no Excel connector, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/LBxK8bN5l6w/maxresdefault.jpg)](https://www.youtube.com/watch?v=LBxK8bN5l6w)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/40-json-to-styled-excel-xlsx/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with RowsJson input
- Add the Zetaleap Styled XLSX Generator action and map the inputs
- Wire the Export button, Filename & Base64 preview formulas in Power Apps
- Build a styled 3-row Excel workbook in memory

## Chapters

- [00:00](https://www.youtube.com/watch?v=LBxK8bN5l6w&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=LBxK8bN5l6w&t=12s) Create the flow & add Zetaleap Styled XLSX Generator action
- [00:29](https://www.youtube.com/watch?v=LBxK8bN5l6w&t=29s) Return workbook metadata & Base64 via fx expression
- [00:42](https://www.youtube.com/watch?v=LBxK8bN5l6w&t=42s) Wire Export button, Filename & Base64 preview formulas
- [00:55](https://www.youtube.com/watch?v=LBxK8bN5l6w&t=55s) Run it — build a styled 3-row Excel workbook in memory & verify the Respond payload
- [01:17](https://www.youtube.com/watch?v=LBxK8bN5l6w&t=77s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapJsonToXlsx` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `RowsJson` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap styled xlsx** and pick **Generate Styled XLSX Workbook from JSON Rows**. Map the fields:

| Field | Value |
|---|---|
| JSON Rows Array * | `json(triggerBody()?['text'])` (expression) |

Optional (advanced parameters): **Output Filename / Worksheet Tab** = `q4-invoices.xlsx · Invoices`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Generate_Styled_XLSX_Workbook_from_JSON_Rows')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapJsonToXlsx`), then set these properties:

**btnBuildXlsx.OnSelect**

```powerapps
Set(varXls, ParseJSON(ZetaleapJsonToXlsx.Run(JSON(colInvoices)).result))
```

**lblFileName.Text**

```powerapps
Text(varXls.data.fileName)
```

**lblXlsxBase64.Text**

```powerapps
Left(Text(varXls.data.xlsxBase64), 48) & "..."
```

### 5. Run it

Sample input used in the video:

`RowsJson`

```text
[\n  {"Invoice":"INV-101","Customer":"Northwind GmbH","Amount":18500,"Status":"Paid"},\n  {"Invoice":"INV-102","Customer":"Contoso BV","Amount":9400,"Status":"Pending"},\n  {"Invoice":"INV-103","Customer":"Fabrikam AG","Amount":24200,"Status":"Paid"}\n]
```

### Sample response

```json
{
  "success": true,
  "data": {
    "fileName": "q4-invoices.xlsx",
    "sheetName": "Invoices",
    "rowCount": 3,
    "columnCount": 4,
    "xlsxBase64": "UEsDBBQAAAgIAAAAIQBLRa7cHwEAAEMDAAAT..."
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
