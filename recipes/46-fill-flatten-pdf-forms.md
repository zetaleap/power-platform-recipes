---
title: "Fill & Flatten PDF Forms in Power Automate — AcroForm Fields from Power Apps, No Code"
description: "Inspect a fillable PDF form's fields, populate them from Power Apps — text and checkboxes — and flatten the result into a tamper-proof read-only PDF, using one Zetaleap action. No code."
recipe: 46
category: Documents & PDF
duration: 1:30
publish_at: 2026-12-04T14:00:00+03:00
youtube_id: n4gt6SycyWk
---

# Fill & Flatten PDF Forms in Power Automate — AcroForm Fields from Power Apps, No Code

Inspect a fillable PDF form's fields, populate them from Power Apps — text and checkboxes — and flatten the result into a tamper-proof read-only PDF, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/n4gt6SycyWk/maxresdefault.jpg)](https://www.youtube.com/watch?v=n4gt6SycyWk)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/46-fill-flatten-pdf-forms/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Fillable PDF AcroForm action and map the inputs
- Wire the button, Fields Filled badge & PDF Viewer formulas in Power Apps
- Fill 4 AcroForm fields & flatten the PDF

## Chapters

- [00:00](https://www.youtube.com/watch?v=n4gt6SycyWk&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=n4gt6SycyWk&t=13s) Create the flow & add Zetaleap Fillable PDF AcroForm action
- [00:32](https://www.youtube.com/watch?v=n4gt6SycyWk&t=32s) Return filled PDF JSON via fx expression and save
- [00:45](https://www.youtube.com/watch?v=n4gt6SycyWk&t=45s) Wire button, Fields Filled badge & PDF Viewer formulas
- [00:57](https://www.youtube.com/watch?v=n4gt6SycyWk&t=57s) Run it — fill 4 AcroForm fields & flatten the PDF
- [01:07](https://www.youtube.com/watch?v=n4gt6SycyWk&t=67s) Verify Zetaleap output & Respond payload in Run details
- [01:19](https://www.youtube.com/watch?v=n4gt6SycyWk&t=79s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapPdfAcroForm` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `PdfBase64` | Text |
| `FieldsJson` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap fillable pdf** and pick **Inspect Fillable PDF Form Fields or Populate and Flatten**. Map the fields:

| Field | Value |
|---|---|
| Form Mode | fill |
| Fillable PDF Base64 * | `PdfBase64` (dynamic content) |
| Field Key-Value Map | `json(triggerBody()?['text_1'])` (expression) |

Optional (advanced parameters): **Flatten Form Fields** = `Yes`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Inspect_Fillable_PDF_Form_Fields_or_Populate_and_Flatten')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapPdfAcroForm`), then set these properties:

**btnFillForm.OnSelect**

```powerapps
Set(varFrm, ParseJSON(ZetaleapPdfAcroForm.Run(varTemplatePdf, txtFieldsJson.Text).result))
```

**lblFieldsFilled.Text**

```powerapps
Text(varFrm.fieldsFilled) & " Fields Filled · Flattened"
```

**pdfFilledDoc.Document**

```powerapps
"data:application/pdf;base64," & Text(varFrm.pdfBase64)
```

### 5. Run it

Sample input used in the video:

`PdfBase64`

```text
Vendor-Registration-AcroForm.pdf
```

`FieldsJson`

```text
{"companyName":"Northwind GmbH","taxCountry":"DE","iban":"DE89370400440532013000","approvedCheck":true}
```

### Sample response

```json
{
  "success": true,
  "mode": "fill",
  "fieldsFilled": 4,
  "flattened": true,
  "pdfBase64": "JVBERi0xLjQK..."
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
