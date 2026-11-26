---
title: "Repair Broken AI JSON in Power Automate — Turn LLM Output into Valid JSON, No Code"
description: "AI models often return JSON with code fences, single quotes, unquoted keys or trailing commas — and Parse JSON fails. Repair it into strict RFC 8259 JSON with a fix log, using one Zetaleap action. No code."
recipe: 27
publish_at: 2026-11-30T16:00:00+03:00
youtube_id: Y4cCDubDtVc
---

# Repair Broken AI JSON in Power Automate — Turn LLM Output into Valid JSON, No Code

AI models often return JSON with code fences, single quotes, unquoted keys or trailing commas — and Parse JSON fails. Repair it into strict RFC 8259 JSON with a fix log, using one Zetaleap action. No code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/Y4cCDubDtVc" title="Repair Broken AI JSON in Power Automate — Turn LLM Output into Valid JSON, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with BrokenJson input
- Add the Zetaleap Repair Malformed LLM JSON action and map the inputs
- Wire the button, Clean JSON & Repair Count formulas in Power Apps
- Clean broken AI output into strict RFC 8259 JSON

## Chapters

- [00:00](https://www.youtube.com/watch?v=Y4cCDubDtVc&t=0s) Intro
- [00:11](https://www.youtube.com/watch?v=Y4cCDubDtVc&t=11s) Create the flow & add Zetaleap Repair Malformed LLM JSON action
- [00:27](https://www.youtube.com/watch?v=Y4cCDubDtVc&t=27s) Return repaired JSON via fx expression and save
- [00:40](https://www.youtube.com/watch?v=Y4cCDubDtVc&t=40s) Wire button, Clean JSON & Repair Count formulas
- [00:53](https://www.youtube.com/watch?v=Y4cCDubDtVc&t=53s) Run it — clean broken AI output into strict RFC 8259 JSON
- [01:04](https://www.youtube.com/watch?v=Y4cCDubDtVc&t=64s) Verify Zetaleap output & Respond payload in Run details
- [01:15](https://www.youtube.com/watch?v=Y4cCDubDtVc&t=75s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapRepairAiJson` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `BrokenJson` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap repair** and pick **Repair Malformed Large Language Model JSON Output**. Map the fields:

| Field | Value |
|---|---|
| Raw LLM Output Text * | `BrokenJson` (dynamic content) |

Optional (advanced parameters): **Optional Required Keys** = `["invoiceNo","total","currency"]`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Repair_Malformed_Large_Language_Model_JSON_Output')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapRepairAiJson`), then set these properties:

**btnRepair.OnSelect**

```powerapps
Set(varFix, ParseJSON(ZetaleapRepairAiJson.Run(txtRawLlm.Text).result))
```

**txtCleanJson.Text**

```powerapps
Text(varFix.data.normalizedJson)
```

**lblRepairs.Text**

```powerapps
CountRows(Table(varFix.data.repairsApplied)) & " Repairs Applied · Valid"
```

### Sample response

```json
{
  "success": true,
  "data": {
    "valid": true,
    "wasModified": true,
    "repairsApplied": ["stripped_markdown_code_fence","converted_single_quotes","quoted_unquoted_object_keys","removed_trailing_commas"],
    "parsed": {"invoiceNo":"INV-2026-441","total":14900.5,"currency":"EUR","approved":true}
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
