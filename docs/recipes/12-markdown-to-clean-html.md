---
title: "Convert Markdown to Clean HTML in Power Apps — Outlook-Ready Emails, No Code"
description: "Turn Markdown — from Copilot/AI output, release notes or meeting summaries — into sanitized, XSS-safe HTML that is ready for Outlook emails and Power Apps HTML text, using one Zetaleap action in Power Automate. No string-replace chains, no code."
recipe: 12
publish_at: 2026-11-27T16:00:00+03:00
youtube_id: IxnwxRy_30M
---

# Convert Markdown to Clean HTML in Power Apps — Outlook-Ready Emails, No Code

Turn Markdown — from Copilot/AI output, release notes or meeting summaries — into sanitized, XSS-safe HTML that is ready for Outlook emails and Power Apps HTML text, using one Zetaleap action in Power Automate. No string-replace chains, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/IxnwxRy_30M" title="Convert Markdown to Clean HTML in Power Apps — Outlook-Ready Emails, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with one Markdown text input
- Add the Zetaleap Markdown ⇄ HTML converter and map the input
- Return the sanitized HTML to Power Apps
- Render release notes as clean, Outlook-ready HTML in one click

## Chapters

- [00:00](https://www.youtube.com/watch?v=IxnwxRy_30M&t=0s) Intro
- [00:11](https://www.youtube.com/watch?v=IxnwxRy_30M&t=11s) Create the flow & add the Zetaleap Markdown converter action
- [00:32](https://www.youtube.com/watch?v=IxnwxRy_30M&t=32s) Return the sanitized HTML and save
- [00:44](https://www.youtube.com/watch?v=IxnwxRy_30M&t=44s) Call the flow from Power Apps & run it
- [01:04](https://www.youtube.com/watch?v=IxnwxRy_30M&t=64s) Verify the flow run output in Power Automate

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with one Text input

Start an instant cloud flow with the Power Apps V2 trigger, and add one text input called Markdown Text.

### 2. Add & map the Zetaleap Markdown converter action

Search for Zetaleap markdown, pick Convert Markdown to Sanitized HTML or HTML to Markdown, and map Markdown Text. Mode defaults to Markdown to HTML.

### 3. Return the sanitized HTML payload and save

Add Respond to a Power App or flow, create a text output named result, map the Zetaleap Body, and save.

### 4. Call the flow from Power Apps

Add the flow to Power Apps and wire it to the Convert button, passing the Markdown text box.

### 5. Run it — render clean Outlook-ready HTML live

Load release notes in Markdown and click Convert. Zetaleap outputs sanitized, safe HTML ready for Power Apps rich text or Outlook emails.

### 6. Verify the flow run output in Power Automate

Back in Power Automate, the run confirms status 200, success true, and the exact sanitized HTML result.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varHtml, ParseJSON(ZetaleapMarkdownHtml.Run(
    txtMarkdown.Text
).result))
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
