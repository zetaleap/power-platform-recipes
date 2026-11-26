---
title: "Parse CSV to Typed JSON in Power Apps — Semicolon CSV & Auto Types, No Code"
description: "Turn raw CSV text — comma, semicolon, tab or pipe — into a typed JSON array with numbers and booleans already converted, right inside Power Apps, using one Zetaleap action in Power Automate. No split() loops, no Select actions, no code."
recipe: 9
publish_at: 2026-11-27T10:00:00+03:00
youtube_id: RFNK8zYfLMQ
---

# Parse CSV to Typed JSON in Power Apps — Semicolon CSV & Auto Types, No Code

Turn raw CSV text — comma, semicolon, tab or pipe — into a typed JSON array with numbers and booleans already converted, right inside Power Apps, using one Zetaleap action in Power Automate. No split() loops, no Select actions, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/RFNK8zYfLMQ" title="Parse CSV to Typed JSON in Power Apps — Semicolon CSV &amp; Auto Types, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with one CSV text input
- Add the Zetaleap CSV parser: delimiter auto-detect, normalized headers, auto types
- Return the JSON result to Power Apps and show it as a table
- Parse a European semicolon CSV with decimals and true/false in one click

## Chapters

- [00:00](https://www.youtube.com/watch?v=RFNK8zYfLMQ&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=RFNK8zYfLMQ&t=12s) Create the flow & add the Zetaleap CSV parser action
- [00:33](https://www.youtube.com/watch?v=RFNK8zYfLMQ&t=33s) Return the JSON result and save
- [00:46](https://www.youtube.com/watch?v=RFNK8zYfLMQ&t=46s) Call the flow from Power Apps
- [00:56](https://www.youtube.com/watch?v=RFNK8zYfLMQ&t=56s) Run it — parse a semicolon CSV in one click
- [01:06](https://www.youtube.com/watch?v=RFNK8zYfLMQ&t=66s) Verify the flow run output in Power Automate

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with one Text input

Start an instant cloud flow with the Power Apps V2 trigger, and add one text input called CSV Text.

### 2. Add & map the Zetaleap CSV parser action

Search for Zetaleap CSV, pick Parse Delimited CSV Text into Typed JSON Array, and map CSV Text. Delimiter auto-detect and type casting are enabled by default.

### 3. Return the JSON result and save

Add Respond to a Power App or flow, create a text output named result, click See more to pick the Zetaleap Body, and save.

### 4. Call the flow from Power Apps

Add the flow to Power Apps and call it from the Parse button, passing the raw CSV text.

### 5. Run it — parse European semicolon CSV in one click

Load a European semicolon-delimited CSV. Zetaleap detects the semicolon, normalizes headers, and converts numbers and booleans automatically.

### 6. Verify the flow run output in Power Automate

Back in Power Automate, the run confirms status 200, detected delimiter semicolon, and two strongly typed JSON rows.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varCsv, ParseJSON(ZetaleapCsvToJson.Run(
    txtCsv.Text
).result))
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
