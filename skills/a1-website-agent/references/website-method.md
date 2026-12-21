<!-- Source: Hemant Vyas / VBC. (1) "Website Prompts by HV sir · EIIM webinar 24 Nov" (Google Doc, Nov 2026), part B, the full prompt chain; part A, the live-demo prompt, is not used. (2) "Website Framework" (Google Doc, 2025). (3) "How to create high converting websites & landing pages" (MMP class PPT, 28 July 2025). Copied as written below the adapter note; the PPT's slide breaks were removed. -->

# How this text is used inside the skill

- **The order of work is the prompt chain (part 1 below): research → offer and positioning → sitemap → copy → design brief → build → export for WordPress / Elementor.** Each step is one sitting in SKILL.md, done inside Claude Code, not pasted into another tool.
- Step 1 (market research) and step 2 (offer and positioning) are mostly already done in the HQ: Module 3 ICP (avatar, empathy map, awareness, objections, dream outcome), `brand-building.md` (big idea, promise, reasons to believe), Module 4 offer, Module 7 message map. Read them; ask only what a website needs and the HQ lacks (what the visitor wants in the first 10 seconds, the website's main and second call to action, market sophistication). Never run step 1 again from scratch.
- Every page's sections follow the Website Framework (part 2): Hero, Authority, Educational content, Visual proof, CTA after every section. A landing page follows `landing-page-structures.md` and the PPT's landing-page elements.
- The PPT's questions decide before anything else: whether this business needs a full website, or a landing page plus an optimised Google Business profile; and one website (or one clear path) per audience.
- Step 6 says "Add relevant images": in this skill images are the owner's real photos from `06 Assets`. Placeholder or AI images are never used for people, products, premises, results or reviews. Part A's demo prompt writes reviews itself; this skill never does (reviews only from `proof.md`).
- Step 7 (Elementor HTML widget) is the default WordPress route, as Hemant teaches it.

---

# 1. The full prompt chain: website version (for teaching / for a real client)

Fill the [brackets]. Each step uses the output of the previous one.

## 1. Market research

You are an expert market research analyst and brand strategist. My business is [business type, city, what we sell].
Based on this, perform the following analysis for the people who will visit our WEBSITE:
1. Customer Avatar: name, age, job, demographics, psychographics and key daily frustrations.
2. Market Sophistication (Eugene Schwartz): the level of market sophistication.
3. Customer Awareness (Eugene Schwartz): the level of customer awareness.
4. Empathy Map: 15-20 things this avatar is thinking, feeling, seeing and hearing.
5. Dream Outcome: what they secretly wish for.
6. Hesitations & Objections: their main doubts before buying or visiting.
7. Why they visit a website like ours: what they want to find in the first 10 seconds.
Use clear headings for each section.

## 2. Offer and positioning

You are an A-list positioning and offer specialist. Using the Customer Persona from Step 1 and the business details below, define how this business should present itself on its website.
[Paste Step 1 output]
Business details: Name: [ ] · What we sell: [ ] · USPs: [ ] · Proof (years, customers, reviews, awards): [ ] · Price range: [ ] · Guarantee / promise: [ ]
Give me: 1. The Big Idea (one sentence). 2. The Core Promise. 3. Top 5 reasons to choose us. 4. Proof points to show. 5. Main call to action and a secondary one. 6. Risk reversal / promise.

## 3. Website architecture (sitemap)

You are a conversion-focused information architect. Design the complete WEBSITE structure (not a landing page).
Inputs: [Step 1] [Step 2]
1. List the pages this website needs (e.g. Home, About, Services/Products, Work/Gallery, Reviews, Blog, Contact) and why each exists.
2. For EACH page, list its sections in order, with a one-line justification and the copywriting goal of each section.
3. Define the top navigation, the footer links, and where the main call to action appears on every page.
4. Mark which sections need images, icons, a form or a map.

## 4. Website copy

You are an A-list direct-response copywriter. Write the complete copy for every page and every section in the sitemap below.
Your sources of truth: COMPONENT 1: Persona [Step 1] · COMPONENT 2: Positioning [Step 2] · COMPONENT 3: Sitemap [Step 3]
Rules: follow each section's copywriting goal; speak to the persona's pains and dreams; short, simple sentences; a headline, subheadline and button text for every section that needs one; SEO title (max 60 characters) and meta description (max 155) for every page.

## 5. Design brief

You are an expert website designer (conversion + UX). Given the website copy below, give a structural design reference that developers can build directly: design system (colours with hex, fonts, spacing, button styles, card styles); for each page and section: layout and UI elements (hero, feature grid, testimonial slider, pricing table, form, map); which words to highlight and how; the conversion flow across pages; mobile layout notes. [Paste Step 4 output]

## 6. Build the website

Create a complete, conversion-focused, modern, branded MULTI-PAGE website for [business] in [city], with icons, styling and full mobile optimisation, using the copy and the design brief below. Do not alter the copy. Do not miss any page or section. Every page has the same header (logo + navigation + main CTA button) and footer. Add relevant images (no text on images except in the hero). Make every link and button work. Add a floating WhatsApp button. Use the colours and fonts from the design brief.
Copy: [Step 4 output] · Design brief: [Step 5 output]
Extra for Bolt: Keep each page and each section as a separate component file in the codebase.

## 7. Export for WordPress / Elementor

Now give me each page as one single HTML file that can be pasted into an Elementor HTML widget. Do not change the design or the copy. Keep the CSS and JavaScript inside each file, with clearly separated sections, inline SVG icons, and full mobile responsiveness, exactly as it looks now.

From the live demo prompt (part A), the design rules used: clean spacing, rounded cards, soft shadows, simple line icons, no clutter; floating WhatsApp button on every page; never write text on top of images except in the hero; mobile first; no "lorem ipsum", no empty sections, no "coming soon"; every button and link must work (WhatsApp link opens wa.me).

---

# 2. Website Framework

## 1. HERO SECTION (Top Banner) – Hook the Attention
**Objective:** Capture the visitor's attention within 3 seconds.
**What It Is:** The top part of the website with: Headline · Sub-headline · Call to Action (CTA)
**Must Include:**
- A clear, benefit-driven headline (what problem you solve)
- A short introduction
- A CTA button (e.g., WhatsApp / Call / Get a Quote)

## 2. AUTHORITY – Build Trust
**Objective:** Establish credibility using social proof and background story.
### A. Social Proof
- Testimonials · Client logos · Awards / Featured In · Trusted By (Brands or Media) · Numbers (e.g., number of clients served)
### B. About You
- Founder image or team photo (video optional)
- Short story: why you started and what values you stand for

## 3. EDUCATIONAL CONTENT – Showcase What You Offer
**Objective:** Inform users of your value in a benefit-driven way.
**What You Do:** Highlight benefits of your product/services
**How You Do It:** Share your process, framework, or unique approach · Focus on how it helps your Ideal Customer Profile (ICP)

## 4. VISUAL PROOF – Show, Don't Just Tell
**Objective:** Reinforce claims with strong visuals.
- Product photos · Before/After images · Installation shots · Reels or video testimonials from real customers

## 5. CALL TO ACTION (CTA) – Drive Conversions
**Objective:** Guide users clearly on the next step.
- Tell users exactly what to do next
- Use: Floating WhatsApp button · Header CTA button · Form at the bottom
- Include a CTA after every major section

---

# 3. MMP class: Website & Landing Page (Hemant Vyas, 28 July 2025)

**Website vs landing page.** A website is like a digital showroom, where people come to see everything about your business: multiple pages (Home, About, Services, Contact, etc.), information about your company, helps in brand building and SEO. A landing page is like a salesman with one job only, to generate a lead or close a sale: a single-page site, created for one specific campaign or audience, focused on only one action (fill form, click WhatsApp, buy now, register for a specific event), used mostly with ads, campaigns or email marketing.

**Things that make an effective website**
- Audience: one website cannot speak to everyone. Decide who it is for. One website per audience type (or a clear ICP path on the homepage). Create custom paths: for distributors, for retailers, for direct consumers. Messaging, offers and tone should align with that audience.
- Purpose: capture emails and addresses · generate leads · sell online · brand building · just to have.
- Structure & content.
- Design: clean and modern, avoid clutter · mobile-first layout · readable fonts and spacing · brand colours and consistent visual identity.
- Platform · Speed · Security.

**Basic questions to ask as a customer for your website (you should know what you want from your website)**
- What is your website all about?
- Who is your website for?
- How does this website help your audience, and why should they take the action you want?
- What should they do on your website?

**Must-have elements of a high-converting website:** Hero section · Authority (social proof, about you) · Educational content · Visual proof · Call to action (as in the Website Framework above).

**Things that make an effective landing page:** one audience · one problem-solution · one goal · structure · design · platform · speed.

**Must-have elements of a high-converting landing page:** pre-headline · headline · sub-headline · VSL · CTA · features vs benefits / current state vs desired state · proof (testimonials, screenshots, videos, clients, reviews, numbers) · process (how you work) · offer / product description · your story / about you / your business · call to action · FAQ / objection handling.

**Technical essentials:** domain · hosting · mobile responsiveness · speed · WhatsApp integration · basic SEO setup · lead magnets · enquiry form · newsletters.

**Do you even need a website, or just a landing page + Google Business?**
- You must have a full website when: you are applying for government tenders or enterprise clients · you want to scale to national or international markets · you have multiple departments, brands or services · you want to build long-term organic SEO traffic.
- You can skip the website if you are a local business: build a high-converting landing page with a WhatsApp funnel; if you are running paid ads (Meta, Google), have an optimised Google Business profile, rank on Google Maps and collect reviews.
- Should have a separate website for each ICP.
