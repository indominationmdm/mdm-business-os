# Design direction: the vibe brief and the platform choice

[added] How the Website Director decides how THIS business's site should look, feel and move, and what it is built on. It works from the HQ (ICP, brand kit, brand building, proof, photos), never from a fixed template. Every site is designed fresh; the lenses below are thinking aids, not themes to copy.

## 1. Start from the visitor, not from a style

Answer from the HQ before any visual choice:
- Who lands on the site (the ICP), on what device (mostly phone, Indian 4G, sometimes slow), from where (ad, Google search, WhatsApp link, visiting card QR, a tender list).
- What they fear and what makes them trust (from the ICP's objections, `proof.md`, `customer-words.md`).
- What they must do (the main CTA from W1) and how fast.
- How the brand speaks (`brand-building.md` voice, `brand-kit.md` colours, fonts, logo, photo style).

## 2. Lenses by kind of business

Use the nearest lens to start thinking, then fit it to the ICP and brand. A business can mix two.

| Kind of business | The visitor wants to feel | Usually right | Usually wrong |
|---|---|---|---|
| AI, software, tech, digital agency | "These people are ahead; this works" | a bold idea in the first screen, product or interface shown working, crisp type, purposeful motion (reveals, a live demo, interactive diagrams), dark or high-contrast palettes when the brand allows | stock "robot" images, buzzwords, motion that hides the offer |
| Manufacturer, exporter, B2B supplier | "Big enough, reliable, certified, delivers on time" | real plant, machines, process and quality photos, numbers with proof (capacity, clients, years, certificates), spec tables, downloadable catalogue or company profile, calm sturdy layout, minimal motion | playful animation, vague lifestyle stock, hiding the factory |
| Service provider, consultant, professional (CA, lawyer, coach, agency) | "This person understands my problem and has solved it before" | the founder's real face and story, case studies, clear process steps, FAQs, warm and clean, a calendar or WhatsApp CTA | corporate filler, too many services on the first screen |
| Experience business (restaurant, travel, events, wellness, salon, school, hospitality) | "I can already imagine being there" | big real photos and short videos, atmosphere first, rich but light motion (gentle parallax, image reveals), reviews, easy booking | text walls, tiny photos, slow-loading video without a fallback |
| E-commerce, D2C brand | "I trust this product and buying is easy" | product photos on clean ground, price and offer clear, reviews, delivery and return terms, fast checkout path, sticky buy button on phone | heavy animation on product pages, hidden prices |
| Local shop, clinic, retail | "They are near me, open, and trustworthy" | address, map, timings, call and WhatsApp buttons in the first screen, Google reviews (with permission), real premises photos | anything that slows the call button |

Regulated businesses (doctors, finance, legal, education results) follow the website rules in SKILL.md before any style choice.

## 3. The vibe brief (`vibe-brief.md`)

One page, approved by the owner in short before the design brief:
1. **In one line**: what the site should feel like, and for whom ("A Jaipur machine-parts maker that feels as solid and precise as its parts, for purchase heads in auto companies").
2. **Three mood words and three words it must never feel like.**
3. **Colour use**: the brand colours with hex from `brand-kit.md` (or the provisional codes chosen as SKILL.md W4 says), which one leads, background light or dark, one accent for CTAs.
4. **Type**: heading and body fonts from the brand kit; if none, two Google Fonts that fit the mood (marked provisional), with the reason.
5. **Layout and density**: airy or dense, grid or editorial, how long the home page is.
6. **Motion level**: none, subtle (fades, small hover states), or rich (scroll reveals, animated figures, interactive pieces). Every motion has a job (guide the eye, show a process, show the product working). Always: respects the phone's "reduce motion" setting, never delays the first screen or the CTA, works on a mid-range Android phone.
7. **Imagery**: which real photos lead (from `06 Assets`), the photo style, what is shot new; illustrations or icons and their style.
8. **One signature element**: the single thing a visitor will remember (a live calculator, an animated process line, a before/after slider, a factory walkthrough video), chosen for this ICP.
9. **Avoid list**: the usual signs of a generic AI-made site (purple-blue gradients by default, glass cards everywhere, emoji as icons, every section centred, fake dashboards, stock smiling people, "Unlock your potential" lines, neon-on-dark grid or particle backgrounds, gradient text, bento grids by default, glowing orbs, hotlinked stock or placeholder images), plus anything the brand kit forbids.
10. **Platform as approved in W0** (section 4; if this brief needs a different platform, say why and ask again) and the design tools that will be used (`design-tools.md`).

Show it with words and, where it helps, one quick rough of the first screen in HTML. Approval: "Approved: vibe brief V<n>".

## 4. The platform choice

The Director chooses at W0, explains the reason in two lines, and gets the owner's yes. **WordPress with Elementor is the default (Hemant)**; choose another only when its row clearly applies. Judge the motion the site will need from the lens in section 2. The owner's own ability to change things later matters as much as the look.

| Choose | When | Built as | Who edits later |
|---|---|---|---|
| **WordPress with Elementor** (Hemant's method) | most SMEs: local businesses, service providers, manufacturers; the owner or their staff want to change text, photos and offers themselves; an existing WordPress site; blogs and SEO pages over time | pages designed in HTML, exported as one self-contained HTML block per page for an Elementor HTML widget (W5) | the owner or their WordPress person |
| **A modern static site** (HTML, CSS and JavaScript, optionally a site framework) | the vibe brief needs rich motion or interactive pieces (AI and tech companies, premium experience brands, a product launch page); few pages that change rarely; speed matters most | `site/` folder, deployed to a static host in the owner's own account (checked live: for example Netlify, Vercel or Cloudflare Pages; check on the day that the free plan allows commercial use), with the domain pointed there; plain HTML any web developer can also edit | changes are made through Claude Code in this HQ ("website continue karo"); say this plainly before choosing |
| **The e-commerce platform the business already uses** (Shopify, WooCommerce, others) | online selling with a catalogue, cart and payments | theme sections or custom HTML blocks as that platform allows (checked live) | the owner on that platform |

**Editing on WordPress** [added]: in an Elementor HTML widget, text is edited as code, which staff can break. So the parts staff will change (news, certificates, products, offers, contact, team) are built as normal Elementor widgets or WordPress posts, around or below the designed HTML blocks; `wordpress-setup.md` gets a section "How to change text safely" with the exact places to click.

If the owner wants rich motion and also wants to edit text themselves: WordPress for the main site, and the rich piece as one HTML block inside it (it still works in an Elementor HTML widget), or a static landing page for the launch.
