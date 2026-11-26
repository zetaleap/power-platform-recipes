---
title: "Generate QR Codes & Code-128 Barcodes in Power Apps — SVG, No Code"
description: "Create crisp, scannable QR codes and Code-128 barcodes as SVG — with a ready Power Apps image data URI and an Outlook img tag — for asset tags, badges and warehouse labels, using one Zetaleap action in Power Automate. No third-party QR websites, no code."
recipe: 13
publish_at: 2026-11-27T18:00:00+03:00
youtube_id: 5NesHxgbnUw
---

# Generate QR Codes & Code-128 Barcodes in Power Apps — SVG, No Code

Create crisp, scannable QR codes and Code-128 barcodes as SVG — with a ready Power Apps image data URI and an Outlook img tag — for asset tags, badges and warehouse labels, using one Zetaleap action in Power Automate. No third-party QR websites, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/5NesHxgbnUw" title="Generate QR Codes &amp; Code-128 Barcodes in Power Apps — SVG, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with one value input
- Add the Zetaleap QR & barcode action — QR or Code-128, size in pixels
- Return the SVG and data URI to Power Apps
- Show the QR code in an Image control with one formula

## Chapters

- [00:00](https://www.youtube.com/watch?v=5NesHxgbnUw&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=5NesHxgbnUw&t=13s) Create the flow & add the Zetaleap QR & barcode action
- [00:34](https://www.youtube.com/watch?v=5NesHxgbnUw&t=34s) Return the SVG & data URI and save
- [00:46](https://www.youtube.com/watch?v=5NesHxgbnUw&t=46s) Call the flow from Power Apps
- [00:56](https://www.youtube.com/watch?v=5NesHxgbnUw&t=56s) Run it — generate an SVG QR code
- [01:08](https://www.youtube.com/watch?v=5NesHxgbnUw&t=68s) Verify the flow run output in Power Automate
- [01:19](https://www.youtube.com/watch?v=5NesHxgbnUw&t=79s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with one Text input

Start an instant cloud flow with the Power Apps V2 trigger, and add one text input called Encode Value.

### 2. Add & map the Zetaleap QR & Barcode action

Search for Zetaleap barcode, pick Generate ISO QR Code or Code-128 Barcode SVG, and map Encode Value. Format defaults to QR at 240 pixels.

### 3. Return the SVG & Data URI payload and save

Add Respond to a Power App or flow, create a text output named result, map the Zetaleap Body, and save.

### 4. Call the flow from Power Apps

Add the flow to Power Apps and wire it to the Generate QR button, binding the Image control to dataUri.

### 5. Run it — generate a crisp SVG QR code live

Load an asset tag URL and click Generate. Zetaleap returns a crisp vector SVG, Power Apps data URI, and email HTML image tag in one step.

### 6. Verify the flow run output in Power Automate

Back in Power Automate, the run confirms status 200, raw SVG markup, data URI, and ready-to-embed HTML.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varQr, ParseJSON(ZetaleapQrBarcode.Run(
    txtEncodeValue.Text
).result))
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
