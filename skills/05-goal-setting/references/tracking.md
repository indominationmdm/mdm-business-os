# Tracking: the weekly review, the month close, the quarterly review, a target change

Everything here is [added] (see `method.md`), built on Hemant's rules: speak in numbers, review every Monday for 30 minutes, fix it this week.

The goal of this design: **the owner's effort per week is one message of numbers.** You do all the arithmetic, the comparison, the diagnosis and the record keeping.

## Weeks and the review day

- Weeks are by date, as in his sheet: **1 to 7, 8 to 14, 15 to 21, 22 to the month's end** (`method.md` 8a). Four weeks always make the calendar month, so the tracker matches the books.
- The review is on **Monday** (Hemant's rule), or the day the owner chooses. It covers the date-week or weeks that have ended since the last review. Now and then no week has ended since the last Monday (around a month's end): then do only a 5-minute check of the team's activities, and say the week closes on the next review.

## The weekly review ("weekly review karo", "hafte ke numbers")

About 30 minutes in all (Hemant's rule); the owner's part is one message, and you send at most 6 messages.

**1. Collect.** Read `weekly-tracker-PRIVATE.csv`, find the week or weeks with no actuals, and give the owner this to fill, with only the lines their plan uses. It is one form, so it counts as one question, whatever its number of lines:

```
Week <1-7 / 8-14 / 15-21 / 22-end> <month>:
1. Billing / sale (₹):
2. Collection (₹):
3. Orders / sales (count):
4. New enquiries (count), and from where for the top 3 sources: <IndiaMART __, dealers __, visits __>
5. <middle step, e.g. quotations sent> (count):
6. Team: <name>: calls __, visits __ · <name>: ...
```

Rough is fine; "pata nahi" is `MISSING` (never 0, never guessed). Save the numbers to the CSV **at once**, before calculating.

**2. Calculate.** Show the result as one small table (plan, actual, % for this week, month to date and year to date); a table counts as one result. Then, separately:
- **Required run rate now** = remaining gap (Committed − actual so far) ÷ remaining weeks, and ÷ remaining working days. "Shuru mein ₹X/hafta chahiye tha, ab ₹Y/hafta chahiye."
- **Status**, for this week and for the year to date: **Green** at 100% of plan or more · **Amber** 85 to 99% · **Red** under 85%. (These cut-offs are this skill's choice, not Hemant's; say so if asked.)

**3. Find the one leak.** Check in this order, looking at **this week and the year to date**; the first line under 85% in either is the leak:
1. **Activities** behind → a people or time problem. Whose numbers, which days?
2. Activities fine, **leads** behind → the channel or the message is not working (activities per lead is worse than planned).
3. Leads fine, **middle step or sales** behind → conversion: follow-up speed, the offer, the price, the objection heard (point to Modules 3 and 4 if the same objection repeats).
4. Sales fine, **revenue** behind → ATV: order size, upsell (Pool 3), discounting.
5. Revenue fine, **collection** behind → the collection process: who calls, when, which invoices.

If nothing is behind, say so in one line and name the line most at risk next week.

**A person's numbers not given** for two reviews running is itself the leak (activities). Ask how they will be counted from now on (a daily WhatsApp message to the owner, the call log, a register), and put it in the scorecard. If the owner is the person, say so kindly: the plan depends on these numbers.

**4. One fix for this week.** Agree one concrete action with the owner: what, who, which day ("Ramesh, Friday-Saturday 40 dormant-customer calls from the A list"). Not "zyada mehnat karenge". Write it in the CSV row: biggest gap, fix, fix owner.

**5. Check last week's fix.** Did it happen (yes / partly / no)? Did its number move? Write it in last week's row.

**Missed weeks.** If the owner comes back after two or more weeks, collect each week's numbers separately if they have them. If they have only one figure for the period, write it in the **last** week's actual columns, write `COMBINED` in the earlier weeks' actual columns, and in the notes "covers <dates>". (`COMBINED` is text, so a sum in Excel still adds up correctly.) Never split a combined figure into weeks as if it were known.

**Tired or "tum dekh lo".** Save what was given, skip the fix, and stop kindly. A fix chosen by you without the owner's yes is not recorded as agreed.

## The month close ("mahina close karo", or at the first review after a month ends)

1. **The month's actual comes from the books** (the month's sale or billing and collection, as the accountant or the billing software shows it). If it differs from the sum of the four weeks, the books win; note the difference.
2. Month actual vs plan: primary, collection, orders, leads by source, the middle step.
3. **By pool and by lens, only where the owner can say it** ("is mahine ke sales mein kitna repeat, kitna naya customer?"). `MISSING` where they cannot. Never apportion actuals to pools by formula.
4. **Recalibrate the ratios** [needs the owner's yes]: if the month had at least 20 leads, show the real conversion %, activities per lead and ATV next to the planned ones, per channel where the sources were given. With the owner's yes, the rest of the plan uses the real ones; leads, activities and the team scorecard are recalculated.
5. **Re-spread the shortfall or the surplus.** The remaining gap is spread over the remaining months by their weights, re-scaled to 100% (Pool 1 stays in its billing months). Show the new monthly targets and the weekly plan for the next month (rounding as in `method.md` 8a). Never add the whole shortfall to next month silently.
6. If a re-spread month comes to more than 1.5 times the best month the business has ever had, say it plainly, and ask which pool will close it (pools 3, 4 and 5 move fastest: those people already know the business).
7. If the owner asks to lower the target, follow "A target change" below.
8. Write the month's line in the plan file's month table and the decisions log.

## The quarterly review ("quarter review karo", or at the month close of June, September, December, March)

- The three months against plan, the pools that worked and did not, the channels that brought leads at what cost (against the allowable CAC from Module 4 if it exists).
- Check that the team scorecard still matches the channels that work. Drop a channel that brought nothing in a full quarter, with the owner's yes.

## A target change (at any review, when the owner asks)

**First, Hemant's rule, said once:** the target is reset only if the market changed (a big customer lost, a new law, a new competitor, a shutdown). A bad month is a reason to change the plan (the fix, the channels, the pools), not the target. "Committed" means "ye to karna hi hai".

**If the owner still wants to change it**, respect it, as with the growth challenge, and do it properly:
1. The new Committed number, and the reason, in the decisions log. If it is below Minimum, say so; ask whether Minimum changes too.
2. Recompute Step 2 on the new number: gap, run rate, required growth.
3. **Re-divide the remaining gap**: the pools (ask which pools shrink; never shrink all evenly by default), then each lens as a drafted list for the owner to correct, then the months by their remaining weights. Every total equals the new gap, ₹0 off.
4. Recompute leads, channels, activities and the team scorecard.
5. In the tracker, change **only the plan columns of future weeks**. Past weeks keep the plan they were judged against.
6. After the owner's yes: `goals-PRIVATE.md` (new target, the old one kept as one line of history, the date and the reason), the scorecard, and the plan file's status.

Until all six are done, the plan file's status says "Target changed on <date>: re-division pending", so the next sitting finishes it.

## The tracker file

`07 Projects/05 Goal Setting FY<YYYY-YY>/weekly-tracker-PRIVATE.csv`: one row per date-week (four per month, 48 a year), created at the end of the planning with the plan columns filled for every remaining week. It opens in Excel or Google Sheets. Money as plain numbers (no ₹ sign, no commas) so it can be summed there.

Columns, in this order:

```
period_start,period_end,month,week_no,plan_billing,actual_billing,plan_collection,actual_collection,plan_orders,actual_orders,plan_leads,actual_leads,plan_middle_step,actual_middle_step,plan_<activity1>,actual_<activity1>,plan_<activity2>,actual_<activity2>,status_week,status_ytd,biggest_gap,fix_this_week,fix_owner,last_fix_done,notes
```

- Dates as YYYY-MM-DD. `week_no` is 1 to 4 within the month.
- Rename `billing` to the primary target's word if it is different (booking, collection), and note it in the plan file. Leave out the middle-step columns if the business has none.
- One pair of columns per activity type (calls, visits, follow-ups...), at most 4 types, as team totals. Never add different activities together. Each person's numbers go in the notes as `name: calls 120/150`.
- `MISSING` and `COMBINED` are text, so a sum in Excel skips them; say so to the owner once.
- A text field with a comma goes in double quotes.

## What never happens in tracking

- An actual is never invented, rounded "to look right" or filled in from the plan.
- The target is never changed without the owner saying so, and never without the re-division above.
- **No money in non-PRIVATE files, in numbers or in words.** Files such as `team-scorecard.md`, `sales-process.md`, `index.md` and `missing-info.md` say nothing about the size, share or change of any money figure. Not allowed, for example: "about a quarter of the year's plan", "a large row in the plan", "target lowered", "we are 30% behind", "a strong month". They may only point to the PRIVATE file ("see goal-plan-PRIVATE.md").
