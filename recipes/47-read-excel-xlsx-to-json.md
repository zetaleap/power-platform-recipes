---
title: "Read Excel Files Without Tables in Power Automate — XLSX Rows to JSON, No Code"
description: "Read raw Excel rows from emailed supplier spreadsheets into typed JSON — sheet and headers detected — with no Format as Table, no OneDrive locks and no Graph limits, using one Zetaleap action. No code."
recipe: 47
category: Data & JSON
duration: 1:29
publish_at: 2026-12-04T16:00:00+03:00
youtube_id: ejuyo-dPvq0
---

# Read Excel Files Without Tables in Power Automate — XLSX Rows to JSON, No Code

Read raw Excel rows from emailed supplier spreadsheets into typed JSON — sheet and headers detected — with no Format as Table, no OneDrive locks and no Graph limits, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/ejuyo-dPvq0/maxresdefault.jpg)](https://www.youtube.com/watch?v=ejuyo-dPvq0)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/47-read-excel-xlsx-to-json/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with XlsxBase64 input
- Add the Zetaleap Read XLSX to JSON action and map the inputs
- Wire the button, Rows Gallery & Sheet Badge formulas in Power Apps
- Parse raw Excel rows with zero Excel Tables

## Chapters

- [00:00](https://www.youtube.com/watch?v=ejuyo-dPvq0&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=ejuyo-dPvq0&t=12s) Create the flow & add Zetaleap Read XLSX to JSON action
- [00:31](https://www.youtube.com/watch?v=ejuyo-dPvq0&t=31s) Return structured rows JSON via fx expression and save
- [00:43](https://www.youtube.com/watch?v=ejuyo-dPvq0&t=43s) Wire button, Rows Gallery & Sheet Badge formulas
- [00:56](https://www.youtube.com/watch?v=ejuyo-dPvq0&t=56s) Run it — parse raw Excel rows with zero Excel Tables
- [01:07](https://www.youtube.com/watch?v=ejuyo-dPvq0&t=67s) Verify Zetaleap output & Respond payload in Run details
- [01:18](https://www.youtube.com/watch?v=ejuyo-dPvq0&t=78s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapExcelToJson` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `XlsxBase64` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap read xlsx** and pick **Read XLSX Workbook Rows into Structured JSON**. Map the fields:

| Field | Value |
|---|---|
| Excel XLSX File Content * | `XlsxBase64` (dynamic content) |

Optional (advanced parameters): **First Row Has Headers** = `Yes`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Read_XLSX_Workbook_Rows_into_Structured_JSON')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapExcelToJson`), then set these properties:

**btnReadXlsx.OnSelect**

```powerapps
Set(varSheet, ParseJSON(ZetaleapExcelToJson.Run(varUploadedXlsx).result))
```

**galExcelRows.Items**

```powerapps
Table(varSheet.data.rows)
```

**lblRowCount.Text**

```powerapps
Text(varSheet.data.sheetName) & " · " & Text(varSheet.data.rowCount) & " Rows"
```

### 5. Run it

Sample input used in the video:

`XlsxBase64`

```text
q4-invoices.xlsx (No Excel Table required!)
```

### Sample response

```json
{
  "success": true,
  "data": {
    "sheetName": "Invoices",
    "rowCount": 3,
    "headers": ["Invoice","Customer","Amount","Status"],
    "rows": [{"Invoice":"INV-101","Customer":"Northwind GmbH","Amount":18500,"Status":"Paid"},...]
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
