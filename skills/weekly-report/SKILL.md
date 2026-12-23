---
name: weekly-report
description: The owner's weekly business report for MDM Business OS - every Monday (or on request) reads what the agents and modules logged in the Business HQ folder (leads and sales from the Sales and CRM agent, the goal tracker, Meta ads, Shikaar calls, Google Business Profile, Instagram, LinkedIn and YouTube calendars, design jobs, to-dos) and writes one page - the week in one line, the numbers against last week and the plan, what worked, what got stuck and why, and the 3 jobs for this week with who does each. Money figures stay in a PRIVATE file; a team copy without money on request. Never invents a number; missing data is named with who can give it. The first report of a month adds last month's totals against the target. Use whenever someone says "report banao", "weekly report", "is hafte ka report", "hafte ka hisaab", "business report", "pichhle hafte kya hua", "monthly report", or when the CEO offers the Monday report.
---

# Weekly Report

Plugin version 0.20.0 (2026-12-23).

One page every week that tells the owner, in five minutes, how the business did and what to do next. It does not run any agent's work; it reads what they have written and joins it up. The owner is usually a busy, non-technical Indian business owner in Hemant Vyas's MDM.

## How to talk to the owner

- The owner's language in chat; if unsure, simple Hinglish in Roman script. First name with "ji", or "Dominator ji" if no name was given. Add a "Faisle" line (open rows in `00 Start Here/decisions.md`, count and the oldest) to the report. The report file is in English, with the summary in chat in the owner's language.
- The chat summary is at most 10 lines: the week in one line, 3 numbers that matter most, the one problem, the 3 jobs.
- At most 3 questions in one message. A table of missing numbers for the owner to fill counts as one question.

## Steps

1. **Find the HQ** as the CEO does (`00 Start Here/index.md`). The week is Monday to Sunday; by default the week just ended. Say the dates.
2. **Collect** (for a large HQ, hand this to the `hq-reader` sub-agent with this list). Read what exists, skip what does not, and never fill a gap with a guess:

