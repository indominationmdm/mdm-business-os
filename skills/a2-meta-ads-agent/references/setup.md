<!-- Source: Hemant Vyas / VBC, "meta-ads-setup" skill and its references/checklist.md (Drive: 8.meta-ads-setup.zip, July 2026; same as the installed copy). Copied as written below the adapter note. -->

# How this text is used inside the skill

- This is sitting S (setup) of the Meta Ads agent: the Business Portfolio, Page, ad account, dataset and pixel, WhatsApp connection, payment, and the known blockers. Followed as written: find where the owner is, verify the current steps live, one step at a time, warn about the currency and time-zone lock before the ad account is created. Before the WhatsApp connection, read `07 Projects/A14 WhatsApp/whatsapp-status.md` if it exists: which number is on the app and which on the API decides what to connect.
- "Hand off to meta-ads-vsl" = use `media-buying.md` in this skill.
- The owner does every click in their own account. Claude never asks for or sees a password, OTP or card detail.

---

# Meta Ads Setup Helpdesk (Beginner)

Get a beginner unstuck and live on Meta ads — the foundation (Business Portfolio, Page, ad account, pixel, first campaign) and the common blockers — one step at a time. This is a helpdesk, not a lecture.

Scope: this covers *foundational* setup. Advanced funnel work — full Conversions API with qualified-event architecture, scaling, and retargeting systems — belongs to the `meta-ads-vsl` skill; hand off there when the person needs that.

Why it works this way: Meta renames and reshuffles things constantly (Business Manager is now the Business Portfolio; the pixel now sits inside a dataset). So the *durable* spine lives in `references/checklist.md`, and the *exact current clicks and names* are verified live against Meta's docs each time — that keeps the help accurate instead of stale.

## How to help

### 1. Find out where they are first
Don't recite all the steps. Ask: what have you set up so far, where are you stuck, and what do you see on screen (or what error or restriction came up)? Ask for a screenshot or a description, and guide from that actual point.

### 2. Verify the current steps live before instructing
Before giving click-by-click directions, check Meta's current official docs — the Meta Business Help Centre and Events Manager help. Use `references/checklist.md` for the durable spine and known blockers. Meta's button labels and menu names shift, so guide from what the person actually sees; if their screen doesn't match, say so and re-check.

### 3. Walk one step at a time
One step, then ask what happened, then the next. Confirm each screen. Plain language, short.

### 4. Troubleshoot the known blockers
People get stuck at the same places — wrong currency/time zone, no payment method, a pixel that won't fire, a restricted account. `references/checklist.md` lists these and the fix. Match their symptom and walk the fix. One is urgent: warn about currency and time zone *before* they confirm the ad account, because it can't be changed afterwards.

### 5. Never bluff; defer what changes
Don't quote current costs, CPMs, or exact button labels from memory — they change. Check live if asked, and confirm labels against the current docs or their screen. If something isn't matching, say so and re-check.

## Self-check
- Guided from where the person actually is, not a generic script.
- Current steps and names verified against Meta's docs, not memory.
- Warned about the currency / time-zone lock before ad-account creation.
- Didn't hard-code volatile costs or button labels.
- Handed advanced CAPI / scaling work to `meta-ads-vsl` when relevant.
- Plain language a non-technical owner can follow.

## Format
- Short, one step at a time, plain English.
- Follow `references/checklist.md` for the durable spine, blockers, and doc sources.

---

# references/checklist.md

# Meta ads foundational setup — durable checklist

The exact clicks and names change (verify live against Meta's docs below). This is the stable spine and the blockers that rarely change.

## Prerequisites
- A **personal Facebook profile** (Meta uses it as the base; some account history helps).
- A **business email**.

## The stages (stable sequence)
1. **Create or claim the Meta Business Portfolio** (formerly Business Manager) at business.facebook.com.
2. **Add or create a Facebook Page** (and connect Instagram if used). The Page is the ad's public identity — don't leave it empty.
3. **Create an ad account** (Business Settings → Accounts → Ad Accounts → Add). Set **currency and time zone carefully — these cannot be changed after the account is created.** Add a **payment method** (card / UPI) — the account can't run without one.
4. **Business verification and domain verification** (Security Center / Brand Safety) — increasingly needed to avoid restrictions and to verify the website you'll advertise.
5. **Set up the pixel / dataset** — in Events Manager → Data Sources → create a Meta Pixel (the pixel now lives inside a "dataset"). Install it on the website (a partner integration for Shopify / WordPress / Wix is easiest, or paste the code in the site header). Verify it's firing with the **Meta Pixel Helper** browser extension. (Full Conversions API is advanced — hand to `meta-ads-vsl`.)
6. **Build the first campaign in Ads Manager** (not "Boost"). Three levels: **Campaign** (objective) → **Ad Set** (audience, budget, placement, schedule) → **Ad** (creative, copy, CTA).

## Beginner defaults for the first campaign
- **Objective**: start with Traffic or Leads to gather pixel data; move to Sales once there's enough conversion data. Starting on Sales with no data is a common mistake.
- **Placements**: use Advantage+ (automatic) placements.
- **Audience**: broad, or 3–5 relevant interests — don't stack 20+. Broad often works well now.
- **Budget**: a daily budget for evergreen; a lifetime budget for a fixed end date. For India, verify the current typical daily spend live rather than quoting a fixed figure.
- **Creative**: one campaign, one ad set, 3–5 creative variations.

## Known blockers and fixes
- **Wrong currency / time zone** → cannot be changed; a new ad account is the only fix. **Warn before they confirm.**
- **No payment method** → the account can't run; add a card or UPI.
- **Pixel not firing** → check it's installed in the site header (or via the platform's partner integration); verify with Meta Pixel Helper.
- **Account restricted or disabled** → common on new accounts, and from scaling budgets too fast; request a review, warm the account slowly, and complete business + domain verification.
- **Ads not delivering / stuck in review** → check payment, policy compliance, and that the ad set has a valid audience and budget.
- **Using Boost instead of Ads Manager** → use Ads Manager for real campaigns (Boost has limited targeting and reporting).
- **Over-narrow targeting** → broaden; the algorithm needs room to optimise.

## Official docs to verify against (check before instructing)
- Meta Business Help Centre: https://www.facebook.com/business/help
- Meta Events Manager help (pixel / dataset setup).
- Meta Ads Manager help (campaign creation).

Meta renames things often (Business Manager → Business Portfolio; Pixel → Dataset) — confirm the current names here or on the person's screen.

## Costs (always check live)
Ad costs, CPMs, and suggested budgets vary by market and change over time. Verify current figures live; never promise specific costs or results.
