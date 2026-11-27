---
title: "Validate Email Domains (MX, SPF, DMARC) & Tax IDs in Power Apps — No Code"
description: "Check an email address live — syntax, disposable mail, MX, SPF and DMARC records — and validate a corporate tax ID checksum in one step, using one Zetaleap action. Block fake signups and typos in Power Apps forms. No code."
recipe: 32
category: Operations
duration: 1:30
publish_at: 2026-12-01T16:00:00+03:00
youtube_id: FA3Hht3goSQ
---

# Validate Email Domains (MX, SPF, DMARC) & Tax IDs in Power Apps — No Code

Check an email address live — syntax, disposable mail, MX, SPF and DMARC records — and validate a corporate tax ID checksum in one step, using one Zetaleap action. Block fake signups and typos in Power Apps forms. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/FA3Hht3goSQ/maxresdefault.jpg)](https://www.youtube.com/watch?v=FA3Hht3goSQ)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/32-email-dns-tax-id-validator/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Email DNS & Tax ID Validator action and map the inputs
- Wire the button, DNS Status & Tax Checksum formulas in Power Apps
- Verify live MX, SPF, DMARC & checksum rules

## Chapters

- [00:00](https://www.youtube.com/watch?v=FA3Hht3goSQ&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=FA3Hht3goSQ&t=13s) Create the flow & add Zetaleap Email DNS & Tax ID Validator action
- [00:31](https://www.youtube.com/watch?v=FA3Hht3goSQ&t=31s) Return the validation JSON via fx expression and save
- [00:43](https://www.youtube.com/watch?v=FA3Hht3goSQ&t=43s) Wire button, DNS Status & Tax Checksum formulas
- [00:56](https://www.youtube.com/watch?v=FA3Hht3goSQ&t=56s) Run it — verify live MX, SPF, DMARC & checksum rules
- [01:08](https://www.youtube.com/watch?v=FA3Hht3goSQ&t=68s) Verify Zetaleap output & Respond payload in Run details
- [01:19](https://www.youtube.com/watch?v=FA3Hht3goSQ&t=79s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapTrustValidator` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `EmailAddress` | Text |
| `TaxIdNumber` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap disposable mail** and pick **Validate Email DNS Records Disposable Mail and Tax ID**. Map the fields:

| Field | Value |
|---|---|
| Email Address | `EmailAddress` (dynamic content) |
| 10-Digit VKN or 11-Digit TCKN | `TaxIdNumber` (dynamic content) |

Optional (advanced parameters): **Domain Name** = `(auto-extracted from email)`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Validate_Email_DNS_Records_Disposable_Mail_and_Tax_ID')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapTrustValidator`), then set these properties:

**btnValidate.OnSelect**

```powerapps
Set(varTrust, ParseJSON(ZetaleapTrustValidator.Run(txtEmail.Text, txtTaxId.Text).result))
```

**lblDnsScore.Text**

```powerapps
If(Boolean(varTrust.data.dns.hasMx), "MX + SPF + DMARC Pass", "No MX")
```

**lblTaxStatus.Text**

```powerapps
Text(varTrust.data.taxId.reason)
```

### 5. Run it

Sample input used in the video:

`EmailAddress`

```text
billing@zetaleap.com
```

`TaxIdNumber`

```text
1234567890
```

### Sample response

```json
{
  "success": true,
  "data": {
    "email": {"validSyntax": true, "isDisposable": false, "domain": "zetaleap.com"},
    "dns": {"hasMx": true, "hasSpf": true, "hasDmarc": true},
    "taxId": {"valid": false, "reason": "10th VKN check digit failed official modulo algorithm."}
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
