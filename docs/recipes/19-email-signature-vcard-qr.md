---
title: "Create Outlook Email Signatures & vCard QR Codes in Power Apps — No Code"
description: "Generate a branded, Outlook-ready HTML email signature and a scannable vCard QR code for every employee — from one self-service Power App, using one Zetaleap action in Power Automate. No HTML tables to hand-build, no signature tools, no code."
recipe: 19
publish_at: 2026-11-29T10:00:00+03:00
youtube_id: 7f_XymrEDqM
---

# Create Outlook Email Signatures & vCard QR Codes in Power Apps — No Code

Generate a branded, Outlook-ready HTML email signature and a scannable vCard QR code for every employee — from one self-service Power App, using one Zetaleap action in Power Automate. No HTML tables to hand-build, no signature tools, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/7f_XymrEDqM" title="Create Outlook Email Signatures &amp; vCard QR Codes in Power Apps — No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with a full name input
- Add the Zetaleap email signature action and set your brand color
- Return the HTML signature and vCard QR to Power Apps
- Preview the signature in HtmlText and the QR code in an Image control

## Chapters

- [00:00](https://www.youtube.com/watch?v=7f_XymrEDqM&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=7f_XymrEDqM&t=13s) Create the flow & add the Zetaleap email signature action
- [00:29](https://www.youtube.com/watch?v=7f_XymrEDqM&t=29s) Return the HTML signature & vCard JSON and save
- [00:41](https://www.youtube.com/watch?v=7f_XymrEDqM&t=41s) Wire the Power Fx formulas in Power Apps
- [00:59](https://www.youtube.com/watch?v=7f_XymrEDqM&t=59s) Run it — branded Outlook signature + vCard QR
- [01:09](https://www.youtube.com/watch?v=7f_XymrEDqM&t=69s) Verify the Zetaleap output & Respond payload
- [01:23](https://www.youtube.com/watch?v=7f_XymrEDqM&t=83s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with FullName input

Start an instant cloud flow with the Power Apps V2 trigger, and add one text input called Full Name.

### 2. Add & map Zetaleap Corporate Email Signature action

Search for Zetaleap email signature, pick Generate Corporate HTML Email Signature and QR vCard, and map Full Name.

### 3. Return the HTML signature & vCard JSON and save

Add Respond to a Power App or flow, create a text output named result, map the Zetaleap Body, and save.

### 4. Wire button, HtmlText & QR Image Power Fx formulas

In Power Apps, wire Generate Signature to parse the response into var Sig. Then bind HtmlText to Text of var Sig dot data dot htmlSignature, and the QR Image control to var Sig dot data dot qrSvgDataUri.

### 5. Run it — generate a branded Outlook signature + vCard QR

Load an employee profile and click Generate Signature. Zetaleap outputs Outlook-ready HTML and a scannable contact vCard QR code instantly.

### 6. Verify Zetaleap output & Respond payload in Run details

In Power Automate Run details, inspect both steps: Zetaleap returns status 200 with HTML and vCard QR data, and Respond confirms the exact payload returned to Power Apps.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varSig, ParseJSON(ZetaleapEmailSignature.Run(txtFullName.Text).result))
```

**HtmlText**

```powerapps
Text(varSig.data.htmlSignature)
```

**Image**

```powerapps
Text(varSig.data.qrSvgDataUri)
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
