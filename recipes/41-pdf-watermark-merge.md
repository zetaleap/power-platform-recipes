---
title: "Watermark & Merge PDFs in Power Automate — Page Numbers & Page Extract, No Code"
description: "Merge PDF files, stamp a diagonal CONFIDENTIAL watermark and page numbers, or extract page ranges in one action — no third-party PDF desktop tools, using one Zetaleap action. No code."
recipe: 41
category: Documents & PDF
duration: 1:29
publish_at: 2026-12-03T14:00:00+03:00
youtube_id: y94OZpi-YT8
---

# Watermark & Merge PDFs in Power Automate — Page Numbers & Page Extract, No Code

Merge PDF files, stamp a diagonal CONFIDENTIAL watermark and page numbers, or extract page ranges in one action — no third-party PDF desktop tools, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/y94OZpi-YT8/maxresdefault.jpg)](https://www.youtube.com/watch?v=y94OZpi-YT8)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/41-pdf-watermark-merge/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap PDF Watermark & Merge action and map the inputs
- Wire the button, PDF Viewer & Page Count formulas in Power Apps
- Stamp a diagonal watermark & page numbers

## Chapters

- [00:00](https://www.youtube.com/watch?v=y94OZpi-YT8&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=y94OZpi-YT8&t=13s) Create the flow & add Zetaleap PDF Watermark & Merge action
- [00:31](https://www.youtube.com/watch?v=y94OZpi-YT8&t=31s) Return the watermarked PDF JSON and save
- [00:42](https://www.youtube.com/watch?v=y94OZpi-YT8&t=42s) Wire button, PDF Viewer & Page Count formulas
- [00:55](https://www.youtube.com/watch?v=y94OZpi-YT8&t=55s) Run it — stamp a diagonal watermark & page numbers
- [01:06](https://www.youtube.com/watch?v=y94OZpi-YT8&t=66s) Verify Zetaleap output & Respond payload in Run details
- [01:18](https://www.youtube.com/watch?v=y94OZpi-YT8&t=78s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapPdfTools` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `PdfBase64` | Text |
| `WatermarkText` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap diagonal watermark** and pick **Merge PDF Files Apply Diagonal Watermark or Extract Pages**. Map the fields:

| Field | Value |
|---|---|
| PDF Operation * | watermark |
| Source PDF Base64 | `PdfBase64` (dynamic content) |
| Diagonal Watermark Text | `WatermarkText` (dynamic content) |

Optional (advanced parameters): **Add Footer Page Numbers** = `Yes`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

the Zetaleap action's **Body** (dynamic content).

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapPdfTools`), then set these properties:

**btnWatermarkPdf.OnSelect**

```powerapps
Set(varPdf, ParseJSON(ZetaleapPdfTools.Run(varSourcePdf, txtWatermark.Text).result))
```

**pdfPreview.Document**

```powerapps
"data:application/pdf;base64," & Text(varPdf.pdfBase64)
```

**lblPageCount.Text**

```powerapps
Text(varPdf.pageCount) & " Pages · Watermarked"
```

### 5. Run it

Sample input used in the video:

`PdfBase64`

```text
Q4-Board-Financial-Deck.pdf (4 pages)
```

`WatermarkText`

```text
CONFIDENTIAL · BOARD REVIEW
```

### Sample response

```json
{
  "success": true,
  "pageCount": 4,
  "byteSize": 48210,
  "pdfBase64": "JVBERi0xLjQKJeLjz9MKMyAwIG9iago..."
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
