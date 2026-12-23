# SEO and AEO method (state as of 23 Dec 2026)

This is the working playbook for the A20 agent. It records what worked and what Google, OpenAI, Anthropic, Perplexity and Microsoft said, as of the date above. **It goes out of date.** At every sitting the agent checks what changed (Growth Partner rule 3) and logs any difference in `00 Start Here/growth-log.md`.

Each claim is marked:
- **[official]**: the platform's own documentation;
- **[reported]**: a dated trade or vendor study;
- **[to verify]**: weak or conflicting evidence.

## 1. What search rewards now

- **Google ranks people-first pages** [official]:
  - first-hand experience and an original point of view;
  - expertise that can be checked: a real owner or author, credentials, real photos, real case data;
  - accurate and current information.

  Specialist sites have gained ground over generalists [reported, Dec 2025].
- **Spam policies that matter most** [official]:
  - **Scaled content abuse.** Many pages made mainly to rank, by people or AI. Google's AI optimization guide says making many pages mainly to influence AI answers also counts.
  - **Site reputation abuse.** Third-party coupon or casino pages hosted on a good site.
  - **Expired domain abuse.**
  - **Doorway pages.** City pages that only swap the city name.
  - **Link spam.**
- **AI help is allowed; low effort is not** [official]. The output must still meet Search Essentials. Google's quality raters give their lowest rating to AI or paraphrased content "with little to no effort, originality, added value" [reported, Jan and Sep 2025].
- **Updates come often.** In 2026 Google ran several core updates (Mar, May, Nov, Dec) and 4 or 5 spam updates. A January 2027 core update was preannounced on 16 Dec 2026 [official]; early reports say it weighs freshness and answers to long, complex questions [reported, to verify when it rolls out]. Freshness means real updates: change a page's "updated" date only when its content really changed.
  - Check the Google Search Status Dashboard every month.
  - Do not react to ranking swings until about two weeks after a rollout ends.

## 2. Technical basics for a small site

- **Search Console** [official]:
  - Domain property verified by a DNS TXT record (A15 Tech Setup, T4), or the URL-prefix route through A1's SEO plugin.
  - XML sitemap submitted.
  - URL Inspection for key pages.
  - The Pages (indexing) and Core Web Vitals reports watched.
  - The setting **"Search generative AI features" must stay ON**. Turning it off removes the site from AI Overviews and AI Mode, and it also covers Discover. It has been available to all sites since 31 Aug 2026 [reported].
- **Bing Webmaster Tools and IndexNow are strongly recommended.** ChatGPT search draws on third-party search providers including Bing [reported], and Copilot runs on Bing, so a site Bing cannot index loses those routes.
- **Core Web Vitals** (good = LCP < 2.5 s, INP < 200 ms, CLS < 0.1):
  - they act as a tie-breaker, not a main ranking factor [reported];
  - Elementor sites often fail INP and LCP; the fixes are caching, compressed images, fewer add-ons and a lighter theme (A1 builds the fixes);
  - claims of stricter targets in 2026 are [to verify].
- **Mobile-first indexing** applies to every site.
- **One domain version** (https, www or not, with 301 redirects) and self-referencing canonical tags.
- **Hreflang** only for real translated pages (for example `hi-IN` and `en-IN` versions of the same page).
  - Hinglish in Roman script usually belongs on the English pages; this is practitioner consensus.
  - Never machine-translate pages at scale.
- **Schema (JSON-LD).**
  - Still useful:
    - LocalBusiness (or its subtype) with NAP, hours and geo;
    - Organization with logo and `sameAs` links to every official profile;
    - Product with Offer, and reviews only where policy allows. Review stars a business marks up about itself (self-serving reviews) show nothing in Search; never use them, and never for clinics;
    - BreadcrumbList, Article (author and date), Event, VideoObject, JobPosting.
  - **Gone:**
    - FAQ rich results: removed from Search since 7 May 2026; the markup is harmless but shows nothing [official notice];
    - HowTo rich results [official];
    - several others removed in June 2025 [official].
  - **There is no special schema for AI answers** [official].
