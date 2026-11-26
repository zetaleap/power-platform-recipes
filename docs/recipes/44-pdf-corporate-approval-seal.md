---
title: "Stamp an Approval Seal on PDFs in Power Automate — APPROVED Invoices, No Code"
description: "Stamp a corporate APPROVED seal — or your own PNG badge — with name and date onto PDF invoices and purchase orders right after an approval completes, using one Zetaleap action. No code."
recipe: 44
category: Documents & PDF
duration: 1:29
publish_at: 2026-12-04T10:00:00+03:00
youtube_id: 
---

# Stamp an Approval Seal on PDFs in Power Automate — APPROVED Invoices, No Code

Stamp a corporate APPROVED seal — or your own PNG badge — with name and date onto PDF invoices and purchase orders right after an approval completes, using one Zetaleap action. No code.

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Corporate Approval Seal action and map the inputs
- Wire the button, PDF Viewer & Pages Stamped formulas in Power Apps
- Stamp a green APPROVED Finance Ops seal

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapPdfSeal` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `PdfBase64` | Text |
| `SealLabel` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap approval seal** and pick **Stamp Corporate Approval Seal or PNG Badge onto PDF Pages**. Map the fields:

| Field | Value |
|---|---|
| Source PDF Base64 * | `PdfBase64` (dynamic content) |
| Seal Stamp Text | `SealLabel` (dynamic content) |

Optional (advanced parameters): **Placement Corner** = `bottom-right`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Stamp_Corporate_Approval_Seal_or_PNG_Badge_onto_PDF_Pages')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapPdfSeal`), then set these properties:

**btnStampSeal.OnSelect**

```powerapps
Set(varSeal, ParseJSON(ZetaleapPdfSeal.Run(varInvoicePdf, txtSealText.Text).result))
```

**pdfStamped.Document**

```powerapps
"data:application/pdf;base64," & Text(varSeal.pdfBase64)
```

**lblStampStatus.Text**

```powerapps
"Seal Stamped · " & Text(varSeal.pagesStamped) & " Pages"
```

### 5. Run it

Sample input used in the video:

`PdfBase64`

```text
PO-2026-4812-Northwind.pdf
```

`SealLabel`

```text
APPROVED · FINANCE OPS · 2026-11-23
```

### Sample response

```json
{
  "success": true,
  "pagesStamped": 2,
  "position": "bottom-right",
  "pdfBase64": "JVBERi0xLjQK..."
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