| Area | Source | What to take |
|---|---|---|
| Leads and sales | `07 Projects/A13 Sales CRM/log.csv`, its `weekly/` file; the CRM sheet through the connector (counts only) | New leads by source, answered within 5 minutes and the same day, follow-ups done, won, lost and the top lost reason |
| Goal | Module 5 `weekly-tracker-PRIVATE.csv` (newest `07 Projects/05 Goal Setting FY<YYYY-YY>/`) | This week's plan and actuals: revenue, orders, the drivers the plan tracks |
| Meta ads | A2 `weekly/` newest file and `ads-log.csv`; the Meta Ads connector if connected (read only); else the owner's Ads Manager screenshot | Spend, results, cost per result, what changed |
| Shikaar | A8 `data-PRIVATE/call-log.csv`, `call-calendar.csv` | Calls planned and made, outcomes in counts, orders from calls |
| Google Business Profile | A11 `weekly-log.csv` | Posts, new reviews, reviews asked, replies, photos |
| Posting | A17 `weekly-log.csv`, `schedule-log.csv` | Scheduled, published, failed, for the owner to post |
| Instagram, LinkedIn, YouTube | each agent's `content-calendar.csv` | Planned this week vs published; the monthly insights only in a month's first report |
| WhatsApp | A14 `monthly-log.csv` (a month's first report), broadcasts sent from `broadcast-plan.csv` | Quality, opt-outs, broadcasts |
| Payments | A16 `monthly-log.csv` (a month's first report); this week's payments from the Razorpay dashboard export or the owner | Payments, refunds, failed payments; money in the PRIVATE file |
| Google Ads | A19 `weekly/` newest file and `ads-log.csv` (counts and changes); spend and cost per conversion from A19's `google-ads-numbers-PRIVATE.md` (this report is PRIVATE, so it may hold them); the owner's Google Ads export if shared | Spend, clicks, conversions, cost per conversion, what changed |
| SEO and AEO | A20 `monthly/` newest file (a month's first report) | Search Console clicks and impressions, pages that moved, the AI-answers check |
| Design | A12 `jobs-log.csv` | Delivered, waiting for approval, waiting for the owner |
| Events | A5 `event-status.md`, `all-events.md` | Next event, registrations if logged |
| To-dos | `00 Start Here/todos.csv`, `roadmap.csv` | Done this week, overdue, the roadmap step in progress |

3. **Missing numbers**: list in one table what the report needs and nobody logged (for example revenue actuals, ad spend). Ask the owner once to fill what they know; the rest is written "not logged" with who can give it next time. A rough number is fine, marked ESTIMATE.
4. **Work the numbers** with a calculation tool or the `analyst` sub-agent, never in your head: change from last week, share of plan, cost per lead and per sale where both numbers exist. Show the working in the file.
5. **Write** `00 Start Here/reports/<YYYY>-W<ww>-PRIVATE.md`:
   - **The week in one line** (true and plain: "Leads badhe, par aadhe 5 minute mein answer nahi hue").
   - **Numbers**: one table, this week, last week, plan, with ESTIMATE and "not logged" marks. Money only in this PRIVATE file.
   - **What worked** (at most 3) and **what got stuck** (at most 3), each with the cause from the logs, not a guess. The rule for the cause: the step with the biggest drop (Hemant's funnel alarms: enquiries fine but visits low = reply speed; visits fine but orders low = price clarity or proof).
   - **This week's 3 jobs**: each with who does it (owner, team role, or an agent with its phrase, for example "sales review karo"), and a date.
   - **Not logged**: what was missing and who logs it.
   - **Growth notes** [added 2026-12-23]: at most 3 open `proposed` rows from `00 Start Here/growth-log.md` (a platform update, a new tool, access worth adding), each with one line on what it would change toward the goal.
6. **Month's first report**: add "Last month" with totals against the Module 5 target and the agents' monthly reviews in one line each.
7. **Chat summary** (step "How to talk"), then ask: "Yeh 3 kaam to-do mein daal doon?" On a yes, add them to `todos.csv` (no names, no money).
8. **Team copy** only when the owner asks: `<YYYY>-W<ww>-team.md` with the same page minus every money figure, margin and target.
9. Refresh the dashboard with the `dashboard` skill (it shows "Weekly report: <date>" in activity; no numbers from the report).

## Every Monday, without being asked

- **The CEO** offers it: when the owner opens the HQ on a Monday, or later in the week if last week has no report, the greeting includes "Pichhle hafte ka report banaun?".
- **Automatic run**: check live whether the owner's Claude app offers scheduled tasks that run on this computer and can open this HQ folder. If it does, offer once to set "every Monday 9 AM: weekly report banao" for this folder, set only on the owner's yes, and write it in `00 Start Here/connections.md`. Cloud scheduled tasks cannot read a folder on this computer, so they are not used for the report. If no local scheduling is available, the CEO's Monday offer is the routine.
- **Email to self** (optional): with Gmail connected and the owner's yes, Claude makes a Gmail **draft** to the owner's own address with the chat summary (no money unless the owner asks). Claude never sends it.

## Rules

- **Never invent a number.** Every figure comes from a log, the CRM, a connector, a screenshot or the owner, and the file says which. A number that disagrees between two sources: show both and ask.
- **Counts and roles, never people.** No customer, lead or patient names, phone numbers or emails anywhere in the report. Lead IDs only if needed.
- **Money only in the PRIVATE file.** Not in `todos.csv`, the dashboard, the team copy, or an email unless the owner asks.
- **No blame on a person.** Problems are about steps ("reply time"), not people.
- **No promises.** The report says what happened and what to do; it does not forecast sales.
- This skill reads and writes only inside the HQ folder (and a Gmail draft on a yes). It never posts, sends, publishes, pays or deletes.

## Changes

- 1.2 (2026-12-23): Google Ads spend and costs read from A19's `google-ads-numbers-PRIVATE.md`, since A19's `weekly/` files hold counts only.
- 1.1 (2026-12-23): Google Ads (A19) and SEO and AEO (A20) rows; growth notes from `growth-log.md`.
- 1.0 (2026-12-22): first version, at Hemant's request (scheduled reporting). Reads the agents' logs and the goal tracker into one page with the week in one line, numbers against last week and plan, causes by the funnel alarms, and 3 jobs; PRIVATE file with a team copy on request; Monday offer by the CEO, local scheduling only where the app offers it; Gmail draft to self on a yes.
