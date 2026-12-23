---
name: dashboard
description: Builds and refreshes the owner's MDM dashboard - one page with the roadmap from business setup to events, this week's to-dos, missing information, every agent's status and next review, connections and recent activity - from the Business HQ folder. Keeps a local copy in the HQ that opens in any browser, and a private Claude artifact link that updates after every sitting. Use when someone says "dashboard dikhao", "dashboard update karo", "roadmap dikhao", "progress dikhao", "link do", and after every sitting at the CEO's request.
---

# Dashboard

Plugin version 0.20.0 (2026-12-23).

One page the owner can open any time to see where the business stands. Two copies of the same page:
- **Local**: `00 Start Here/Dashboard.html` in the HQ. Opens by double-click in any browser, works without internet (the fonts fall back to system fonts).
- **Online**: a private Claude artifact in the owner's claude.ai account (only the owner can see it until they share it themselves). Its link is kept in `00 Start Here/dashboard-link.md`.

The page design is fixed: the html code block in `references/dashboard-template.md` in this skill. Only the data changes.

## Steps

1. **Collect the data** (for a large HQ, ask the `hq-reader` sub-agent for it, with this schema). Sources: `00 Start Here/roadmap.csv`, `todos.csv`, `index.md` (business name, Agents section), `missing-info.md`, the `*-status.md` files in `07 Projects/` ("Stopped at", last sitting date, next review), `00 Start Here/connections.md` (from the `connect` skill), and approvals and sittings of the last 30 days for the activity list.
2. **Build the JSON** exactly in this shape (leave out what is not known; never invent):
   ```
   {"business":"<name, city>","updated":"<YYYY-MM-DD HH:MM local time>",
    "now":{"stage":"<the first main roadmap step that is in progress; if none, the first not started>","next_step":"<one line>","next_sitting":"<skill sitting, if any>"},
    "roadmap":[{"id":"S","label":"Business setup","status":"done","date":"YYYY-MM-DD"}, ... the 10 main steps in order],
    "todos":[{"task":"","who":"Owner|Team|<role>","due":"YYYY-MM-DD","from":"<skill>","status":"open"}],   (open ones, soonest first, at most 12)
    "decisions_open":<count of open rows in 00 Start Here/decisions.md>,"missing_total":<count>,"missing":[{"item":"","file":"<HQ folder>"}],   (the 5 most important)
    "agents":[{"id":"A3","name":"Instagram","status":"active|paused|not started|not needed","last":"YYYY-MM-DD","next":"YYYY-MM-DD","note":"<short>"}],
    "connections":[{"name":"Google Drive","status":"connected|not connected|not needed"}],
    "activity":[{"date":"YYYY-MM-DD","what":"<skill>: <what happened>"}]}   (at most 8, newest first)
   ```
   Do not include `"sample"`. Agent status: a roadmap agent row `in progress` is `active` here, `done` or `paused` is `paused`. Dates always YYYY-MM-DD.
3. **What never goes on the dashboard**, in any field (task, note, missing item, activity line): money figures of any kind (revenue, margins, budgets, prices, ad spend, ₹ amounts), anything from a PRIVATE file, the names, phone numbers or emails of customers, leads, patients or anyone giving a testimonial, passwords or keys, health or personal details of anyone. Rewrite such text with roles, IDs and counts ("Permission for one customer's testimonial", "3 leads to call"). When `hq-reader` built the JSON, check every text field against this rule yourself before writing it.
4. **Write the local page**: the first time, copy the html code block of `references/dashboard-template.md` exactly (without the fence lines) to `00 Start Here/Dashboard.html`, and check the copy starts with `<!DOCTYPE html>` and ends with `</html>`. Every time, replace only the JSON between `<script id="mdm-data" type="application/json">` and its `</script>` with the new JSON, written with every `</` as `<\/`. Keep the rest of the file as it is.
5. **Publish or update the online copy**, if the Claude artifact tools are available in this session (tools named like `publish_files`, `publish_version`, `get_artifact`):
   - First time: read the artifact server's guide (the pages topic) once, then publish `00 Start Here/Dashboard.html` as the page (with the tool that publishes files, serve it `as` `index.html`), titled "<Business name> MDM dashboard", icon "chart". Write the returned link, slug and version in `00 Start Here/dashboard-link.md`, and give the owner the link once with one line: only they can see it; they can open it on the phone in the Claude app or browser.
   - Later: read the slug and version from `dashboard-link.md` (or `get_artifact`), republish the same file with that slug and base version, and save the new version. On a conflict, read the live version and retry once.
   - Never change who can see it; sharing is the owner's own choice on claude.ai.
   - No artifact tools in this session: say once that the online copy needs Claude Code to be signed in with the owner's claude.ai account, and keep the local page.
6. Tell the owner in one line what changed ("2 naye to-dos, Module 4 poora"), unless the CEO asked for a quiet refresh.

## If the page looks wrong

Open the local file in a browser. A blank page usually means the JSON is broken: check it parses and that no `</` was left unescaped. Never edit the template's design for one business; ask the plugin team.
