---
title: "Convert Invoice Amounts to Any Currency in Power Apps — Live FX Rates, No Code"
description: "Convert contract and invoice amounts — like €250,000 — into USD, GBP, TRY and CHF with live exchange rates, right inside Power Apps, using one Zetaleap action in Power Automate and a simple Power Fx formula. No rate tables to update, no code."
recipe: 14
publish_at: 2026-11-28T10:00:00+03:00
youtube_id: ZWpq-3wtpCU
---

# Convert Invoice Amounts to Any Currency in Power Apps — Live FX Rates, No Code

Convert contract and invoice amounts — like €250,000 — into USD, GBP, TRY and CHF with live exchange rates, right inside Power Apps, using one Zetaleap action in Power Automate and a simple Power Fx formula. No rate tables to update, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/ZWpq-3wtpCU" title="Convert Invoice Amounts to Any Currency in Power Apps — Live FX Rates, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with a base currency input
- Add the Zetaleap exchange rates action and return the full rates map
- Write the Power Fx formulas: ParseJSON on the button, amount × rate on each label
- Convert €250,000 into four currencies live — and check the Respond payload

## Chapters

- [00:00](https://www.youtube.com/watch?v=ZWpq-3wtpCU&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=ZWpq-3wtpCU&t=13s) Create the flow & add the Zetaleap exchange rates action
- [00:32](https://www.youtube.com/watch?v=ZWpq-3wtpCU&t=32s) Return the full JSON rates map and save
- [00:46](https://www.youtube.com/watch?v=ZWpq-3wtpCU&t=46s) Write the Power Fx formulas in Power Apps
- [01:03](https://www.youtube.com/watch?v=ZWpq-3wtpCU&t=63s) Run it — convert €250,000 into 4 currencies
- [01:16](https://www.youtube.com/watch?v=ZWpq-3wtpCU&t=76s) Verify the Zetaleap output & Respond payload
- [01:29](https://www.youtube.com/watch?v=ZWpq-3wtpCU&t=89s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with BaseCurrency input

Start an instant cloud flow with the Power Apps V2 trigger, and add one text input called Base Currency.

### 2. Add & map Zetaleap Exchange Rates in Advanced parameters

Search for Zetaleap exchange rates, pick Get Real-Time ISO 4217 Currency Exchange Rates, and map Base Currency under Advanced parameters.

### 3. Return the full JSON rates map and save

Add Respond to a Power App or flow, create a text output named result, click See more to select the Zetaleap Body, and save.

### 4. Wire button OnSelect AND result label Power Fx formulas

In Power Apps, wire the Convert button to parse the JSON response into var FX. Then bind each currency card label to multiply the entered invoice amount by the live rate — for example, Value of amount times var FX dot rates dot USD and TRY.

### 5. Run it — convert €250,000 into 4 currencies live

Load a 250,000 Euro contract amount and click Convert Amount. Instantly see exact live totals in US Dollars, British Pounds, Turkish Lira, and Swiss Francs.

### 6. Verify Zetaleap output AND Respond payload in Run details

In Power Automate Run details, inspect both steps: Zetaleap returns status 200 with the live rates map, and Respond to a Power App confirms the exact JSON payload returned to the app.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varFx, ParseJSON(ZetaleapFxAmountConverter.Run(txtBase.Text).result))
```

**Text**

```powerapps
"$" & Text(Value(txtAmount.Text) * Value(varFx.rates.USD), "#,##0.00")
```

**Text**

```powerapps
"₺" & Text(Value(txtAmount.Text) * Value(varFx.rates.TRY), "#,##0.00")
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
