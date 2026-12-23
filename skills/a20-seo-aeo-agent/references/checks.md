# A20 checks: audit, prompt test, monthly routine

## 1. The audit (sitting E1)

Mark each line: **OK**, **X** (broken; say how it hurts), **needs access** (who can give it), or **not checked** (why). Check from outside first: web fetch and search, the PageSpeed Insights page, `site:` searches. Use the owner's access only with their yes.

**Indexing and technical**
1. Search Console verified, sitemap submitted, key pages indexed (URL Inspection or a `site:` search).
2. The "Search generative AI features" setting is ON, where the property shows it.
3. Bing Webmaster Tools verified (it can import from Search Console), sitemap submitted, IndexNow on (a plugin on WordPress).
4. One domain version with 301 redirects; self-referencing canonical tags; no important page set to `noindex`.
5. robots.txt allows the search and user bots in `seo-aeo-method.md` section 2. The training bots are as the owner chose. The firewall or CDN (for example Cloudflare's AI-bot setting) is not blocking AI search bots. A block found here is fixed first, by A15 (T4) or A1.
6. Core Web Vitals for the home page and the top 3 service pages, on mobile (PageSpeed Insights): LCP, INP, CLS, with the field data if shown.
7. Mobile: text readable, buttons tappable, no element wider than the screen.
8. Schema present and valid (Rich Results Test or the Schema Markup Validator): LocalBusiness or Organization with `sameAs`, plus BreadcrumbList, Product, Article or Event where they fit. FAQ markup is not counted as a win. No self-serving review stars.
9. HTTPS everywhere, no broken internal links on the main pages, a working 404 page.

**Pages and content**

10. Every service has its own page with a clear title (60 characters or fewer, counted; Devanagari titles checked by pixel width in a results preview), a meta description (155 or fewer), one H1, the direct answer near the top, real photos and proof.
11. City or area pages only where the business is really present, each with its own local proof. Copies are flagged as doorway risk.
12. Author or owner named, with credentials where relevant; an "updated" date on articles.
13. Thin, duplicate or AI-padded pages listed, each marked merge, improve or remove. Removal is the owner's decision, after A1 sets redirects.
14. Contact details and the WhatsApp button work on every page (shared with A1).

**Entity and local**

15. NAP identical (as in A11's `nap.md`; a home-based or service-area business shows no street address) on the website, the Google profile, Justdial, IndiaMART or the vertical sites, Bing Places, Apple Business Connect, Facebook, LinkedIn and Instagram. Each mismatch listed.
16. The same one-line description, founder name and category across profiles; Organization `sameAs` lists them.
17. Reviews: count and average on Google and on 2 or 3 other sites that matter for this category. Replies present (A11 owns the Google replies).

**Competitors**

18. For 5 to 10 money queries: who ranks in the top 5 and the map pack, and who AI answers name.
19. What their pages have that ours lack: proof, depth, prices, area pages, video.
20. Never copy their text.

**AI visibility baseline**

21. The first prompt test (section 2 below).

The audit ends with the **three biggest problems**, in plain words, and what fixing each would change toward the goal.

## 2. The prompt test (AI visibility)

**The prompts**
- Write prompts from the ICP and `customer-words.md`, the way the ideal customer would really ask. Kinds of prompt, never fixed wording:
  - "best <service> in <city> for <situation>";
  - "<problem> ka solution <city> mein";
  - "<product A> vs <product B> for <use>";
  - "who makes <product> near <area>".
- Mix English, Hinglish, Hindi, and the regional language the ICP uses.
- **The core set:** 8 prompts, the ones closest to money. **The full set:** up to 15, including the core set.
- Save them in `prompts.csv` (`prompt_id,set(core/full),language,prompt`) and keep them the same each month, so the months can be compared. A changed prompt gets a new id.

**How often and where**
- **Monthly:** the core set, on the 3 engines this ICP uses most (often ChatGPT, Google AI Mode or AI Overview, and Gemini). Run each prompt twice.
- **Quarterly:** the full set, on all engines: ChatGPT (with search), Gemini, Google AI Mode or AI Overview, Perplexity, Claude, and Meta AI (WhatsApp, Instagram) or Copilot where the ICP uses them.

**The setup, so results are fair**
- Logged out, or in the owner's private window. Never inside this Claude session, because it knows the business.
- Claude is tested in a fresh claude.ai chat with no project and memory off.
- Record the city and the device (phone or laptop), because answers change with location.
- The owner runs the prompts and shares screenshots, or Claude runs them in the owner's Chrome with a yes, logged out only. Never automate the owner's logged-in ChatGPT or other AI accounts.
- Screenshots are read in the chat and not saved; account emails in them are never copied.

**What to record** in `ai-visibility-log.csv`, columns:

`date,prompt_id,engine,language,city,device,named_runs(0-2),cited_url,position(first/listed/not),who_else_named,notes`

- Copy no answer text beyond a short phrase.
- Record no private data.

**Reading the results**
- Name the patterns: which engines name the business, and which competitors appear and why. The reasons are usually reviews, directory presence, clear specialty pages or YouTube videos.
- Turn the patterns into at most 3 actions.
- AI answers vary from run to run. Judge trends over 2 to 3 months, not a single run.

## 3. The monthly review (sitting E6)

Keep it under 30 minutes of the owner's time.

1. **What changed in search this month.** The Google Search Status Dashboard, plus news on AI Overviews, AI Mode, ChatGPT search and Bing. If a core update rolled out, say so and wait about two weeks before reacting.
2. **Search Console**, this month against last month (no Search Console data yet: use the fallbacks below):
   - clicks, impressions, top queries and top pages;
   - new queries;
   - the Generative AI report;
   - indexing errors.
3. **Bing Webmaster:** AI Performance citations and errors.
4. **GA4:** leads or conversions from organic search, and from the AI channel. **A13:** lead counts by source from its `weekly/` files.
5. **The prompt test**, the core set (section 2).
6. **Core Web Vitals** of the top pages.
7. **The plan:**
   - content published against `content-calendar.csv`;
   - pages refreshed;
   - mentions or citations gained;
   - reviews gained (from A11).
8. **Tools:** is there a better free or paid tool for this work now? Only a suggestion, logged in `growth-log.md`.
9. **Three actions for next month**, each tied to the goal number, with who does it, and the progress on each milestone.

**Fallbacks without Search Console:** `site:` searches for indexed pages, the PageSpeed Insights page, A13's lead counts by source, the owner's GA4 screenshots, Bing Webmaster if set up, and the prompt test. Say plainly that the numbers are partial until Search Console data comes in.

Write it in `monthly/<YYYY-MM>.md`: counts and percentages only, no rupees, no customer names.

## 4. Quarterly review

- A content gap check against competitors.
- A schema and entity audit (checks 8, 15 and 16).
- The full prompt test (section 2), and the prompt list reviewed against new products and the ICP.
- An update of the 90-day plan.
