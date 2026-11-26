---
title: "Fix Parse JSON Null Errors in Power Automate — Generate a Null-Safe Schema, No Code"
description: "Stop \"Invalid type. Expected String but got Null\" errors: paste a sample payload and get a null-safe JSON schema for the Parse JSON action, with nullable types inferred for every property. One Zetaleap action, no code."
recipe: 24
publish_at: 2026-11-30T10:00:00+03:00
youtube_id: FDyVxSbDUgo
---

# Fix Parse JSON Null Errors in Power Automate — Generate a Null-Safe Schema, No Code

Stop "Invalid type. Expected String but got Null" errors: paste a sample payload and get a null-safe JSON schema for the Parse JSON action, with nullable types inferred for every property. One Zetaleap action, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/FDyVxSbDUgo" title="Fix Parse JSON Null Errors in Power Automate — Generate a Null-Safe Schema, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with SampleJson input
- Add the Zetaleap Null-Safe JSON Schema action and map the inputs
- Wire the button, Schema viewer & Root Type formulas in Power Apps
- Infer a null-safe schema with nullable types

## Chapters

- [00:00](https://www.youtube.com/watch?v=FDyVxSbDUgo&t=0s) Intro
- [00:11](https://www.youtube.com/watch?v=FDyVxSbDUgo&t=11s) Create the flow & add Zetaleap Null-Safe JSON Schema action
- [00:28](https://www.youtube.com/watch?v=FDyVxSbDUgo&t=28s) Return the generated schema JSON and save
- [00:39](https://www.youtube.com/watch?v=FDyVxSbDUgo&t=39s) Wire button, Schema viewer & Root Type formulas
- [00:52](https://www.youtube.com/watch?v=FDyVxSbDUgo&t=52s) Run it — infer a null-safe schema with nullable types & verify the Respond payload
- [01:11](https://www.youtube.com/watch?v=FDyVxSbDUgo&t=71s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapJsonSchema` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `SampleJson` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap json schema** and pick **Generate Null-Safe JSON Schema from Sample Payload**. Map the fields:

| Field | Value |
|---|---|
| Sample JSON Object * | `json(triggerBody()?['text'])` (expression) |

Optional (advanced parameters): **Allow Null Values** = `Yes`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

the Zetaleap action's **Body** (dynamic content).

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapJsonSchema`), then set these properties:

**btnGenSchema.OnSelect**

```powerapps
Set(varSch, ParseJSON(ZetaleapJsonSchema.Run(txtSampleJson.Text).result))
```

**txtSchemaOut.Text**

```powerapps
Text(varSch.schemaString)
```

**lblRootType.Text**

```powerapps
"Null-Safe · " & Text(varSch.rootType)
```

### 5. Run it

Sample input used in the video:

`SampleJson`

```text
{\n  "orderId": "ORD-9041",\n  "customer": "Northwind GmbH",\n  "total": 18500,\n  "notes": null,\n  "approved": true\n}
```

### Sample response

```json
{
  "success": true,
  "nullSafe": true,
  "rootType": "object",
  "schemaString": "{\n  \"type\": \"object\",\n  \"properties\": { \"orderId\": { \"type\": [\"string\", \"null\"] } ... }\n}"
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
