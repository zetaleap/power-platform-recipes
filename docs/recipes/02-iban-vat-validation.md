---
title: "Validate Vendor IBAN & VAT Numbers in Power Apps — Catch Typos, No Code"
description: "Check a supplier's IBAN (ISO 13616 MOD-97) and EU, UK or Turkish VAT / tax number before you onboard the vendor or send a payment — right inside Power Apps, with one Zetaleap action in Power Automate. No regex, no VBA, no custom code."
recipe: 2
publish_at: 2026-11-24T11:00:00+03:00
youtube_id: TOsJ7Zk9mtM
---

# Validate Vendor IBAN & VAT Numbers in Power Apps — Catch Typos, No Code

Check a supplier's IBAN (ISO 13616 MOD-97) and EU, UK or Turkish VAT / tax number before you onboard the vendor or send a payment — right inside Power Apps, with one Zetaleap action in Power Automate. No regex, no VBA, no custom code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/TOsJ7Zk9mtM" title="Validate Vendor IBAN &amp; VAT Numbers in Power Apps — Catch Typos, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with the Power Apps (V2) trigger
- Add the Zetaleap IBAN & VAT validation action
- Return clear valid / invalid results with the reason back to Power Apps
- Test real German and Turkish vendors — and catch a one-digit typo instantly

## Chapters

- [00:00](https://www.youtube.com/watch?v=TOsJ7Zk9mtM&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=TOsJ7Zk9mtM&t=13s) Create a flow with the Power Apps (V2) trigger
- [00:27](https://www.youtube.com/watch?v=TOsJ7Zk9mtM&t=27s) Add the Zetaleap validation action
- [00:39](https://www.youtube.com/watch?v=TOsJ7Zk9mtM&t=39s) Map the trigger inputs
- [00:51](https://www.youtube.com/watch?v=TOsJ7Zk9mtM&t=51s) Return the result to Power Apps
- [01:02](https://www.youtube.com/watch?v=TOsJ7Zk9mtM&t=62s) Call the flow from Power Apps
- [01:14](https://www.youtube.com/watch?v=TOsJ7Zk9mtM&t=74s) Run it — valid vendors and a typo
- [01:33](https://www.youtube.com/watch?v=TOsJ7Zk9mtM&t=93s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a flow with the Power Apps (V2) trigger

Create an instant cloud flow with the **Power Apps (V2)** trigger and add the text inputs your app will send.

### 2. Add the Zetaleap validation action

Add a new step, search for **Zetaleap** and pick the action shown in the video. Map the trigger inputs to its fields.

### 3. Map the trigger inputs

Map each Power Apps (V2) trigger input to the matching field of the Zetaleap action.

### 4. Return the result to Power Apps

Add **Respond to a Power App or flow**, create a Text output named `result` and set it to the Zetaleap action's **Body**. Save the flow.

### 5. Call the flow from Power Apps

In Power Apps, add the flow from the **Power Automate** pane and call it from your button (formula below).

### 6. Run it — valid vendors and a typo

Play the app, enter the sample data and select the button — the result comes back from Zetaleap in seconds.

### Power Apps formulas



```powerapps
UpdateContext({varResult: ParseJSON(ZetaleapValidateIbanVat.Run(txtIban.Text, txtVat.Text).result), varDone: true})
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
