---
title: "Create Outlook Calendar Invites (.ICS) in Power Apps & Power Automate — No Code"
description: "Generate a valid RFC 5545 .ics calendar invite — title, UTC start time, duration and a reminder — plus a Base64 payload ready to attach to Outlook emails, using one Zetaleap action in Power Automate. No hand-built iCalendar text, no code."
recipe: 17
publish_at: 2026-11-28T16:00:00+03:00
youtube_id: LdAplsUQGVI
---

# Create Outlook Calendar Invites (.ICS) in Power Apps & Power Automate — No Code

Generate a valid RFC 5545 .ics calendar invite — title, UTC start time, duration and a reminder — plus a Base64 payload ready to attach to Outlook emails, using one Zetaleap action in Power Automate. No hand-built iCalendar text, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/LdAplsUQGVI" title="Create Outlook Calendar Invites (.ICS) in Power Apps &amp; Power Automate — No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with event title and UTC start inputs
- Add the Zetaleap ICS calendar invite action and map the inputs
- Return the file name, ICS text and Base64 to Power Apps
- Attach the .ics file to an Outlook email with base64ToBinary

## Chapters

- [00:00](https://www.youtube.com/watch?v=LdAplsUQGVI&t=0s) Intro
- [00:14](https://www.youtube.com/watch?v=LdAplsUQGVI&t=14s) Create the flow & add the Zetaleap ICS invite action
- [00:34](https://www.youtube.com/watch?v=LdAplsUQGVI&t=34s) Return the ICS attachment JSON and save
- [00:47](https://www.youtube.com/watch?v=LdAplsUQGVI&t=47s) Wire the Power Fx formulas in Power Apps
- [01:01](https://www.youtube.com/watch?v=LdAplsUQGVI&t=61s) Run it — build a ready-to-attach .ics invite
- [01:16](https://www.youtube.com/watch?v=LdAplsUQGVI&t=76s) Verify the Zetaleap output & Respond payload
- [01:30](https://www.youtube.com/watch?v=LdAplsUQGVI&t=90s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with 2 Text inputs

Start an instant cloud flow with the Power Apps V2 trigger, and add two text inputs: Event Title and Start UTC.

### 2. Add & map Zetaleap RFC 5545 ICS Calendar Invite action

Search for Zetaleap calendar ICS, pick Generate RFC 5545 ICS Calendar Invite Attachment, and map Event Title and Start UTC.

### 3. Return the ICS attachment JSON and save

Add Respond to a Power App or flow, create a text output named result, map the Zetaleap Body containing fileName, icsText, and icsBase64, and save.

### 4. Wire button, Filename & ICS Preview Power Fx formulas

In Power Apps, wire Generate Invite to parse the response into var ICS. Then bind the filename label to Text of var ICS dot fileName, and the code box to Text of var ICS dot icsText.

### 5. Run it — build a ready-to-attach .ics invite live

Load a meeting title and UTC start time, then click Generate ICS Invite. Zetaleap outputs a valid RFC 5545 calendar file and Base64 payload ready for Outlook email attachments.

### 6. Verify Zetaleap output & Respond payload in Run details

In Power Automate Run details, inspect both steps: Zetaleap returns status 200 with fileName, icsText, and icsBase64, and Respond confirms the exact payload returned to Power Apps.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varIcs, ParseJSON(ZetaleapOutlookIcs.Run(txtEventTitle.Text, txtStartUtc.Text).result))
```

**Text**

```powerapps
Text(varIcs.fileName)
```

**Text**

```powerapps
Text(varIcs.icsText)
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
