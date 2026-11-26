---
title: "Redact Emails, IBANs, Card & Phone Numbers in Power Apps — Mask PII, No Code"
description: "Mask emails, IBANs, payment card and phone numbers in any text before it leaves your system — CRM notes, tickets, logs or AI prompts — right inside Power Apps, using one Zetaleap action in Power Automate. No regex to write, no code to maintain."
recipe: 7
publish_at: 2026-11-26T16:00:00+03:00
youtube_id: WQpaRmdTNbs
---

# Redact Emails, IBANs, Card & Phone Numbers in Power Apps — Mask PII, No Code

Mask emails, IBANs, payment card and phone numbers in any text before it leaves your system — CRM notes, tickets, logs or AI prompts — right inside Power Apps, using one Zetaleap action in Power Automate. No regex to write, no code to maintain.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/WQpaRmdTNbs" title="Redact Emails, IBANs, Card &amp; Phone Numbers in Power Apps — Mask PII, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with the Power Apps (V2) trigger and one text input
- Add the Zetaleap PII redaction action and return its JSON to Power Apps
- Call the flow from a button and read the result with ParseJSON
- Mask emails, IBANs, cards and phones in a CRM note — and see what was detected

## Chapters

- [00:00](https://www.youtube.com/watch?v=WQpaRmdTNbs&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=WQpaRmdTNbs&t=12s) Create the flow & add the Zetaleap PII redaction action
- [00:30](https://www.youtube.com/watch?v=WQpaRmdTNbs&t=30s) Return the redacted JSON and save
- [00:43](https://www.youtube.com/watch?v=WQpaRmdTNbs&t=43s) Call the flow from Power Apps
- [00:53](https://www.youtube.com/watch?v=WQpaRmdTNbs&t=53s) Run it — mask emails, IBANs, cards & phones
- [01:04](https://www.youtube.com/watch?v=WQpaRmdTNbs&t=64s) Verify the flow run output in Power Automate
- [01:14](https://www.youtube.com/watch?v=WQpaRmdTNbs&t=74s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with one Text input

Start an instant cloud flow with the Power Apps V2 trigger, and add one text input called Input Text.

### 2. Add & map the Zetaleap PII redaction action

Search for redact, pick Zetaleap's Redact Emails, I-Bans, Payment Cards and Phones in Text, and map Input Text.

### 3. Return the redacted JSON and save

Add Respond to a Power App or flow, create a text output named result set to the Zetaleap Body, and save.

### 4. Call the flow from Power Apps

Add the flow to Power Apps and call it from the Redact button, passing the input text and parsing the JSON response.

### 5. Run it — mask emails, IBANs, cards & phones

Load a CRM call note with an email, phone number, card, and I-Ban. One click redacts all four items, ready to share or send to AI.

### 6. Verify the flow run output in Power Automate

In Power Automate, the run history confirms status 200, the masked text, count four, and all four detected categories.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varPii, ParseJSON(ZetaleapRedactPii.Run(
    txtInput.Text
).result))
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
