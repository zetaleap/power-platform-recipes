---
title: "Extract Text, Tables & Metadata from Word DOCX in Power Automate — No Code"
description: "Extract plain text, headings, tables and author metadata from Word DOCX files — ready for AI summaries, RAG chunking, search indexing or Dataverse — using one Zetaleap action. No code."
recipe: 48
category: Documents & PDF
duration: 1:29
publish_at: 2026-12-04T18:00:00+03:00
youtube_id: 5rAEx3s_jRo
---

# Extract Text, Tables & Metadata from Word DOCX in Power Automate — No Code

Extract plain text, headings, tables and author metadata from Word DOCX files — ready for AI summaries, RAG chunking, search indexing or Dataverse — using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/5rAEx3s_jRo/maxresdefault.jpg)](https://www.youtube.com/watch?v=5rAEx3s_jRo)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/48-extract-word-docx-content/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with DocxBase64 input
- Add the Zetaleap DOCX Content Extractor action and map the inputs
- Wire the button, Document Title & Word Count formulas in Power Apps
- Extract headings, tables & metadata cleanly

## Chapters

- [00:00](https://www.youtube.com/watch?v=5rAEx3s_jRo&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=5rAEx3s_jRo&t=12s) Create the flow & add Zetaleap DOCX Content Extractor action
- [00:30](https://www.youtube.com/watch?v=5rAEx3s_jRo&t=30s) Return extracted DOCX JSON via fx expression and save
- [00:43](https://www.youtube.com/watch?v=5rAEx3s_jRo&t=43s) Wire button, Document Title & Word Count formulas
- [00:56](https://www.youtube.com/watch?v=5rAEx3s_jRo&t=56s) Run it — extract headings, tables & metadata cleanly
- [01:07](https://www.youtube.com/watch?v=5rAEx3s_jRo&t=67s) Verify Zetaleap output & Respond payload in Run details
- [01:18](https://www.youtube.com/watch?v=5rAEx3s_jRo&t=78s) Need help or a custom solution?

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
