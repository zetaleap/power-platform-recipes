---
title: "Create & Extract ZIP Files in Power Automate — In-Memory ZIP Pack & Unpack, No Code"
description: "Bundle several files into a ZIP archive in memory — or unpack an incoming ZIP attachment — and save it to SharePoint, using one Zetaleap action. No OneDrive extract, no temp folders, no code."
recipe: 49
category: Data & JSON
duration: 1:30
publish_at: 2026-12-05T10:00:00+03:00
youtube_id: 
---

# Create & Extract ZIP Files in Power Automate — In-Memory ZIP Pack & Unpack, No Code

Bundle several files into a ZIP archive in memory — or unpack an incoming ZIP attachment — and save it to SharePoint, using one Zetaleap action. No OneDrive extract, no temp folders, no code.

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap In-Memory ZIP Archive action and map the inputs
- Wire the button, Archive Name & File Count formulas in Power Apps
- Bundle 3 audit files into q4-audit-pack.zip

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapZipArchive` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `ArchiveName` | Text |
| `FilesJson` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap zip archive** and pick **Pack or Unpack ZIP Archive in Memory**. Map the fields:

| Field | Value |
|---|---|
| Mode | pack |
| Output Archive Name | `ArchiveName` (dynamic content) |
| Files to Pack | `json(triggerBody()?['text_1'])` (expression) |

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Pack_or_Unpack_ZIP_Archive_in_Memory')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapZipArchive`), then set these properties:

**btnPackZip.OnSelect**

```powerapps
Set(varZip, ParseJSON(ZetaleapZipArchive.Run(txtZipName.Text, JSON(colFiles)).result))
```

**lblArchiveName.Text**

```powerapps
Text(varZip.data.archiveName)
```

**lblFileCount.Text**

```powerapps
Text(varZip.data.fileCount) & " Files Packed · Ready"
```

### 5. Run it

Sample input used in the video:

`ArchiveName`

```text
q4-audit-pack.zip
```

`FilesJson`

```text
1. summary.txt (Q4 Compliance Summary)\n2. metrics.json (Revenue & KPI Snapshot)\n3. readme.md (Bundle Verification Guide)
```

### Sample response

```json
{
  "success": true,
  "data": {
    "mode": "pack",
    "archiveName": "q4-audit-pack.zip",
    "fileCount": 3,
    "zipBase64": "UEsDBBQAAAgIAAAAIQAAAAAAAgAAAAAAAAAO..."
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
