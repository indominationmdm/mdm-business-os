# The CRM: sheet, stages, formulas and sources

Read at S1, and whenever the sheet needs a change. The sheet is the owner's, in the owner's own Google Drive. The `connect` skill creates the "<Business> Leads CRM" with exactly the `Leads` columns below, so this agent adds tabs and formulas without moving columns. An older sheet with other columns: section 7.

## 1. Tabs and columns

**`Leads`** (one row per lead; headers in row 1; never sort this tab and never delete a row: use filter views):

| Col | Column | What goes in it |
|---|---|---|
| A | `lead_id` | Made by a formula (section 3): `L-0001`, `L-0002` … The only way a lead is named outside the CRM |
| B | `date` | Date of the enquiry |
| C | `time` | Time of the enquiry (helps measure the 5-minute reply) |
| D | `source` | From the `Sources` list only (Meta form, Google Ads, WhatsApp, call, website, Instagram, GMB, walk-in, IndiaMART, JustDial, event, referral, other). `Google Ads` covers Google lead forms, calls and WhatsApp chats from Google ads (the pre-filled WhatsApp text carries the tag A19 sets, for example "(G)") |
| E | `name` | |
| F | `company` | B2B only; blank for consumers |
| G | `phone` | Indian numbers as 10 digits (Claude drops +91, spaces and a leading 0 at import); other countries with their country code, no + |
| H | `city` | |
| I | `need` | What they asked, in a few words, in their language |
| J | `product` | From `products.md` names |
| K | `fit` | A, B or C (`sales-method.md` section 3) |
| L | `stage` | From this business's stage set (section 2), as a dropdown |
| M | `first_reply_at` | Date and time of the first reply; blank means not answered or not logged |
| N | `last_contact` | Date of the last message or call |
| O | `next_action` | The one next step |
| P | `next_date` | Its date |
| Q | `next_message` | The text Claude prepared for the next WhatsApp, from the approved templates |
| R | `wa_link` | Made by a formula (section 3) |
| S | `assigned_to` | First name or role of the team member |
| T | `consent` | Opt-in for offers and updates on WhatsApp: `yes`, `no` or `unknown` (imported old rows are `unknown`). Broadcasts and nurture use only `yes` |
| U | `lost_reason` | From the list in `sales-method.md` section 7 |
| V | `notes` | Short, about the sale only |
| W | `optin_source` | Where the yes came from (form tick, payment page tick, the person's own message) |
| X | `optin_date` | Date of that yes |

**`Aaj`**: today's list, made by a formula (section 3). With several people, one tab per person (`Aaj - <name>`). Nobody types in these tabs.

**`Templates`**: `name,stage,source_or_product,language,script,text,approved_on` (`script` says Devanagari, Gujarati or Roman).

**`Sources`**: one row per source, with its click-to-chat link text and its count.

**`Summary`**: counts by stage and by source for this month. No money in this tab if the sheet is shared with the team.

**`Customers`**: won leads are copied here at M (the `Leads` row stays, stage `won`); A8 Shikaar reads it.

**The CRM is the only place where phone numbers live.** A8's own files and sheets, HQ files, reports and the dashboard never copy them.

If the connector cannot add a dropdown, a protected range or a formula, write the exact steps for the owner (for example: select column L, Data, Data validation, Dropdown) and check the result by reading the sheet back.

## 2. Stage sets by business model

Pick one at S0 with the owner. **Fixed keys**: `new` (first stage) and the closing stages `won`, `lost`, `not now`, `do not contact`, `removed` stay exactly these English words, because the formulas look for them. The middle stages may be renamed in the owner's words or language; when they are, update the formulas and the dropdown in the same sitting.

| Model | Stages between `new` and `won` |
|---|---|
| Walk-in retail, showroom, restaurant | `replied` → `visit planned` → `visited` |
| Clinic, salon, appointment services | `replied` → `appointment booked` → `came` |
| Coaching, courses, education | `replied` → `registered` (paid a low-ticket seat, for example a Rs 99 webinar) → `counselling or demo booked` → `demo attended` → `fee discussed` |
| B2B manufacturer or trader | `contacted` → `requirement clear` → `sample or visit` → `quote sent` → `negotiation` |
| Projects (interiors, solar, construction, real estate) | `contacted` → `site visit booked` → `site visit done` → `proposal sent` → `follow-up` |
| B2B services, agencies, consultants | `contacted` → `discovery call` → `proposal sent` → `decision pending` |
| Online shop | `replied` → `cart or payment link sent` |

`won` means paid (advance or full) for consumers; for B2B, what the owner defines (advance paid, or a purchase order received on agreed credit terms), written in `crm-setup.md`. A low-ticket buyer is `registered`, not `won`, so the main sale stays visible. `not now` gets a `next_date`. `do not contact` is final. `removed`: personal fields cleared on request (SKILL, Rules).

## 3. Formulas (Google Sheets)

Write them with the Sheets connector, read the sheet back, and check one row by hand. They use the column letters in section 1.

**`lead_id`** (cell A1, fills every row that has a date):
```
={"lead_id"; ARRAYFORMULA(IF(B2:B="", "", "L-" & TEXT(ROW(B2:B)-1, "0000")))}
```

**`wa_link`** (cell R1):
```
={"wa_link"; ARRAYFORMULA(IF((G2:G="")+(Q2:Q=""), "", HYPERLINK("https://wa.me/" & IF(LEN(REGEXREPLACE(TO_TEXT(G2:G), "[^0-9]", ""))=10, "91", "") & REGEXREPLACE(TO_TEXT(G2:G), "[^0-9]", "") & "?text=" & ENCODEURL(Q2:Q), "WhatsApp kholo")))}
```
The link only opens WhatsApp with the text typed in; the person still reads it and taps send.

Columns A and R are formula columns: protect them with a warning (`Data, Protect sheets and ranges, Show a warning`), because typing in them breaks the whole column.

**`Aaj` tab**: copy the `Leads` headers into row 1; in A2:
```
=IFERROR(SORT(FILTER(Leads!A2:X, Leads!B2:B<>"", ISNA(MATCH(Leads!L2:L, {"won";"lost";"not now";"do not contact";"removed"}, 0)), (Leads!L2:L="new") + (Leads!P2:P="") + (Leads!P2:P<=TODAY())), 11, TRUE, 16, TRUE), "Aaj koi follow-up nahi")
```
It shows new leads, everything due or overdue, and open leads with no next date (they need one). Sorted by `fit` (column 11, A first), then `next_date` (column 16). A person's own tab adds the condition `Leads!S2:S="<name>"` inside FILTER.

**Duplicates**: conditional formatting on G2:G with `=COUNTIF($G$2:$G, $G2)>1` (after numbers are stored as 10 digits).

**Counts** in `Summary`: `=COUNTIFS(Leads!L:L, "<stage>", Leads!B:B, ">="&(EOMONTH(TODAY(),-1)+1))` for each stage this month, and the same with column D for each source. The 5-minute share counts only rows where both `date`+`time` and `first_reply_at` are filled; if few rows have them, the review says "not logged" instead of a number.

## 4. Getting every source into the sheet

The rule: **reply fast at the source; record in one place the same day.** Speed and record-keeping are separate.

| Source | Fast reply | Into the sheet |
|---|---|---|
| Website and QR on print | The thank-you page or auto-reply says when they will hear back | A Google Form (name, phone, city, need, a one-line notice of why the data is collected, a consent tick for offers, unticked). The owner builds it in Google Forms and links it to the CRM file (Responses, Link to Sheets). At D, Claude copies new responses into `Leads` with the owner's yes |
| Meta lead forms | Lead notifications in the Meta Business Suite app on the replier's phone, or A14's ad-lead flow | A daily download from Meta's leads centre, or a connector tool the owner chooses (named with its monthly cost). The downloaded file stays in Downloads, never in the HQ folder; after the import the owner deletes it |
| Google Ads lead forms (A19) | Google's Sheets or CRM integration, set by the owner before launch, with a test lead. Google sends no alert by default, so the replier gets the integration's or CRM app's alert where it offers one (check live), or checks the sheet through the day | The integration writes new leads with source `Google Ads`; a downloaded lead file is handled as for Meta |
| WhatsApp | The business's WhatsApp number (A14) | The person replying adds the row (20 seconds) or tells Claude at D |
| Calls and walk-ins | The person who takes it | Added the same day, or told to Claude |
| Instagram DMs, GMB chat, LinkedIn | As WhatsApp | Added the same day |
| IndiaMART, JustDial, marketplaces | Their app's alerts | Their lead download, then into the sheet at D (file handled as for Meta) |
| Events and referrals | — | From the event's registration (A5) or the referrer's message |
| Payments (A16) | A14's confirmation | Buyers added with source and stage `registered` or `won` |

Duplicates: the last 10 digits are the match. A new enquiry from an old lead updates that row (and `notes` records the new door). Same company with a different phone: separate rows, linked in `notes`, never merged.

## 5. A CRM app instead of the sheet

If the business already uses a CRM app (Zoho, HubSpot, LeadSquared, Kylas and others), it stays the home of the leads.
- **With its official connector**: D reads due tasks and stages through it; prepared messages go into the lead's notes or tasks in the app (owner's yes); stage changes are written there (owner's yes per batch); each salesperson sees their own list in the app.
- **Without a connector**: the daily list comes from the app itself; Claude prepares messages from the approved scripts when the owner pastes a lead's ID and last note; a weekly export (handled as in section 4) feeds W and M only.
- Map the app's stages to section 2 in `crm-setup.md`. Approved texts live in `scripts/`, and in the app's own templates if the owner wants. Never ask for the app's password or API key in chat (the `connect` skill's route (b)).

## 6. On this computer (route c)

Only when the owner declines connecting their own Google account and leads are under about 30 a month. `data-PRIVATE/leads.csv` with the same columns, without `wa_link`. At D, Claude writes today's click-to-send links into `data-PRIVATE/aaj-links-PRIVATE.html` for the owner to open by double-click; phone numbers never appear in chat, not even inside links. Tell the owner not to open and save `leads.csv` in Excel (it changes numbers and dates); changes go through Claude. Move to route (a) when leads grow.

## 7. An older sheet with different columns

If the `Leads` tab has no data rows, rewrite the header in section 1's order. If it has rows: with the owner's yes, map the old columns in `crm-setup.md` and either move them into section 1's order on a copy of the tab, or rewrite every formula with the real letters and column positions. Map old stage values to the new set (for example `interested` to the matching middle stage) and update the dropdown.
