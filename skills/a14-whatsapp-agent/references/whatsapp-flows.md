# Templates and flows

Every text is written fresh for this business from its ICP, offers and message map. The shapes below are the order of steps, not words to copy.

## 1. Templates

A template is a pre-approved message the business may send first (outside the 24-hour window after the customer's last message). Inside that window, normal replies need no template.
- **Categories** (as Meta defines them today, checked live): **utility** (about something the person did or asked for: a registration, a payment, a booking, a reminder for it, with no persuasion at all: time, link, what to bring), **marketing** (offers, invitations, news, re-engagement, and any message that mixes in a sales line), **authentication** (one-time codes). Meta approves a utility template it judges promotional as marketing; check the category after approval and budget for it; an appeal is possible within Meta's time limit (checked live). Never dress marketing as utility.
- Each template file: name, category, language, header (text or image from A12), body with variables `{{1}}` and their sample values, footer, buttons (quick reply, link, call), the opt-out line or button for marketing, the approval line, Meta's status.
- Short: readable on one phone screen. One action. The person's first name only as a variable.
- Consider, by this business's funnel (not a fixed set): enquiry received, quote or price band sent, appointment or visit confirmation and reminder, webinar registration confirmed and reminders (utility when the person registered and the text only informs), 0-2-5 day 2 and day 5 (marketing), festival greeting (marketing), reorder or next-batch reminder (marketing), payment received and receipt (utility), review request after purchase (as Meta decides).

## 2. Ad lead filter (click-to-WhatsApp ads, website button)

1. The first message names the source (pre-filled text from the ad or button).
2. Greeting with the business name, one line of what they will get.
3. 2 to 4 questions with buttons, from the ICP's fit criteria (for example need, city or area, timeline, budget band asked politely and last).
4. Tag A, B or C; save name, number, answers and source to the CRM (A13) through the provider's integration.
5. A: tell them truthfully when a person will reply (in working hours, within minutes; outside, the time), and alert the person on duty. B: the useful thing they asked for, and 0-2-5. C: a polite answer and where to find help; no chasing.
6. Any typed question at any step goes to a person.

## 3. Webinar or event flow

1. Registration: from the payment page (A16, Razorpay) or the form; the confirmation template with date, time and what they will learn; the calendar link.
2. Reminders: the timing set for this event with A5 (Hemant's rule is 24 hours, 1 hour and 10 minutes before; A5 may add a morning one), each with the joining link, purely informational; the last one short. A5 and A7 point here for WhatsApp reminders.
3. After: the recording or summary to every registrant (utility, no offer in it). Then 0-2-5 for the offer (day 2 a customer's words and the top objection, day 5 the offer with its real deadline and risk remover) **only to registrants whose opt-in is `yes`** (the payment page or form tick). Then stop.
4. Whoever replies at any step: a call the same day (A13 list).
5. Paid seat not used: the recording (utility); the next date only to those who opted in.

## 4. 0-2-5 for other enquiries

Day 0 deliver what they asked (price band, brochure, slot); day 2 a customer's line and the top objection; day 5 the offer with the deadline and the anxiety remover, one action; then stop and move to the monthly list (A13). Never daily.

## 5. Customer service

Greeting with a short menu (the top 4 needs), answers for the top 10 questions from `customer-words.md` and the FAQ, working hours, "talk to a person" at every step, and a hand-over that tells the customer who will reply and by when. Complaints always to a person.

## 6. Broadcasts (opted-in only)

Hemant's three segments: everyone who opted in (festival greetings, at most about 4 a month), customers (value: tips, results, how-to), unconverted leads (offers, invitations, re-engagement). About 70 per cent value, 30 per cent offer. Plan one month in `broadcast-plan.csv` with `date,segment,template,purpose,status`. Start small (a few hundred) and grow only while quality stays high. The owner presses send or schedule.

## 7. Connections

- CRM (A13): new contacts, tags and answers into the Google Sheet or CRM app through the provider's own integration; Claude writes the field mapping, the owner connects it.
- Payments: A16 owns `after-payment.md` and the Razorpay side; A14 writes the confirmation template and builds the trigger in the provider (its Razorpay or payment integration, checked live); tested together at A16 P6 and A14 W6.
- Opt-in record: the CRM's `consent` (yes, no, unknown), `optin_source` and `optin_date` columns (A13). Segments for broadcasts and nurture are built only from `yes`; imported old lists default to `unknown`.
- Website: a WhatsApp button with pre-filled text naming the page.
- Meta ads (A2): click-to-WhatsApp ads open the lead filter.

## 8. The numbers to watch

Quality rating and messaging limit; marketing messages held back by per-user limits; per template: delivered, read, replied, button clicks; opt-outs and blocks; leads per flow and how many became A, booked, won (from A13); webinar show-up rate; cost per delivered marketing message against the budget (PRIVATE). Compare with this business's last month, not with benchmarks.
