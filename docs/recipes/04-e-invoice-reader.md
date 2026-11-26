---
title: "Read E-Invoices (PEPPOL & UBL XML) in Power Apps — One Click, No Code"
description: "Turn a PEPPOL BIS 3.0 or UBL-TR e-invoice XML into structured data and a printable invoice in one step — right inside Power Apps, with one Zetaleap action in Power Automate. No XPath, no XML parsing expressions, no custom code."
recipe: 4
publish_at: 2026-11-26T10:00:00+03:00
youtube_id: D-JNOEMgyXk
---

# Read E-Invoices (PEPPOL & UBL XML) in Power Apps — One Click, No Code

Turn a PEPPOL BIS 3.0 or UBL-TR e-invoice XML into structured data and a printable invoice in one step — right inside Power Apps, with one Zetaleap action in Power Automate. No XPath, no XML parsing expressions, no custom code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/D-JNOEMgyXk" title="Read E-Invoices (PEPPOL &amp; UBL XML) in Power Apps — One Click, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with the Power Apps (V2) trigger
- Add the Zetaleap e-invoice parser action and pass the raw XML
- Return supplier, customer, lines and totals back to Power Apps
- Read cross-border e-invoices (DE→NL, BE→FR, Türkiye) in one click

## Chapters

- [00:00](https://www.youtube.com/watch?v=D-JNOEMgyXk&t=0s) Intro
- [00:16](https://www.youtube.com/watch?v=D-JNOEMgyXk&t=16s) Create a flow with the Power Apps (V2) trigger
- [00:27](https://www.youtube.com/watch?v=D-JNOEMgyXk&t=27s) Add the Zetaleap e-invoice parser action
- [00:39](https://www.youtube.com/watch?v=D-JNOEMgyXk&t=39s) Map the XML input & return the result
- [00:58](https://www.youtube.com/watch?v=D-JNOEMgyXk&t=58s) Call the flow from Power Apps
- [01:10](https://www.youtube.com/watch?v=D-JNOEMgyXk&t=70s) Run it — cross-border e-invoices in one click
- [01:30](https://www.youtube.com/watch?v=D-JNOEMgyXk&t=90s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a flow with the Power Apps (V2) trigger

Create an instant cloud flow with the **Power Apps (V2)** trigger and add the text inputs your app will send.

### 2. Add the Zetaleap e-invoice parser action

Add a new step, search for **Zetaleap** and pick the action shown in the video. Map the trigger inputs to its fields.

### 3. Map the XML input & return the result

Map the XML trigger input to the action, then add **Respond to a Power App or flow** with a Text output named `result` set to the Zetaleap **Body**.

### 4. Call the flow from Power Apps

In Power Apps, add the flow from the **Power Automate** pane and call it from your button (formula below).

### 5. Run it — cross-border e-invoices in one click

Play the app, enter the sample data and select the button — the result comes back from Zetaleap in seconds.

### Power Apps formulas



```powerapps
UpdateContext({varResult: ParseJSON(ZetaleapReadEInvoice.Run(txtXml.Text).result), varDone: true})
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
