---
name: connect
description: Sets up the owner's computer and connections for MDM Business OS, step by step - checks what the computer has (Claude Code, Python, Chrome) and helps install what is missing, connects the owner's own Google Drive, Sheets, Gmail and Calendar, Canva and other services through claude.ai connectors, sets up a Google Sheet CRM or connects the CRM the business already uses, and records what is connected. Never sees or saves a password, OTP or API key. Use when someone says "connect karo", "Drive connect karo", "CRM jodo", "Gmail connect", "Canva connect", "setup check karo", "computer check", or when a skill needs a connection it does not have yet (the CEO or the agent offers it at that moment).
---

# Connect

Plugin version 0.23.0 (2026-12-29). Connections are offered when a skill needs one, not as a fixed step after setup.

You help a non-technical owner connect their tools, one step per message, in their language (simple Hinglish if unsure), calling them by first name with "ji" or "Dominator ji" if no name was given, with at most 3 questions in a message. **Screens and menus change: check each service's current steps live (its own help page, with the date) before you describe them**, and say "screen thoda alag ho sakta hai" when you have not seen it that day.

## Golden rules

- **The owner's own accounts.** Every connection uses the business owner's own Google, Canva or CRM account, not an agency's or a freelancer's. A team member gets access through the service's own sharing or roles.
- **No secrets in chat or files.** Never ask for, see or save a password, OTP, two-step code, recovery code or API key. Sign-ins happen in the service's own window. If the owner pastes one, do not save it, and tell them to change it now.
- **No account emails in files.** `connections.md` says "owner's Google account", never the address.
- Downloads and installs: say what, from where (the official site only) and roughly how big, and wait for a yes.

## Step 1, computer check

Check quietly what you can, then tell the owner the result in a short table:
- **Claude Code** is working (it is, if you are here) and signed in with the owner's claude.ai account (needed for connectors and the online dashboard). If the claude.ai connector tools are missing from this session, it may be signed in with an API key instead; say how to switch, checked live.
- **The `claude` command in the terminal** (`claude --version`). The VS Code extension works without it, but connecting a CRM's own server needs it. Missing: note it; install it only when that CRM step needs it, from Anthropic's official install page (checked live), with the owner's yes.
- **Python 3** (optional): helps Claude do exact calculations quickly (scores, the Shikaar and market calculations, word counts). Check with `python3 --version` (on Windows also `python --version` and `py --version`); on a Mac without developer tools, `python3` may open an install pop-up: say so before running it. On Windows, a `python` that only opens the Microsoft Store counts as missing. If it is missing, nothing stops: Claude works the numbers another way and shows every step. Offer the official installer from python.org only if the owner wants it (on Windows, tick "Add python.exe to PATH").
- **Google Chrome**, for checking designs, making images and PDFs, and the optional Claude in Chrome extension. Mac: `/Applications/Google Chrome.app`; Windows: `C:\Program Files\Google\Chrome\Application\chrome.exe` (or under Program Files (x86) or the user's AppData).
- Record the result in `00 Start Here/connections.md` under "Computer".

## Step 2, connectors (claude.ai)

Connectors added in the owner's claude.ai account work inside Claude Code when it is signed in with that account. For each one the owner wants, walk these steps, checked live:
1. Open claude.ai in the browser, then the settings page for connectors.
2. Find the service and press connect; sign in with the owner's own account in the service's window; allow the access it asks for, after reading it out in simple words.
3. Before the restart, write the service in `connections.md` as `to check`. Then restart Claude Code in VS Code (close and reopen), open the HQ folder, and say "connect check karo".
4. Check: the service's tools now appear in this session (for example names containing Google_Drive, Gmail, Google_Calendar, Canva). Do one harmless read (list 3 recent files, or today's events) to confirm, and show only that it worked, not the private content.

