# Folder and file templates

Create exactly this structure. Names must match for every business, because other skills look for these paths. Several names contain spaces and "&": put the full path in quotes in every command.

```text
<Business Name> HQ/
  CLAUDE.md
  00 Start Here/
    index.md
    ai-rules.md
    missing-info.md
    team.md          (company chart; formats in the `ceo` skill's references/company.md)
    decisions.md     ("Aapka Faisla", empty table)
    handover.md      (handover notes, newest on top)
    lessons.md       (repeated mistakes as rules, empty table)
  01 Business/
    business.md
    competitors.md
    sales-process.md
    goals-PRIVATE.md
  02 Products & Offers/
    products.md
    faqs.md
    margins-PRIVATE.md
  03 Customers/
    ideal-customer-profile.md
    segments.md
    customer-product-matrix.md
    customer-words.md
  04 Brand Kit/
    brand-building.md
    brand-kit.md
    design-system/
      design-system.md
      logos/
      fonts/
  05 Founder & Trust/
    founder-story.md
    proof.md
  06 Assets/
    Logo/
    Founder & Team/
    Products/
    Creatives/
    Videos/
    Proof/
      Testimonials/
      Case Studies/
    Website/
      Client Wins/
    Scripts & Collaterals/
    assets-index.md
  07 Projects/
    README.md
  08 Inbox/
    Yahan nayi cheezein daalein.txt
```

Create every file at the start, with its header, its section headings and one line "Not filled yet". Later skills must never hit a file that is not there. When a part of the interview is saved, replace that line with the facts; what is still unknown and will be needed gets `[Missing]`. A file the owner gave nothing for keeps its headings and one `[Missing]` line.

Every document except `CLAUDE.md` and `07 Projects/README.md` starts with this header:

```markdown
# <Title>
Business: <name> | Last updated: <YYYY-MM-DD> | Updated by: Claude with <owner's name>
```

## Status tags

Written inline after a fact, or once for a table row or paragraph:

- `[Verified]`: the owner stated or confirmed it about their own business. A draft the owner approved: `[Verified: drafted by Claude, approved by owner]`
- `[Owner's claim: <proof that would support it>]`: a judgement or big result with no evidence on file yet
- `[Owner's retelling]`: the owner repeating what customers say; not a testimonial
- `[Unverified: <source>]`: found online or in a document, or `[Unverified: drafted by Claude]`
- `[Missing]`: not known yet

Only `[Verified]` facts may be used as claims in public material.

## Where each changing fact lives

One home file per fact. Other files point to the home file; they do not repeat the fact.

| Fact | Home file |
|---|---|
| Business name, city, legal type, since when, team size, contact details, links | `01 Business/business.md` (Snapshot) |
| What makes us different, with the proof status of each point | `01 Business/business.md` |
| Prices, inclusions, offers, guarantee, payment terms for new customers, delivery time | `02 Products & Offers/products.md` |
| Margins, average bill, repeat frequency, most profitable product, credit given to regular customers | `02 Products & Offers/margins-PRIVATE.md` |
| Revenue, targets, budgets, lead and conversion numbers | `01 Business/goals-PRIVATE.md` |
| The ideal customer in depth: who they are, pains, fears, desires, how they buy | `03 Customers/ideal-customer-profile.md` |
| The position, the one idea, the promise, messaging pillars, discount rule, brand decisions | `04 Brand Kit/brand-building.md` |
| Buying moments: the confirmed list and the one to lead with (the ICP keeps the trigger moments as found and points here) | `04 Brand Kit/brand-building.md`, section 2 |
| Brand feel, colour names and choices, photo style, tone of voice rules | `04 Brand Kit/brand-kit.md` |
| Exact design values: colour codes and roles, fonts and sizes, logo files, corners, shadows, spacing, buttons, cards, forms, image style, slide rules | `04 Brand Kit/design-system/design-system.md` |
| Customers' own words: praise, complaints, objections | `03 Customers/customer-words.md` |
| Testimonials that may be shown, proof numbers, awards, client names | `05 Founder & Trust/proof.md` |
| Rules on what must never be said, claimed or shown | `00 Start Here/ai-rules.md` |
| When a file was last updated | that file's own header |

The story of the business (how it started, turning points) is told in `founder-story.md` even though the founding year also appears in the Snapshot. That overlap is fine; the rule is for facts that change.

---

## CLAUDE.md (folder root)

Short. Claude Code loads it automatically when this folder is opened.

