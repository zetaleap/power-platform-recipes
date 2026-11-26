---
title: "Compare Contract Clauses in Power Apps — Redline Diff with Changes Marked, No Code"
description: "Compare two versions of a contract clause and get a word-level redline — additions in green, deletions struck through — plus a similarity score, using one Zetaleap action. Ready for Power Apps HtmlText, legal review emails or PDF. No code."
recipe: 26
publish_at: 2026-11-30T14:00:00+03:00
youtube_id: ZjQwjXa7J0A
---

# Compare Contract Clauses in Power Apps — Redline Diff with Changes Marked, No Code

Compare two versions of a contract clause and get a word-level redline — additions in green, deletions struck through — plus a similarity score, using one Zetaleap action. Ready for Power Apps HtmlText, legal review emails or PDF. No code.

<div class="video"><iframe src="https://www.youtube-nocookie.com/embed/ZjQwjXa7J0A" title="Compare Contract Clauses in Power Apps — Redline Diff with Changes Marked, No Code" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe></div>

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with 2 Text inputs
- Add the Zetaleap Contract Clause Redline action and map the inputs
- Wire the button, Redline HtmlText & Similarity formulas in Power Apps
- Highlight exact legal additions and deletions

## Chapters

- [00:00](https://www.youtube.com/watch?v=ZjQwjXa7J0A&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=ZjQwjXa7J0A&t=12s) Create the flow & add Zetaleap Contract Clause Redline action
- [00:29](https://www.youtube.com/watch?v=ZjQwjXa7J0A&t=29s) Return the redline JSON via fx expression and save
- [00:41](https://www.youtube.com/watch?v=ZjQwjXa7J0A&t=41s) Wire button, Redline HtmlText & Similarity formulas
- [00:54](https://www.youtube.com/watch?v=ZjQwjXa7J0A&t=54s) Run it — highlight exact legal additions and deletions
- [01:06](https://www.youtube.com/watch?v=ZjQwjXa7J0A&t=66s) Verify Zetaleap output & Respond payload in Run details
- [01:17](https://www.youtube.com/watch?v=ZjQwjXa7J0A&t=77s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapContractRedline` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `OriginalText` | Text |
| `RevisedText` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap redline** and pick **Compare Contract Clauses and Generate Redline Diff HTML**. Map the fields:

| Field | Value |
|---|---|
| Original Text * | `OriginalText` (dynamic content) |
| Revised Text * | `RevisedText` (dynamic content) |

Optional (advanced parameters): **Document or Clause Title** = `Payment & Termination Clause`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Compare_Contract_Clauses_and_Generate_Redline_Diff_HTML')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapContractRedline`), then set these properties:

**btnCompare.OnSelect**

```powerapps
Set(varRed, ParseJSON(ZetaleapContractRedline.Run(txtOrig.Text, txtRev.Text).result))
```

**htmlRedline.HtmlText**

```powerapps
Text(varRed.data.redlineHtml)
```

**lblSimilarity.Text**

```powerapps
Text(varRed.data.similarityPercent) & "% Similar · +" & Text(varRed.data.addedWords)
```

### 5. Run it

Sample input used in the video:

`OriginalText`

```text
Payment is due within 30 calendar days of invoice receipt. Late balances accrue interest at 1.5% per month. Either party may terminate this agreement with 60 days written notice.
```

`RevisedText`

```text
Payment is due within 45 business days of invoice approval. Late balances accrue interest at 1.0% per month after a 10-day grace period. Either party may terminate this agreement with 30 days written notice.
```

### Sample response

```json
{
  "success": true,
  "data": {
    "identical": false,
    "similarityPercent": 73,
    "addedWords": 11,
    "removedWords": 6,
    "redlineHtml": "&lt;div&gt;...&lt;del&gt;30&lt;/del&gt;&lt;ins&gt;45&lt;/ins&gt;...&lt;/div&gt;"
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
