# The CRM: sheet, stages, formulas and sources

Read at S1, and whenever the sheet needs a change. The sheet is the owner's, in the owner's own Google Drive. It starts from the "<Business> Leads CRM" that the `connect` skill makes (tabs `Leads`, `Customers`, `Sources`); this agent extends it and never rebuilds a sheet the owner already uses.

## 1. Tabs and columns

**`Leads`** (one row per lead; never delete a row):

| Column | What goes in it |
|---|---|
| `lead_id` | `L-0001`, `L-0002` … in order. The only way a lead is named outside the sheet |
| `date`, `time` | When the enquiry came (time helps measure the 5-minute reply) |
| `source` | From the `Sources` list only (Meta form, WhatsApp, call, website, Instagram, GMB, walk-in, IndiaMART, JustDial, event, referral, other) |
| `name`, `phone`, `city` | Phone as 10 digits for India; other countries with their code |
| `need` | What they asked, in a few words, in their language |
| `product` | From `products.md` names |
| `fit` | A, B or C (`sales-method.md` section 3) |
| `stage` | From this business's stage set (section 2), as a dropdown |
| `first_reply_at` | Time of the first reply (blank = not answered yet) |
| `last_contact` | Date of the last message or call |
| `next_action`, `next_date` | The one next step and its date |
| `next_message` | The text Claude prepared for the next WhatsApp, from the approved templates |
| `wa_link` | Formula, section 3: opens WhatsApp with `next_message` for the owner to send |
| `assigned_to` | A role or first name of the team member |
| `consent` | `yes` if they agreed to offers and updates; blank otherwise |
| `lost_reason` | From the list in `sales-method.md` section 7 |
| `notes` | Short, about the sale only |

**`Aaj`**: today's list, made by a formula (section 3), sorted A first, then by date. Nobody types in it.

**`Templates`**: `name,stage,source_or_product,language,text,approved_on`. Only approved texts.

**`Sources`**: one row per source, with its click-to-chat link text and the count formula.

**`Summary`**: counts by stage and by source for this month, made by formulas. No money in this tab if the sheet is shared with the team.

**`Customers`**: kept from `connect`; won leads are copied here at M, and A8 Shikaar reads them.

If the connector cannot add a dropdown or a formula, write the exact steps for the owner (for example: select the stage column, Data, Data validation, Dropdown from a range, pick `Sources` or a stage list) and check the result by reading the sheet back.

## 2. Stage sets by business model

Pick one at S0 with the owner; rename stages in the owner's words if they like. Every set ends with `won`, `lost`, `not now`, `do not contact`.

| Model | Stages before won |
|---|---|
| Walk-in retail, showroom, restaurant | `new` → `replied` → `visit planned` → `visited` |
| Clinic, salon, appointment services | `new` → `replied` → `appointment booked` → `came` |
| Coaching, courses, education | `new` → `replied` → `counselling or demo booked` → `demo attended` → `fee discussed` |
| B2B manufacturer or trader | `new` → `contacted` → `requirement clear` → `sample or visit` → `quote sent` → `negotiation` |
| Projects (interiors, solar, construction, real estate) | `new` → `contacted` → `site visit booked` → `site visit done` → `proposal sent` → `follow-up` |
| B2B services, agencies, consultants | `new` → `contacted` → `discovery call` → `proposal sent` → `decision pending` |
| Online shop | `new` → `replied` → `cart or payment link sent` |

`won` means paid (advance or full), not "said yes". `not now` gets a `next_date` for the nurture message. `do not contact` is final.

## 3. Formulas (Google Sheets)

Write them with the Sheets connector, then read the sheet back and check one row by hand. Column letters below assume the order in section 1 (A `lead_id` … F `phone` … J `fit`, K `stage` … O `next_date`, P `next_message`, Q `wa_link` … U `notes`); use the real letters of the owner's sheet.

**Click-to-send link** (in the header cell of `wa_link`, it fills every row):
```
={"wa_link"; ARRAYFORMULA(IF((F2:F="")+(P2:P=""), "", HYPERLINK("https://wa.me/91" & RIGHT(REGEXREPLACE(TO_TEXT(F2:F), "[^0-9]", ""), 10) & "?text=" & ENCODEURL(P2:P), "WhatsApp kholo")))}
```
(Column Q. F = phone, P = next_message. For a non-Indian number, store it with its country code and adjust the formula for that row.) The link only opens WhatsApp with the text typed in; the person still taps send and can edit first.

**`Aaj` tab** (cell A1), new leads and everything due today or overdue, open stages only, A first:
```
=SORT(FILTER(Leads!A2:U, (Leads!K2:K="new") + (Leads!O2:O<>"")*(Leads!O2:O<=TODAY())*ISNA(MATCH(Leads!K2:K, {"won";"lost";"not now";"do not contact"}, 0))), 10, TRUE, 15, TRUE)
```
(K = stage, O = next_date, 10 = fit column, 15 = next_date column within A:U.) If nothing is due, FILTER shows an error: wrap it in `IFERROR(…, "Aaj koi follow-up nahi")`.

**Counts** in `Summary`: `=COUNTIFS(Leads!K:K, "<stage>", Leads!B:B, ">="&EOMONTH(TODAY(),-1)+1)` for each stage this month, and the same with the source column for each source. Answered within 5 minutes: count rows where `first_reply_at - (date+time)` is at most 5 minutes; only where both times are filled.

## 4. Getting every source into the sheet

The rule: **one place for every lead, the same day.** Cheapest working route first; a paid tool only on the owner's choice with its cost said first.

| Source | Route |
|---|---|
| Website and QR on print | A Google Form (name, phone, city, need, a consent tick box for offers). In the form's Responses, "Link to Sheets", choose the CRM file: a "Form responses" tab appears. At D, Claude copies new responses into `Leads` (owner's yes) |
| Meta lead forms | Daily download from Meta Business Suite's leads area (the owner downloads; Claude imports the file). Or a connector tool (Meta's own CRM integrations, or tools like Zapier or Pabbly), named with its monthly cost, set up by the owner |
| WhatsApp | Click-to-chat links with pre-filled text naming the source ("Hi, Instagram se aaya hoon, … ke baare mein"). The person replying adds the row (20 seconds) or tells Claude. Labels in WhatsApp Business by stage. Above about 500 conversations a month, the official API through a provider (owner's choice and cost) |
| Calls and walk-ins | The person who took the call adds the row, or tells Claude at D |
| Instagram DMs, GMB chat, LinkedIn | As WhatsApp: added the same day |
| IndiaMART, JustDial, marketplaces | Their own lead download or app, then into the sheet at D |
| Events and referrals | From the event's registration sheet (A5) or the referrer's message |

Duplicates: the same phone number is one lead; a new enquiry from an old lead updates that row (and `source` notes the new door).

## 5. A CRM app instead of the sheet

If the business already uses a CRM app, it stays the home of the leads. Through its official connector: read stages, due tasks and sources; changes with the owner's yes. Map its stages to section 2 in `crm-setup.md`. No connector: a weekly export into a sheet for the review, and the daily list from the app itself. Never ask for the app's password or API key in chat (the `connect` skill's route (b)).

## 6. On this computer (route c)

`data-PRIVATE/leads.csv` with the same columns, without `wa_link`. At D, Claude shows the click-to-send links for today's leads in chat only, for the owner to tap, and does not save them anywhere else. Recommend moving to route (a) when leads pass about 30 a month.
