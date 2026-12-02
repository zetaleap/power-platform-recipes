---
title: "Convert Word, Excel & PowerPoint to PDF in Power Automate — No OneDrive, No Code"
description: "Convert DOCX, XLSX or PPTX files to PDF in one action and save them to SharePoint — no OneDrive conversion limits, no premium connectors, using one Zetaleap action. No code."
recipe: 53
category: Documents & PDF
duration: 1:28
publish_at: 2026-12-05T18:00:00+03:00
youtube_id: MTgw35GEvsg
---

# Convert Word, Excel & PowerPoint to PDF in Power Automate — No OneDrive, No Code

Convert DOCX, XLSX or PPTX files to PDF in one action and save them to SharePoint — no OneDrive conversion limits, no premium connectors, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/MTgw35GEvsg/maxresdefault.jpg)](https://www.youtube.com/watch?v=MTgw35GEvsg)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/53-office-docx-xlsx-pptx-to-pdf/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Office to PDF Converter action and map the inputs
- Wire the button, PDF Viewer & Page Count formulas in Power Apps
- Convert a 6-page Word proposal into PDF

## Chapters

- [00:00](https://www.youtube.com/watch?v=MTgw35GEvsg&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=MTgw35GEvsg&t=13s) Create the flow & add Zetaleap Office to PDF Converter action
- [00:31](https://www.youtube.com/watch?v=MTgw35GEvsg&t=31s) Return converted PDF JSON via fx expression and save
- [00:43](https://www.youtube.com/watch?v=MTgw35GEvsg&t=43s) Wire button, PDF Viewer & Page Count formulas
- [00:56](https://www.youtube.com/watch?v=MTgw35GEvsg&t=56s) Run it — convert a 6-page Word proposal into PDF & verify the Respond payload
- [01:17](https://www.youtube.com/watch?v=MTgw35GEvsg&t=77s) Need help or a custom solution?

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
