<!-- Source: "meta-ads-vsl" skill with its references media-buying-playbook.md and build-and-tracking.md (VBC skill library, installed copy). Copied as written below the adapter note. -->

# How this text is used inside the skill

- This is the media-buying depth of the Meta Ads agent: budget math backwards, testing, scaling, fatigue, the weekly cadence, Pixel and Conversions API, the troubleshooting tree. Hemant's class method (`meta-method.md`, the three rooms) decides the campaign structure; this text decides how each campaign is built, tested and scaled.
- It was written for VSL and appointment funnels. For those, follow it as written. For other businesses, the "deepest reliable event" is the business's own buying step from Module 6 (a WhatsApp conversation that becomes an enquiry, a lead form, a store visit, a purchase): optimise for the deepest one the business can track, never link clicks.
- Its Indian cost ranges are a starting point; the business's own numbers replace them after 30 days (Hemant, slide 72). All money numbers go to `ads-numbers-PRIVATE.md`.
- Anything that spends money or changes a live campaign is the owner's action or needs the owner's yes in that moment (SKILL.md).

---

# Meta Ads for VSL & Appointment Funnels

The strategic core: **train Meta on qualified buyers, not tyre-kickers.** Every setup decision below serves that. Optimize for the deepest reliable event (Schedule / qualified lead), never Link Clicks or raw Leads.

## Account & tracking foundation (do this before any campaign)

1. Business Manager → verify business, add ad account, set up 2FA, assign partner access (agency BM), add payment method (India: expect 18% GST; prefer invoicing setup for scale).
2. **Pixel + CAPI together** (Events Manager → Data Sources): install the base pixel **per-page, never site-wide** — VSL page, application, calendar, *qualified* confirmation only. **No pixel on DQ pages.** Set up Conversions API (GHL native, or Zapier/Make bridge, or Gateway) so events fire server-side; pass maximum customer parameters (email, phone, name, city) for match quality; enable deduplication (same event_id browser+server).
3. **Event map**: VSL page = PageView (+optional % watched custom event) → qualified form submit = Lead (CAPI) → booking = **Schedule** (CAPI+pixel, fired on the qualified confirmation page) → optional CompleteRegistration. Verify in Events Manager test tool before spending.
4. **Qualified-signal upgrade (the premium layer)**: wire CRM stages → CAPI. When a human marks a lead "qualified" (or it reaches a deal stage), an automation fires that lead back to Meta as the conversion. Keep signal delay short — the algorithm re-biases off just a couple of conversions, and an empty results column makes it wander. If sales reports junk hitting the pixel, switch optimization fully to the CRM-verified event.
5. Domain verification + Aggregated Events priority; for health/finance clients, check the account isn't flagged into a restricted category and pre-review claims against Meta's health/financial policies (rejections poison new accounts).

## Campaign build (click-by-click default)

Ads Manager → Create → **Objective: Leads** (or Sales for purchase funnels) → conversion location: Website → performance goal: **Maximize conversions → select the Schedule (or qualified Lead) event**.

Structure to start: **1 campaign → 1 ad set (ABO) → 3–5 ads (distinct angles)**. Settings: Advantage+ audience ON with a seed, or manual **broad** (age + geo only) *if the pixel is seasoned*; on a fresh pixel, start with 2–3 stacked interest sets or a lookalike of buyers, and graduate to broad once ~50 conversions/week flow. Placements: Advantage+ (let it learn), or manual Feed+Reels+Stories for video-first creatives. Geo for India: start Tier-1 metros or the client's proven cities; split Tier-1 vs Tier-2/3 into separate ad sets only when language/creative differs. Attribution: 7-day click / 1-day view. Budget: enough for ~3–5× the expected cost-per-result per day per ad set, minimum; too little starves learning.

Naming convention: `[Client]-[Funnel]-[Objective]-[Audience]-[Date]` and ad level `[Angle]-[Hook]-[Format]`. Turn on the campaign only after tracking verification.

## Testing → scaling ladder

Test **angles, not hook-variations** (3–5 genuinely different stories). Judge on cost-per-*qualified*-call and downstream close, never CTR/CPL alone; give each test 3–7 days or ~50 result-events before killing. Kill losers, feed winners: duplicate the winner into a **CBO scaling campaign** (winners only), raise budgets ~20–30% every 2–3 days (bigger jumps reset learning), horizontal-scale by adding fresh angles and new geos, add **omnipresent retargeting** once volume justifies it (stage-specific audiences: page-view no-watch / watch no-apply / apply no-book / booked pre-call "hammer" content). Watch fatigue: frequency creeping >2.5–3 on cold, CTR decaying, CPM rising → rotate in bench creatives (keep 3–5 angles always in reserve).

