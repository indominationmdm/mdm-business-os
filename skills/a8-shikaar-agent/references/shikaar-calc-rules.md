# Shikaar: calculation rules

The exact arithmetic of the Shikaar report, from Hemant Vyas's Shikaar Theory. These rules replace the earlier calculator file. Work every number with a calculation tool (a spreadsheet formula, or a short calculation you write and run yourself on the CSV files in the `data-PRIVATE` folder), never in your head, and show the working. The columns of every file are in `sheet-tabs.md`. Report the result in sections, one section per file that exists, then a "Checks" list.

## Reading values

- **Never invent a value.** A blank or `[MISSING]` cell is reported, never filled.
- Money is in lakh (L) unless the column says Cr. Read "12 L", "2 Cr" (= 200 L) and "4 [ESTIMATE]" (= 4) correctly; drop commas, `₹` and bracketed tags before reading. In a Cr column, a value in lakh is divided by 100. Anything else is "not a number": report it and ask for a plain number.
- Dates are YYYY-MM-DD; any other form is reported.
- A row with more values than columns (a comma inside a name) is skipped and reported: put that value in double quotes.
- Source tags are BOOKS, OWNER, ESTIMATE or MISSING.
- Today's date is the sitting's date unless the owner gives another.

## The ocean: market share (`1-market-share.csv`)

- Market share = my turnover ÷ category size × 100 (both in Cr). Show the category's source tag.
- With next year's target: share needed = target ÷ category size × 100; extra share to win = needed - current.
- Missing category size or turnover: say market share is not worked out.

## Ground 1: current customers (`3-current-customers.csv`)

For each customer, A = what he buys from us a year, B = his total category spend a year.
- A blank A is never filled from monthly × 12: ask the owner for the year's figure from the books.
- Each of `A_source` and `B_source` must carry a source tag; report any without.
- A or B missing: wallet share and gap are `[MISSING]`.
- B below A: "CHECK: B below A". B is his TOTAL category spend, so it cannot be smaller; recheck with the owner.
- A or B zero: a customer who bought nothing this year belongs in Ground 2 (sleeping), not Ground 1.
- Otherwise: **wallet share = A ÷ B × 100**; **GAP = B - A**; **12-month figure = GAP × 10%**; **90-day slice = GAP × 10% ÷ 4**.
- Wallet share below 5%: challenge B once with the arithmetic (B is n times A), then accept the owner's call and keep it `[ESTIMATE]`.
- Totals row: sum of A, B and GAP over the customers counted (say "only n of m counted" if some were skipped); total wallet share = total A ÷ total B; total 12-month and 90-day figures from the total GAP.

Table: `| ID | Customer | A per year | B per year | Wallet share | GAP | 12-month (10%) | 90-day slice | Referrals |`.

## Reorder calls (`reorder-cycle.csv`)

- **Call date = last order date + cycle days - 7.** If the cycle is 7 days or less, call on every order day (the minus-7 rule does not apply) and say so.
- Status: OVERDUE if the call date is before today; "this week" if within 7 days from today; otherwise "later".
- Every call needs one named owner, not "team", "the team" or "sales team".
- Sort by last order date. These calls run beside the top 10, each with its named owner.

## Grounds 2 to 4: lists and ceilings

Hemant's realistic yields (upper ends): **Ground 1 10%, Ground 2 25%, Ground 3 3%, Ground 4 20%**.

For `6-sleeping-customers.csv` (Ground 2), `7-dead-leads.csv` (Ground 3) and `referral-plan.csv` (Ground 4), count only open rows (status not closed, won, lost, need gone or converted):
- Open names, how many have a known potential (order value), and their total.
- Ceiling: about yield × open names come back, worth about yield × the known total. Targets stay inside this.
- Ground 2: count N (naraz), B (bhool gaya), S (badal gaya) and not marked (Hemant: don't know, write B). Fewer than ten names: give the retrieval homework (fill at least ten rows).
- Ground 3: open dead leads that died on NEED GONE are closed and taken off the list (Hemant).

## Ground 4: referral score (`referral-score.csv`)

Per period: active customers, asked, gave.
- Asked must be at most active, and gave at most asked; otherwise recheck.
- **Ask rate = asked ÷ active × 100; give rate = gave ÷ asked × 100; referral score = ask rate × give rate ÷ 100.**
- Where you stand: below 5% "You are not asking at all"; 5 to below 15% "You ask sometimes. There is no system"; 15 to below 30% "A system is running"; 30% or more "Referral has become your main channel".

## VIP club (`vip-club.csv`)

- **Top 20% by margin, never by revenue.** Club size = 20% of the customers, rounded, at least 1; the highest margins first.
- If any margin is missing: the club waits; never use revenue instead; ask for the margins.

## The cycle (`cycles.csv`, `top-10.csv`, `call-log.csv`)

Use the cycle the owner names, or the latest.
- **Space left = what we can deliver this month - already committed.** If either is missing, no one calls until the space left is known (Hemant).
- Targets for Grounds 1 to 4 and their total. Report: Ground 1 target above the 90-day slice (the owner decides); a Ground 2 to 4 target above its ceiling (yield × that list's known total); the total above the space left.
- **Top list**: effort Low = 1, Med = 2, High = 3 (anything else is reported). Order by **rupees ÷ effort** (opportunity ÷ effort). Report: the list's total opportunity above the space left (cut the list or add capacity before anyone calls); a rank column that differs from the rupees ÷ effort order (show why, or re-rank); more than ten names (Hemant says only TEN); more Ground 2 to 4 names than about four times the yield of that list would bring back (check the opportunity is not overstated).
- **Call log**: calls to top-list names and to how many names; business opened (yes, y, haan, ha) and the total amount against the total target; a call that opened business without an amount is reported; calls per ground with how many opened; other calls (reorder or outside the list); top-list names not called yet.
