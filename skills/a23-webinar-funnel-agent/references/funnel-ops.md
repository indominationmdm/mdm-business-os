# Funnel ops: the parts A23 builds itself

Write every automation in `automation.md` as numbered steps (trigger, each action, the fields mapped, what happens on failure) so the owner or anyone else can repair it. The owner creates every account and signs in; Claude guides one screen at a time, or works through a connector the owner has connected, and never sees passwords or keys.

## 1. Automation (Pabbly Connect, Zapier, Make or n8n)

The core flows, built and tested one at a time:
1. **New registration** (landing page form, payment for a paid webinar, or the webinar platform's registration) → add a row to the lead sheet (date, source and UTM, name, phone, email, consent, segment) → add the contact to the email tool with the tag `registered-<funnel-id>` → start the pre-webinar sequence → send the WhatsApp confirmation template through the API provider (A14) → register them on the webinar platform if registration is separate.
2. **Form answers** (Google Form) → the same row in the sheet, matched by phone or email.
3. **Payment received** (gateway webhook) → mark `enrolled` in the sheet and tag in the email tool and WhatsApp provider → stop the sales sequences → send the welcome and access message → A16's receipt chain.
4. **After the webinar:** the attendance report (export or API) → each person's watch-time into the sheet → the segment tag (`no-show`, `under-30`, `60-100`) → the matching post-webinar sequence.
5. **Errors:** a failed step sends an alert to the owner's email; the tool's task history is checked daily during the funnel.

Rules: one tool for the flows where possible; each flow has a clear name (`F01 registration`); test each flow with a test contact before the next; keep within the plan's task limits (check usage); webhooks and keys are pasted by the owner into the tool, never into chat or HQ files.

## 2. Email

- **Sending domain:** send from the business's domain, with SPF, DKIM and DMARC records added at the domain (A15 does the DNS). Without them, emails land in spam.
- **List and tags:** one list for the business; tags per funnel and segment; consent recorded at the form.
- **Sequences:** pre-webinar and post-webinar from `funnel-map.md`, each email short, one goal, one link; the stop rule (`enrolled` leaves the sales sequence); unsubscribe in every email; the sender name the owner's or the brand's.
- **Check:** send each email to the test contacts; check spam placement, links, mobile view and the stop rule.

## 3. Webinar platform

- **Choose** by size and needs (`tool-options.md`): attendee limit, registration with custom questions, reminders, recording, attendance report with join and leave times, a practice session, a backup.
- **Set up:** the session (title, date, time zone IST), registration or a single join link (decide which system sends reminders so people do not get duplicates), host and co-host (someone handles chat and links), waiting room or not, recording to the cloud, polls if used, the offer link ready to drop in chat at the pitch.
- **Watch-time:** from the attendance report, total minutes in the session ÷ the webinar's length = percentage watched; joins and leaves add up per person.
- **Rehearsal** the day before: audio, slides, screen share, the offer link, the backup link and a second host.

## 4. The funnel tracker (a Google Sheet in the owner's Drive)

One tab per run with daily rows: ad spend, link clicks, page visits, registrations, cost per registration, form answers, WhatsApp delivered/read, emails opened, show-up, watch-time split, offer page visits, sales, revenue (revenue and spend in a PRIVATE tab or a sheet only the owner opens). Totals compare with the W0 target. The dashboard skill can show the headline numbers. No names or phone numbers on the summary tab.

## 5. The end-to-end test (W6)

With 2 or 3 test contacts (the owner's and team's own phone numbers and emails):
1. ad link (or the page link with test UTM) → page loads on mobile;
2. form → row in the sheet with the right source → thank-you page with the WhatsApp group button;
3. confirmation on WhatsApp and email within a minute;
4. each reminder fires at its time (use a test session a short time ahead, or check the schedule rules);
5. joining link works; attendance report shows the test contact with watch-time;
6. payment in the gateway's test mode → `enrolled` in the sheet → sales sequence stops → welcome message arrives;
7. unsubscribe and "stop" work.
Save screenshots and the sheet rows in `test-log.md` (no real customer data). Remove test contacts from lists before go-live.
