# MDM Business OS

A Claude Code plugin by IN DOMINATION / Vyas Business Consulting for participants of Hemant Vyas's **Market Domination Mastery (MDM)** program and Indian business owners who follow it.

It turns Claude Code (inside VS Code) into a business team that works on the owner's own **Business HQ** folder on their computer:

- **Coach** (main agent): knows where the business is on the MDM roadmap, keeps the to-do list, says what to do today, and runs the right skill.
- **MDM module skills**: Business Setup, Profit Market Discovery, Ideal Customer Profiling, Pricing and Offer, Goal Setting, Marketing Funnel Architect (SERVE and Shikaar), Marketing Messages, Marketing Collaterals, One-to-Many Selling.
- **Channel agents**: Website, Meta Ads, Instagram, Offer and Pricing, Events, LinkedIn, 100 Crore Sales Pitch, Shikaar, Market and ICP, YouTube.
- **Specialist sub-agents** working in the background: researcher, checker, designer, analyst, HQ reader.
- **Connect**: a step-by-step wizard for the computer check, Google Drive, Sheets, Gmail, Calendar, Canva and a Google Sheet CRM (or the CRM the business already uses).
- **Dashboard**: the roadmap, to-dos, missing information, agents and connections on one page: a private Claude artifact link that updates after every sitting, plus a local copy in the HQ folder.

Nothing is posted, sent, published, paid for or deleted without the owner's clear yes. Passwords, OTPs and API keys are never asked for or saved.

## Install

Needs Claude Code (VS Code extension or terminal), signed in with your claude.ai account.

In the Claude Code chat, run these two lines one by one:

```
/plugin marketplace add indominationmdm/mdm-business-os
/plugin install mdm-business-os@in-domination
```

Then restart VS Code, open your Business HQ folder (or any folder, for a new business), and type **shuru karo**.

Updates: in `/plugin`, open Marketplaces, choose `in-domination` and turn on auto-update. Or run `/plugin marketplace update in-domination` when the team announces a new version.

If you installed the MDM skills earlier from zip files, ask Claude to move the old folders in `~/.claude/skills/` (the ones named like `02-profit-market-discovery` or `a3-instagram-agent`) to the Bin after installing, so each skill exists only once.

## What it needs on the computer

- Claude Code, signed in with your claude.ai account (for connectors and the online dashboard).
- Python 3 for three calculators and the pitch deck builder (the Connect skill checks and helps).
- Google Chrome (recommended) for design checks and image or PDF export.

## What this plugin runs, sends and fetches

- **Session hook**: when a Claude Code session starts, a single `echo` prints a short note telling Claude to act as the MDM Coach only if the open folder is a Business HQ folder. It runs nothing else and sends nothing.
- **Local Python scripts** (run on your computer, offline, with `python3 -I`): `skills/a8-shikaar-agent/scripts/shikaar_calc.py`, `skills/a9-market-icp-agent/scripts/pmd_calc.py` (calculators that read CSV files in your HQ folder) and `skills/a7-100cr-pitch-agent/scripts/build_deck.py` (builds an HTML slide deck). They make no network calls.
- **Google Chrome in headless mode** (local) to check page layouts and export images or PDFs of files the skills create.
- **Web search and web pages**: Claude's own web search and fetch tools, used to research your business, competitors and current platform rules. Only public information is searched; your private files are never sent to search.
- **Your own connected accounts**: Google Drive, Sheets, Gmail, Calendar, Canva or your CRM, only after you connect them yourself through claude.ai connectors or your CRM's official connector. Nothing is sent, posted or changed there without your yes.
- **Claude artifacts**: the dashboard is published as a private artifact in your own claude.ai account. It holds no money figures, customer names or phone numbers.
- No other servers, no analytics, no tracking. The plugin ships no MCP server and no API keys.

## Privacy

Your business files stay on your computer in your HQ folder. Connected services are your own accounts. The online dashboard is private to your claude.ai account until you share it yourself, and it never shows money figures, customer names or phone numbers.

## Licence

Copyright IN DOMINATION / Vyas Business Consulting. For use by MDM participants and the businesses they run. Not for resale or redistribution.
