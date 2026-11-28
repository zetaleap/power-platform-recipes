---
title: "Parse MT940 & CAMT.053 Bank Statements in Power Automate — Reconciliation, No Code"
description: "Parse SWIFT MT940 and ISO 20022 CAMT.053 bank statements into balances and ledger lines — IBAN, credits, debits, remittance text — ready for ERP reconciliation, using one Zetaleap action. No code."
recipe: 39
category: Finance
duration: 1:35
publish_at: 2026-12-03T10:00:00+03:00
youtube_id: wrUddIBIA6M
---

# Parse MT940 & CAMT.053 Bank Statements in Power Automate — Reconciliation, No Code

Parse SWIFT MT940 and ISO 20022 CAMT.053 bank statements into balances and ledger lines — IBAN, credits, debits, remittance text — ready for ERP reconciliation, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/wrUddIBIA6M/maxresdefault.jpg)](https://www.youtube.com/watch?v=wrUddIBIA6M)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/39-mt940-camt053-bank-parser/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with StatementText input
- Add the Zetaleap SWIFT MT940 / CAMT.053 Parser action and map the inputs
- Wire the button, Account IBAN & Transactions Gallery formulas in Power Apps
- Parse MT940 opening balance & ledger entries

## Chapters

- [00:00](https://www.youtube.com/watch?v=wrUddIBIA6M&t=0s) Intro
- [00:16](https://www.youtube.com/watch?v=wrUddIBIA6M&t=16s) Create the flow & add Zetaleap SWIFT MT940 / CAMT.053 Parser action
- [00:36](https://www.youtube.com/watch?v=wrUddIBIA6M&t=36s) Return parsed ledger JSON via fx expression and save
- [00:48](https://www.youtube.com/watch?v=wrUddIBIA6M&t=48s) Wire button, Account IBAN & Transactions Gallery formulas
- [01:01](https://www.youtube.com/watch?v=wrUddIBIA6M&t=61s) Run it — parse MT940 opening balance & ledger entries
- [01:13](https://www.youtube.com/watch?v=wrUddIBIA6M&t=73s) Verify Zetaleap output & Respond payload in Run details
- [01:25](https://www.youtube.com/watch?v=wrUddIBIA6M&t=85s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapBankStatement` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `StatementText` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap bank statement** and pick **Parse SWIFT MT940 or ISO 20022 CAMT 053 Bank Statement**. Map the fields:

| Field | Value |
|---|---|
| Raw MT940 or CAMT053 XML Text | `StatementText` (dynamic content) |

Optional (advanced parameters): **Generate XLSX Workbook** = `Yes`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Parse_SWIFT_MT940_or_ISO_20022_CAMT_053_Bank_Statement')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapBankStatement`), then set these properties:

**btnParseBank.OnSelect**

```powerapps
Set(varBank, ParseJSON(ZetaleapBankStatement.Run(txtMt940.Text).result))
```

**lblAccountIban.Text**

```powerapps
Text(varBank.data.accountIdentifier)
```

**galTransactions.Items**

```powerapps
Table(varBank.data.transactions)
```

### 5. Run it

Sample input used in the video:

`StatementText`

```text
:20:STMT20261123\n:25:DE89370400440532013000\n:28C:00042/001\n:60F:C261122EUR125000,00\n:61:2611231123C18500,00NTRFINV2026881\n:86:Payment INV-2026-881 Northwind GmbH\n:61:2611231123D4250,00NTRFCLD202611\n:86:Cloud Infrastructure Subscription\n:62F:C261123EUR139250,00
```

### Sample response

```json
{
  "success": true,
  "data": {
    "format": "MT940",
    "accountIdentifier": "DE89370400440532013000",
    "currency": "EUR",
    "openingBalance": {"signedAmount": 125000},
    "summary": {"transactionCount": 2, "totalCredits": 18500, "totalDebits": 4250}
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
