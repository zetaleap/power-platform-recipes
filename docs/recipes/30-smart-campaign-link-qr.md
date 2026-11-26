---
title: "Create UTM Campaign Links & QR Codes in Power Apps — Tracked Marketing Links, No Code"
description: "Build a UTM-tracked campaign link — source, medium, campaign — and a scannable QR code SVG in one step, ready for posters, events and Outlook campaigns, using one Zetaleap action. No code."
recipe: 30
publish_at: 2026-12-01T12:00:00+03:00
youtube_id: N15w22p1uVk
---

# Create UTM Campaign Links & QR Codes in Power Apps — Tracked Marketing Links, No Code

Build a UTM-tracked campaign link — source, medium, campaign — and a scannable QR code SVG in one step, ready for posters, events and Outlook campaigns, using one Zetaleap action. No code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/N15w22p1uVk" title="Create UTM Campaign Links &amp; QR Codes in Power Apps — Tracked Marketing Links, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Smart Campaign Link action and map the inputs
- Wire the button, Campaign URL & QR Image formulas in Power Apps
- Build a tracked UTM link and scannable QR code

## Chapters

- [00:00](https://www.youtube.com/watch?v=N15w22p1uVk&t=0s) Intro
- [00:11](https://www.youtube.com/watch?v=N15w22p1uVk&t=11s) Create the flow & add Zetaleap Smart Campaign Link action
- [00:29](https://www.youtube.com/watch?v=N15w22p1uVk&t=29s) Return the link & QR JSON via fx expression and save
- [00:41](https://www.youtube.com/watch?v=N15w22p1uVk&t=41s) Wire button, Campaign URL & QR Image formulas
- [00:54](https://www.youtube.com/watch?v=N15w22p1uVk&t=54s) Run it — build a tracked UTM link and scannable QR code
- [01:05](https://www.youtube.com/watch?v=N15w22p1uVk&t=65s) Verify Zetaleap output & Respond payload in Run details
- [01:17](https://www.youtube.com/watch?v=N15w22p1uVk&t=77s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapCampaignLink` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `TargetUrl` | Text |
| `CampaignMsg` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap campaign link** and pick **Build Direct Messaging or UTM Campaign Link with QR SVG**. Map the fields:

| Field | Value |
|---|---|
| Channel | utm |
| Target URL | `TargetUrl` (dynamic content) |
| Pre-filled Message | `CampaignMsg` (dynamic content) |

Optional (advanced parameters): **UTM Campaign** = `q4_enterprise`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Build_Direct_Messaging_or_UTM_Campaign_Link_with_QR_SVG')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapCampaignLink`), then set these properties:

**btnBuildLink.OnSelect**

```powerapps
Set(varLink, ParseJSON(ZetaleapCampaignLink.Run(txtUrl.Text, txtMsg.Text).result))
```

**lblCampaignUrl.Text**

```powerapps
Text(varLink.data.url)
```

**imgCampaignQr.Image**

```powerapps
Text(varLink.data.qrDataUri)
```

### 5. Run it

Sample input used in the video:

`TargetUrl`

```text
https://zetaleap.com/pricing
```

`CampaignMsg`

```text
Enterprise Power Platform Demo Request
```

### Sample response

```json
{
  "success": true,
  "data": {
    "channel": "utm",
    "url": "https://zetaleap.com/pricing?utm_source=powerapps&utm_medium=portal&utm_campaign=q4_enterprise",
    "qrDataUri": "data:image/svg+xml;base64,PHN2Zy..."
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
