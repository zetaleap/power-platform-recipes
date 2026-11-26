---
title: "Explain Cron Expressions in Power Apps — Plain English & Next Run Times, No Code"
description: "Turn any 5-field cron expression like 30 9 * * 1-5 into plain English and preview the next 5 run times in local and UTC time, using one Zetaleap action. Ideal for self-service job schedulers in Power Apps. No code."
recipe: 29
publish_at: 2026-12-01T10:00:00+03:00
youtube_id: kW_awnLB9Wg
---

# Explain Cron Expressions in Power Apps — Plain English & Next Run Times, No Code

Turn any 5-field cron expression like 30 9 * * 1-5 into plain English and preview the next 5 run times in local and UTC time, using one Zetaleap action. Ideal for self-service job schedulers in Power Apps. No code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/kW_awnLB9Wg" title="Explain Cron Expressions in Power Apps — Plain English &amp; Next Run Times, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with CronExpr input
- Add the Zetaleap Cron Schedule Analyzer action and map the inputs
- Wire the button, Human Summary & Next Runs formulas in Power Apps
- Explain 30 9 * * 1-5 and preview next 5 runs

## Chapters

- [00:00](https://www.youtube.com/watch?v=kW_awnLB9Wg&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=kW_awnLB9Wg&t=12s) Create the flow & add Zetaleap Cron Schedule Analyzer action
- [00:28](https://www.youtube.com/watch?v=kW_awnLB9Wg&t=28s) Return the schedule JSON via fx expression and save
- [00:40](https://www.youtube.com/watch?v=kW_awnLB9Wg&t=40s) Wire button, Human Summary & Next Runs formulas
- [00:53](https://www.youtube.com/watch?v=kW_awnLB9Wg&t=53s) Run it — explain 30 9 * * 1-5 and preview next 5 runs
- [01:04](https://www.youtube.com/watch?v=kW_awnLB9Wg&t=64s) Verify Zetaleap output & Respond payload in Run details
- [01:16](https://www.youtube.com/watch?v=kW_awnLB9Wg&t=76s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapCronAnalyzer` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `CronExpr` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap cron** and pick **Explain 5-Field Cron Expression and Calculate Next Runs**. Map the fields:

| Field | Value |
|---|---|
| 5-Field Cron Expression * | `CronExpr` (dynamic content) |

Optional (advanced parameters): **UTC Offset Hours** = `3`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Explain_5-Field_Cron_Expression_and_Calculate_Next_Runs')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapCronAnalyzer`), then set these properties:

**btnAnalyzeCron.OnSelect**

```powerapps
Set(varCron, ParseJSON(ZetaleapCronAnalyzer.Run(txtCronExpr.Text).result))
```

**lblHumanSummary.Text**

```powerapps
Text(varCron.data.summaryEn)
```

**galNextRuns.Items**

```powerapps
Table(varCron.data.nextRunsLocal)
```

### 5. Run it

Sample input used in the video:

`CronExpr`

```text
30 9 * * 1-5
```

### Sample response

```json
{
  "success": true,
  "data": {
    "expression": "30 9 * * 1-5",
    "valid": true,
    "summaryEn": "At 09:30, Monday through Friday",
    "nextRunsLocal": ["2026-11-24T09:30:00.000+03:00", "2026-11-25T09:30:00.000+03:00", ...]
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
