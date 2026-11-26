---
title: "Fill Excel & PowerPoint Templates with Data in Power Automate — Quote Rows, No Code"
description: "Populate Excel and PowerPoint templates with JSON — single fields and repeating rows like quote lines — while formulas and styling stay intact, or list every placeholder tag first, using one Zetaleap action. No code."
recipe: 54
category: Documents & PDF
duration: 1:28
publish_at: 2026-12-06T10:00:00+03:00
youtube_id: 
---

# Fill Excel & PowerPoint Templates with Data in Power Automate — Quote Rows, No Code

Populate Excel and PowerPoint templates with JSON — single fields and repeating rows like quote lines — while formulas and styling stay intact, or list every placeholder tag first, using one Zetaleap action. No code.

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Office Template Populate action and map the inputs
- Wire the button, Output Filename & Status Badge formulas in Power Apps
- Fill scalar fields & repeating quote rows

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapOfficeTemplate` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `FileName` | Text |
| `TemplateDataJson` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap inspect tags** and pick **Populate XLSX or PPTX Template and Inspect Tags**. Map the fields:

| Field | Value |
|---|---|
| Template Mode | populate_xlsx |
| Output File Name | `FileName` (dynamic content) |
| Scalar Tags and Loop Arrays JSON | `json(triggerBody()?['text_1'])` (expression) |

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Populate_XLSX_or_PPTX_Template_and_Inspect_Tags')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapOfficeTemplate`), then set these properties:

**btnPopulateTpl.OnSelect**

```powerapps
Set(varTpl, ParseJSON(ZetaleapOfficeTemplate.Run(txtOutName.Text, txtQuoteJson.Text).result))
```

**lblOutputFile.Text**

```powerapps
Text(varTpl.data.fileName)
```

**lblTagsFilled.Text**

```powerapps
Text(varTpl.data.fileName) & " · Ready"
```

### 5. Run it

Sample input used in the video:

`FileName`

```text
northwind-quote.xlsx
```

`TemplateDataJson`

```text
{"companyName":"Northwind GmbH","quoteNumber":"QT-2026-904","totalAmount":"42,500 EUR","items":[{"name":"Enterprise License","qty":2,"price":18500},{"name":"Priority Support","qty":1,"price":5500}]}
```

### Sample response

```json
{
  "success": true,
  "data": {
    "mode": "populate_xlsx",
    "fileName": "northwind-quote.xlsx",
    "fileBase64": "UEsDBBQAAAgI..."
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
