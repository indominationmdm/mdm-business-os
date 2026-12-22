# Templates and flows

Every text is written fresh for this business from its ICP, offers and message map. The shapes below are the order of steps, not words to copy.

## 1. Templates

A template is a pre-approved message the business may send first (outside the 24-hour window after the customer's last message). Inside that window, normal replies need no template.
- **Categories** (as Meta defines them today, checked live): **utility** (about something the person did or asked for: a registration, a payment, a booking, a reminder for it), **marketing** (offers, invitations, news, re-engagement), **authentication** (one-time codes). Meta may re-categorise a template; utility is cheaper, so never dress marketing as utility.
- Each template file: name, category, language, header (text or image from A12), body with variables `{{1}}` and their sample values, footer, buttons (quick reply, link, call), the opt-out line or button for marketing, the approval line, Meta's status.
- Short: readable on one phone screen. One action. The person's first name only as a variable.
- The usual set for an MDM business: enquiry received (utility), quote or price band sent (utility), appointment or visit confirmation and reminder (utility), webinar registration confirmed, reminders and recording (utility, when the person registered), 0-2-5 day 2 and day 5 (marketing), festival greeting (marketing), reorder or next-batch reminder (marketing), payment received and receipt (utility), review request after purchase (marketing or utility as Meta decides).

## 2. Ad lead filter (click-to-WhatsApp ads, website button)

1. The first message names the source (pre-filled text from the ad or button).
2. Greeting with the business name, one line of what they will get.
3. 2 to 4 questions with buttons, from the ICP's fit criteria (for example need, city or area, timeline, budget band asked politely and last).
4. Tag A, B or C; save name, number, answers and source to the CRM (A13) through the provider's integration.
5. A: "Hamari team 5 minute mein aapse baat karegi" and an alert to the person on duty (in working hours; outside, the time they will hear back). B: the useful thing they asked for, and 0-2-5. C: a polite answer and where to find help; no chasing.
6. Any typed question at any step goes to a person.

## 3. Webinar or event flow

1. Registration: from the payment page (Razorpay, when the Payments agent sets it up) or the form; the confirmation template with date, time and what they will learn; the calendar link.
2. Reminders: 24 hours, 1 hour, 10 minutes before (Hemant's rule), each with the joining link; the last one short.
3. After: the recording or summary to everyone (day 0), then 0-2-5 for the offer: day 2 a customer's words and the top objection, day 5 the offer with its real deadline and risk remover. Then stop.
4. Whoever replies at any step: a call the same day (A13 list).
5. Paid seat not used: one message with the recording and the next date.

## 4. 0-2-5 for other enquiries

Day 0 deliver what they asked (price band, brochure, slot); day 2 a customer's line and the top objection; day 5 the offer with the deadline and the anxiety remover, one action; then stop and move to the monthly list (A13). Never daily.

## 5. Customer service

Greeting with a short menu (the top 4 needs), answers for the top 10 questions from `customer-words.md` and the FAQ, working hours, "talk to a person" at every step, and a hand-over that tells the customer who will reply and by when. Complaints always to a person.

## 6. Broadcasts (opted-in only)

Hemant's three segments: everyone who opted in (festival greetings, at most about 4 a month), customers (value: tips, results, how-to), unconverted leads (offers, invitations, re-engagement). About 70 per cent value, 30 per cent offer. Plan one month in `broadcast-plan.csv` with `date,segment,template,purpose,status`. Start small (a few hundred) and grow only while quality stays high. The owner presses send or schedule.

## 7. Connections

- CRM (A13): new contacts, tags and answers into the Google Sheet or CRM app through the provider's own integration; Claude writes the field mapping, the owner connects it.
- Payments: payment success triggers the confirmation template (through the provider's Razorpay or payment integration, set with the Payments agent).
- Website: a WhatsApp button with pre-filled text naming the page.
- Meta ads (A2): click-to-WhatsApp ads open the lead filter.

## 8. The numbers to watch

Quality rating and messaging limit; per template: delivered, read, replied, button clicks; opt-outs and blocks; leads per flow and how many became A, booked, won (from A13); webinar show-up rate; cost per delivered marketing message against the budget (PRIVATE). Compare with this business's last month, not with benchmarks.
