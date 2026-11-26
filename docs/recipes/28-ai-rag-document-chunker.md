---
title: "Chunk Documents for RAG in Power Automate — Heading-Aware AI Chunks & Tokens, No Code"
description: "Split long text or Markdown into heading-aware, token-bounded chunks for RAG — with overlap and token counts — ready for Azure AI Search, Dataverse vectors or Copilot Studio knowledge, using one Zetaleap action. No code."
recipe: 28
publish_at: 2026-11-30T18:00:00+03:00
youtube_id: G7qh0mOgRm4
---

# Chunk Documents for RAG in Power Automate — Heading-Aware AI Chunks & Tokens, No Code

Split long text or Markdown into heading-aware, token-bounded chunks for RAG — with overlap and token counts — ready for Azure AI Search, Dataverse vectors or Copilot Studio knowledge, using one Zetaleap action. No code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/G7qh0mOgRm4" title="Chunk Documents for RAG in Power Automate — Heading-Aware AI Chunks &amp; Tokens, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with DocText input
- Add the Zetaleap Heading-Aware RAG Chunker action and map the inputs
- Wire the button, Chunks Gallery & Token Count formulas in Power Apps
- Split a security policy into 3 RAG chunks

## Chapters

- [00:00](https://www.youtube.com/watch?v=G7qh0mOgRm4&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=G7qh0mOgRm4&t=12s) Create the flow & add Zetaleap Heading-Aware RAG Chunker action
- [00:28](https://www.youtube.com/watch?v=G7qh0mOgRm4&t=28s) Return the chunks JSON via fx expression and save
- [00:40](https://www.youtube.com/watch?v=G7qh0mOgRm4&t=40s) Wire button, Chunks Gallery & Token Count formulas
- [00:53](https://www.youtube.com/watch?v=G7qh0mOgRm4&t=53s) Run it — split a security policy into 3 RAG chunks
- [01:03](https://www.youtube.com/watch?v=G7qh0mOgRm4&t=63s) Verify Zetaleap output & Respond payload in Run details
- [01:14](https://www.youtube.com/watch?v=G7qh0mOgRm4&t=74s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapRagChunker` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `DocText` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap rag chunks** and pick **Split Long Text or Markdown into Heading-Aware RAG Chunks**. Map the fields:

| Field | Value |
|---|---|
| Document Text or Markdown * | `DocText` (dynamic content) |

Optional (advanced parameters): **Max Tokens Per Chunk** = `220`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Split_Long_Text_or_Markdown_into_Heading-Aware_RAG_Chunks')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapRagChunker`), then set these properties:

**btnChunkDoc.OnSelect**

```powerapps
Set(varRag, ParseJSON(ZetaleapRagChunker.Run(txtDoc.Text).result))
```

**galRagChunks.Items**

```powerapps
Table(varRag.data.chunks)
```

**lblTotalTokens.Text**

```powerapps
Text(varRag.data.chunkCount) & " Chunks · " & Text(varRag.data.totalEstimatedTokens) & " Tokens"
```

### 5. Run it

Sample input used in the video:

`DocText`

```text
# Security Policy\nAll API tokens must rotate every 90 days and never be stored in source code.\n\n## Incident Response\nCritical security alerts must be triaged within 15 minutes and escalated to the on-call lead.\n\n## Data Retention\nAudit logs are archived for 7 years in encrypted immutable storage.
```

### Sample response

```json
{
  "success": true,
  "data": {
    "chunkCount": 3,
    "totalEstimatedTokens": 79,
    "chunks": [{"index":1,"sectionHeading":"Security Policy","estimatedTokens":25},{"index":2,"sectionHeading":"Incident Response","estimatedTokens":31},{"index":3,"sectionHeading":"Data Retention","estimatedTokens":23}]
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