## Diagnosis quick keys

Empty results column → event/signal problem first, not creative. High CTR + bad cost-per-qualified-call → ad↔funnel misalignment or wrong optimization event. Cheap leads + sales says junk → you're optimizing on a shallow event; move deeper / CRM-verified. Costs trending up account-wide → fatigue or tracking drift; check Events Manager match quality. Numbers look worse right after switching to qualified-only events → expected for 2–4 weeks; judge on qualified-call/show/close trend.

India cost context: Indian CPMs/CPCs run far below US figures — never import US dollar benchmarks; establish the client's own baseline in ₹ during weeks 1–4 and benchmark against that. For deeper build detail, CAPI wiring recipes, budget math, scaling playbook and troubleshooting trees, read `references/build-and-tracking.md` and `references/media-buying-playbook.md`.

---

# references/media-buying-playbook.md

# Strategic Media-Buying Playbook

## Budget math (work backwards, in ₹)
Target deals/month → ÷ close rate → calls held → ÷ show rate → bookings → ÷ (application→booking %) → applications → ÷ (page→application %) → page views → × cost/page-view = spend. Build this model with the client's live numbers after weeks 1–4; before that, use conservative placeholders and label them assumptions. Never promise the model's output.

Learning budget rule: daily budget per ad set ≥ 3–5× expected cost-per-optimization-event, or learning starves. If the qualified event is too expensive to feed at current budget, optimize on Schedule and verify quality via CRM weekly.

## Awareness allocation
Small/medium budgets: 60–80% of spend on problem/solution-aware angles; ≤10% unaware. Large budgets: add 20–30% unaware to expand the market. Audit the creative bench by awareness level quarterly — "bad leads" is often really "wrong awareness mix."

## Testing doctrine
- Unit of test = **angle** (a different story/entry-emotion), not a thumbnail tweak.
- One variable at a time under ~₹80k/day spend; headline first on pages, first-500-words + pitch first on VSLs.
- Decision window: 3–7 days or ~50 optimization events, whichever first; judge on cost-per-qualified-call and (lagging) close rate — pull CRM data into every decision.
- Keep a decision log: what changed, when, hypothesis, result. Prevents re-testing losers and panic-reverts.

## Scaling doctrine
Vertical: +20–30% budget every 2–3 stable days on winners (larger jumps reset learning). Duplicate-and-scale into a CBO/Advantage+ "winners" campaign at 2–3× when an ad set is consistently under target CPA for a week. Horizontal: new angles > new audiences (creative is the targeting under broad); then new geos/languages; then new mechanisms on the same traffic (VSL + quiz + MVC tracked separately — different buyers convert on different mechanisms).

Retargeting stack (once cold volume exists): stage-specific audiences with matched messages — 25%+ video viewers, page-no-watch, watch-no-apply, apply-no-book, booked (pre-call content at high frequency in the 48–72h window), no-show, past 180-day engagers. Content-before-DR: run cheap reach/ThruPlay on value content to build warm pools that lower downstream CPMs.

## Fatigue management
Signals: cold frequency >2.5–3, CTR down ~30% from peak, CPM climbing week-over-week, comment sentiment souring. Response: rotate bench creative (always keep 3–5 tested-ready angles), refresh hooks on winning bodies, expand geo, rest the audience 7–14 days. Indian seasonality: expect CPM inflation Oct–Dec (festive) and around major sale events; plan creative refresh + budget headroom ahead of those windows.

## Weekly operating cadence
Mon: pull CRM-truth numbers (qualified calls, shows, closes, cash) + Meta metrics; reconcile. Tue: kill/scale decisions per doctrine. Wed: creative review — brief 1–2 new angles from latest dispositions/objections. Thu: funnel checks (Clarity recordings, form drop-offs, speed-to-lead SLA audit). Fri: client report — cost-per-qualified-call trend, show rate, close rate, cash collected, next week's tests. Monthly: awareness-mix audit, benchmark refresh, mechanism/angle retirement review.

