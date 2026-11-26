---
title: "Collect Files from Suppliers & Clients in Power Apps — Upload Portal Link, No Code"
description: "Send external clients and suppliers a secure upload link to collect documents — KYC files, invoices, onboarding forms — with expiry and file limits, created right from Power Apps using one Zetaleap action in Power Automate. No guest Microsoft 365 licenses, no SharePoint sharing setup, no code."
recipe: 15
publish_at: 2026-11-28T12:00:00+03:00
youtube_id: NlDU-fn2ZJI
---

# Collect Files from Suppliers & Clients in Power Apps — Upload Portal Link, No Code

Send external clients and suppliers a secure upload link to collect documents — KYC files, invoices, onboarding forms — with expiry and file limits, created right from Power Apps using one Zetaleap action in Power Automate. No guest Microsoft 365 licenses, no SharePoint sharing setup, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/NlDU-fn2ZJI" title="Collect Files from Suppliers &amp; Clients in Power Apps — Upload Portal Link, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with a portal title input
- Add the Zetaleap file & form request portal action and set max attachments
- Return the portal link JSON to Power Apps with a string() expression
- Generate a live supplier upload link and open it with Launch()

## Chapters

- [00:00](https://www.youtube.com/watch?v=NlDU-fn2ZJI&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=NlDU-fn2ZJI&t=13s) Create the flow & add the Zetaleap upload portal action
- [00:33](https://www.youtube.com/watch?v=NlDU-fn2ZJI&t=33s) Return the JSON response and save
- [00:47](https://www.youtube.com/watch?v=NlDU-fn2ZJI&t=47s) Wire the Power Fx formulas in Power Apps
- [01:01](https://www.youtube.com/watch?v=NlDU-fn2ZJI&t=61s) Run it — generate a supplier file-upload link
- [01:12](https://www.youtube.com/watch?v=NlDU-fn2ZJI&t=72s) Verify the Zetaleap output & Respond payload
- [01:25](https://www.youtube.com/watch?v=NlDU-fn2ZJI&t=85s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with PortalTitle input

Start an instant cloud flow with the Power Apps V2 trigger, and add one text input called Portal Title.

### 2. Add Zetaleap External File & Form Request Portal action

Search for Zetaleap intake, pick Create External Client or Supplier File and Form Request Portal, and map Portal Title. No guest Microsoft 365 license required.

### 3. Return the JSON response via fx expression and save

Add Respond to a Power App or flow, create a text output named result, use the FX expression string of outputs body to return the portal link JSON, and save.

### 4. Wire button, Portal Link label & Launch button formulas

In Power Apps, wire Create Portal to parse the response into var Portal. Then bind the link label to Text of var Portal dot data dot portal URL, and the Open Portal button to Launch that link.

### 5. Run it — generate a live supplier file-upload link

Load a supplier onboarding request and click Create Upload Link. Zetaleap generates a live, shareable file-attachment portal link with expiry and upload limits.

### 6. Verify Zetaleap output & Respond payload in Run details

In Power Automate Run details, check both steps: Zetaleap returns status 200 with the live portal URL and token, and Respond confirms the exact payload sent back to Power Apps.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varPortal, ParseJSON(ZetaleapFileUploadPortal.Run(txtPortalTitle.Text).result))
```

**Text**

```powerapps
Text(varPortal.data.portalUrl)
```

**OnSelect**

```powerapps
Launch(Text(varPortal.data.portalUrl))
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
