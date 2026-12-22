# Hemant's "Shikar Theory" sheet: the tabs

Source: Hemant Vyas, VBC, Google Sheet "Shikar Theory" (linked from the class deck), read on 21 Dec 2026. Below are the tab names and the headings of each tab as he wrote them; the rows are empty in his sheet.

**How this is used:** the agent's files keep his tab names and columns, so an owner who did the class sees the same sheet. The agent adds only an ID column, source-tag columns ([BOOKS], [OWNER], [ESTIMATE], [MISSING]) and the calculated columns; the exact CSV columns are in the table at the end of this file. The agent never opens or edits Hemant's own sheet for a participant.

| Tab | Headings as written |
|---|---|
| 1 Market Share | "1 · MARKET SHARE, THE OCEAN AND THE MUG". Way · How many · Each one (₹ Cr) · Category size (₹ Cr); rows "Way 1 · Buyers × Spend", "Way 2 · Competitors × Turnover". "STEP 2, YOUR NUMBERS": 1 · My category size in my state (₹ Cr) · 2 · My turnover (₹ Cr) · 3 · MY MARKET SHARE · 4 · Next year's target (₹ Cr) · 5 · Share I will need · Extra share I have to win |
| 2 Relationship File | Customer · Birthday · Family details · Last purchase · Feedback he gave · Who referred him · Notes |
| 3 Current Customers-Upsell | "3 · GROUND 1, CURRENT CUSTOMERS". Customer name · Current Monthly · Total Spent (Yearly) · How I estimated B · B, his TOTAL category spend, per YEAR (₹ L) · WALLET SHARE · GAP per year · 12-month realistic recovery (₹ L) · 90-day slice (₹ L) · Referrals possible (how many names). A TOTAL (top 5) row. A worked-example block "(Slide 27). Do not type here." |
| 4 Cross-Sell Map | "Mark every box: B = he buys it from me · O = he buys it from someone else · N = he has no need for it". What you make or sell · Customer 1 to Customer 5 |
| 5 Upsell | "BLOCK 1, THE UPSELL LADDER. Four rungs. Every rung raises your order value. None of them needs a new customer." Customer · 1 · MORE QUANTITY, what slab rate? · 2 · BETTER GRADE, which premium? · 3 · LONGER COMMITMENT, annual rate lock? · 4 · BUNDLE, which two things? · Which rung will I try first? |
| REORDER CYCLE | "Order date + cycle − 7 days = your call date. He orders every 45 days → your reminder fires on day 38." Customer · Last order date · Cycle (days) · CALL HIM ON · Who owns this call (name a person, not 'the team') |
| 6 Sleeping Customers Activation | "SORT THEM BEFORE YOU CALL. THREE KINDS, THREE DIFFERENT CALLS. N = NARAZ (angry) · B = BHOOL GAYA (drifted) · S = BADAL GAYA (switched). Don't know which one? Write B. Most of them are B." Name · N / B / S · What this means for the call · Use this script · Potential business per year (₹ L) · Target follow-up date |
| 7 Dead Leads | "WHY DID IT DIE, AND WHAT OPENS IT". Name · Why did it die · What opens it · Potential business (₹ L) · Target follow-up date |

Note the difference: his Ground 1 tab says "B, his TOTAL category spend, per YEAR" and "Total Spent (Yearly)" is A (what he buys from you in a year), matching the deck's A, B and GAP.

## The agent's CSV files and their columns [added]

All in `07 Projects/A8 Shikaar/data-PRIVATE/`. Money in lakh (L) unless the column says Cr. Dates as YYYY-MM-DD. A `*_source` column holds BOOKS, OWNER, ESTIMATE or MISSING. IDs: C01 for customers (the same ID in every file), S01 for sleeping customers who are not in the customer list, D01 for dead leads, R01 for referral names. A value with a comma goes in double quotes.

| File | Columns | Notes |
|---|---|---|
| `1-market-share.csv` | category_size_Cr, category_source, way_used, my_turnover_Cr, turnover_source, next_year_target_Cr | One row. The calculation rules (`shikaar-calc-rules.md`) gives share, needed share, extra share |
| `2-relationship-file.csv` | id, customer, birthday, family_details, last_purchase, who_referred, feedback, notes, relationship_owner | Only what the customer shared; nothing on health, religion, caste or politics; no phone numbers |
| `3-current-customers.csv` | id, customer, monthly_L, A_year_L, A_source, how_B, B_year_L, B_source, referrals_possible | A = what he buys from you in a year; B = his total category spend in a year |
| `4-cross-sell-map.csv` | product (from products.md), then one column per customer ID | Each cell B (buys from me), O (buys from someone else), N (no need), or blank |
| `5-upsell.csv` | id, customer, more_quantity, better_grade, longer_commitment, bundle, rung_first | Only slabs, grades, rate locks and bundles the business really has |
| `reorder-cycle.csv` | id, customer, last_order_date, cycle_days, call_owner | Call date = last order + cycle − 7 |
| `help-him-sell.csv` | id, customer, help (offer, video, training, banner or rate-list; for B2C, "bring his circle"), who_makes_it, by_when, status | Free help only |
| `vip-club.csv` | id, customer, margin_year_L, margin_source, in_club (yes/no), access_given | Top 20% by margin, never by revenue |
| `6-sleeping-customers.csv` | id, name, nbs, why_we_think_so, potential_L, source, follow_up_date, status | potential_L = the first order expected if he comes back |
| `7-dead-leads.csv` | id, name, enquiry_date, product, why_died, what_opens, potential_L, source, follow_up_date, status | NEED GONE is closed |
| `referral-score.csv` | period, active_customers, asked, gave | One row per year or cycle |
| `referral-plan.csv` | id, name (the happy customer to ask), moment, type (deal-lover or established), incentive_or_appreciation, potential_L, status | Incentive only if the owner decided it and the business is allowed one |
| `cycles.csv` | cycle, start_date, end_date, max_deliver_month_L, committed_L, target_g1_L, target_g2_L, target_g3_L, target_g4_L | Delivery is per month (Hemant's question) |
| `top-10.csv` | cycle, rank, id, name, ground, opportunity_L, source, effort (Low, Med, High), script, call_date, caller | opportunity_L = new orders expected inside this cycle, not a year's value |
| `call-calendar.csv` | cycle, day, date, id, name, ground, script, ask, caller | Ten calls over 15 days |
| `call-log.csv` | date, cycle, id, ground, script, what_they_said, business_opened (yes/no), amount_L, next_step | amount_L is filled by the owner, not the team |
| `segment-data-PRIVATE.csv` | segment, revenue_L, margin_pct, payment_days, repeat_orders, referrals_given | Last 12 months; the class homework |
