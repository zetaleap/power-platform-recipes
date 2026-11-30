---
title: "Parse .EML Emails & Extract Attachments in Power Automate — No Outlook, No Code"
description: "Parse RFC 5322 .eml files — from, to, subject, body — and extract their attachments as Base64 from SharePoint archives or legal discovery folders, using one Zetaleap action. No Outlook desktop, no code."
recipe: 50
category: Data & JSON
duration: 1:28
publish_at: 2026-12-05T12:00:00+03:00
youtube_id: ARJYKMQQWAg
---

# Parse .EML Emails & Extract Attachments in Power Automate — No Outlook, No Code

Parse RFC 5322 .eml files — from, to, subject, body — and extract their attachments as Base64 from SharePoint archives or legal discovery folders, using one Zetaleap action. No Outlook desktop, no code.

[![Watch on YouTube](https://i.ytimg.com/vi/ARJYKMQQWAg/maxresdefault.jpg)](https://www.youtube.com/watch?v=ARJYKMQQWAg)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/50-parse-eml-email-attachments/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with RawEmlText input
- Add the Zetaleap EML Email Parser action and map the inputs
- Wire the button, Subject label & Attachments Gallery formulas in Power Apps
- Extract headers & po-lines.csv attachment

## Chapters

- [00:00](https://www.youtube.com/watch?v=ARJYKMQQWAg&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=ARJYKMQQWAg&t=12s) Create the flow & add Zetaleap EML Email Parser action
- [00:30](https://www.youtube.com/watch?v=ARJYKMQQWAg&t=30s) Return parsed email JSON via fx expression and save
- [00:42](https://www.youtube.com/watch?v=ARJYKMQQWAg&t=42s) Wire button, Subject label & Attachments Gallery formulas
- [00:55](https://www.youtube.com/watch?v=ARJYKMQQWAg&t=55s) Run it — extract headers & po-lines.csv attachment
- [01:07](https://www.youtube.com/watch?v=ARJYKMQQWAg&t=67s) Verify Zetaleap output & Respond payload in Run details
- [01:17](https://www.youtube.com/watch?v=ARJYKMQQWAg&t=77s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapParseEml` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `RawEmlText` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap eml email** and pick **Parse RFC 5322 EML Email Message and Extract Attachments**. Map the fields:

| Field | Value |
|---|---|
| Raw RFC-5322 EML MIME String | `RawEmlText` (dynamic content) |

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Parse_RFC_5322_EML_Email_Message_and_Extract_Attachments')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapParseEml`), then set these properties:

**btnParseEml.OnSelect**

```powerapps
Set(varEml, ParseJSON(ZetaleapParseEml.Run(txtRawEml.Text).result))
```

**lblEmailSubject.Text**

```powerapps
Text(varEml.data.headers.subject)
```

**galAttachments.Items**

```powerapps
Table(varEml.data.attachments)
```

### 5. Run it

Sample input used in the video:

`RawEmlText`

```text
From: Procurement Desk <procurement@example.com>\nTo: Finance Approvals <finance@example.com>\nSubject: Q4 Enterprise Renewal PO-2026-884\nContent-Type: multipart/mixed; boundary="ZLBOUND"\n\nPlease find attached the signed Q4 purchase order...\n--ZLBOUND [attachment: po-lines.csv]
```

### Sample response

```json
{
  "success": true,
  "data": {
    "headers": {"from":"Procurement Desk <procurement@example.com>","subject":"Q4 Enterprise Renewal PO-2026-884"},
    "attachmentCount": 1,
    "attachments": [{"fileName":"po-lines.csv","contentType":"text/csv","contentBase64":"U0tVLFF0eSxVbml0..."}]
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
