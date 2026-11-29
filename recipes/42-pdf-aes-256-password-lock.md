---
title: "Password-Protect PDFs with AES-256 in Power Automate — Lock & Unlock, No Code"
description: "Encrypt a PDF with an AES-256 password — payslips, HR letters, statements — or unlock an incoming protected PDF, and attach it straight to Outlook, using one Zetaleap action. No code."
recipe: 42
category: Documents & PDF
duration: 1:30
publish_at: 2026-12-03T16:00:00+03:00
youtube_id: YT25W-VuU4Y
---

# Password-Protect PDFs with AES-256 in Power Automate — Lock & Unlock, No Code

Encrypt a PDF with an AES-256 password — payslips, HR letters, statements — or unlock an incoming protected PDF, and attach it straight to Outlook, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/YT25W-VuU4Y/maxresdefault.jpg)](https://www.youtube.com/watch?v=YT25W-VuU4Y)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/42-pdf-aes-256-password-lock/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap AES-256 PDF Protect / Unlock action and map the inputs
- Wire the button, Encryption Badge & Byte Size formulas in Power Apps
- Lock an HR payslip with AES-256 encryption

## Chapters

- [00:00](https://www.youtube.com/watch?v=YT25W-VuU4Y&t=0s) Intro
- [00:13](https://www.youtube.com/watch?v=YT25W-VuU4Y&t=13s) Create the flow & add Zetaleap AES-256 PDF Protect / Unlock action
- [00:32](https://www.youtube.com/watch?v=YT25W-VuU4Y&t=32s) Return protected PDF JSON via fx expression and save
- [00:45](https://www.youtube.com/watch?v=YT25W-VuU4Y&t=45s) Wire button, Encryption Badge & Byte Size formulas
- [00:58](https://www.youtube.com/watch?v=YT25W-VuU4Y&t=58s) Run it — lock an HR payslip with AES-256 encryption & verify the Respond payload
- [01:20](https://www.youtube.com/watch?v=YT25W-VuU4Y&t=80s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapProtectPdf` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `PdfBase64` | Text |
| `PdfPassword` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap aes-256** and pick **Encrypt PDF with AES-256 Password or Unlock Protected PDF**. Map the fields:

| Field | Value |
|---|---|
| Source PDF Base64 * | `PdfBase64` (dynamic content) |
| PDF Password * | `PdfPassword` (dynamic content) |

Optional (advanced parameters): **Operation Mode** = `encrypt (AES-256)`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Encrypt_PDF_with_AES-256_Password_or_Unlock_Protected_PDF')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapProtectPdf`), then set these properties:

**btnEncryptPdf.OnSelect**

```powerapps
Set(varLock, ParseJSON(ZetaleapProtectPdf.Run(varPayslipPdf, txtPin.Text).result))
```

**lblEncryption.Text**

```powerapps
Text(varLock.encryption) & " Encrypted"
```

**lblOutputBytes.Text**

```powerapps
Text(Value(varLock.byteSize), "#,##0") & " bytes"
```

### 5. Run it

Sample input used in the video:

`PdfBase64`

```text
Payslip-2026-11-Employee-042.pdf
```

`PdfPassword`

```text
•••••••••••• (Demo PIN)
```

### Sample response

```json
{
  "success": true,
  "mode": "encrypt",
  "encryption": "AES-256",
  "byteSize": 24890,
  "pdfBase64": "JVBERi0xLjcg..."
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