- **robots.txt for AI crawlers** [official docs of each company]:

  | Bot | What it does | Default for an SME |
  |---|---|---|
  | Googlebot, Bingbot | Search | Allow |
  | OAI-SearchBot | ChatGPT search; blocking it removes the site from ChatGPT answers | Allow |
  | ChatGPT-User | Fetches pages a user asks for | Allow |
  | Claude-SearchBot, Claude-User | Claude search and user fetches | Allow |
  | PerplexityBot | Perplexity search | Allow |
  | Perplexity-User | Fetches pages a user asks for | Allow |
  | GPTBot, ClaudeBot | Model training | The owner's choice; whether allowing helps a small brand become known is [to verify] |
  | Google-Extended | Gemini training and grounding (a token, not a crawler); does not affect Search ranking, AI Overviews or AI Mode | The owner's choice |

  **Check the firewall or CDN too.** Cloudflare's AI-bot blocking can block search bots without the owner knowing.
- **llms.txt.** Google says Search does not use it [official]. Studies found almost no requests for it and no link to being cited [reported, 2026]. It is optional and harmless, but never sell it as a lever.

## 3. Keywords and content

- **Sources, free first:**
  - Search Console queries (real data, the best source);
  - Google Keyword Planner (exact volumes need an active Ads account; A19 may have one);
  - Google Trends (India and the state; festivals);
  - autocomplete and People Also Ask;
  - Bing keyword research;
  - AnswerThePublic and AlsoAsked free tiers.

  The business's own questions are gold: `customer-words.md`, WhatsApp chats, sales calls, reviews and A9's words harvest.

  Paid tools are suggested only when they would change the plan (Growth Partner rule 5): Ahrefs, Semrush, Ubersuggest. Prices change, so check them on the day.
- **Clusters.** One strong page per service (the pillar), and supporting pages that answer real customer questions.
- **National B2B:** industry or use-case pages (for example by buyer industry or application) instead of city pages.
- **Service + city pages.** Only where the business is really present (an office, a delivery area, local projects). Each page needs proof unique to that area: local projects or photos, a local testimonial, prices, FAQs for that area. Copies that swap the city name are doorway pages: never.
- **Language.** Indians search in English, Hinglish in Roman script, Devanagari, and regional languages (Gujarati, Marathi, Tamil, Bengali, Telugu, Kannada and others), often typed in Roman script.
  - A regional page is worth making only where the business serves those customers and someone can check the language. Never machine-translate at scale.
  - Devanagari and other scripts take more width per character, so check titles in a results preview by pixel width.
  - Google's AI Mode works in Hindi and 7 other Indian languages since late 2025, and Search Live (voice and camera) is available in India [official].
  - So write the way people ask, including spoken-style questions.
- **Cadence.** 2 to 4 genuinely useful pieces a month beat 20 thin AI posts. Refresh the best pages every quarter.
- **Format that gets cited, by search and by AI** [reported, consensus]:
  - a question-style heading, then the direct answer in the first 1 or 2 sentences;
  - specifics: INR price ranges, timelines, sizes;
  - original data, comparison tables, "X vs Y" between options or methods (never a named competitor), "best for whom";
  - a clear statement of the services and the areas served;
  - the author's name and an updated date;
  - real photos.

## 4. Local search (with A11)

- **The Google Business Profile is run by A11**, which covers category, services, photos, posts, reviews and replies. Google names the Business Profile and Merchant Center as inputs to its AI answers [official].
- **Reviews.** Ask every customer for a review, with no incentives, staff quotas or pressure; Google's review policy was tightened in April 2026 [reported].
- **Citations in India.** Justdial, IndiaMART, TradeIndia, Sulekha, and the vertical sites (Practo, Zomato and Swiggy, Housing and MagicBricks, UrbanCompany), plus Bing Places, Apple Business Connect, and the Facebook and LinkedIn pages.
  - NAP must be identical everywhere.
  - Reviews on these sites matter too: ChatGPT leans on directories and Bing more than on the Google profile [reported, BrightLocal Sep 2026].

## 5. Links and mentions

- **Safe:**
  - digital PR from original data (a city-level survey or price index);
  - local news and associations, and partner and supplier pages;
  - podcasts and webinars;
  - guest expertise on relevant sites;
  - sponsorships with substance.

  Mentions without a link still help, especially with AI answers.
