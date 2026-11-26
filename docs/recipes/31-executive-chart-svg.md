---
title: "Create Executive Bar, Donut & Gauge Charts in Power Apps — SVG, No Chart License"
description: "Render crisp executive charts — bar, donut or gauge — as SVG and show them in a Power Apps Image control, Teams card or Outlook digest, using one Zetaleap action. No third-party chart license, no code."
recipe: 31
publish_at: 2026-12-01T14:00:00+03:00
youtube_id: MUQWqrxwrxM
---

# Create Executive Bar, Donut & Gauge Charts in Power Apps — SVG, No Chart License

Render crisp executive charts — bar, donut or gauge — as SVG and show them in a Power Apps Image control, Teams card or Outlook digest, using one Zetaleap action. No third-party chart license, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/MUQWqrxwrxM" title="Create Executive Bar, Donut &amp; Gauge Charts in Power Apps — SVG, No Chart License" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with ChartTitle input
- Add the Zetaleap Executive Chart SVG action and map the inputs
- Wire the button, Chart Image & Dimensions formulas in Power Apps
- Render a dark-mode executive bar chart

## Chapters

- [00:00](https://www.youtube.com/watch?v=MUQWqrxwrxM&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=MUQWqrxwrxM&t=12s) Create the flow & add Zetaleap Executive Chart SVG action
- [00:28](https://www.youtube.com/watch?v=MUQWqrxwrxM&t=28s) Return the chart SVG JSON via fx expression and save
- [00:41](https://www.youtube.com/watch?v=MUQWqrxwrxM&t=41s) Wire button, Chart Image & Dimensions formulas
- [00:53](https://www.youtube.com/watch?v=MUQWqrxwrxM&t=53s) Run it — render a dark-mode executive bar chart
- [01:05](https://www.youtube.com/watch?v=MUQWqrxwrxM&t=65s) Verify Zetaleap output & Respond payload in Run details
- [01:15](https://www.youtube.com/watch?v=MUQWqrxwrxM&t=75s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapExecutiveChart` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `ChartTitle` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap executive bar** and pick **Render Executive Bar Donut or Gauge Chart SVG**. Map the fields:

| Field | Value |
|---|---|
| Chart Type | bar |
| Theme | dark |
| Chart Title | `ChartTitle` (dynamic content) |

Optional (advanced parameters): **Category Labels / Numeric Values** = `['DACH','Benelux','Nordics','UK'] · [420,310,245,380]`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Render_Executive_Bar_Donut_or_Gauge_Chart_SVG')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapExecutiveChart`), then set these properties:

**btnRenderChart.OnSelect**

```powerapps
Set(varChart, ParseJSON(ZetaleapExecutiveChart.Run(txtTitle.Text).result))
```

**imgExecChart.Image**

```powerapps
Text(varChart.data.dataUri)
```

**lblChartMeta.Text**

```powerapps
Text(varChart.data.width) & "x" & Text(varChart.data.height) & " Dark SVG"
```

### 5. Run it

Sample input used in the video:

`ChartTitle`

```text
Q4 Regional Revenue
```

### Sample response

```json
{
  "success": true,
  "data": {
    "chartType": "bar",
    "theme": "dark",
    "width": 720,
    "height": 340,
    "dataUri": "data:image/svg+xml;base64,PHN2Zy..."
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
