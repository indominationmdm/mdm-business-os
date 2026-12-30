# MDM Business OS

A Claude Code plugin by IN DOMINATION / Vyas Business Consulting for participants of Hemant Vyas's **Market Domination Mastery (MDM)** program and Indian business owners who follow it.

It turns Claude Code (inside VS Code) into a business team that works on the owner's own **Business HQ** folder on their computer:

- **One company**: the owner is the Malik (called by first name, or "Dominator ji"). The **CEO** (main agent, formerly the Coach) knows where the business is on the MDM roadmap, keeps the to-do list, gives the daily briefing, keeps an "Aapka Faisla" list of decisions waiting for the owner, and sends each job to one of five **Department Heads**: Strategy, Marketing & Content, Ads & Growth, Sales & Revenue, Operations. Each Head runs its own module skills and agents in the right order; helper sub-agents do the background work. A short handover note after every sitting lets the next chat start where the last one stopped, without re-reading old work.
- **MDM module skills**: Business Setup, Profit Market Discovery, Ideal Customer Profiling, Pricing and Offer, Goal Setting, Marketing Funnel Architect (SERVE and Shikaar), Marketing Messages, Marketing Collaterals, One-to-Many Selling.
- **Channel agents**: Website, Meta Ads, Instagram, Offer and Pricing, Events, LinkedIn, 100 Crore Sales Pitch, Shikaar, Market and ICP, YouTube, Google Business Profile (GMB), a Creative Head for all design work, Sales & CRM (every lead answered fast and followed up, in your own Google Sheet CRM), and WhatsApp (Business app or API through Interakt or another provider: verification, templates, lead filter, webinar reminders), and Tech Setup (domain, Hostinger hosting or VPS, business email, DNS and SSL, all in your own name), and Payments & D2C (Razorpay payment pages, invoices, confirmations, Shopify store, shipping and COD), and Posting (one weekly list of approved posts; after your yes, Claude schedules them in Meta Business Suite, LinkedIn and Google Business Profile), and Ad Creative (image ads, carousels and video ad scripts built from your customer's real world and emotions, judged blind before any money is spent), and Google Ads (Search, Performance Max and local ads, keywords, conversion tracking and the weekly review), and SEO and AEO (ranking on Google, and being named when people ask ChatGPT, Gemini or Google's AI answers), and Video Editing (your raw footage turned into a finished Reel, Short, YouTube video, founder story or business story: the style chosen from a shared Reel Style Library after a scan of what is winning in your niche now, cut by the agent, shown to you with its finishing plan and suggestions, then cleaned, coloured and captioned on your own computer), and Software Builder (small business software, tools and apps: it interviews you, checks whether a ready-made tool is enough, writes a SPEC for your approval, shows a clickable prototype, then builds and tests one feature at a time and goes live only after your yes), and Webinar Funnel (a complete online webinar, masterclass or challenge funnel: it plans the funnel backwards from the sale, gets the pages, ads, pitch, WhatsApp and payment made by the agents above, wires the automation, email, Zoom and tracker itself, tests the whole chain, and runs the pre- and post-webinar sequences after your yes).
- **Growth Partner**: every module and agent works toward your end goal, writes down a shared understanding of each job before starting, checks what changed online (platform updates, new tools, new Claude features) before advising, builds small tools (calculators, trackers, pages) when they help, and tells you which connector or tool would let it do more.
- **Specialist sub-agents** working in the background: researcher, checker, designer, analyst, ad judge, HQ reader, spec reviewer and a department worker (one agent's draft work in the background, so the CEO can get several departments ready at once), each on the right-sized model (the HQ reader on the fast, low-cost one) to save tokens.
- **Connect**: a step-by-step wizard for the computer check, Google Drive, Sheets, Gmail, Calendar, Canva and a Google Sheet CRM (or the CRM the business already uses).
- **Weekly report**: every Monday, one page on how the week went (leads, sales, ads, calls, posts, reviews) against last week and your plan, with the 3 jobs for this week. Money figures stay in a PRIVATE file.
- **Dashboard**: the roadmap, to-dos, missing information, agents and connections on one page: a private Claude artifact link that updates after every sitting, plus a local copy in the HQ folder.

Nothing is posted, sent, published, paid for or deleted without the owner's clear yes. Passwords, OTPs and API keys are never asked for or saved.

## Install

Needs Claude Code (VS Code extension or terminal), signed in with your claude.ai account.

Keep VS Code and Claude Code updated. No GitHub account is needed.

**Order matters on Windows:** install Git for Windows (git-scm.com) **before** opening VS Code, because VS Code only finds Git if it was installed first. If VS Code was already open, close every VS Code window and open it again. On a Mac, accept the popup if it offers to install the command line tools.

**In the VS Code extension:** type `/plugins` alone in the Claude Code chat. In the window that opens: **Marketplaces** → add `https://github.com/indominationmdm/mdm-business-os.git`; then **Plugins** → **mdm-business-os** → **Install for you**. Close the window; Claude loads the plugin itself. If the skills do not show, type `/reload-plugins` or open a new chat.

**In the terminal:** run these two lines one by one:

```
/plugin marketplace add https://github.com/indominationmdm/mdm-business-os.git
/plugin install mdm-business-os@in-domination
```

Then open your Business HQ folder (or any folder, for a new business) and write anything, for example **shuru karo**. The plugin's **MDM CEO** style is switched on for every chat, so the CEO answers business work from the first message, walks you down the MDM Path and suggests each next step; for work that is not about your business, Claude behaves as usual. When the HQ is set up, the CEO keeps a short `CLAUDE.md` file in it, so the CEO greets you each time you open that folder.

Updates: in `/plugins`, open Marketplaces and refresh `in-domination` (turn on auto-update if offered). In the terminal: `/plugin marketplace update in-domination`.

If you installed the MDM skills earlier from zip files, ask Claude to move the old folders in `~/.claude/skills/` (the ones named like `02-profit-market-discovery` or `a3-instagram-agent`) to the Bin after installing, so each skill exists only once.

## How to use (participant guide)

1. **Install** (above), once.
2. **Day one:** type **mera business setup karo** (or just **shuru karo**). It builds your Business HQ folder in five short sittings.
3. **The MDM Path:** after each step the CEO says what is done, the next step and why, and asks "Shuru karun?": Business setup → Profit Market Discovery → ICP → Pricing and Offer → Goals → Funnel → Messages → Collaterals → Events → the channel agents the funnel chose. You only say yes.
4. **Every day:** open the HQ folder in VS Code and type **shuru karo** or **aaj kya karna hai**. The CEO picks the next job and calls the right agent.
5. **Unfinished work:** type **<work> continue karo**, for example "video continue karo".
6. **Approvals:** nothing is posted, sent, paid or deleted without your yes, in the exact words the agent gives (for example "Approved: go live").

The full step-by-step guide, with the prompt for every module and every agent (A1 to A23), is in [GUIDE.md](GUIDE.md).

## What it needs on the computer

- Claude Code, signed in with your claude.ai account (for connectors and the online dashboard).
- Python 3 is optional: it helps Claude work numbers exactly and quickly; without it Claude works them another way and shows every step.
- Google Chrome (recommended) for design checks and image or PDF export.

## What this plugin runs, sends and fetches

- **No hooks, no scripts, no MCP server, no API keys.** The plugin is skills (instructions for Claude), eight sub-agents, reference files and one output style (`MDM CEO`, written instructions that are on in every chat while the plugin is enabled; you can see it in `/output-style`).
- **Files in your HQ folder**: Claude reads and writes Markdown, CSV and HTML files in your own Business HQ folder on your computer, including a short `CLAUDE.md` that brings the CEO in when the folder is opened.
- **Calculations**: Claude works numbers with its own tools (for example a short calculation it writes and runs on your computer, or a spreadsheet formula) and shows the working. Nothing is sent anywhere for this.
- **Google Chrome in headless mode** (optional, local) to check page layouts and save PDFs or images of files the skills create.
- **Web search and web pages**: Claude's own web search and fetch tools, used to research your business, competitors and current platform rules. Only public information is searched; your private files are never sent to search.
- **Your own connected accounts**: Google Drive, Sheets, Gmail, Calendar, Canva or your CRM, only after you connect them yourself through claude.ai connectors or your CRM's official connector. Nothing is sent, posted or changed there without your yes.
- **Your browser, with your yes**: the GMB agent can fill your Google Business Profile, the WhatsApp agent can fill template and flow drafts in your WhatsApp provider, and the Posting agent schedules your approved weekly posts in Meta Business Suite, LinkedIn and Google Business Profile after your one weekly yes, all in your own Chrome through Claude in Chrome, after you sign in. Nothing is published without your yes; sending messages and payments stay with you.
- **Design system pack first**: before any design, the Creative Head finalises your brand's exact colours, fonts, logo files and slide rules in `04 Brand Kit/design-system/`, with a one-page brand sample. On a paid Claude plan it then helps you turn that pack into a Claude Design system, so every design and deck comes out on-brand.
- **Optional design tools**: the Creative Head and Website agents may suggest other people's design plugins (Taste Skill, Emil Kowalski, Interfaces, designer-skills, frontend-design, Unslop and others) and the Magnific connector for AI images and video. You install or connect each one yourself; some run their own scripts and Magnific uses paid credits, which Claude tells you before use.
- **Tools built for you**: with your yes, an agent may build a small tool in your HQ folder (a calculator, a tracker sheet, a checklist page, a simple portal). Putting one online or connecting it to a paid service is done only after your yes.
- **Claude artifacts**: the dashboard is published as a private artifact in your own claude.ai account. It holds no money figures, customer names or phone numbers.
- No other servers, no analytics, no tracking.

## Privacy

Your business files stay on your computer in your HQ folder. Connected services are your own accounts. The online dashboard is private to your claude.ai account until you share it yourself, and it never shows money figures, customer names or phone numbers.

## Licence

Copyright IN DOMINATION / Vyas Business Consulting. For use by MDM participants and the businesses they run. Not for resale or redistribution.
