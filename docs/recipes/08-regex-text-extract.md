---
title: "Use RegEx in Power Apps — Extract Invoice Numbers from Any Text, No Code"
description: "Power Automate has no built-in regular expressions — now it does. Match, extract or replace text with any RegEx pattern inside Power Apps, using one Zetaleap action in Power Automate. No split/substring formulas, no Office Scripts, no code."
recipe: 8
publish_at: 2026-11-26T18:00:00+03:00
youtube_id: -gVpsz9KlZo
---

# Use RegEx in Power Apps — Extract Invoice Numbers from Any Text, No Code

Power Automate has no built-in regular expressions — now it does. Match, extract or replace text with any RegEx pattern inside Power Apps, using one Zetaleap action in Power Automate. No split/substring formulas, no Office Scripts, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/-gVpsz9KlZo" title="Use RegEx in Power Apps — Extract Invoice Numbers from Any Text, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with two text inputs: source text and pattern
- Add the Zetaleap RegEx action (match, extract or replace) and map the inputs
- Return the JSON result to Power Apps with Respond to a Power App or flow
- Extract every invoice number from a payment note with one pattern

## Chapters

- [00:00](https://www.youtube.com/watch?v=-gVpsz9KlZo&t=0s) Intro
- [00:10](https://www.youtube.com/watch?v=-gVpsz9KlZo&t=10s) Create the flow & add the Zetaleap RegEx action
- [00:30](https://www.youtube.com/watch?v=-gVpsz9KlZo&t=30s) Return the JSON result and save
- [00:43](https://www.youtube.com/watch?v=-gVpsz9KlZo&t=43s) Call the flow from Power Apps
- [00:53](https://www.youtube.com/watch?v=-gVpsz9KlZo&t=53s) Run it — extract invoice IDs with RegEx
- [01:03](https://www.youtube.com/watch?v=-gVpsz9KlZo&t=63s) Verify the flow run output in Power Automate

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with two inputs

Start an instant cloud flow with the Power Apps V2 trigger, and add two text inputs: Source Text and Pattern.

### 2. Add & map the Zetaleap RegEx action

Search for Zetaleap regular, pick Match Extract or Replace Text with Regular Expressions, and map Source Text and Pattern.

### 3. Return the JSON result and save

Add Respond to a Power App or flow, create a text output named result, click See more to pick the Zetaleap Body, and save.

### 4. Call the flow from Power Apps

Add the flow to Power Apps and call it from the Extract button, passing the source text and RegEx pattern.

### 5. Run it — extract invoice IDs with RegEx

Load a payment batch note and run the invoice pattern. Zetaleap instantly extracts all three invoice numbers with zero complex formulas.

### 6. Verify the flow run output in Power Automate

Back in Power Automate, the run output confirms status 200, match count three, the first match, and the full matches array.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varRegex, ParseJSON(ZetaleapRegexExtract.Run(
    txtSource.Text,
    txtPattern.Text
).result))
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
