---
title: "Extract Text, Tables & Metadata from Word DOCX in Power Automate — No Code"
description: "Extract plain text, headings, tables and author metadata from Word DOCX files — ready for AI summaries, RAG chunking, search indexing or Dataverse — using one Zetaleap action. No code."
recipe: 48
category: Documents & PDF
duration: 1:29
publish_at: 2026-12-04T18:00:00+03:00
youtube_id: 
---

# Extract Text, Tables & Metadata from Word DOCX in Power Automate — No Code

Extract plain text, headings, tables and author metadata from Word DOCX files — ready for AI summaries, RAG chunking, search indexing or Dataverse — using one Zetaleap action. No code.

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with DocxBase64 input
- Add the Zetaleap DOCX Content Extractor action and map the inputs
- Wire the button, Document Title & Word Count formulas in Power Apps
- Extract headings, tables & metadata cleanly

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapExtractDocx` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `DocxBase64` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap extract plain text** and pick **Extract Plain Text Tables and Metadata from DOCX Document**. Map the fields:

| Field | Value |
|---|---|
| Word File Base64 * | `DocxBase64` (dynamic content) |

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Extract_Plain_Text_Tables_and_Metadata_from_DOCX_Document')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapExtractDocx`), then set these properties:

**btnExtractDocx.OnSelect**

```powerapps
Set(varDoc, ParseJSON(ZetaleapExtractDocx.Run(varWordB64).result))
```

**lblDocTitle.Text**

```powerapps
Text(varDoc.data.metadata.title)
```

**lblWordStats.Text**

```powerapps
Text(varDoc.data.wordCount) & " Words · " & Text(varDoc.data.tableCount) & " Table"
```

### 5. Run it

Sample input used in the video:

`DocxBase64`

```text
Master-Cloud-Automation-Agreement.docx
```

### Sample response

```json
{
  "success": true,
  "data": {
    "wordCount": 59,
    "headingCount": 2,
    "tableCount": 1,
    "metadata": {"title": "Master Cloud Automation Service Agreement", "creator": "ZetaLeap Legal Ops (Demo)"}
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
