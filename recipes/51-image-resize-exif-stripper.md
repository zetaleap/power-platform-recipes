---
title: "Resize Images & Remove EXIF GPS Data in Power Automate — WebP & Watermark, No Code"
description: "Resize and convert camera photos to WebP, add a watermark and strip EXIF metadata including GPS location — 4.8 MB down to 184 KB — for privacy-safe Dataverse and SharePoint libraries, using one Zetaleap action. No code."
recipe: 51
category: Security & Compliance
duration: 1:31
publish_at: 2026-12-05T14:00:00+03:00
youtube_id: 1Eya_pEmj2g
---

# Resize Images & Remove EXIF GPS Data in Power Automate — WebP & Watermark, No Code

Resize and convert camera photos to WebP, add a watermark and strip EXIF metadata including GPS location — 4.8 MB down to 184 KB — for privacy-safe Dataverse and SharePoint libraries, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/1Eya_pEmj2g/maxresdefault.jpg)](https://www.youtube.com/watch?v=1Eya_pEmj2g)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/51-image-resize-exif-stripper/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Image Resize & EXIF Stripper action and map the inputs
- Wire the button, Savings Badge & EXIF Status formulas in Power Apps
- Shrink a 4.8 MB camera photo & wipe GPS data

## Chapters

- [00:00](https://www.youtube.com/watch?v=1Eya_pEmj2g&t=0s) Intro
- [00:14](https://www.youtube.com/watch?v=1Eya_pEmj2g&t=14s) Create the flow & add Zetaleap Image Resize & EXIF Stripper action
- [00:32](https://www.youtube.com/watch?v=1Eya_pEmj2g&t=32s) Return optimized image JSON via fx expression and save
- [00:44](https://www.youtube.com/watch?v=1Eya_pEmj2g&t=44s) Wire button, Savings Badge & EXIF Status formulas
- [00:57](https://www.youtube.com/watch?v=1Eya_pEmj2g&t=57s) Run it — shrink a 4.8 MB camera photo & wipe GPS data
- [01:10](https://www.youtube.com/watch?v=1Eya_pEmj2g&t=70s) Verify Zetaleap output & Respond payload in Run details
- [01:20](https://www.youtube.com/watch?v=1Eya_pEmj2g&t=80s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapImageTools` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `ImageBase64` | Text |
| `WatermarkLabel` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap strip exif** and pick **Resize Convert Watermark Image and Strip EXIF Metadata**. Map the fields:

| Field | Value |
|---|---|
| Source Image Base64 * | `ImageBase64` (dynamic content) |
| Optional Watermark Label | `WatermarkLabel` (dynamic content) |

Optional (advanced parameters): **Target Format / Strip EXIF & GPS** = `webp (Q82) · Yes`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Resize_Convert_Watermark_Image_and_Strip_EXIF_Metadata')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapImageTools`), then set these properties:

**btnOptimizeImg.OnSelect**

```powerapps
Set(varImg, ParseJSON(ZetaleapImageTools.Run(varPhotoB64, txtStamp.Text).result))
```

**lblSavings.Text**

```powerapps
"WebP · " & Text(varImg.savingsPercent) & "% Smaller"
```

**lblExifStripped.Text**

```powerapps
If(Boolean(varImg.exifStripped), "EXIF & GPS Stripped", "Retained")
```

### 5. Run it

Sample input used in the video:

`ImageBase64`

```text
IMG_4821_Warehouse.jpg (4032x3024 · 4.8 MB)
```

`WatermarkLabel`

```text
ZETALEAP AUDIT · SITE 09
```

### Sample response

```json
{
  "success": true,
  "outputFormat": "webp",
  "width": 1280,
  "height": 960,
  "exifStripped": true,
  "savingsPercent": 96.2
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
