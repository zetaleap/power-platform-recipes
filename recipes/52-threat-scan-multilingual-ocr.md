---
title: "Scan Uploaded Files for Malware & OCR Text in Power Automate — Multilingual, No Code"
description: "Check uploaded files against malware signatures and extract OCR text in English, Turkish or German in one step — gate external portal uploads and index scanned invoices into Dataverse, using one Zetaleap action. No code."
recipe: 52
category: Security & Compliance
duration: 1:28
publish_at: 2026-12-05T16:00:00+03:00
youtube_id: 
---

# Scan Uploaded Files for Malware & OCR Text in Power Automate — Multilingual, No Code

Check uploaded files against malware signatures and extract OCR text in English, Turkish or German in one step — gate external portal uploads and index scanned invoices into Dataverse, using one Zetaleap action. No code.

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Threat Scan & Multilingual OCR action and map the inputs
- Wire the button, Clean Verdict badge & OCR Text formulas in Power Apps
- Verify file safety & extract invoice OCR text

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapScanAndOcr` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `FileName` | Text |
| `FileBase64` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap multilingual ocr** and pick **Scan Uploaded File for Threats and Extract Multilingual OCR**. Map the fields:

| Field | Value |
|---|---|
| Operation Mode | scan_and_ocr |
| Uploaded File Name | `FileName` (dynamic content) |
| File Base64 ContentBytes * | `FileBase64` (dynamic content) |

Optional (advanced parameters): **OCR Language** = `eng+tur`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Scan_Uploaded_File_for_Threats_and_Extract_Multilingual_OCR')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapScanAndOcr`), then set these properties:

**btnScanOcr.OnSelect**

```powerapps
Set(varOcr, ParseJSON(ZetaleapScanAndOcr.Run(txtFile.Text, varFileB64).result))
```

**lblThreatStatus.Text**

```powerapps
If(Boolean(varOcr.clean), "Clean · " & Text(varOcr.ocrConfidence) & "% OCR", "Quarantined")
```

**txtOcrResult.Text**

```powerapps
Text(varOcr.ocrText)
```

### 5. Run it

Sample input used in the video:

`FileName`

```text
scanned-invoice-2026-991.png
```

### Sample response

```json
{
  "success": true,
  "clean": true,
  "threatsFound": 0,
  "ocrConfidence": 98.4,
  "ocrText": "INVOICE #2026-991\nVendor: Northwind Industrial GmbH..."
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
