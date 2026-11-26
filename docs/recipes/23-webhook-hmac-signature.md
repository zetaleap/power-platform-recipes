---
title: "Sign & Verify Webhooks with HMAC SHA-256 in Power Automate — Hex & Base64, No Code"
description: "Sign outgoing API payloads and verify incoming webhook signatures with HMAC SHA-256 or SHA-512 — hex and Base64 digests plus a ready X-Signature header — using one Zetaleap action. No Azure Function, no code."
recipe: 23
publish_at: 2026-11-29T18:00:00+03:00
youtube_id: 7g-rDuu4qFI
---

# Sign & Verify Webhooks with HMAC SHA-256 in Power Automate — Hex & Base64, No Code

Sign outgoing API payloads and verify incoming webhook signatures with HMAC SHA-256 or SHA-512 — hex and Base64 digests plus a ready X-Signature header — using one Zetaleap action. No Azure Function, no code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/7g-rDuu4qFI" title="Sign &amp; Verify Webhooks with HMAC SHA-256 in Power Automate — Hex &amp; Base64, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Webhook HMAC Signature action and map the inputs
- Wire the button, Hex Digest & Base64 Digest formulas in Power Apps
- Compute live SHA-256 hex & Base64 signatures

## Chapters

- [00:00](https://www.youtube.com/watch?v=7g-rDuu4qFI&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=7g-rDuu4qFI&t=13s) Create the flow & add Zetaleap Webhook HMAC Signature action
- [00:31](https://www.youtube.com/watch?v=7g-rDuu4qFI&t=31s) Return the HMAC signature JSON and save
- [00:42](https://www.youtube.com/watch?v=7g-rDuu4qFI&t=42s) Wire button, Hex Digest & Base64 Digest formulas
- [00:55](https://www.youtube.com/watch?v=7g-rDuu4qFI&t=55s) Run it — compute live SHA-256 hex & Base64 signatures
- [01:08](https://www.youtube.com/watch?v=7g-rDuu4qFI&t=68s) Verify Zetaleap output & Respond payload in Run details
- [01:20](https://www.youtube.com/watch?v=7g-rDuu4qFI&t=80s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapWebhookHmac` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `RawPayload` | Text |
| `SecretKey` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap hmac** and pick **Sign Payload or Verify Webhook HMAC Signature**. Map the fields:

| Field | Value |
|---|---|
| Raw Request Body * | `RawPayload` (dynamic content) |
| Webhook Signing Secret * | `SecretKey` (dynamic content) |

Optional (advanced parameters): **Hash Algorithm** = `SHA-256`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

the Zetaleap action's **Body** (dynamic content).

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapWebhookHmac`), then set these properties:

**btnSignPayload.OnSelect**

```powerapps
Set(varHmac, ParseJSON(ZetaleapWebhookHmac.Run(txtPayload.Text, txtSecret.Text).result))
```

**lblSignatureHex.Text**

```powerapps
Text(varHmac.signatureHex)
```

**lblSignatureB64.Text**

```powerapps
Text(varHmac.signatureBase64)
```

### 5. Run it

Sample input used in the video:

`RawPayload`

```text
{"event":"invoice.paid","invoiceId":"INV-2026-881","amount":12450.00}
```

`SecretKey`

```text
demo_signing_key_2026_test
```

### Sample response

```json
{
  "success": true,
  "algorithm": "SHA-256",
  "signatureHex": "7e050a2b31938418ea50868930b8173feb66b1dc4cde532d65aded00b5be4b6c",
  "signatureBase64": "fgUKKzGThBjqUIaJMLgXP+tmsdxM3lMtZa3tALW+S2w=",
  "headerShaPrefix": "sha256=7e050a2b31938418ea50868930b8173feb66b1dc4cde532d65aded00b5be4b6c"
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