```markdown
# <Business Name> HQ

This folder is the single source of truth for <Business Name>. Owner: <owner's name>.
Before any task, read `00 Start Here/index.md` and `00 Start Here/ai-rules.md`, then only the files the task needs.
Talk to the owner in <their language>, simply, a few questions at a time.
```

Below these lines add the "MDM Business OS" section exactly as the `ceo` skill's `references/hq-instructions.md` gives it; that file is the source for this section. Create `team.md`, `decisions.md`, `handover.md` and `lessons.md` in the formats of the `ceo` skill's `references/company.md`, with `Malik: Dominator ji` until the owner's name is known.

## 00 Start Here/index.md

- 5-line summary of the business: what it sells, to whom, where, main difference, main goal this year. Write the goal in words, without private numbers (for example "grow sales of printed boxes", not the revenue figure).
- Owner's name and preferred language
- How the owner likes to work (one line, filled during setup: short messages, short sittings, voice notes, best time)
- "The 12 things every business needs, and where each one is" table, so the owner can see nothing is left out:

  | # | Knowledge area | Where it is |
  |---|---|---|
  | 1 | Business index | `00 Start Here/index.md` |
  | 2 | Business identity and model | `01 Business/business.md` |
  | 3 | Products, services and offers | `02 Products & Offers/products.md`, `faqs.md` |
  | 4 | Customers: the ideal customer profile, segments, their words | `03 Customers/ideal-customer-profile.md`, `segments.md`, `customer-product-matrix.md`, `customer-words.md` |
  | 5 | Positioning and competition | `01 Business/competitors.md`; the position itself in `04 Brand Kit/brand-building.md` |
  | 6 | Brand: position, promise, proof, message (brand building); logo, colours, fonts, voice (brand kit); exact design values (design system pack) | `04 Brand Kit/brand-building.md`, `brand-kit.md`, `design-system/design-system.md` |
  | 7 | Founder, team and trust | `05 Founder & Trust/` (both files) |
  | 8 | Asset library | `06 Assets/assets-index.md` |
  | 9 | Customer journey and sales system | `01 Business/sales-process.md` |
  | 10 | Goals and economics | `01 Business/goals-PRIVATE.md`, `02 Products & Offers/margins-PRIVATE.md` |
  | 11 | AI instructions and rules | `00 Start Here/ai-rules.md`, `CLAUDE.md` |
  | 12 | Execution projects | `07 Projects/` |
- Table: file, what it contains
- Two empty sections for later work, each a short list that later skills fill: "Modules" (MDM module runs: name, status, date, path, how to continue) and "Agents" (channel agents such as Website or Meta Ads: status, date, path, how to continue)
- "Where new things go" table, so that anything the owner adds later has one home:

  | New thing | Written up in | The original file is kept in |
  |---|---|---|
  | A testimonial (message, review, video) | `05 Founder & Trust/proof.md`, word for word, with name, source and permission status | `06 Assets/Proof/Testimonials` |
  | A case study, or a customer's result | `05 Founder & Trust/proof.md` (situation, what was done, result, permission) | `06 Assets/Proof/Case Studies` or `Client Wins` |
  | A notable client | `05 Founder & Trust/proof.md`, with whether the name may be used in public | `06 Assets/Proof` |
  | A script or collateral (calling script, sales script, brochure, deck, catalogue) | Listed in `06 Assets/assets-index.md` | `06 Assets/Scripts & Collaterals` |
  | A change in how customers find and buy | `01 Business/sales-process.md` | — |
  | A new product, offer, price or bonus | `02 Products & Offers/products.md`, and `faqs.md` | — |
  | Anything new learned about the ideal customer (a pain, a fear, an objection, how they decide) | `03 Customers/ideal-customer-profile.md` | — |
  | A new customer type; a customer quote | `03 Customers/segments.md`; `customer-words.md` | — |
  | Logo, photos, creatives, videos | Listed in `06 Assets/assets-index.md` | the matching `06 Assets` subfolder |
- "Which file to read for which task" table (website: business, products, faqs, ideal-customer-profile, segments, customer-words, brand-building, brand-kit, proof, assets-index; ads: products, ideal-customer-profile, segments, matrix, customer-words, brand-building, brand-kit, proof, goals; content: brand-building, brand-kit, founder-story, ideal-customer-profile, customer-words, products)
- Where the owner's original documents are, if any were read
- What the status tags mean

## 00 Start Here/ai-rules.md

