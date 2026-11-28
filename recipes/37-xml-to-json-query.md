---
title: "Convert XML to JSON in Power Automate — Parse ERP & SOAP Without xpath, No Code"
description: "Convert ERP and SOAP XML payloads to clean JSON — or JSON back to XML — and query fields with built-in filters, using one Zetaleap action. No fragile xml() and xpath() expressions, no code."
recipe: 37
category: Data & JSON
duration: 1:28
publish_at: 2026-12-02T16:00:00+03:00
youtube_id: nmaDf5B0eSk
---

# Convert XML to JSON in Power Automate — Parse ERP & SOAP Without xpath, No Code

Convert ERP and SOAP XML payloads to clean JSON — or JSON back to XML — and query fields with built-in filters, using one Zetaleap action. No fragile xml() and xpath() expressions, no code.

[![Watch on YouTube](https://i.ytimg.com/vi/nmaDf5B0eSk/maxresdefault.jpg)](https://www.youtube.com/watch?v=nmaDf5B0eSk)

📖 Read it on the site: [docs.zetaleap.com](https://docs.zetaleap.com/recipes/37-xml-to-json-query/)

## What you'll learn

- Create a Power Automate flow (Power Apps V2 trigger) with XmlPayload input
- Add the Zetaleap XML & JSON Converter action and map the inputs
- Wire the button, JSON Output & Customer field formulas in Power Apps
- Parse an ERP order XML into structured JSON

## Chapters

- [00:00](https://www.youtube.com/watch?v=nmaDf5B0eSk&t=0s) Intro
- [00:12](https://www.youtube.com/watch?v=nmaDf5B0eSk&t=12s) Create the flow & add Zetaleap XML & JSON Converter action
- [00:30](https://www.youtube.com/watch?v=nmaDf5B0eSk&t=30s) Return converted JSON via fx expression and save
- [00:42](https://www.youtube.com/watch?v=nmaDf5B0eSk&t=42s) Wire button, JSON Output & Customer field formulas
- [00:55](https://www.youtube.com/watch?v=nmaDf5B0eSk&t=55s) Run it — parse an ERP order XML into structured JSON
- [01:06](https://www.youtube.com/watch?v=nmaDf5B0eSk&t=66s) Verify Zetaleap output & Respond payload in Run details
- [01:17](https://www.youtube.com/watch?v=nmaDf5B0eSk&t=77s) Need help or a custom solution?

## Prerequisites

- A Zetaleap account and the **Zetaleap** connector in Power Automate — [zetaleap.com](https://zetaleap.com)
- Power Automate (instant cloud flow with the **Power Apps (V2)** trigger)
- A Power Apps canvas app

## Step-by-step

### 1. Create the flow

Create an **instant cloud flow** named `ZetaleapXmlJson` with the **Power Apps (V2)** trigger and these inputs:

| Input | Type |
|---|---|
| `XmlPayload` | Text |

### 2. Add the Zetaleap action

Add an action, search for **zetaleap xml and json** and pick **Convert Between XML and JSON and Evaluate Filter Query**. Map the fields:

| Field | Value |
|---|---|
| Mode | xml_to_json |
| XML String | `XmlPayload` (dynamic content) |

Optional (advanced parameters): **Dot or Filter Query** = `Order.Items.Item`.

### 3. Return the result to Power Apps

Add **Respond to a Power App or flow**, add a **Text** output named `result` and set it to:

```text
string(outputs('Convert_Between_XML_and_JSON_and_Evaluate_Filter_Query')?['body'])
```

Save the flow.

### 4. Wire it up in Power Apps

Add the flow to your app (**Power Automate** pane → `ZetaleapXmlJson`), then set these properties:

**btnConvertXml.OnSelect**

```powerapps
Set(varXml, ParseJSON(ZetaleapXmlJson.Run(txtXml.Text).result))
```

**txtJsonOut.Text**

```powerapps
JSON(varXml.data.json)
```

**lblCustomer.Text**

```powerapps
Text(varXml.data.json.Order.Customer)
```

### 5. Run it

Sample input used in the video:

`XmlPayload`

```text
<Order id="ORD-2026-91">\n  <Customer>Northwind GmbH</Customer>\n  <Currency>EUR</Currency>\n  <Items>\n    <Item sku="ZL-ENT" qty="2" price="12500"/>\n    <Item sku="ZL-SUP" qty="1" price="3500"/>\n  </Items>\n</Order>
```

### Sample response

```json
{
  "success": true,
  "data": {
    "mode": "xml_to_json",
    "json": {"Order":{"@id":"ORD-2026-91","Customer":"Northwind GmbH","Currency":"EUR","Items":{"Item":[...]}}}
  }
}
```

## Need help or a custom solution?

Contact the Zetaleap Support Team: [support_team@zetaleap.com](mailto:support_team@zetaleap.com) · [zetaleap.com](https://zetaleap.com)
