---
title: "Generate PowerPoint Decks from Data in Power Automate — PPTX & PDF, No Code"
description: "Fill PowerPoint slide placeholders from CRM or Power Apps data and export a personalized deck as PPTX or PDF — QBRs, proposals, client reports — using one Zetaleap action. No code."
recipe: 55
category: Documents & PDF
duration: 1:31
publish_at: 2026-12-06T12:00:00+03:00
youtube_id: BdsBUMCL6dI
---

# Generate PowerPoint Decks from Data in Power Automate — PPTX & PDF, No Code

Fill PowerPoint slide placeholders from CRM or Power Apps data and export a personalized deck as PPTX or PDF — QBRs, proposals, client reports — using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/BdsBUMCL6dI/maxresdefault.jpg)](https://www.youtube.com/watch?v=BdsBUMCL6dI)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/55-powerpoint-pptx-merge-to-pdf/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap PowerPoint Template Merge action and map the inputs
- Wire the button, Deck PDF Viewer & Slide Count formulas in Power Apps
- Generate a personalized 8-slide QBR deck

## Chapters

- [00:00](https://www.youtube.com/watch?v=BdsBUMCL6dI&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=BdsBUMCL6dI&t=12s) Create the flow & add Zetaleap PowerPoint Template Merge action
- [00:33](https://www.youtube.com/watch?v=BdsBUMCL6dI&t=33s) Return merged presentation JSON via fx expression
- [00:45](https://www.youtube.com/watch?v=BdsBUMCL6dI&t=45s) Wire button, Deck PDF Viewer & Slide Count formulas
- [00:58](https://www.youtube.com/watch?v=BdsBUMCL6dI&t=58s) Run it — generate a personalized 8-slide QBR deck
- [01:08](https://www.youtube.com/watch?v=BdsBUMCL6dI&t=68s) Verify Zetaleap output & Respond payload in Run details
- [01:20](https://www.youtube.com/watch?v=BdsBUMCL6dI&t=80s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapPptxMerge` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `PptxBase64` | Text |
| `SlideValuesJson` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap pptx presentation** and pick **Populate PPTX Presentation Placeholders and Export PPTX or PDF**. Map the fields:

| Field | Value |
|---|---|
| Template PPTX Base64 * | `PptxBase64` (dynamic content) |
| Slide Tag Key-Value Map * | `json(triggerBody()?['text_1'])` (expression) |

Optional (advanced parameters): **Output Format** = `pdf (direct deck export)`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Populate_PPTX_Presentation_Placeholders_and_Export_PPTX_or_PDF')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapPptxMerge`), then set these properties:

**btnMergeDeck.OnSelect**

```powerapps
Set(varDeck, ParseJSON(ZetaleapPptxMerge.Run(varDeckTpl, txtSlideJson.Text).result))
```

**pdfDeckPreview.Document**

```powerapps
"data:application/pdf;base64," & Text(varDeck.pdfBase64)
```

**lblSlideStats.Text**

```powerapps
Text(varDeck.slideCount) & " Slides · Exported PDF"
```

### 5. Run it

Sample input used in the video:

`PptxBase64`

```text
QBR-Executive-Deck-Template.pptx (8 slides)
```

`SlideValuesJson`

```text
{"clientName":"Northwind GmbH","quarter":"Q4 2026","arrValue":"EUR 420,000","slaUptime":"99.98%","accountLead":"Alex Morgan"}
```

### Sample response

```json
{
  "success": true,
  "outputFormat": "pdf",
  "slideCount": 8,
  "replacementsCount": 5,
  "pdfBase64": "JVBERi0xLjQK..."
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
