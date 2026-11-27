---
title: "Add 2FA TOTP Codes to Power Apps — Authenticator QR & 6-Digit Verification, No Code"
description: "Provision a two-factor authenticator secret with a scannable QR code and verify RFC 6238 six-digit codes, so high-value approvals and wire transfers in Power Apps get a second factor, using one Zetaleap action. No code."
recipe: 34
category: Security & Compliance
duration: 1:31
publish_at: 2026-12-02T10:00:00+03:00
youtube_id: Kx7RjcI8x_k
---

# Add 2FA TOTP Codes to Power Apps — Authenticator QR & 6-Digit Verification, No Code

Provision a two-factor authenticator secret with a scannable QR code and verify RFC 6238 six-digit codes, so high-value approvals and wire transfers in Power Apps get a second factor, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/Kx7RjcI8x_k/maxresdefault.jpg)](https://www.youtube.com/watch?v=Kx7RjcI8x_k)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/34-2fa-totp-authenticator/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with AccountEmail input
- Add the Zetaleap 2FA TOTP Authenticator action and map the inputs
- Wire the button, QR Image & Base32 Secret formulas in Power Apps
- Generate a live Authenticator QR & 6-digit code

## Chapters

- [00:00](https://www.youtube.com/watch?v=Kx7RjcI8x_k&t=0s) Intro
- [00:14](https://www.youtube.com/watch?v=Kx7RjcI8x_k&t=14s) Create the flow & add Zetaleap 2FA TOTP Authenticator action
- [00:32](https://www.youtube.com/watch?v=Kx7RjcI8x_k&t=32s) Return TOTP secret & QR JSON via fx expression
- [00:44](https://www.youtube.com/watch?v=Kx7RjcI8x_k&t=44s) Wire button, QR Image & Base32 Secret formulas
- [00:58](https://www.youtube.com/watch?v=Kx7RjcI8x_k&t=58s) Run it — generate a live Authenticator QR & 6-digit code
- [01:09](https://www.youtube.com/watch?v=Kx7RjcI8x_k&t=69s) Verify Zetaleap output & Respond payload in Run details
- [01:20](https://www.youtube.com/watch?v=Kx7RjcI8x_k&t=80s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapTotpAuth` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `AccountEmail` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap authenticator** and pick **Provision or Verify RFC 6238 Two-Factor Authenticator Code**. Map the fields:

| Field | Value |
|---|---|
| Mode | provision |
| Account Email | `AccountEmail` (dynamic content) |

Optional (advanced parameters): **Issuer Name** = `Zetaleap`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Provision_or_Verify_RFC_6238_Two-Factor_Authenticator_Code')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapTotpAuth`), then set these properties:

**btnProvision2FA.OnSelect**

```powerapps
Set(varOtp, ParseJSON(ZetaleapTotpAuth.Run(txtAccount.Text).result))
```

**imgTotpQr.Image**

```powerapps
Text(varOtp.data.qrDataUri)
```

**lblBase32Secret.Text**

```powerapps
Text(varOtp.data.secret)
```

### 5. Run it

Sample input used in the video:

`AccountEmail`

```text
ops.admin@example.com
```

### Sample response

```json
{
  "success": true,
  "data": {
    "mode": "provision",
    "secret": "OGCE422I2NDRB3D36SUUBSGPNU",
    "currentCode": "054499",
    "periodSeconds": 30,
    "qrDataUri": "data:image/svg+xml;base64,PHN2Zy..."
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
