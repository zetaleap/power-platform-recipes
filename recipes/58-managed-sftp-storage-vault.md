---
title: "List SFTP Files in Power Apps — Managed SFTP & Storage Vault for Bank Files, No Code"
description: "Browse bank and ERP files synced from SFTP — MT940, CAMT.053, EDI CSV — in the Zetaleap Storage Vault, straight from Power Apps, and chain them into parsing flows, using one Zetaleap action. No SSH, no code."
recipe: 58
category: Operations
duration: 1:27
publish_at: 2026-12-06T18:00:00+03:00
youtube_id: CnBcYY49nAQ
---

# List SFTP Files in Power Apps — Managed SFTP & Storage Vault for Bank Files, No Code

Browse bank and ERP files synced from SFTP — MT940, CAMT.053, EDI CSV — in the Zetaleap Storage Vault, straight from Power Apps, and chain them into parsing flows, using one Zetaleap action. No SSH, no code.

[![Watch on YouTube](https://i.ytimg.com/vi/CnBcYY49nAQ/maxresdefault.jpg)](https://www.youtube.com/watch?v=CnBcYY49nAQ)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/58-managed-sftp-storage-vault/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with FilterPrefix input
- Add the Zetaleap List SFTP Storage Vault Files action and map the inputs
- Wire the button, Vault Files Gallery & Count Badge formulas in Power Apps
- Browse synced bank & ERP SFTP drops

## Chapters

- [00:00](https://www.youtube.com/watch?v=CnBcYY49nAQ&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=CnBcYY49nAQ&t=12s) Create the flow & add Zetaleap List SFTP Storage Vault Files action
- [00:28](https://www.youtube.com/watch?v=CnBcYY49nAQ&t=28s) Return synced SFTP file list JSON and save
- [00:39](https://www.youtube.com/watch?v=CnBcYY49nAQ&t=39s) Wire button, Vault Files Gallery & Count Badge formulas
- [00:51](https://www.youtube.com/watch?v=CnBcYY49nAQ&t=51s) Run it — browse synced bank & ERP SFTP drops
- [01:05](https://www.youtube.com/watch?v=CnBcYY49nAQ&t=65s) Verify Zetaleap output & Respond payload in Run details
- [01:16](https://www.youtube.com/watch?v=CnBcYY49nAQ&t=76s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapSftpVault` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `FilterPrefix` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap sftp vault** and pick **List Synced SFTP Files in Zetaleap Storage Vault**. Map the fields:

| Field | Value |
|---|---|

Optional (advanced parameters): **Managed SFTP Suite** = `ListSftpProfiles · ListSftpDirectory · DownloadSftpFile · ListSftpVaultFiles`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

the Zetaleap action's **Body** (dynamic content).

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapSftpVault`), then set these properties:

**btnSyncVault.OnSelect**

```powerapps
Set(varSftp, ParseJSON(ZetaleapSftpVault.Run(txtPrefix.Text).result))
```

**galVaultFiles.Items**

```powerapps
Table(varSftp.files)
```

**lblSyncedCount.Text**

```powerapps
CountRows(Table(varSftp.files)) & " Synced Vault Files"
```

### 5. Run it

Sample input used in the video:

`FilterPrefix`

```text
/inbound/bank-statements/
```

### Sample response

```json
{
  "success": true,
  "files": [{"name":"MT940_20261123_EUR.sta","profile":"Treasury-Bank-SFTP","size":49152},{"name":"CAMT053_20261123.xml",...}]
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