```markdown
# AI Rules
Business: <name> | Last updated: <YYYY-MM-DD> | Updated by: Claude with <owner's name>

## General rules
1. Read index.md first, then only the files the task needs.
2. Use only facts from this folder. Never invent prices, claims, testimonials, numbers or product features.
3. Only facts tagged Verified may be used as claims in public material. Facts tagged Owner's claim, Owner's retelling, Unverified or Missing must not be used as claims: ask the owner, and list what you could not use.
4. Follow 04 Brand Kit/brand-building.md for what the brand stands for and says (position, promise, proof, pillars), and 04 Brand Kit/brand-kit.md for voice, language and look. Every design uses the exact values in 04 Brand Kit/design-system/design-system.md; while its status is DRAFT, a design is marked provisional and the A12 Creative Head finalises the pack first. A section of brand-building.md marked DRAFT is not approved: do not build public material on it.
5. Files with PRIVATE in the name are for strategy only. Never put their contents in anything public.
6. Always show a draft first. Do not publish, deploy, send, or spend ad budget without the owner's clear approval for that specific action.
7. Never store passwords, OTPs, API keys, logins or bank details in this folder.
8. When the owner gives new or changed information, update the home file for that fact and its "Last updated" date.
9. Do not name a competitor in public material.
10. Save outputs in 07 Projects/<project name>/ and end every task with a short note of what was done and what is pending.
11. When the owner says "inbox check karo", or 08 Inbox has files in it: read each file fully, write it up in its home file as the "Where new things go" table in index.md says, move the original to the folder named there, and tell the owner in their language what went where. A testimonial, result or client name is recorded with permission status "not asked" until the owner says the person has agreed. Never delete a file from the Inbox; move it.

## Rules specific to this business
<what must never be said, claimed or shown, from the brand kit interview and the owner's corrections; or one [Missing] line>
```

## 00 Start Here/missing-info.md

Two tables.

Setup progress, updated after every step. If a sitting stopped in the middle, write the exact point in Status ("stopped after round 3 of the customer profile").

| Sitting | Step | Status (Done / Not done / Nothing to do) | Date |
|---|---|---|---|
| 1 | Folder created | | |
| 1 | Owner's documents read | | |
| 1 | Online research and owner's corrections | | |
| 1 | Part 1 Products & Offers | | |
| 2 | Part 2 Customers: types and ratings | | |
| 2 | Part 2 Customers: ideal customer profile written | | |
| 2 | Part 2 Customers: profile read back and confirmed by owner | | |
| 3 | Part 3 Business & Competition | | |
| 3 | Part 4 How customers find and buy | | |
| 3 | Part 5 Brand: brand building (position chosen by owner?) | | |
| 4 | Part 5 Brand: brand kit | | |
| 5 | Part 6 Founder & Trust | | |
| 5 | Check with the owner (Step 5) | | |
| 5 | Hand-over (Step 6) | | |

What is missing, most important first. First the items that block a website or an ad (contact details, prices, logo and colours, proof for the main claims, permission for testimonials), then the rest:

| # | What is missing | File to update | Why it matters | Reason (Not asked yet / Owner does not know / Owner will send later) | How the owner can provide it |
|---|---|---|---|---|---|

## 01 Business/business.md

