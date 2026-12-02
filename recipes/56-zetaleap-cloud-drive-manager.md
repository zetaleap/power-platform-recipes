---
title: "Create Cloud Folders from Power Apps — Zetaleap Drive File Manager, No Code"
description: "Create color-coded client folders in Zetaleap Drive straight from Power Apps and list their contents in a gallery — a simple cloud document portal — using Zetaleap actions in Power Automate. No code."
recipe: 56
category: Operations
duration: 1:20
publish_at: 2026-12-06T14:00:00+03:00
youtube_id: KIFAJ6jWTnY
---

# Create Cloud Folders from Power Apps — Zetaleap Drive File Manager, No Code

Create color-coded client folders in Zetaleap Drive straight from Power Apps and list their contents in a gallery — a simple cloud document portal — using Zetaleap actions in Power Automate. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/KIFAJ6jWTnY/maxresdefault.jpg)](https://www.youtube.com/watch?v=KIFAJ6jWTnY)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/56-zetaleap-cloud-drive-manager/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with FolderName input
- Add the Zetaleap Create Folder in Drive action and map the inputs
- Wire the button, Drive Gallery & Provision Status formulas in Power Apps
- Provision a color-coded client folder live

## Chapters

- [00:00](https://www.youtube.com/watch?v=KIFAJ6jWTnY&t=0s) Intro
- [00:11](https://www.youtube.com/watch?v=KIFAJ6jWTnY&t=11s) Create the flow & add Zetaleap Create Folder in Drive action
- [00:25](https://www.youtube.com/watch?v=KIFAJ6jWTnY&t=25s) Return Drive folder JSON and save
- [00:36](https://www.youtube.com/watch?v=KIFAJ6jWTnY&t=36s) Wire button, Drive Gallery & Provision Status formulas
- [00:49](https://www.youtube.com/watch?v=KIFAJ6jWTnY&t=49s) Run it — provision a color-coded client folder live & verify the Respond payload
- [01:09](https://www.youtube.com/watch?v=KIFAJ6jWTnY&t=69s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapDriveManager` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `FolderName` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap drive folder** and pick **Create Folder in Zetaleap Drive**. Map the fields:

| Field | Value |
|---|---|
| Folder Name * | `FolderName` (dynamic content) |

Optional (advanced parameters): **Folder Hex Color** = `#2563eb`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

the Zetaleap action's **Body** (dynamic content).

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapDriveManager`), then set these properties:

**btnCreateFolder.OnSelect**

```powerapps
Set(varDrv, ParseJSON(ZetaleapDriveManager.Run(txtFolderName.Text).result))
```

**galDriveItems.Items**

```powerapps
Table(varDrv.folders)
```

**lblDriveStatus.Text**

```powerapps
If(Boolean(varDrv.success), "Folder Provisioned", "Error")
```

### 5. Run it

Sample input used in the video:

`FolderName`

```text
2026-Q4-Northwind-Deliverables
```

### Sample response

```json
{
  "success": true,
  "folder": {"id":"fld_89a2c4","name":"2026-Q4-Northwind-Deliverables","color":"#2563eb"}
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