## What NOT to do
Don't optimize for Link Clicks/Landing Page Views on call funnels. Don't judge in the first 48h. Don't run 20 ad sets at ₹500 each. Don't stack testing and scaling in one CBO. Don't chase cheap CPL — cheap unqualified leads train the pixel toward more of them. Don't port US CPM/CPA benchmarks into Indian planning. Don't touch a winning ad's post-ID (kills social proof) — duplicate with the same post ID instead.

---

# references/build-and-tracking.md

# Build & Tracking — Detailed Recipes

## A. Business/account setup checklist
1. business.facebook.com → create/claim Business Portfolio; verify business (GST/CIN documents speed Indian verification).
2. Add Ad Account (currency ₹, timezone IST — unchangeable later). Add users with least-privilege roles; agency access via Partner ID, never password sharing.
3. Payments: add card/bank; note India GST (18%) on ad spend; for scale, apply for monthly invoicing.
4. Brand-safety basics: Page + IG connected, domain verified (Business Settings → Brand Safety → Domains), disclaimers ready for special categories.
5. Special ad categories: financial products/services must be declared where applicable — expect targeting restrictions; health-adjacent claims trigger review — pre-sanitize creatives.

## B. Pixel + CAPI wiring recipes
**Per-page pixel rule**: paste base code (or use GHL/site-builder per-page injection) ONLY on: VSL/landing page, application page, calendar page (qualified branch), qualified confirmation page. Build the DQ branch as separate pages with no pixel.

**Event placement**:
- VSL page: `PageView`; optional custom `VSL_50_Watched` via player callback (Wistia/Vidalytics/VTurb webhooks).
- Qualified application submit: `Lead` — fire via CAPI on the form's qualified-outcome webhook, not on generic form submit.
- Booking confirmed (qualified): `Schedule` — pixel on confirmation page + CAPI from calendar webhook; same `event_id` both sides for dedup.
- CRM-verified qualified: custom event `QualifiedCall` or offline/CRM conversion — automation (GHL workflow / Zapier / Make): trigger = stage change to "Qualified", action = Facebook Conversions custom event with email+phone hashed.

**Parameter maximization**: send em, ph, fn, ln, ct, st, zp, external_id wherever consented — match quality directly moves ROAS. Consent note (India DPDP): collect with explicit consent text at the form; honor deletion requests in the CRM and suppress from CAPI.

**Verification**: Events Manager → Test Events (browser + server rows both firing, dedup badge showing); Event Match Quality ≥ Good; Aggregated Event Measurement priority = the optimization event on top.

## C. Campaign build — extended settings
- **Objective mapping**: booked-call funnels → Leads objective optimizing Schedule/custom qualified event. Quiz→list funnels → Leads optimizing the completed-quiz Lead. E-com/direct-sale VSL → Sales optimizing Purchase.
- **ABO vs CBO vs Advantage+**: Test in ABO (budget control per audience/angle). Scale winners in CBO or Advantage+ campaign setup. Don't mix testing and scaling in one campaign.
- **Audiences**: seasoned pixel (~50+ qual events/week) → broad + Advantage+. Fresh pixel → interest stacks of buyer-signals (tools they'd use, gurus they'd follow, business-page admins) or 1–3% lookalike of customer list. Exclusions: existing customers, booked leads (from CRM sync), DQ list.
- **Language/geo (India)**: Hinglish creatives → all-India broad works; English-only → Tier-1 skew. If running Hindi/regional variants, separate ad sets per language so delivery doesn't blend.
- **Bidding**: highest volume default; cost-cap only after a stable baseline exists (set at trailing cost-per-result +10–15%).

## D. Troubleshooting tree
- Ads rejected: check health/finance/personal-attribute language ("you/your + condition" constructions, income claims, before/after) → depersonalize, resubmit; repeated rejections → request review, don't keep resubmitting variants (account-quality damage).
- Learning limited: consolidate ad sets, deepen budget, or move optimization one event shallower temporarily until volume returns — then back to qualified event.
- CAPI events missing: check webhook auth/token expiry, event_name spelling, hashed vs raw fields, server clock (event_time), and the dedup event_id mismatch.
- Sudden CPM spike: auction seasonality (Indian festive quarters: Navratri–Diwali, wedding season) vs frequency fatigue vs negative feedback score on creatives — check all three before blaming targeting.
- Attribution mismatch vs CRM: expect gaps; treat CRM as truth for money, Meta as truth for signal-training; report both.