Sections: Snapshot table (owner, business name, city, legal type and GST registration, since, team size, areas served, phone, WhatsApp, email, address, working hours, links) · What we do in one paragraph · How we make money · Why we exist (mission, vision, beliefs, in the owner's words) · How we work (process, values, what we never do) · What makes us different, with the proof status of each point · Owner's claims that still need proof (the claim in the owner's words, and what would prove it)

## 01 Business/competitors.md

Table per competitor or alternative: name, link, what they offer, their strength, their weakness, why customers pick them, and how we compare. Fill from research only what their page shows; the rest comes from the owner, or stays Missing. Include "do nothing" and "do it yourself" as alternatives. For why customers pick us, point to `business.md`.

**Category crowd** [added 1.7]: the colours, words and claims nearly everyone in this category uses, from the research, confirmed by the owner. The brand does not stand here.

The positioning statement is not written here. End with one line pointing to `04 Brand Kit/brand-building.md`, section 3.

## 01 Business/sales-process.md

Where enquiries come from (with rough share) · Steps from enquiry to payment (who, how, how long) · What counts as a confirmed order or booking versus only an enquiry · After sale (delivery, service, follow-up, referral) · Where enquiries get lost

## 01 Business/goals-PRIVATE.md

12-month goal and by which month · revenue now versus target · priority segments (the product to push is in `products.md`) · monthly marketing budget · key numbers if known (leads per month, conversion)

## 02 Products & Offers/products.md

One block per product/service/package: name · what it is · what is included and not included · price or range, with date and whether GST is included · minimum order · who it is for · main benefits in the customer's language (from what the owner and customers said) · delivery time and area · guarantee and policies. Then: payment terms for new customers · current offers with end dates · best seller · priority to push · price history.

Proof for a product is not repeated here: point to `proof.md`.

## 02 Products & Offers/faqs.md

Question and the owner's real answer, grouped by product, with a "General" group. If none were collected, one `[Missing]` line.

## 02 Products & Offers/margins-PRIVATE.md

Per product: rough margin, most profitable product, average bill value (per customer type if known), repeat frequency, credit given to regular customers. If the owner shares nothing, keep the file with one `[Missing]` line.

## 03 Customers/ideal-customer-profile.md

The deep profile of the customer type rated ideal. The method, the interview rounds, the sections of the file and how to mark each line are in `references/icp.md`; follow it exactly. One profile per file section if a second ideal type is added later. This is the first file any marketing task reads after `index.md` and `ai-rules.md`.

## 03 Customers/segments.md

Summary table of all segments with rating A (ideal), B (okay), C (avoid), and the owner's reason. A rating the owner did not give is `[Missing]`, not a guess. For a C segment, say whether the business still sells to them when they come, or not at all. The A segment gets a two-line block that points to `ideal-customer-profile.md`. Each B segment (and a segment with no rating yet) gets a short block: who they are · buying trigger · main problem · usual reason for not buying · who decides and who pays · where to find them · how they feel about price, in words (bargains hard, pays for quality). Spending amounts are private and go in `margins-PRIVATE.md`.

## 03 Customers/customer-product-matrix.md

Table: segment · product they buy · buying situation · main reason to buy · message angle (draft by Claude) · proof to show (point to `proof.md`). One row for each combination the owner confirmed. Combinations nobody confirmed go in one `[Missing]` line below the table, not in invented rows. This is what ads and website pages are built from.

## 03 Customers/customer-words.md

Exact quotes, grouped as: what they praise about us · what they complain about (about us, and about their earlier supplier, kept apart) · how they describe their problem · what they say when they do not buy. This file is the one home of every customer's words; `proof.md` lists only the quotes that may be shown in public and points here.

Each quote has its source, in one of these forms:
- a review: the link and date
- a message the owner pasted or forwarded: `"<exact words>" (WhatsApp from <name or "a customer">, <business type, city>, pasted by owner on <date>; permission: not asked / yes on <date>)`
- a review the owner read out or copied with no link: `"<exact words>" (<platform> review by <name as shown>, read out by owner on <date>; link: Missing)`
- something the owner repeated from memory: `[Owner's retelling, <date>]`, which is not a quote and is never shown in public as one

## 04 Brand Kit/brand-building.md

The brand strategy: the one idea, position, promise, proof, personality, message, rights, decisions and assumptions. The method, the questions and the sections of the file are in `references/brand-building.md`; follow it exactly. Any marketing task reads this file before `brand-kit.md`.

## 04 Brand Kit/brand-kit.md

The kit that carries the strategy. How the business wants to be seen, the messaging pillars and the position are in `brand-building.md`, not here.


The feeling the brand should give at first sight (the owner's choice, in a few words) · Logo (files in 06 Assets/Logo, design copies in design-system/logos; versions available: full, icon, one-colour, editable file; usage do's and don'ts only if the owner or designer has any) · Colours (the names and the choice in words, where used, colours to avoid; codes, roles and CMYK: see `design-system/design-system.md`) · Fonts (the font feel the owner chose, any Hindi or regional script; font names, files and sizes: see `design-system/design-system.md`) · Visual style (photo style chosen and what photos must never look like, mood, brands they like, what they dislike in their industry's ads) · How ads, posts and print should look (photos or graphics, how much text, owner's face or product in front) · The owner in creatives, if they appear (photos, how to show them, do's and don'ts) · Voice (personality in 3 or 4 words, language, formality; tone of voice rules: three or four, each with an "aise bolte hain" and an "aise nahi" line, approved by the owner) · Words we use / never use · Tagline · Never claim or show: point to `ai-rules.md` · How to stay on-brand: a short checklist for AI and design tools (colours to use, the voice in one line, must-dos, never-dos)

## 04 Brand Kit/design-system/design-system.md

The design system pack: every exact value a designer or a design tool (Claude Design, Canva, Magnific, the designer sub-agent) needs, decided **before** any design is made, so that every post, ad, page, brochure and deck looks like the same brand. Exact codes and sizes live only here; `brand-kit.md` keeps the owner's choices in words and points here.

At the top: `Status: DRAFT` (business-setup fills what is known) or `Status: FINAL V<n>, approved by owner on <date>` (only the A12 Creative Head sets FINAL, at its C0), and one line "Claude Design: not made / made on <date> as '<name>' / not available on this plan".

Sections, each value with Verified, Unverified or Missing:
1. **Colours**: a table of name, hex, role (primary, secondary, accent, background, surface, text, muted text, border, success, warning, error), where it is used and roughly how much (for example 60 / 30 / 10), the text-on-background pairs that are easy to read, CMYK only if a printer or designer gave it, colours never to use.
2. **Fonts**: heading font, body font, and the Hindi or regional script font if the brand writes in one; for each, the Google Fonts name or the file name in `fonts/` and its licence (free for business use, bought, or unknown); weights used; a size scale for phone, web, print and slides; line height.
3. **Logo files**, kept in `logos/`: full colour, icon or symbol, light version for dark backgrounds, dark version for light backgrounds, one-colour; SVG where it exists, else a PNG with a transparent background of at least 1000 px. For each: available or Missing. Clear space, minimum size, backgrounds it may sit on, never-dos (stretch, recolour, shadow, busy photo behind it).
4. **Shapes and parts**: corner radius (sharp, soft, round, with a number), shadows (none, light, strong), borders, a spacing scale, buttons (main and second: colour, text style, shape), cards, form fields, icon style (line or filled, stroke).
5. **Images**: photo style, AI-image style (the look and the prompt words for Magnific), illustration style if any, what images must never look like.
6. **Slides and decks**: size 16:9; layouts for the title slide, a section slide, a content slide, a numbers or chart slide, a quote or testimonial slide, the closing slide with the call to action; most words on a slide; where the logo and the footer sit.
7. **Layout and motion**: grid and margins for phone and web, where text sits on photos, how much movement (none, gentle, lively).
8. **Do and don't**: five or six of each, plus the avoid list (category clichés, generic AI looks).
9. **Brand sample page**: `brand-sample.html` in this folder, made by the A12 Creative Head at C0. It shows everything above on one page (colour swatches with codes, the fonts in English and the brand's script, logo on light and dark, buttons, a card, a form, a sample post, a sample slide). It is the file Claude Design reads best.

Business-setup creates this file as DRAFT, fills sections 1, 2, 3 and 5 from the owner's brand-kit answers, writes "decided by the Creative Head at C0" in sections 4, 6, 7, 8 and 9, and adds the missing logo and font files to `missing-info.md`. It never invents a code: colours read from a logo stay Unverified until the owner or their designer confirms them.

## 05 Founder & Trust/founder-story.md

Facts timeline first (before the business, the trigger, early struggle, turning point, today, what drives them), in the founder's own words where possible. Then team list. A polished story script can be written later from these facts.

## 05 Founder & Trust/proof.md

Numbers we can state (years, customers, projects), each with its status · testimonials word for word with name, source and permission status (agreed / not asked / refused) · case studies (situation, what was done, result) · awards, certificates, media, memberships · notable clients, and whether each may be named publicly

## 06 Assets/assets-index.md

Table: file name, folder, what it shows, can it be used in ads (yes / no / ask). Screenshots that show a customer's name or number are "ask" until the customer agrees. Start with whatever files exist, plus a "please add" list: logo (PNG with transparent background), founder photo, team photo, 5 to 10 product or work photos, any videos, old creatives, testimonial screenshots, result screenshots and certificates (these go in `Proof`), and scripts, brochures and decks already in use (these go in `Scripts & Collaterals`).

Create the empty subfolders shown in the tree, unless the owner already keeps these files in their own folders (then only index them, as SKILL.md Step 2 says).

## 08 Inbox/Yahan nayi cheezein daalein.txt

A short note in the owner's language. It says: put anything new here (a testimonial screenshot or video, a customer's result, a new script, details of a new offer, any document or photo), then tell Claude "inbox check karo"; Claude will read it, put it in the right file and folder, and say what went where. Never put passwords, OTPs or bank details here.

## 07 Projects/README.md

One line: each task (website, Meta ads, content) gets its own subfolder here with drafts and final outputs.
