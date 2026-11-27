---
title: "Decode JWT Claims & Build Safe OData Filters in Power Automate — No Code"
description: "Inspect a JWT token — header, roles, tenant ID and expiry — or build injection-safe OData filter strings for SharePoint and Dataverse with quotes escaped automatically, using one Zetaleap action. No code."
recipe: 35
category: Security & Compliance
duration: 1:31
publish_at: 2026-12-02T12:00:00+03:00
youtube_id: jTWXbFdqV9A
---

# Decode JWT Claims & Build Safe OData Filters in Power Automate — No Code

Inspect a JWT token — header, roles, tenant ID and expiry — or build injection-safe OData filter strings for SharePoint and Dataverse with quotes escaped automatically, using one Zetaleap action. No code.

[![Watch on YouTube](https://i.ytimg.com/vi/jTWXbFdqV9A/maxresdefault.jpg)](https://www.youtube.com/watch?v=jTWXbFdqV9A)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/35-jwt-claims-odata-builder/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with JwtToken input
- Add the Zetaleap OData & JWT Inspector action and map the inputs
- Wire the button, Role Claim & Expiry UTC formulas in Power Apps
- Decode claims, tenant ID & token expiry

## Chapters

- [00:00](https://www.youtube.com/watch?v=jTWXbFdqV9A&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=jTWXbFdqV9A&t=12s) Create the flow & add Zetaleap OData & JWT Inspector action
- [00:30](https://www.youtube.com/watch?v=jTWXbFdqV9A&t=30s) Return decoded claims JSON via fx expression and save
- [00:43](https://www.youtube.com/watch?v=jTWXbFdqV9A&t=43s) Wire button, Role Claim & Expiry UTC formulas
- [00:57](https://www.youtube.com/watch?v=jTWXbFdqV9A&t=57s) Run it — decode claims, tenant ID & token expiry
- [01:09](https://www.youtube.com/watch?v=jTWXbFdqV9A&t=69s) Verify Zetaleap output & Respond payload in Run details
- [01:20](https://www.youtube.com/watch?v=jTWXbFdqV9A&t=80s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapJwtOdata` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `JwtToken` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap inspect jwt** and pick **Build Escaped OData Filter Expression or Inspect JWT Claims**. Map the fields:

| Field | Value |
|---|---|
| Mode | jwt |
| JWT Token | `JwtToken` (dynamic content) |

Optional (advanced parameters): **Logical Join (OData mode)** = `and`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Build_Escaped_OData_Filter_Expression_or_Inspect_JWT_Claims')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapJwtOdata`), then set these properties:

**btnInspectJwt.OnSelect**

```powerapps
Set(varJwt, ParseJSON(ZetaleapJwtOdata.Run(txtJwt.Text).result))
```

**lblClaimRole.Text**

```powerapps
Text(varJwt.data.claims.role)
```

**lblExpiryUtc.Text**

```powerapps
Text(varJwt.data.expiresAtUtc)
```

### 5. Run it

Sample input used in the video:

`JwtToken`

```text
eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ1c3JfODQyMSIsIm5hbWUiOiJBbGV4IE1vcmdhbiIsInJvbGUiOiJQb3dlclBsYXRmb3JtQWRtaW4iLCJ0aWQiOiJ6ZXRhbGVhcC1kZWZhdWx0IiwiZXhwIjoxODkzNDU2MDAwfQ.demo_sig
```

### Sample response

```json
{
  "success": true,
  "data": {
    "mode": "jwt",
    "header": {"alg":"HS256","typ":"JWT"},
    "claims": {"sub":"usr_8421","name":"Alex Morgan","role":"PowerPlatformAdmin"},
    "isExpired": false,
    "expiresAtUtc": "2030-01-01T00:00:00.000Z"
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
