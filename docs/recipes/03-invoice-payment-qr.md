---
title: "Generate Invoice Payment QR Codes in Power Apps — SEPA & TR FAST, No Code"
description: "Turn a supplier's IBAN and invoice amount into a scannable payment QR code — SEPA GiroCode (EUR) or Turkish FAST Karekod (TRY) — right inside Power Apps, with one Zetaleap action in Power Automate. The IBAN checksum is verified before the QR is created."
recipe: 3
publish_at: 2026-11-25T11:00:00+03:00
youtube_id: JEYNSiWavUE
---

# Generate Invoice Payment QR Codes in Power Apps — SEPA & TR FAST, No Code

Turn a supplier's IBAN and invoice amount into a scannable payment QR code — SEPA GiroCode (EUR) or Turkish FAST Karekod (TRY) — right inside Power Apps, with one Zetaleap action in Power Automate. The IBAN checksum is verified before the QR is created.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/JEYNSiWavUE" title="Generate Invoice Payment QR Codes in Power Apps — SEPA &amp; TR FAST, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with the Power Apps (V2) trigger
- Add the Zetaleap payment QR action and map the invoice fields
- Return the QR image and payment card back to Power Apps
- Generate German (SEPA) and Turkish (FAST) payment QR cards — and catch a typo IBAN

## Chapters

- [00:00](https://www.youtube.com/watch?v=JEYNSiWavUE&t=0s) Intro
- [00:17](https://www.youtube.com/watch?v=JEYNSiWavUE&t=17s) Create a flow with the Power Apps (V2) trigger
- [00:33](https://www.youtube.com/watch?v=JEYNSiWavUE&t=33s) Add the payment QR action & map the inputs
- [00:52](https://www.youtube.com/watch?v=JEYNSiWavUE&t=52s) Return the result & add the flow to Power Apps
- [01:13](https://www.youtube.com/watch?v=JEYNSiWavUE&t=73s) Run it — multi-country payment QR cards
- [01:29](https://www.youtube.com/watch?v=JEYNSiWavUE&t=89s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a flow with the Power Apps (V2) trigger

Create an instant cloud flow with the **Power Apps (V2)** trigger and add the text inputs your app will send.

### 2. Add the payment QR action & map the inputs

Add a new step, search for **Zetaleap** and pick the action shown in the video. Map the trigger inputs to its fields.

### 3. Return the result & add the flow to Power Apps

Add **Respond to a Power App or flow** with a Text output named `result` set to the Zetaleap **Body**, save, and add the flow to your app.

### 4. Run it — multi-country payment QR cards

Play the app, enter the sample data and select the button — the result comes back from Zetaleap in seconds.

### Power Apps formulas



```powerapps
UpdateContext({varResult: ParseJSON(ZetaleapPaymentQr.Run(If(varStd = "tr_fast", "tr_fast", "sepa_epc"), txtName.Text, txtIban.Text, Value(txtAmount.Text), If(varStd = "tr_fast", "TRY", "EUR"), txtRef.Text).result), varDone: true})
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
