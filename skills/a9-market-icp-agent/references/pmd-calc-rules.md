# Profit Market Discovery: calculation rules

These are the exact rules for scoring segments, deciding and building the Focus Map, in Hemant Vyas's Module 2 method (`pmd-method.md`). They replace the earlier calculator file. Work every number with a calculation tool (a spreadsheet formula, or a short calculation you write and run yourself), never in your head, and show the working so the owner can check it.

## Input: `segments.csv`

Columns, header row required: `business, vertical, line, segment, pain, money, expertise, profit, repeat, reach, readiness, growth, gap`.

Every answer is the **option number (1 to 5)** from Hemant's fixed scales in `pmd-method.md`, exactly as the owner picked it. Blank means not answered. A value that is not 1 to 5 is reported in Checks ("is not an option number 1 to 5") and treated as blank. Skip rows with neither a segment nor a line.

## Step 1: the three gates

| Gate | OUT when the option is | OUT reason |
|---|---|---|
| pain | 4 or 5 | no pain |
| money | 3, 4 or 5 | no money |
| expertise | 4 or 5 | no expertise |

- The first failing gate (in the order pain, money, expertise) gives the status `OUT (<reason>)`.
- If no gate fails but one or more gates are blank: `PENDING (<blank gates>)`.
- Otherwise the segment is scored.

## Step 2: points and score

- Points for each scored question: **option 1 = 5 points, 2 = 4, 3 = 3, 4 = 2, 5 = 1** (points = 6 - option).
- Weights: profit 0.25, repeat 0.20, reach 0.15, readiness 0.15, growth 0.10, gap 0.15.
- Score = sum of points × weight, rounded to 2 decimals. Show the working as `p×0.25 + p×0.20 + p×0.15 + p×0.15 + p×0.10 + p×0.15 = score`.
- If any of the six answers is blank: `NOT SCORED (missing <questions>)`.

## Step 3: rank and decision inside each line

Group by business, vertical and line. Among scored segments:
- Rank = 1 + the number of segments in the line with a higher score (ties share a rank).
- Rank 1: **LOCK**.
- Rank 2 with a score of at least 90% of the top score: **TEST 30 days**.
- Every other scored segment: **NOT FOR US (12 months)**.
- Two or more at rank 1: both show LOCK. Tell the owner that the client calls (or, with no clients yet, the 30-day test) decide which leads (Hemant). The next segment is then rank 3 and NOT FOR US even if close; the method does not cover this, so say so.
- If any segment in the line is PENDING on a gate while others are scored: any LOCK in this line is provisional until the gate is answered.

Table per line: `| Segment | Gates | Working (points × weight) | Score | Rank | Decision |` with scored segments first (highest score first), then the rest with their status.

## Step 4: Focus Map, line ranks inside each vertical

For each line, take its best segment score.
- Lines with no scored segment: rank `-`; decision "Not decided yet: gates or answers pending" if any segment is PENDING or NOT SCORED, otherwise "No segment passed the gates yet".
- Otherwise line rank = 1 + the number of lines in the same vertical with a higher best score.
  - Rank 1: **FOCUS LINE of <vertical>**.
  - Rank 2 with a best score of 3 or more: **2nd line: also build it**.
  - Otherwise: **Parked (no outbound)**.
- Lines tied at rank 1: the method does not break the tie; the owner chooses the focus line.

Table: `| Business | Vertical | Line | Best segment score | Line rank | Line decision | LOCK | TEST | Not for us | OUT |`, where the last four columns list the segments with that decision (OUT with its reason), or "None".

## Step 5: Checks

End with a "Checks" list of every problem found above, or "No problems found."

## The size check (PRIVATE, a separate step)

Only for LOCK and TEST segments (Hemant). Its results go only into `goals-PRIVATE.md`, never into the working file or the dashboard.

Input per segment: customers in the area, share %, per customer per year (in lakh), and optionally the extra needed (in lakh). Read numbers without commas, `%` or `₹`; each must be a plain number of 0 or more, otherwise report it in Checks and skip the row. A segment not in `segments.csv` is reported.

- Revenue a year = customers × share % ÷ 100 × per customer a year. Show as `<n> customers × <share>% × <per> L = <revenue> L a year`.
- With an extra-needed figure: add "extra needed <x> L", and "(this segment alone cannot carry the target)" when the revenue is below it.
- A share above 20% is reported: above Hemant's range (1 to 5% for a new entrant, 10 to 20% established).
