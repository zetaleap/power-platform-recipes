---
title: "Fuzzy Match Vendor Names & Remove Duplicates in Power Automate — No Code"
description: "Match a misspelled supplier name to your ERP vendor master with a similarity score, or deduplicate JSON records, with legal suffixes like GmbH, BV and Ltd normalized, using one Zetaleap action. No code."
recipe: 33
category: Operations
duration: 1:25
publish_at: 2026-12-01T18:00:00+03:00
youtube_id: aj_Nblmo39E
---

# Fuzzy Match Vendor Names & Remove Duplicates in Power Automate — No Code

Match a misspelled supplier name to your ERP vendor master with a similarity score, or deduplicate JSON records, with legal suffixes like GmbH, BV and Ltd normalized, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/aj_Nblmo39E/maxresdefault.jpg)](https://www.youtube.com/watch?v=aj_Nblmo39E)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/33-fuzzy-match-deduplicator/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with VendorQuery input
- Add the Zetaleap Fuzzy Match & Deduplicator action and map the inputs
- Wire the button, Best Match & Score Badge formulas in Power Apps
- Match a misspelled supplier to the ERP master

## Chapters

- [00:00](https://www.youtube.com/watch?v=aj_Nblmo39E&t=0s) Intro
- [00:11](https://www.youtube.com/watch?v=aj_Nblmo39E&t=11s) Create the flow & add Zetaleap Fuzzy Match & Deduplicator action
- [00:26](https://www.youtube.com/watch?v=aj_Nblmo39E&t=26s) Return match results via fx expression and save
- [00:39](https://www.youtube.com/watch?v=aj_Nblmo39E&t=39s) Wire button, Best Match & Score Badge formulas
- [00:52](https://www.youtube.com/watch?v=aj_Nblmo39E&t=52s) Run it — match a misspelled supplier to the ERP master
- [01:04](https://www.youtube.com/watch?v=aj_Nblmo39E&t=64s) Verify Zetaleap output & Respond payload in Run details
- [01:14](https://www.youtube.com/watch?v=aj_Nblmo39E&t=74s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapFuzzyMatch` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `VendorQuery` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap fuzzy match** and pick **Fuzzy Match Vendor Names or Deduplicate JSON Records**. Map the fields:

| Field | Value |
|---|---|
| Operation Mode | match |
| Target Vendor or Customer Name | `VendorQuery` (dynamic content) |

Optional (advanced parameters): **Similarity Threshold / Strip Legal Suffixes** = `0.78 · True (GmbH, LLC, Ltd)`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Fuzzy_Match_Vendor_Names_or_Deduplicate_JSON_Records')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapFuzzyMatch`), then set these properties:

**btnFuzzyMatch.OnSelect**

```powerapps
Set(varFuz, ParseJSON(ZetaleapFuzzyMatch.Run(txtVendor.Text).result))
```

**lblBestMatch.Text**

```powerapps
Text(varFuz.data.bestMatch.label)
```

**lblMatchScore.Text**

```powerapps
Text(varFuz.data.bestMatch.score) & "% " & Text(varFuz.data.bestMatch.confidence)
```

### 5. Run it

Sample input used in the video:

`VendorQuery`

```text
Northwnd Logistics G.m.b.H.
```

### Sample response

```json
{
  "success": true,
  "data": {
    "mode": "match",
    "matchedCount": 1,
    "bestMatch": {"matched": true, "score": 94.2, "confidence": "high", "label": "Northwind Logistics GmbH"}
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
