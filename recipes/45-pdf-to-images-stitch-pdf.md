---
title: "Convert PDF Pages to Images & Images to PDF in Power Automate — No Code"
description: "Split a PDF into page images at 150 DPI for previews and vision AI, or stitch mobile receipt photos into a single PDF, using one Zetaleap action. Show the pages in a Power Apps gallery. No code."
recipe: 45
category: Documents & PDF
duration: 1:29
publish_at: 2026-12-04T12:00:00+03:00
youtube_id: nsP9nKc0sws
---

# Convert PDF Pages to Images & Images to PDF in Power Automate — No Code

Split a PDF into page images at 150 DPI for previews and vision AI, or stitch mobile receipt photos into a single PDF, using one Zetaleap action. Show the pages in a Power Apps gallery. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/nsP9nKc0sws/maxresdefault.jpg)](https://www.youtube.com/watch?v=nsP9nKc0sws)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/45-pdf-to-images-stitch-pdf/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with PdfBase64 input
- Add the Zetaleap PDF & Images Converter action and map the inputs
- Wire the button, Page Gallery & Image Count formulas in Power Apps
- Split a 3-page report into 150 DPI PNGs

## Chapters

- [00:00](https://www.youtube.com/watch?v=nsP9nKc0sws&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=nsP9nKc0sws&t=12s) Create the flow & add Zetaleap PDF & Images Converter action
- [00:30](https://www.youtube.com/watch?v=nsP9nKc0sws&t=30s) Return rendered page images via fx expression
- [00:43](https://www.youtube.com/watch?v=nsP9nKc0sws&t=43s) Wire button, Page Gallery & Image Count formulas
- [00:56](https://www.youtube.com/watch?v=nsP9nKc0sws&t=56s) Run it — split a 3-page report into 150 DPI PNGs
- [01:07](https://www.youtube.com/watch?v=nsP9nKc0sws&t=67s) Verify Zetaleap output & Respond payload in Run details
- [01:19](https://www.youtube.com/watch?v=nsP9nKc0sws&t=79s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapPdfImages` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `PdfBase64` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap stitch images** and pick **Convert PDF Pages to Images or Stitch Images into PDF**. Map the fields:

| Field | Value |
|---|---|
| Conversion Mode | pdf_to_images |
| Source PDF Base64 | `PdfBase64` (dynamic content) |

Optional (advanced parameters): **Image Format / Render DPI** = `png · 150 DPI`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Convert_PDF_Pages_to_Images_or_Stitch_Images_into_PDF')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapPdfImages`), then set these properties:

**btnConvertPages.OnSelect**

```powerapps
Set(varImgs, ParseJSON(ZetaleapPdfImages.Run(varDeckPdf).result))
```

**galPageImages.Items**

```powerapps
Table(varImgs.pages)
```

**lblImageCount.Text**

```powerapps
CountRows(Table(varImgs.pages)) & " PNGs · 150 DPI"
```

### 5. Run it

Sample input used in the video:

`PdfBase64`

```text
Field-Inspection-Report.pdf (3 pages)
```

### Sample response

```json
{
  "success": true,
  "mode": "pdf_to_images",
  "format": "png",
  "pages": [{"page":1,"width":1240,"height":1754,"base64":"iVBORw0KGgo..."},{"page":2,...},{"page":3,...}]
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
