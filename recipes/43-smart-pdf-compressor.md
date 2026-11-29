---
title: "Compress Large PDFs in Power Automate — Shrink 7 MB Scans to Under 2 MB, No Code"
description: "Shrink oversized scanned PDFs with screen, ebook or prepress presets — 7.1 MB down to 1.8 MB — so they fit email limits and save SharePoint storage, using one Zetaleap action. No code."
recipe: 43
category: Documents & PDF
duration: 1:27
publish_at: 2026-12-03T18:00:00+03:00
youtube_id: 0cSE2Dj4X2I
---

# Compress Large PDFs in Power Automate — Shrink 7 MB Scans to Under 2 MB, No Code

Shrink oversized scanned PDFs with screen, ebook or prepress presets — 7.1 MB down to 1.8 MB — so they fit email limits and save SharePoint storage, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/0cSE2Dj4X2I/maxresdefault.jpg)](https://www.youtube.com/watch?v=0cSE2Dj4X2I)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/43-smart-pdf-compressor/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with PdfBase64 input
- Add the Zetaleap Smart PDF Compressor action and map the inputs
- Wire the button, Savings Percentage & Final Size formulas in Power Apps
- Shrink a 7.1 MB scanned PDF down to 1.8 MB

## Chapters

- [00:00](https://www.youtube.com/watch?v=0cSE2Dj4X2I&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=0cSE2Dj4X2I&t=13s) Create the flow & add Zetaleap Smart PDF Compressor action
- [00:31](https://www.youtube.com/watch?v=0cSE2Dj4X2I&t=31s) Return compressed PDF JSON via fx expression and save
- [00:43](https://www.youtube.com/watch?v=0cSE2Dj4X2I&t=43s) Wire button, Savings Percentage & Final Size formulas
- [00:56](https://www.youtube.com/watch?v=0cSE2Dj4X2I&t=56s) Run it — shrink a 7.1 MB scanned PDF down to 1.8 MB & verify the Respond payload
- [01:16](https://www.youtube.com/watch?v=0cSE2Dj4X2I&t=76s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapCompressPdf` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `PdfBase64` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap compress pdf** and pick **Compress Oversized PDF Document Using Preset Profile**. Map the fields:

| Field | Value |
|---|---|
| Oversized PDF Base64 * | `PdfBase64` (dynamic content) |

Optional (advanced parameters): **Compression Profile** = `ebook (balanced 150 DPI)`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Compress_Oversized_PDF_Document_Using_Preset_Profile')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapCompressPdf`), then set these properties:

**btnCompress.OnSelect**

```powerapps
Set(varCmp, ParseJSON(ZetaleapCompressPdf.Run(varLargePdf).result))
```

**lblSavingsPct.Text**

```powerapps
Text(varCmp.savingsPercent) & "% Smaller"
```

**lblFinalSize.Text**

```powerapps
Round(Value(varCmp.compressedBytes)/1048576, 2) & " MB"
```

### 5. Run it

Sample input used in the video:

`PdfBase64`

```text
Scanned-Supplier-Dossier-2026.pdf (7.10 MB)
```

### Sample response

```json
{
  "success": true,
  "profile": "ebook",
  "originalBytes": 7444889,
  "compressedBytes": 1908409,
  "savingsPercent": 74.4
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
