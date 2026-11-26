---
title: "Convert Invoice Amounts to Words in Power Apps — 9 Languages, No Code"
description: "Turn any invoice amount into legal written words — in 9 languages — inside Power Apps, using a single Zetaleap action in Power Automate. No VBA, no complex formulas, no custom code to maintain."
recipe: 1
publish_at: 2026-11-23T11:00:00+03:00
youtube_id: OhkyMexpTq8
---

# Convert Invoice Amounts to Words in Power Apps — 9 Languages, No Code

Turn any invoice amount into legal written words — in 9 languages — inside Power Apps, using a single Zetaleap action in Power Automate. No VBA, no complex formulas, no custom code to maintain.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/OhkyMexpTq8" title="Convert Invoice Amounts to Words in Power Apps — 9 Languages, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with the Power Apps (V2) trigger
- Add the Zetaleap "amount to legal words" action and connect it with an API key
- Return the amount in words and a check/invoice format back to Power Apps
- Call the flow from a button and switch between 9 languages in one click

## Chapters

- [00:00](https://www.youtube.com/watch?v=OhkyMexpTq8&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=OhkyMexpTq8&t=13s) Create a flow with the Power Apps (V2) trigger
- [00:33](https://www.youtube.com/watch?v=OhkyMexpTq8&t=33s) Add the Zetaleap action
- [00:55](https://www.youtube.com/watch?v=OhkyMexpTq8&t=55s) Connect your API key & map the inputs
- [01:13](https://www.youtube.com/watch?v=OhkyMexpTq8&t=73s) Return the result to Power Apps
- [01:40](https://www.youtube.com/watch?v=OhkyMexpTq8&t=100s) Call the flow from Power Apps
- [01:56](https://www.youtube.com/watch?v=OhkyMexpTq8&t=116s) Run it — nine languages, one click
- [02:22](https://www.youtube.com/watch?v=OhkyMexpTq8&t=142s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a flow with the Power Apps (V2) trigger

Create an instant cloud flow with the **Power Apps (V2)** trigger and add the text inputs your app will send.

### 2. Add the Zetaleap action

Add a new step, search for **Zetaleap** and pick the action shown in the video. Map the trigger inputs to its fields.

### 3. Connect your API key & map the inputs

Create the Zetaleap connection with the API key from your Zetaleap portal, then map the trigger inputs to the action fields.

### 4. Return the result to Power Apps

Add **Respond to a Power App or flow**, create a Text output named `result` and set it to the Zetaleap action's **Body**. Save the flow.

### 5. Call the flow from Power Apps

In Power Apps, add the flow from the **Power Automate** pane and call it from your button (formula below).

### 6. Run it — nine languages, one click

Play the app, enter the sample data and select the button — the result comes back from Zetaleap in seconds.

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
