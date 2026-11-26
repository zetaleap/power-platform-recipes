---
title: "Validate URLs in Power Apps — Check Syntax, HTTP Status & Redirects Live, No Code"
description: "Check that a website or API link is valid and actually online — syntax, live HTTP status, redirects and the real domain — before you save it to vendor or CRM records, right inside Power Apps, using one Zetaleap action in Power Automate. No HTTP requests to build, no code."
recipe: 10
publish_at: 2026-11-27T12:00:00+03:00
youtube_id: o6y0g7eUN9U
---

# Validate URLs in Power Apps — Check Syntax, HTTP Status & Redirects Live, No Code

Check that a website or API link is valid and actually online — syntax, live HTTP status, redirects and the real domain — before you save it to vendor or CRM records, right inside Power Apps, using one Zetaleap action in Power Automate. No HTTP requests to build, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/o6y0g7eUN9U" title="Validate URLs in Power Apps — Check Syntax, HTTP Status &amp; Redirects Live, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with one URL input
- Add the Zetaleap URL validator action and map the target URL
- Return the validation JSON to Power Apps
- Check syntax, HTTP 200, redirects and hostname with one click

## Chapters

- [00:00](https://www.youtube.com/watch?v=o6y0g7eUN9U&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=o6y0g7eUN9U&t=13s) Create the flow & add the Zetaleap URL validator action
- [00:31](https://www.youtube.com/watch?v=o6y0g7eUN9U&t=31s) Return the validation JSON and save
- [00:44](https://www.youtube.com/watch?v=o6y0g7eUN9U&t=44s) Call the flow from Power Apps & run it
- [01:04](https://www.youtube.com/watch?v=o6y0g7eUN9U&t=64s) Verify the flow run output in Power Automate
- [01:14](https://www.youtube.com/watch?v=o6y0g7eUN9U&t=74s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with one Text input

Start an instant cloud flow with the Power Apps V2 trigger, and add one text input called Target URL.

### 2. Add & map the Zetaleap URL Validator action

Search for Zetaleap validate URL, pick Validate URL Syntax Reachability and Redirect Destination, and map Target URL.

### 3. Return the validation JSON and save

Add Respond to a Power App or flow, create a text output named result, click See more to pick the Zetaleap Body, and save.

### 4. Call the flow from Power Apps

Add the flow to Power Apps and call it from the Check URL button, passing the input address.

### 5. Run it — verify syntax, status 200 & domain live

Load the Zetaleap address and click Check URL. Zetaleap confirms valid syntax, live status 200, direct resolution, and extracts the domain.

### 6. Verify the flow run output in Power Automate

Back in Power Automate, the run confirms status 200, valid syntax true, reachable true, and hostname domain zetaleap.com.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varUrl, ParseJSON(ZetaleapValidateUrl.Run(
    txtTargetUrl.Text
).result))
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
