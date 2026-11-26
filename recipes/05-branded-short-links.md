---
title: "Create Branded Short Links in Power Apps — Custom Alias & Click Tracking, No Code"
description: "Turn long product, campaign or invoice URLs into branded, trackable short links — with an optional custom alias — right inside Power Apps, using one Zetaleap action in Power Automate. No custom code, no third-party scripts. Note: Shorten URL access is activated on request — email support_team@zetaleap.com with your destination domain(s) and use case."
recipe: 5
category: Links & Portals
duration: 2:19
publish_at: 2026-11-26T12:00:00+03:00
youtube_id: pAgZ7dZD2XA
---

# Create Branded Short Links in Power Apps — Custom Alias & Click Tracking, No Code

Turn long product, campaign or invoice URLs into branded, trackable short links — with an optional custom alias — right inside Power Apps, using one Zetaleap action in Power Automate. No custom code, no third-party scripts. Note: Shorten URL access is activated on request — email support_team@zetaleap.com with your destination domain(s) and use case.

[![Watch on YouTube](https://i.ytimg.com/vi/pAgZ7dZD2XA/maxresdefault.jpg)](https://www.youtube.com/watch?v=pAgZ7dZD2XA)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/05-branded-short-links/)

## What you'll learn

- Create a Power Automate flow with the Power Apps (V2) trigger
- Add the Zetaleap "Create Branded Short Link" action and map URL, alias and title
- Return the short link back to Power Apps and copy it in one click
- Inspect the run output (HTTP 201, code and short URL) in Power Automate

## Chapters

- [00:00](https://www.youtube.com/watch?v=pAgZ7dZD2XA&t=0s) Intro
- [00:15](https://www.youtube.com/watch?v=pAgZ7dZD2XA&t=15s) Create a flow with the Power Apps (V2) trigger
- [00:29](https://www.youtube.com/watch?v=pAgZ7dZD2XA&t=29s) Add the Zetaleap short link action & map the inputs
- [00:48](https://www.youtube.com/watch?v=pAgZ7dZD2XA&t=48s) Return the result to Power Apps
- [00:58](https://www.youtube.com/watch?v=pAgZ7dZD2XA&t=58s) Call the flow from Power Apps
- [01:11](https://www.youtube.com/watch?v=pAgZ7dZD2XA&t=71s) Run it — create a branded short link
- [01:27](https://www.youtube.com/watch?v=pAgZ7dZD2XA&t=87s) Verify the flow run output in Power Automate
- [01:43](https://www.youtube.com/watch?v=pAgZ7dZD2XA&t=103s) Access note — how to activate Shorten URL
- [02:04](https://www.youtube.com/watch?v=pAgZ7dZD2XA&t=124s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a flow with the Power Apps (V2) trigger

Create an instant cloud flow with the **Power Apps (V2)** trigger and add the text inputs your app will send.

### 2. Add the Zetaleap short link action & map the inputs

Add a new step, search for **Zetaleap** and pick the action shown in the video. Map the trigger inputs to its fields.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, create a Text output named `result` and set it to the Zetaleap action's **Body**. Save the flow.

### 4. Call the flow from Power Apps

In Power Apps, add the flow from the **Power Automate** pane and call it from your button (formula below).

### 5. Run it — create a branded short link

Play the app, enter the sample data and select the button — the result comes back from Zetaleap in seconds.

### 6. Verify the flow run output in Power Automate

Open the run in Power Automate to check the Zetaleap action's output and the Respond payload.

### 7. Access note — how to activate Shorten URL

This action must be activated for your Zetaleap workspace — contact support if it is not visible yet.

### Power Apps formulas



```powerapps
UpdateContext({varResult: ParseJSON(ZetaleapShortLink.Run(Trim(txtUrl.Text), Lower(Substitute(Trim(txtAlias.Text), " ", "-")), txtLinkTitle.Text).result), varDone: true})
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
