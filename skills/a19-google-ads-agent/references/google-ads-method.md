# Google Ads method (state as of 23 Dec 2026, revised after the desk test)

This is the working playbook for the A19 agent. **It goes out of date.** Google changes campaign types, names, controls and policies many times a year. At every sitting the agent checks Google's current help pages and announcements (Growth Partner rule 3), and logs differences in `00 Start Here/growth-log.md`.

Each claim is marked:
- **[official]**: Google's Help Center, blog or developer docs;
- **[reported]**: dated trade press;
- **[to verify]**: not confirmed for India.

## 1. Which campaign for which business

| Campaign | Fits | Notes |
|---|---|---|
| **Search** (with AI Max on or off) | Intent-driven leads: clinics, coaching, services, B2B, local trades. The default first campaign | **AI Max** is one switch on a Search campaign. It adds search-term matching beyond keywords, text customization and final-URL expansion. Out of beta in 2026; Hindi supported [official / reported] |
| **Performance Max** | Ecommerce with a Merchant Center feed; lead generation only once qualified-lead or sale signals flow back | Covers Search, YouTube, Display, Gmail, Discover and Maps. 2026 added channel priority and caps (rolling out from 15 Oct 2026), campaign negatives, search terms, and channel and placement reports [official] |
| **Demand Gen** | Visual products and local businesses with good video or images; awareness to consideration | Replaced Video Action; Display is moving into it by 2027. Maps promoted pins in 2026 (India availability to verify) [official] |
| **YouTube video** (reach, views) | Awareness for a business with strong video (A10) | Video campaign groups are new in 2026 [official] |
| **Shopping, and AI Max for Shopping** | Retailers with Merchant Center | [official] |

**Retired or retiring** [official]:
- **Call-only ads:** none can be created since early 2026, and existing ones stop serving in Feb 2027. Replace them with responsive search ads plus a call asset.
- **Automatically created assets and campaign-level broad match** moved into AI Max in Sept 2026 [reported, checked 23 Dec 2026; check live]. In an audit, check whether the upgrade has already switched AI Max on, and set its controls (section 3).
- **Dynamic Search Ads** were delayed: the move to AI Max is due from Feb 2027, and creating new DSA is reported to end around Jan 2027 [reported, 23 Dec 2026; check live]. Do not build new DSA; upgrading early keeps control.

**Ads in AI answers** [official]:
- Ads have shown in AI Overviews in India since 19 Dec 2025, and in AI Mode from 28 Oct 2026, labelled "Sponsored".
- Existing Search, Shopping and PMax campaigns are eligible automatically [reported: no opt-out].
- Ads in AI Overviews skip sensitive categories such as finance and health [reported].
- Ads in AI Mode in India are reported as English only [reported, 23 Dec 2026; check live].

**A small budget** (for example a few hundred to two thousand rupees a day):
- one Search campaign with tight themes, not several campaigns;
- optimise for a real lead (form, call, WhatsApp), never page views.

