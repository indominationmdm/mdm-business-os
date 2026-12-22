# WhatsApp setup: decision, provider, Meta, blockers

The stable spine and the known blockers. Exact clicks, prices and limits change: check them live (section 7) before telling the owner, and guide from what the owner actually sees.

## 1. App or API

| Need | Free WhatsApp Business app | WhatsApp Business API (through a provider) |
|---|---|---|
| Up to a few dozen chats a day, one or two people replying | Enough | Not needed yet |
| Above about 500 conversations a month (Hemant's line) | Strained | Yes |
| Webinar reminders to hundreds of registrants | Broadcast lists only reach people who saved your number | Yes, with approved templates |
| Click-to-WhatsApp ads at volume, a bot that asks fit questions | No real bot | Yes |
| Several team members on one number, shared inbox | Limited (linked devices) | Yes |
| Leads into a CRM sheet automatically | No | Yes, through the provider's integrations |
| Cost | Free | Provider's monthly plan plus Meta's charge per delivered template message (marketing costs much more than utility; customer-service replies inside the 24-hour window are mostly free; all checked live) |

If the app is enough: set it up well (profile, catalogue, greeting and away messages, quick replies, labels by stage, a `wa.me` link with pre-filled text per source) and revisit at the monthly review.

## 2. The number route (API)

- **A new number** (cleanest): a SIM or landline that has never been on WhatsApp, able to get an OTP by SMS or call. It becomes an API number and cannot be used in the normal apps.
- **The same number with coexistence**: the business keeps using the WhatsApp Business app on the phone while the provider uses the API on the same number, connected by scanning a QR from the app during sign-up. Only if the provider supports it and Meta allows it for India today (checked live), with the app on a recent version. Some features differ; say which.
- **Moving the current number to the API**: its WhatsApp account is deleted from the app first; chat history on the phone does not move. Only with the owner's clear yes after hearing this.

## 3. Choosing a provider

Interakt first (Hemant's choice). Another provider only for a stated reason (the business already pays for one, a CRM that has its own WhatsApp, a feature Interakt lacks today). Compare live, in one small table: monthly plan price, markup on Meta's charges (if any), coexistence support, Google Sheets or CRM integration, payment-gateway integration (Razorpay), bot builder, team inbox, India support hours. **Direct Meta Cloud API** with no provider is free of platform fees but needs a developer, hosting for the webhook, and upkeep: only with the Tech Setup agent and a developer.

## 4. What Meta will ask (W1 checklist)

- A **Meta business portfolio** (Business Manager, business.facebook.com) where the owner is admin; a **Facebook Page** of the business with the owner as admin.
- **Legal name and address** exactly as on the document; the same spelling everywhere.
- A **document**: GST certificate, Udyam, certificate of incorporation, shop and establishment licence, or a utility bill or bank statement for the address (Meta's current list checked live).
- A **website** that shows the business name and contact (or another accepted proof).
- A **display name** that matches the business (Meta's display name rules checked live): no generic words alone, no extra emojis or claims.
- The **number** ready for an OTP.

## 5. The stages (stable order)

1. Sign up on the provider (the owner; trial or plan).
2. Embedded sign-up: the provider opens Facebook; choose or create the business portfolio and the WhatsApp Business account; the profile.
3. The number: OTP by SMS or call (the owner types it); the two-step PIN (the owner keeps it).
4. Business verification in Meta's Security Center (Business Settings): details matching the document, upload, the method Meta offers. Messaging is limited until it is done; it can take days or weeks.
5. Display name review.
6. Templates submitted and approved.
7. Flows, integrations and broadcasts.

## 6. Known blockers and fixes

- **Display name rejected**: match the business's real name (as on the website or document); re-check Meta's rules; resubmit.
- **"Number already on WhatsApp"**: delete that WhatsApp account first (after a backup the owner wants), use coexistence if supported, or use a new number.
- **Verification stuck or rejected**: the name, address and phone must match the document and the website exactly; use a business-domain email if possible; read what the Security Center asks for; one clean resubmission, not many.
- **No website**: build a simple one (A1) or use another accepted proof, checked live.
- **Restricted category**: some categories cannot use the API or need extra rules (Meta's commerce and business policy, checked live). Say so before any payment.
- **Template rejected**: read the reason; marketing content in a utility template, wrong variables, missing sample values, or a policy issue; rewrite and resubmit.
- **Messaging limited or quality low**: too many blocks or reports; stop marketing sends, check who received them (opt-in?), slow down, improve relevance, then restart small.
- **Number restricted or banned**: stop all marketing; read Meta's notice in the business portfolio; the appeal path checked live; fix the cause (lists without opt-in, too many messages) before asking for review.

## 7. Check live (each time it matters)

- Meta: WhatsApp Business Platform pricing and the India rate card; messaging limits (set per business portfolio today; they start low and grow with good quality); template categories and guidelines; display name rules; coexistence and embedded sign-up; business verification in the Meta Business Help Centre.
- The provider's own help centre (for Interakt, its resource centre) for onboarding, pricing and integrations.
Write the date checked in `whatsapp-status.md`.
