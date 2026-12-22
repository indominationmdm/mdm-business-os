# Payments set-up: the durable spine

Fees, documents, features and menus change: check live on Razorpay's own docs and pricing pages (and the other tool's) before telling the owner, and write the date. Tax and legal points are confirmed with the owner's CA or lawyer.

## 1. Razorpay account and KYC

- The account is in the name of the business owner or the business (the one who owns the sale and pays its tax), with the owner's email and phone; family or team members get access through Razorpay's own team roles, never their own account for the business's money.
- **Coming from personal UPI**: from go-live the business's money comes only into the business settlement account; past receipts on personal UPI are listed for the CA (counts and months, amounts only in PRIVATE files).
- KYC: the owner types and uploads PAN, bank account, business proof (GST certificate, Udyam, incorporation or shop licence as applicable) themselves. Claude prepares a checklist of what is likely to be asked (checked live) and makes sure the name and address match across documents, website and bank account.
- Website: if Razorpay lets KYC go ahead with the website added later (checked live), start KYC first and finish the policy pages (P1b) in parallel.
- Business category: chosen truthfully; some categories need extra documents or are restricted (checked live).
- Website: Razorpay's docs ask for live website details and pages such as About, Contact, Pricing, Terms, Privacy and Cancellation or Refund; a 2026 FAQ says some policy pages are no longer required at onboarding. The docs disagree, so publish the pages anyway (section 7): they are needed under the e-commerce rules and for trust.
- Two-factor login on. Settlement bank account confirmed by the owner.

## 2. Payment Pages and Links, by kind of sale

| Sale | Tool | Fields and settings |
|---|---|---|
| Webinar or event seat (for example Rs 99) | Payment Page | Name, WhatsApp number, email, city, state, optional GSTIN, one ICP question (for A13's fit), consent (unticked tick, or a required Haan/Nahi with no default); fixed price; seat limit only if real, set as the page's stock; the thank-you message with the date, time and what happens next |
| Course, workshop, digital product | Payment Page, or the course platform's own checkout | As above, plus access delivery (the platform's login or a link sent by the right step) |
| Membership or monthly plan | Razorpay Subscriptions or the platform's recurring billing | Plan, cycle, first charge; the mandate rules for UPI Autopay and cards (RBI e-mandate, checked live); a clear cancel route |
| Service advance, project milestone | Payment Link from A13's quote (part payment if wanted) | The quote ID in the notes, the amount, expiry date, the customer's name and number filled by the owner |
| Booking (consultation, appointment) | A calendar booking page plus a Payment Link or Page | Slot first or payment first, chosen for this business; reschedule and refund rule |
| Products with delivery | A store (`d2c-store.md`); a Payment Page only for a single product or pre-orders | Address fields, delivery time, shipping charge |

Page words: the promise, what is included, price with GST said clearly ("Rs 99, GST included" or "+18% GST"), date and time for events, refund rule in one line, support contact. The pay button label is short (Razorpay limits its length; checked live).

## 3. Fees, said before sign-up

The gateway's fee per payment (a percentage plus GST on the fee, by method; checked live on Razorpay's pricing page), international and EMI fees if used, and any store or platform charge on top. Show the owner what a Rs 99 seat and their main offer actually bring in after fees, worked with a calculation tool. EMI: card EMI and cardless EMI may cost the business or the buyer (checked live); say who pays before switching it on. COD on a Shopify store is Shopify's manual payment method (no gateway fee, no Shopify third-party charge); Razorpay's Magic Checkout with COD is a separate product with its own fee (checked live).

## 4. The after-payment chain

Every sale type gets a numbered chain in `after-payment.md`, for example for a webinar seat:
1. Payment success.
2. Razorpay's receipt email to the buyer (on).
3. WhatsApp confirmation template (utility) with date, time and link or "link 1 din pehle aayega", through A14's provider and its Razorpay integration if available, checked live.
4. The buyer into the CRM (A13) with source, stage `registered` and a tag (for example `webinar-99`; `won` is kept for the main offer), consent from the page, and the order ID: through the provider's integration, a connector tool the owner chooses (with its cost), or a daily export from Razorpay that the owner downloads and Claude imports.
5. The registration list for A5 and A7 (counts in HQ files; names only in the CRM).
6. Reminders as A14 designs them with A5 for this event.

