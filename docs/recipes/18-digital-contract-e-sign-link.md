---
title: "Send Contracts for E-Signature from Power Apps — Signing Link & Audit Trail, No Code"
description: "Create a contract signing link with a SHA-256 audit seal and automatic expiry — straight from Power Apps, using one Zetaleap action in Power Automate. Light digital e-signing for NDAs, service agreements and approvals: no per-envelope fees, no code."
recipe: 18
publish_at: 2026-11-28T18:00:00+03:00
youtube_id: U5cNzS1KH6k
---

# Send Contracts for E-Signature from Power Apps — Signing Link & Audit Trail, No Code

Create a contract signing link with a SHA-256 audit seal and automatic expiry — straight from Power Apps, using one Zetaleap action in Power Automate. Light digital e-signing for NDAs, service agreements and approvals: no per-envelope fees, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/U5cNzS1KH6k" title="Send Contracts for E-Signature from Power Apps — Signing Link &amp; Audit Trail, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow with contract title and body inputs
- Add the Zetaleap digital contract e-sign portal action and set the expiry hours
- Return the signing link JSON to Power Apps
- Generate a live signing link for a service agreement and open it with Launch()

## Chapters

- [00:00](https://www.youtube.com/watch?v=U5cNzS1KH6k&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=U5cNzS1KH6k&t=12s) Create the flow & add the Zetaleap e-sign portal action
- [00:31](https://www.youtube.com/watch?v=U5cNzS1KH6k&t=31s) Return the JSON response and save
- [00:44](https://www.youtube.com/watch?v=U5cNzS1KH6k&t=44s) Wire the Power Fx formulas in Power Apps
- [00:58](https://www.youtube.com/watch?v=U5cNzS1KH6k&t=58s) Run it — generate a contract signing link
- [01:10](https://www.youtube.com/watch?v=U5cNzS1KH6k&t=70s) Verify the Zetaleap output & Respond payload
- [01:22](https://www.youtube.com/watch?v=U5cNzS1KH6k&t=82s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create a Power Apps (V2) flow with 2 Text inputs

Start an instant cloud flow with the Power Apps V2 trigger, and add two text inputs: Contract Title and Contract Body.

### 2. Add Zetaleap Digital Contract E-Sign Portal action

Search for Zetaleap e-sign, pick Create Light Digital Contract E-Sign Portal, and map Contract Title and Contract Body.

### 3. Return the JSON response via fx expression and save

Add Respond to a Power App or flow, create a text output named result, use the FX expression string of outputs body to return the signing link JSON, and save.

### 4. Wire button, Signing Link label & Launch button formulas

In Power Apps, wire Create E-Sign Link to parse the response into var Sign. Then bind the link label to Text of var Sign dot data dot signing URL, and Open Signing Portal to Launch that link.

### 5. Run it — generate a live contract signing portal link

Load a Master Service Agreement and click Create E-Sign Link. Zetaleap generates a live signing link with SHA-256 audit trail and automatic expiry.

### 6. Verify Zetaleap output & Respond payload in Run details

In Power Automate Run details, inspect both steps: Zetaleap returns status 200 with the live signing link and token, and Respond confirms the exact JSON returned to Power Apps.

### Power Apps formulas

**OnSelect**

```powerapps
Set(varSign, ParseJSON(ZetaleapEsignPortal.Run(txtContractTitle.Text, txtContractBody.Text).result))
```

**Text**

```powerapps
Text(varSign.data.signingUrl)
```

**OnSelect**

```powerapps
Launch(Text(varSign.data.signingUrl))
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
