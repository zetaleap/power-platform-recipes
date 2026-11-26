---
title: "Get Live Currency Exchange Rates in Power Apps — 150+ Currencies, No Code"
description: "Pull real-time exchange rates for 150+ ISO 4217 currencies against any base currency — EUR, USD, GBP and more — right inside Power Apps, using one Zetaleap action in Power Automate. No rate-provider API keys, no HTTP calls to build, no code."
recipe: 11
publish_at: 2026-11-27T14:00:00+03:00
youtube_id: 4WorON-lOjY
---

# Get Live Currency Exchange Rates in Power Apps — 150+ Currencies, No Code

Pull real-time exchange rates for 150+ ISO 4217 currencies against any base currency — EUR, USD, GBP and more — right inside Power Apps, using one Zetaleap action in Power Automate. No rate-provider API keys, no HTTP calls to build, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/4WorON-lOjY" title="Get Live Currency Exchange Rates in Power Apps — 150+ Currencies, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with a base currency input
- Add the Zetaleap exchange rates action and map the base currency
- Return the live rates JSON to Power Apps
- Show EUR → USD, GBP, TRY and CHF rates with one click

## Chapters

- [00:00](https://www.youtube.com/watch?v=4WorON-lOjY&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=4WorON-lOjY&t=12s) Create the flow & add the Zetaleap exchange rates action
- [00:30](https://www.youtube.com/watch?v=4WorON-lOjY&t=30s) Return the live rates payload and save
- [00:44](https://www.youtube.com/watch?v=4WorON-lOjY&t=44s) Call the flow from Power Apps & run it
- [01:04](https://www.youtube.com/watch?v=4WorON-lOjY&t=64s) Verify the flow run output in Power Automate
- [01:14](https://www.youtube.com/watch?v=4WorON-lOjY&t=74s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with one Text input

Start an instant cloud flow with the Power Apps V2 trigger, and add one text input called Base Currency.

### 2. Add & map the Zetaleap Exchange Rates action

Search for Zetaleap exchange rates, pick Get Real-Time ISO 4217 Currency Exchange Rates, and map Base Currency in Advanced parameters.

### 3. Return the live rates payload and save

Add Respond to a Power App or flow, create a text output named result, click See more to pick the Zetaleap Body, and save.

### 4. Call the flow from Power Apps

Add the flow to Power Apps and wire it to the Get Live Rates button, passing the selected base currency.

### 5. Run it — fetch live EUR exchange rates in one click

Select Euro and click Get Live Rates. Zetaleap returns real-time rates for US Dollar, British Pound, Turkish Lira, and Swiss Franc instantly.

### 6. Verify the flow run output in Power Automate

Back in Power Automate, the run confirms status 200, base currency Euro, and the full ISO 4217 exchange rate map.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varFx, ParseJSON(ZetaleapExchangeRates.Run(
    txtBaseCurrency.Text
).result))
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
