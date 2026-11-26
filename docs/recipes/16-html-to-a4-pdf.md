---
title: "Convert HTML to PDF in Power Automate & Power Apps — A4 Invoice PDF, No Code"
description: "Render any HTML and CSS template — invoices, quotes, certificates — into a print-ready A4 or Letter PDF, preview it in Power Apps and attach it to Outlook emails as Base64, using one Zetaleap action in Power Automate. No Word templates, no OneDrive conversion tricks, no code."
recipe: 16
publish_at: 2026-11-28T14:00:00+03:00
youtube_id: a12193gHR-E
---

# Convert HTML to PDF in Power Automate & Power Apps — A4 Invoice PDF, No Code

Render any HTML and CSS template — invoices, quotes, certificates — into a print-ready A4 or Letter PDF, preview it in Power Apps and attach it to Outlook emails as Base64, using one Zetaleap action in Power Automate. No Word templates, no OneDrive conversion tricks, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/a12193gHR-E" title="Convert HTML to PDF in Power Automate &amp; Power Apps — A4 Invoice PDF, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with one HTML content input
- Add the Zetaleap HTML to PDF action — paper format, orientation, margin
- Return the PDF Base64 and data URI to Power Apps
- Preview an A4 invoice PDF in the PDF viewer and attach it to Outlook

## Chapters

- [00:00](https://www.youtube.com/watch?v=a12193gHR-E&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=a12193gHR-E&t=13s) Create the flow & add the Zetaleap HTML to PDF action
- [00:32](https://www.youtube.com/watch?v=a12193gHR-E&t=32s) Return the PDF Base64 & data URI and save
- [00:44](https://www.youtube.com/watch?v=a12193gHR-E&t=44s) Wire the Power Fx formulas in Power Apps
- [01:00](https://www.youtube.com/watch?v=a12193gHR-E&t=60s) Run it — render an A4 invoice PDF
- [01:13](https://www.youtube.com/watch?v=a12193gHR-E&t=73s) Verify the Zetaleap output & Respond payload
- [01:28](https://www.youtube.com/watch?v=a12193gHR-E&t=88s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with HtmlContent input

Start an instant cloud flow with the Power Apps V2 trigger, and add one text input called HTML Content.

### 2. Add & map Zetaleap HTML to Print-Ready PDF action

Search for Zetaleap HTML PDF, pick Convert HTML and CSS into Print-Ready A4 or Letter PDF, and map HTML Content.

### 3. Return the PDF Base64 & Data URI payload and save

Add Respond to a Power App or flow, create a text output named result, map the Zetaleap Body containing p-d-f Base64 and data URI, and save.

### 4. Wire Generate button, PDF Viewer & Size label formulas

In Power Apps, wire Generate PDF to parse the response into var PDF. Then bind the PDF Viewer Document property to Text of var PDF dot data URI, and the file size badge to var PDF dot byteSize.

### 5. Run it — render an A4 Invoice PDF live in one click

Load an invoice HTML template and click Render A4 PDF. Zetaleap returns a print-ready A4 PDF preview, page count, byte size, and Base64 ready for Outlook email attachments.

### 6. Verify Zetaleap output & Respond payload in Run details

In Power Automate Run details, inspect both steps: Zetaleap returns status 200 with pageCount, byteSize, and pdfBase64, and Respond confirms the exact JSON returned to Power Apps.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varPdf, ParseJSON(ZetaleapHtmlToPdf.Run(txtHtml.Text).result))
```

**Document**

```powerapps
Text(varPdf.dataUri)
```

**Text**

```powerapps
"A4 · " & Text(varPdf.pageCount) & " page · " & Round(Value(varPdf.byteSize)/1024, 1) & " KB"
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