Ownership: A16 owns this file and Razorpay's side; A14 writes the confirmation template and builds the trigger in its provider. Exports the owner downloads stay in Downloads and are deleted after import.
7. Invoice or receipt (section 5).
Test the whole chain at P6.

## 5. Invoices and receipts

- **GST-registered (regular)**: a tax invoice for each sale with the details GST rules require (invoice number in one series, date, the business's GSTIN, buyer details and GSTIN for B2B, the HSN or SAC code, taxable value, the tax split as CGST and SGST within the state or IGST across states, place of supply); e-invoicing only above the turnover limit (checked live). Tools: Razorpay's invoicing, the store's invoice app, or the accounting software the CA uses (Zoho Books, Tally, Vyapar and others). The format is set once with the CA.
- **Small sales to unregistered buyers**: GST Rule 46 allows one consolidated invoice a day for supplies under Rs 200 each to unregistered buyers who do not ask for an invoice (checked live, set with the CA); a Rs 99 seat with GST included splits as Rs 83.90 value + Rs 15.10 GST at 18%. Invoice numbers: one series per financial year, at most 16 characters.
- **Composition scheme**: a bill of supply, no tax charged on it.
- **Not registered**: a simple receipt; no GST charged. Whether registration is needed (turnover limits, selling across states, online sales) is a question for the CA, written in `missing-info.md`.
- Invoices live in the invoicing tool and are sent to the buyer by the tool; HQ files keep counts only.

## 6. Refunds, settlements, disputes, problems

- **Refunds**: the owner issues them in the Razorpay dashboard only (never by a separate UPI transfer); the refund policy says when and how fast; the gateway fee on the original payment is usually not returned (checked live), and is not charged to the buyer as a cancellation fee unless the policy said so before payment; if the business cancels or moves an event, a full refund is offered. Claude drafts the message to the buyer.
- **Settlements**: Razorpay pays out to the bank after a settlement cycle (checked live); the owner matches settlements with the bank monthly (`monthly-PRIVATE.md`).
- **Disputes or chargebacks**: respond before the deadline with evidence (order, delivery proof or attendance, messages, the policy the buyer accepted); the owner submits.
- **Fake payment screenshots**: a payment is real only when it shows in the Razorpay dashboard or the bank.
- **Payment failing**: method, bank downtime, page settings, KYC limits; Razorpay's status page and support.
- **Account on hold or suspended**: read the notice; supply what is asked; no new pages meanwhile.

## 7. The policy pages

Drafted here fresh for this business (never copied from another site), placed on the website by A1, reviewed by the owner, and by a lawyer where possible: **Terms and conditions**; **Privacy policy** (what data is collected on the page and in the CRM, why, how long, who it is shared with, how to ask for deletion, in line with the DPDP Act, checked live); **Cancellation and refund** (when a refund is possible, how fast, and for events, what happens if the buyer misses it); **Shipping and delivery** for products; **Contact** with the business's legal name, physical address, email, phone, and for online selling the grievance officer's name, designation and contact (Consumer Protection (E-Commerce) Rules 2020: returns, refunds, exchange, warranty, delivery, payment modes and grievance redressal shown clearly; complaints acknowledged within 48 hours and resolved within a month, checked live). A refund cannot be refused for a defective, deficient or late product or service. A16 drafts these pages; A1 publishes them (one privacy policy on the site, with A1's own data notes merged in).

## 8. Gates before taking money

- **GST and other states**: a business that ships goods to another state generally needs GST registration whatever its turnover (CGST Act section 24; checked live, confirmed with the CA). No GSTIN: sell only within the state (pin codes limited in the store) until registered. Services and online events follow different rules: a CA question.
- **Food**: FSSAI licence or registration before the first online sale; its number on the page and label.
- **Marketplaces** (Amazon, Flipkart, Meesho): they collect TCS and may deduct TDS; that applies only to marketplace sales, not to the business's own Razorpay page or Shopify store.
- **Personal accounts**: no business money into a personal UPI or account after go-live.