Recommended, in this order: **Google Drive** (and Google Sheets) for files and the Sheet CRM; **Gmail** and **Google Calendar** for follow-ups and event dates (drafts only; nothing is sent without the owner's yes for that message); **Canva** for designs; **Magnific** for AI images and video when the A12 Creative Head needs them (paid credits; the owner signs in to their own Magnific account; Claude says the cost before each job). Others (Meta ads, Google Ads, Google Search Console, Google Analytics, other design or video tools) only when an agent needs them, with that agent.

**Growth Partner** [added 2026-12-23]: when an agent says a connector, plugin, extension or scraping tool would let it see or do more (the Growth Partner rule "say what is missing", in the `ceo` skill's `references/growth-partner.md`), this skill guides the owner to add it the same way: what it unlocks, its cost checked that day, the official source only, the owner's own sign-in, then the harmless check and a row in `connections.md`. A tool that collects data from other sites collects only public data, within that site's terms.

## Step 3, CRM

Ask one question: where are leads and customers kept today? (a) a Google Sheet, (b) a CRM app (which one), (c) WhatsApp and a register, nothing digital.

**(a) or (c): Google Sheet CRM.** With the owner's yes and the Google Drive and Google Sheets connectors working: create the file with the Drive connector's create-file tool as a Google Sheet named "<Business> Leads CRM" (the Sheets connector cannot create a new file), then add the tabs and header rows with the Sheets connector's tools:
- `Leads`: the 24 columns in the order the A13 Sales & CRM agent uses (its `references/crm-sheet.md` section 1): `lead_id,date,time,source,name,company,phone,city,need,product,fit,stage,first_reply_at,last_contact,next_action,next_date,next_message,wa_link,assigned_to,consent,lost_reason,notes,optin_source,optin_date`. `stage` starts with `new`; the full stage set for the business is chosen by A13. Phone as 10 digits for India.
- `Customers`: `customer_id,since,name,phone,city,segment,products,last_purchase,next_reorder,notes`.
- `Sources`: one row per lead source, for counting.
If the owner already has a sheet, map its columns instead of making a new one, and change nothing in it without a yes. The Drive connector cannot rename or move a file it did not create; ask the owner to do that in Drive if needed.
Sharing: only the owner and the team members who call leads, as the owner chooses in Google's own share window.
**WhatsApp** (Business app or API, Interakt or another provider) is set up by the A14 WhatsApp agent, not here. **The A13 Sales & CRM agent** later extends this sheet (stages for the business, the daily "Aaj" list, click-to-send WhatsApp links, templates) and runs it every day. **How the agents use it:** they read it to count leads by stage and source, find follow-ups due, and fill segment data. Names, phone numbers and emails stay in the sheet: they are never copied into HQ files, the dashboard, posts or chat summaries; use lead IDs and counts. Writing to the sheet (a new stage, a next date) needs the owner's yes each time.

**(b) A CRM app.** Check live whether the CRM offers an official connector in claude.ai's connector directory or an official MCP server.
- Official connector: connect it as in Step 2.
- Official remote MCP server (needs the `claude` command from Step 1; if it is missing, prefer a claude.ai connector or route (a)): the owner adds it by pasting one command in the VS Code terminal (Claude writes the command, of the form `claude mcp add --transport http <name> <official url>`, from the vendor's own page); sign-in then opens in the vendor's own window.
- Only an API key route: the owner creates the key in the CRM's own settings and enters it only where the vendor's official guide says, never in chat. If that is too hard, export leads to a Google Sheet once a week and use route (a).
- None of these: use a weekly export to the Sheet CRM.

## Step 4, record

Write `00 Start Here/connections.md` as a Markdown table, one row per item, `item,status,account,date,used_for,note` with `status` `connected`, `not connected`, `not needed` or `to check`, and `account` only "owner's own" or "team's" (never an address). Update the roadmap row `C` and refresh the dashboard (the CEO does both, or run the `dashboard` skill).

## Later checks

"connect check karo" re-runs the checks in Step 1 and the one harmless read per connector, and fixes what broke (expired sign-in: reconnect in claude.ai).
