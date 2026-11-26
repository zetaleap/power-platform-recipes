---
title: "Send Approval Adaptive Cards to Microsoft Teams from Power Apps — No JSON, No Code"
description: "Send an interactive approval card — title, amount, budget check and Approve / Reject buttons — from Power Apps straight into a Microsoft Teams channel. Zetaleap builds the Adaptive Card v1.5 JSON, Power Automate posts it live. No Adaptive Card Designer, no hand-written JSON, no code."
recipe: 22
publish_at: 2026-11-29T16:00:00+03:00
youtube_id: OACX_D2ckV0
---

# Send Approval Adaptive Cards to Microsoft Teams from Power Apps — No JSON, No Code

Send an interactive approval card — title, amount, budget check and Approve / Reject buttons — from Power Apps straight into a Microsoft Teams channel. Zetaleap builds the Adaptive Card v1.5 JSON, Power Automate posts it live. No Adaptive Card Designer, no hand-written JSON, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/OACX_D2ckV0" title="Send Approval Adaptive Cards to Microsoft Teams from Power Apps — No JSON, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Build the Adaptive Card JSON with the Zetaleap action
- Post the card to a Microsoft Teams channel and return the message ID to Power Apps
- Send a live $48,500 PO approval card to Teams with one button

## Chapters

- [00:00](https://www.youtube.com/watch?v=OACX_D2ckV0&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=OACX_D2ckV0&t=12s) Create the flow & build the Adaptive Card JSON in Zetaleap
- [00:32](https://www.youtube.com/watch?v=OACX_D2ckV0&t=32s) Post card to Microsoft Teams channel, Respond & save
- [00:53](https://www.youtube.com/watch?v=OACX_D2ckV0&t=53s) Wire Send to Teams button & delivery confirmation formulas
- [01:06](https://www.youtube.com/watch?v=OACX_D2ckV0&t=66s) Run it — post an interactive approval card live to Teams
- [01:22](https://www.youtube.com/watch?v=OACX_D2ckV0&t=82s) Verify Zetaleap, Microsoft Teams & Respond in Run details
- [01:37](https://www.youtube.com/watch?v=OACX_D2ckV0&t=97s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with 2 Text inputs

Start an instant cloud flow with the Power Apps V2 trigger, and add two text inputs: Card Title and Summary Body.

### 2. Build the Adaptive Card JSON in Zetaleap

Search for Zetaleap adaptive card, pick Build Interactive Adaptive Card JSON Payload, map Card Title and Summary Body, and use the approval template.

### 3. Post card to Microsoft Teams channel, Respond & save

Add Microsoft Teams Post card in a chat or channel, select Finance Approvals, and map Zetaleap's Card JSON String directly into Adaptive Card. Then return the Teams Message ID and schema version to Power Apps and save.

### 4. Wire Send to Teams button & delivery confirmation formulas

In Power Apps Studio, wire Send Approval to Teams to run the flow, then bind the status labels to var Teams dot teamsmessageid and var Teams dot schemaversion.

### 5. Run it — post an interactive approval card live to Teams

Load a 48,500 dollar budget approval and click Send Approval to Teams. Zetaleap builds the Adaptive Card, Flow bot posts it straight into Finance Approvals, and the Finance Lead approves right inside Microsoft Teams.

### 6. Verify Zetaleap, Microsoft Teams & Respond in Run details

In Power Automate Run details, inspect all three steps: Zetaleap returns schema 1.5 JSON, Microsoft Teams confirms 201 Created with the live message ID, and Respond passes the result back to Power Apps.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varTeams, ZetaleapTeamsApprovalCard.Run(txtTitle.Text, txtSummary.Text))
```

**Text**

```powerapps
varTeams.teamsmessageid & " · statusCode 201 Created"
```

**Text**

```powerapps
"Posted to Teams · Schema v" & varTeams.schemaversion
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