A practical rule (not Google's): the daily budget should be about 3 to 5 times the expected cost per lead, or smart bidding learns too slowly. Below that, say plainly that learning will be slow, and consider manual control or Maximize clicks only for a short test.

## 2. Account and tracking (India)

- **The account:**
  - in the owner's own Google account, never an agency's;
  - currency INR and the Indian time zone, both chosen at creation and not changeable later [official, stable].
  - at sign-up Google asks for a first campaign and billing: choose "Switch to Expert Mode", then "Create an account without a campaign" (check live), so nothing starts spending by accident;
  - an agency-held account: the owner gets admin access, or makes their own account and adds the agency as a user; logins are never shared;
  - auto-apply recommendations all off.
- **Billing** [official, to verify on the day]:
  - automatic payments need a card e-mandate with a per-charge limit (the amount is on Google's India help page; bank support varies; check live);
  - manual (prepay) payments with UPI, cards or netbanking give the owner the most control; recommend manual for small budgets;
  - the payments profile type (business or individual), legal name and GSTIN must match the GST registration and advertiser verification; some of these cannot be changed later (check live);
  - GST is 18%; the GSTIN in the payments profile lets the business claim input credit, which the CA confirms;
  - the owner adds every payment method and pays; Claude never does.
- **Advertiser verification:**
  - mandatory;
  - involves a questionnaire and identity or business documents;
  - the owner completes it and uploads documents (GST, PAN, Udyam) in Google's own screens; they are never copied into the HQ;
  - accounts can be paused if it is not done [official].
- **Conversion tracking**, the deepest event the business can track:
  1. The Google tag on the site, or GA4 key events imported (A1 installs).
  2. Enhanced conversions.
  3. Lead form submits. Google sends no alert by default and keeps lead downloads only for a limited time (reported as 30 days; check live), so lead form leads go to the A13 CRM through Google's Sheets or CRM integration before launch, with a test lead.
  4. Calls from ads (call assets).
  5. WhatsApp: message assets, available in India, auto-create a "conversation started" goal [official]. For a WhatsApp-first business, the wa.me click is the main signal: a primary conversion until booked-appointment data comes back from the CRM, then secondary.
  6. Feeding back **qualified leads and sales** through offline conversion import or Google's Data Manager. This needs a click ID (GCLID or GBRAID) or a hashed phone or email, which is personal data leaving the CRM. So:
     - only the owner uploads, through Data Manager or a scheduled import from the CRM sheet; Claude never makes a file with phones or emails;
     - the form or WhatsApp notice tells people their data is used for ads measurement (DPDP, checked live);
     - until consent and click-ID capture exist, optimise to booked-appointment counts entered by the owner, or to the primary lead actions.

  **Counting:** leads count One; purchases count Every.

  Not counted as conversions: page views, time on site, button clicks with no lead (the wa.me click above is the one stated exception).
- **Consent and privacy:**
  - India's DPDP rules are phasing in from Nov 2025 to about May 2027 [reported];
  - Customer Match lists need verifiable consent;
  - **health businesses:** Google's "Health in personalized advertising" policy bars Customer Match, remarketing and data segments built from health data, including PMax and Demand Gen audience signals [official; check live];
  - never target or track people under 18;
  - a consent banner with Consent Mode is the safe path [to verify how it maps to DPDP].
- **Location and language settings** [official; check live]:
  - locations: "Presence: people in or regularly in your locations", not "presence or interest";
  - language targeting means the user's Google interface language, mostly English in India: target English plus Hindi; the ad text can still be in Hinglish.
- **Links:** the Google Business Profile (location assets, local inventory, A11), Merchant Center for products, GA4, and YouTube for video.

## 3. Keywords

- **Google's direction is broad match or AI Max with smart bidding**, good assets and good landing pages. Exact and phrase match are the control tools [official].
- **A starting set for a small account:**
  - 10 to 30 keywords per theme from Keyword Planner and A20's `keyword-map.csv`, and `customer-words.md`;
  - phrase and exact match first;
  - broad or AI Max only once conversions are tracked and flowing.
- **Negatives from day one:**
  - jobs, free, course, salary, DIY, wholesale (where not served), areas not served, competitor brands (the owner's choice);
  - use account-level lists, and campaign negatives in PMax only for clearly irrelevant terms [official];
  - **brand exclusions** to keep brand terms in their own campaign, used only when a separate brand campaign exists (only when brand searches are many).
- **Search terms:** a growing share of low-volume terms shows as "Other" for privacy reasons, so use Search Terms Insights for themes [official / reported].
- **AI Max controls:**
  - URL exclusions (keep blog and careers pages out);
  - text guidelines (words to avoid);
  - "AI Brief", plain-language steering in beta [reported; India availability to verify].

## 4. Bidding and learning [official SMB guidance]

1. **Start** with Maximize conversions when the cost per lead is unknown. Set a first Target CPA only once the cost per lead is known, a little higher than hoped.
2. **"Learning"** lasts up to about 7 days. Judge over 2 conversion cycles or 2 weeks, whichever is longer.
3. **Changes:**
   - change budgets and targets in steps;
   - do not pause and restart (recovery is slower);
   - do not make several changes inside one conversion cycle.
4. **2026 tools:**
   - campaign total budgets for a fixed-date offer (a festival sale).
5. **Scaling:** raise the budget in steps while the cost per qualified lead holds. Add PMax or Demand Gen only when tracking measures lead quality.
6. **Budget math backwards** (G0; all numbers in `google-ads-numbers-PRIVATE.md`):
   - **Lead businesses:** sales wanted, close rate, leads needed, affordable cost per lead from the margin, monthly budget.
   - **Online shops (D2C):** average order value and margin (`margins-PRIVATE.md`), COD share, RTO and return rates, then a break-even ROAS on **delivered** orders. Purchase conversions from Shopify count COD orders that later return, so the ROAS shown reads too high until returns are taken out.

## 5. Ads and assets

- **Responsive search ads:**
  - up to 15 headlines (30 characters each) and 4 descriptions (90 each), two display paths (15 each), counted by tool [stable; check on the day];
  - each headline must make sense alone, because Google mixes them;
  - pin only what the law or the brand requires, since pinning reduces reach.
- **Assets:**
  - sitelinks, callouts, structured snippets;
  - call (the replacement for call-only ads) and location;
  - image, business name and logo;
  - price and promotion (only real offers from `products.md`);
  - lead form (with qualifying questions; phone OTP verification on Search only [official]);
  - message (WhatsApp).
- **AI-made assets:**
  - Google's Asset Studio and auto-assets write and make images;
  - every AI-made text or image is checked against `products.md`, `proof.md` and the A12 Creative Head rules before it runs;
  - unwanted auto-assets are removed or restricted with text guidelines and brand settings.
- **Visual assets** (PMax, Demand Gen, YouTube) come from the **A18 Ad Creative** agent (concepts judged blind) and the **A12 Creative Head** (design). Google's ratios are 1.91:1, 1:1, 4:5 and 9:16, checked on the day.
- **Ad strength** is advice, not a ranking factor.

## 6. Landing page and policy

- **Quality Score** has three parts: expected clicks, ad relevance, and landing-page experience.
  - The landing page must say the same thing as the ad, load fast on a phone, show proof, and make the next step obvious.
  - A1 builds or fixes it.
  - With final-URL expansion, exclude pages that do not convert.
- **India policy points** (checked live on the day):
  - **Financial services:** third-party verification and regulator licence (RBI, SEBI, MCA, ICAI, SIDBI or exempt), with business details exactly as on the regulator's record [official].
  - **Healthcare:** prescription-drug promotion only for certified pharmacies after applying [official, Apr 2026]. Doctors and clinics also follow their council's rules and the Drugs and Magic Remedies Act list.
  - **Real estate:** the RERA number, as required [to verify].
  - **Education:** results claims ("100% placement", "guaranteed") are misleading unless proven.
  - **Political or election ads:** pre-certification.
  - **Trademarks:** no competitor's brand in ad text.
- **Health businesses:** also the healthcare checklist in the SKILL (title use under the NCAHP Act and the state council, ASCI health claims, consent for patient photos, no before-and-after).
- **Misrepresentation:** no fake urgency, no hidden fees, no claims the site does not support.

## 6b. Merchant Center (online shops) [official; each step checked live]

- The owner creates the account and verifies and claims the site; on Shopify through the Google & YouTube app.
- Business information and contact details match the site.
- Shipping, returns and policy pages are live and easy to find.
- The feed: real titles in buyers' words; true data; `identifier_exists` set to no for handmade items without a barcode.
- Free listings first, then Shopping or PMax.
- **Misrepresentation suspensions** come from claims the site cannot back, hidden costs, missing policies or contact details. Craft and origin claims ("pure silk", "handloom", Silk Mark, Handloom Mark, a GI tag) only with proof in `products.md` or `proof.md`.

## 7. The routine

- **Weekly:**
  - search terms and themes, then add negatives;
  - lead quality against the A13 CRM: count real, junk and duplicate leads, with no names;
  - asset report: replace the weakest;
  - disapprovals and policy;
  - budget pacing.
- **Monthly:**
  - cost per qualified lead or ROAS against the target, over 2 conversion cycles;
  - upload qualified leads and sales;
  - PMax channel and placement reports;
  - impression share lost to budget;
  - one experiment (landing page, assets or bidding).
- **Junk leads:**
  - lead-form qualifying questions and OTP;
  - reCAPTCHA on site forms;
  - bid on qualified-lead conversions, not raw form fills (PMax especially drifts to cheap junk otherwise) [reported];
  - Search Partners and Display left on only after checking.
- **Common mistakes to prevent:**
  - no tracking, or page views counted as conversions;
  - too many campaigns for the budget;
  - daily tinkering;
  - pause and restart;
  - a generic home page as the landing page;
  - no GSTIN on billing;
  - auto-apply recommendations left on (they can raise budgets, add broad keywords and turn on auto-assets);
  - changes from a Google rep's call or Ask Advisor made without the plan and the owner's yes;
  - regulated categories run without verification.

## 8. Tools Claude can use, and access to ask for

| Need | Route |
|---|---|
| Competitors' ads | Google Ads Transparency Center (public; web fetch, else Claude in Chrome with the owner's yes, else 5 to 10 screenshots from the owner; it often does not load in a web fetch) |
| Keyword volumes and costs | Keyword Planner (needs an account; the owner shares exports or screenshots). Before an account exists: Google Trends, autocomplete and A20's `keyword-map.csv` |
| Reading the account | The owner's exports or screenshots. The official Google Ads MCP server reads only, as of Dec 2026 [official]; a late-2026 update added asset and label write tools only, never campaign status, bids or budgets [reported]. It needs a developer token and a Cloud project the owner sets up (Claude never sees the token), and Google's developer policy now restricts hosted wrappers (check live). A claude.ai connector if one exists, added by the owner with the `connect` skill and recorded in `connections.md` (check status, write scope, cost and safety on the day). Google's own "Ask Advisor" agent inside the Ads screens, English beta, changes only with the owner's approval and logged in `ads-log.csv` |
| Building | Step-by-step build sheet for the owner, or a Google Ads Editor CSV with status Paused that the owner imports, reviews and posts. In the Ads screens, Publish turns a campaign on, so publish only after the pre-launch check passes. Claude in Chrome fills screens only after a yes per screen and stops before Publish, Enable, billing, terms, verification and any "Apply recommendation". A third-party connector with write access only after it is checked live and the owner says yes, creating campaigns paused |
| Reporting | Looker Studio with the native Google Ads and GA4 connectors; Google Ads scripts for alerts (the owner installs them) |
