---
title: "Extract Tables from Email HTML to JSON in Power Automate — Strip Replies, No Code"
description: "Clean incoming email HTML — strip quoted replies and signatures — and turn embedded HTML tables into structured JSON rows ready for SharePoint, Dataverse or Apply to each, using one Zetaleap action. No code."
recipe: 36
category: Data & JSON
duration: 1:28
publish_at: 2026-12-02T14:00:00+03:00
youtube_id: dDuMc1adZ5U
---

# Extract Tables from Email HTML to JSON in Power Automate — Strip Replies, No Code

Clean incoming email HTML — strip quoted replies and signatures — and turn embedded HTML tables into structured JSON rows ready for SharePoint, Dataverse or Apply to each, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/dDuMc1adZ5U/maxresdefault.jpg)](https://www.youtube.com/watch?v=dDuMc1adZ5U)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/36-email-html-table-extractor/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with EmailHtml input
- Add the Zetaleap Clean Email HTML & Table Extractor and map the inputs
- Wire the button, Clean Text & Extracted Table formulas in Power Apps
- Strip quoted replies & extract structured rows

## Chapters

- [00:00](https://www.youtube.com/watch?v=dDuMc1adZ5U&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=dDuMc1adZ5U&t=12s) Create the flow & add Zetaleap Clean Email HTML & Table Extractor
- [00:31](https://www.youtube.com/watch?v=dDuMc1adZ5U&t=31s) Return extracted tables JSON via fx expression
- [00:43](https://www.youtube.com/watch?v=dDuMc1adZ5U&t=43s) Wire button, Clean Text & Extracted Table formulas
- [00:56](https://www.youtube.com/watch?v=dDuMc1adZ5U&t=56s) Run it — strip quoted replies & extract structured rows
- [01:06](https://www.youtube.com/watch?v=dDuMc1adZ5U&t=66s) Verify Zetaleap output & Respond payload in Run details
- [01:17](https://www.youtube.com/watch?v=dDuMc1adZ5U&t=77s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapEmailTables` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `EmailHtml` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap clean email html** and pick **Clean Email HTML Strip Replies and Convert Tables to JSON**. Map the fields:

| Field | Value |
|---|---|
| Raw HTML Body * | `EmailHtml` (dynamic content) |

Optional (advanced parameters): **Strip Quoted Reply Thread / Signature** = `Yes · Yes`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Clean_Email_HTML_Strip_Replies_and_Convert_Tables_to_JSON')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapEmailTables`), then set these properties:

**btnExtract.OnSelect**

```powerapps
Set(varMail, ParseJSON(ZetaleapEmailTables.Run(txtEmailHtml.Text).result))
```

**lblCleanReply.Text**

```powerapps
Text(varMail.data.latestReplyOnlyText)
```

**galExtractedRows.Items**

```powerapps
Table(First(Table(varMail.data.tables)).Value.rows)
```

### 5. Run it

Sample input used in the video:

`EmailHtml`

```text
<p>Hi Finance Team, please review Q4 supplier quotes:</p>\n<table><tr><th>Supplier</th><th>Region</th><th>AmountEUR</th></tr>\n<tr><td>Northwind GmbH</td><td>DE</td><td>42500</td></tr>\n<tr><td>Contoso Systems</td><td>NL</td><td>28900</td></tr></table>\n<blockquote>On Mon wrote: Old reply...</blockquote>
```

### Sample response

```json
{
  "success": true,
  "data": {
    "latestReplyOnlyText": "Hi Finance Team, please review Q4 supplier quotes:...",
    "tableCount": 1,
    "tables": [{"headers":["Supplier","Region","AmountEUR"],"rows":[{"Supplier":"Northwind GmbH","Region":"DE","AmountEUR":"42500"}]}]
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
