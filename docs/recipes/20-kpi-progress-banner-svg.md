---
title: "Create KPI & SLA Progress Bars in Power Apps — SVG Banner for Dashboards, No Code"
description: "Turn any target vs. actual number — sales goals, SLA uptime, sprint progress — into a crisp SVG progress banner for Power Apps dashboards, Teams cards and executive emails, using one Zetaleap action in Power Automate. No charting libraries, no SVG to hand-write, no code."
recipe: 20
publish_at: 2026-11-29T12:00:00+03:00
youtube_id: yl7K5dQ8UBI
---

# Create KPI & SLA Progress Bars in Power Apps — SVG Banner for Dashboards, No Code

Turn any target vs. actual number — sales goals, SLA uptime, sprint progress — into a crisp SVG progress banner for Power Apps dashboards, Teams cards and executive emails, using one Zetaleap action in Power Automate. No charting libraries, no SVG to hand-write, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/yl7K5dQ8UBI" title="Create KPI &amp; SLA Progress Bars in Power Apps — SVG Banner for Dashboards, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with a title and two number inputs
- Add the Zetaleap progress bar SVG action and map current and target values
- Return the SVG data URI and percentage to Power Apps
- Render a live €845K / €1M sales banner in an Image control

## Chapters

- [00:00](https://www.youtube.com/watch?v=yl7K5dQ8UBI&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=yl7K5dQ8UBI&t=13s) Create a Power Apps (V2) flow with 3 inputs
- [00:23](https://www.youtube.com/watch?v=yl7K5dQ8UBI&t=23s) Add & map the Zetaleap progress bar SVG action
- [00:36](https://www.youtube.com/watch?v=yl7K5dQ8UBI&t=36s) Return the SVG banner data URI and save
- [00:48](https://www.youtube.com/watch?v=yl7K5dQ8UBI&t=48s) Wire the Power Fx formulas in Power Apps
- [01:02](https://www.youtube.com/watch?v=yl7K5dQ8UBI&t=62s) Run it — render a €845K / €1M Q4 sales banner
- [01:16](https://www.youtube.com/watch?v=yl7K5dQ8UBI&t=76s) Verify the Zetaleap output & Respond payload
- [01:29](https://www.youtube.com/watch?v=yl7K5dQ8UBI&t=89s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with 3 inputs

Start an instant cloud flow with the Power Apps V2 trigger, and add Banner Title as text, plus Current Val and Target Val as numbers.

### 2. Add & map Zetaleap Goal / SLA Progress Bar SVG action

Search for Zetaleap progress bar, pick Generate Goal or SLA Progress Bar SVG Banner, and map all three inputs.

### 3. Return the SVG banner Data URI payload and save

Add Respond to a Power App or flow, create a text output named result, map the Zetaleap Body, and save.

### 4. Wire button, Image control & Percent label formulas

In Power Apps, wire Render Banner to parse the response into var Banner. Then bind the Image control to Text of var Banner dot data dot dataUri, and the KPI label to var Banner dot data dot percent.

### 5. Run it — render a live €845K / €1M Q4 sales banner

Load Q4 Sales Target at 845,000 out of 1,000,000 and click Render Banner. Zetaleap generates a crisp vector SVG progress card ready for Power Apps dashboards or executive emails.

### 6. Verify Zetaleap output & Respond payload in Run details

In Power Automate Run details, inspect both steps: Zetaleap returns status 200 with exact percentage and SVG Data URI, and Respond confirms the JSON returned to Power Apps.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varBanner, ParseJSON(ZetaleapProgressBanner.Run(txtTitle.Text, Value(txtCur.Text), Value(txtTgt.Text)).result))
```

**Image**

```powerapps
Text(varBanner.data.dataUri)
```

**Text**

```powerapps
Text(varBanner.data.percent) & "% Complete"
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
