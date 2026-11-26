---
title: "Convert Word, Excel & PowerPoint to PDF in Power Automate — No OneDrive, No Code"
description: "Convert DOCX, XLSX or PPTX files to PDF in one action and save them to SharePoint — no OneDrive conversion limits, no premium connectors, using one Zetaleap action. No code."
recipe: 53
category: Documents & PDF
duration: 1:28
publish_at: 2026-12-05T18:00:00+03:00
youtube_id: 
---

# Convert Word, Excel & PowerPoint to PDF in Power Automate — No OneDrive, No Code

Convert DOCX, XLSX or PPTX files to PDF in one action and save them to SharePoint — no OneDrive conversion limits, no premium connectors, using one Zetaleap action. No code.

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Office to PDF Converter action and map the inputs
- Wire the button, PDF Viewer & Page Count formulas in Power Apps
- Convert a 6-page Word proposal into PDF

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapOfficeToPdf` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `FileName` | Text |
| `FileBase64` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap office to pdf** and pick **Convert DOCX XLSX or PPTX Document to PDF**. Map the fields:

| Field | Value |
|---|---|
| Source Filename * | `FileName` (dynamic content) |
| Office File Base64 ContentBytes * | `FileBase64` (dynamic content) |

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Convert_DOCX_XLSX_or_PPTX_Document_to_PDF')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapOfficeToPdf`), then set these properties:

**btnConvertPdf.OnSelect**

```powerapps
Set(varConv, ParseJSON(ZetaleapOfficeToPdf.Run(txtFileName.Text, varOfficeB64).result))
```

**pdfPreview.Document**

```powerapps
"data:application/pdf;base64," & Text(varConv.pdfBase64)
```

**lblPages.Text**

```powerapps
"PDF Ready · " & Text(varConv.pageCount) & " Pages"
```

### 5. Run it

Sample input used in the video:

`FileName`

```text
Enterprise-Service-Proposal-2026.docx
```

### Sample response

```json
{
  "success": true,
  "fileName": "Enterprise-Service-Proposal-2026.pdf",
  "pageCount": 6,
  "byteSize": 142880,
  "pdfBase64": "JVBERi0xLjQK..."
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