- **Never:**
  - paid do-follow links, private blog networks, bulk "guest post" sellers;
  - expired-domain redirects;
  - fake reviews, or posting as fake customers on Reddit or Quora.

## 6. AEO: being named in AI answers

- **Google AI Overviews and AI Mode** [official]:
  - Google says no special optimization is needed beyond being indexed and eligible for a snippet;
  - it splits a question into many sub-searches (query fan-out), so a page that answers related sub-questions well can be cited even when it does not rank top 10 for the main query [reported: Ahrefs about 38%, BrightEdge about 17% of citations from the top 10];
  - YouTube is the most-cited domain in AI Overviews [reported]; Hindi explainers from A10 help.
- **ChatGPT search:**
  - Bing plus OpenAI's own crawler;
  - business websites are its most-cited local source, then directories and Bing [reported];
  - it recommends few businesses: about 1.2% of locations in one study, against 35.9% in Google's local 3-pack, with an average of about 4.3 stars [reported, SOCi];
  - clear specialty statements win specific questions.
- **Across engines**, Reddit, YouTube, LinkedIn and Wikipedia are cited most, with a different mix per engine [reported]. For an SME:
  - **real participation** by the owner (answers on Quora and city subreddits, LinkedIn posts with A6, YouTube with A10), never astroturfing;
  - Wikipedia or Wikidata only if the business is genuinely notable.
- **Other engines.** Meta AI inside WhatsApp and Instagram, and Microsoft Copilot (on Bing), matter where the ICP uses them. Test them in the quarterly prompt test.
- **Entity consistency.** The same name, one-line description, founder, category and NAP on the website, Google profile, LinkedIn, Justdial or IndiaMART, YouTube and Instagram, all linked through Organization `sameAs`.

## 7. Measuring

- **Search Console:**
  - Performance: clicks, impressions, queries, pages;
  - the **Generative AI** report: AI Overviews and AI Mode together, with no query list;
  - the API's `generativeAi` scope (Dec 2026) gives clicks, impressions and CTR by page, with data from 18 May 2026 [official].
- **Bing Webmaster Tools, AI Performance:** citations in Copilot and Bing AI, with grounding queries [official, Feb and Jun 2026].
- **GA4:**
  - leads from organic search;
  - an AI channel. The built-in "AI Assistant" channel undercounts [reported], so add a custom channel group matching chatgpt.com, perplexity.ai, gemini.google.com, claude.ai and copilot.microsoft.com. Much AI traffic still arrives as Direct.
- **The prompt test** (the method is in `checks.md` section 2). Monthly, a core set of 8 questions an ideal customer would ask, on the 3 engines the ICP uses most, each run twice. Quarterly, the full set of up to 15 on all engines. Logged out or in a private window, never inside this session. For each, record whether the business is named or cited, and who is named instead.
- **Paid AI-visibility trackers** (Semrush, Ahrefs Brand Radar and others) are not needed for most SMEs. Suggest one only when the plan needs it, with its price checked on the day.

## 8. Timelines and honesty

- **Realistic timelines:**
  - a new site: early traction in 4 to 6 months, competitive terms in 6 to 12;
  - Google profile improvements: 4 to 12 weeks;
  - AI citations follow organic strength and brand mentions, so expect months.
- **No guarantee** of rankings, AI citations or timelines. Google's own starter guide warns against anyone who guarantees rankings.
- **Report data as it is.** Say when a change came with a core update.

## 9. Tools and access

| Need | Free route | Better route (owner's yes, cost checked that day) |
|---|---|---|
| Search Console data | Owner shares exports or screenshots (Claude cannot be added as a user) | A Search Console connector or MCP server the owner signs into (community ones wrap the free API; check for an official one first) |
| Analytics | Owner's GA4 screenshots | Google's Analytics MCP or a GA4 connector |
| Speed | PageSpeed Insights web page | PageSpeed or CrUX API (free key, kept only in the tool's secure settings) |
| Crawl | Web fetch of key pages | Screaming Frog (free to 500 URLs) |
| SERP, Maps, reviews, Reddit and YouTube questions | Web search | Apify scrapers (pay per use; public data only) |
| AI answers | Manual prompt test | A paid tracker |
| Publishing fixes | A1 builds them | WordPress access through A1's route |
