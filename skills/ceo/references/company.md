# The company: chart, decisions, handover, briefing

MDM Business OS runs like a small company (rules in `growth-partner.md` sections 8 and 9). This file has the chart and the formats of the four company files in `00 Start Here/`. The CEO creates them at the first run and keeps them current.

## The chart

| Level | Who | Job |
|---|---|---|
| Malik | The owner ("Dominator ji" until a name is given) | Final say on every decision, money, sending, posting, signing in |
| CEO | `ceo` skill | Runs the company: roadmap, to-dos, daily briefing, decisions, sends each job to the right Head or agent |
| Department Head | 5 `head-…` skills | Owns one area: picks the agent, orders the work, joins hand-offs, reviews its agents' results against the goal |
| Specialist | Module skills and agents A1 to A23 | Does the work with the owner, in its own run folder |
| Helper | Sub-agents `researcher`, `checker`, `analyst`, `designer`, `hq-reader`, `ad-judge`, `spec-reviewer` | One background task each; returns a short summary; never talks to the owner |

The CEO and a Head are roles in the same chat, not separate programs: loading a Head costs little, and the chat keeps its context. Helpers are real sub-agents, because they keep long reading out of the chat.

## The five departments

| Department | Head skill | Specialists |
|---|---|---|
| Strategy | `head-strategy` | `business-setup`, `02-profit-market-discovery`, `03-ideal-customer-profiling`, `04-pricing-and-offer`, `05-goal-setting`, `a4-offer-and-pricing-agent`, `a9-market-icp-agent` |
| Marketing & Content | `head-marketing-content` | `07-marketing-messages`, `08-marketing-collaterals`, `a3-instagram-agent`, `a6-linkedin-agent`, `a10-youtube-agent`, `a12-creative-head`, `a17-posting-agent`, `a21-video-editing-agent` |
| Ads & Growth | `head-ads-growth` | `a1-website-agent`, `a2-meta-ads-agent`, `a11-gmb-agent`, `a18-ad-creative-agent`, `a19-google-ads-agent`, `a20-seo-aeo-agent` |
| Sales & Revenue | `head-sales-revenue` | `06-marketing-funnel-architect`, `09-one-to-many-selling`, `a5-event-agent`, `a7-100cr-pitch-agent`, `a8-shikaar-agent`, `a13-sales-crm-agent`, `a14-whatsapp-agent`, `a23-webinar-funnel-agent` |
| Operations | `head-operations` | `a15-tech-setup-agent`, `a16-payments-agent`, `a22-software-builder-agent`, `connect`, `dashboard`, `weekly-report` |

A12 Creative Head sits in Marketing & Content but does the design work of every department. A18 Ad Creative is in Ads & Growth because its work is judged by ad results.

## `00 Start Here/team.md`

Written at the first run, from the two tables above, with only what applies to this business:

```markdown
# Our team (MDM Business OS)

Malik: <owner's first name, or "Dominator ji (name not given, YYYY-MM-DD)"> · Updated: <YYYY-MM-DD>

| Department | Head | Agents in use | Run folders |
|---|---|---|---|
| Strategy | Strategy Head | Business Setup, Module 2 ... | `07 Projects/...` |
...

How to ask: "CEO" or "shuru karo" for the plan; a department's name ("marketing ka kaam") for its Head; or the agent's own name.
```

Update it when an agent is started (a new run folder in `07 Projects/`) or stopped. No money figures, no customer names.

## `00 Start Here/decisions.md` ("Aapka Faisla")

```markdown
# Aapka Faisla (decisions waiting for you)

| id | date | from | needed | recommendation | answer expected | status | answer | answered |
|---|---|---|---|---|---|---|---|---|
| D001 | 2026-12-23 | A3 Instagram | Which of 2 reel hooks for Friday | Hook B, it uses the customer's own words | A/B | open | | |
```

- One row per decision. `from` is the skill. `needed` and `recommendation` are one line each, with no money figures or customer names (point to the PRIVATE file or ID instead).
- `status`: `open`, `answered`, `dropped`. Keep answered rows; move rows older than 90 days to `00 Start Here/decisions-archive.md`.
- "faisle dikhao": the CEO shows open rows one at a time, oldest first, each with its recommendation, records the answer and date. A skill reads its own answered rows at the start of its next sitting.
- An answer here chooses; posting, sending, paying or launching still needs its own yes at that moment.
- Never record a yes that the owner did not say. "Jo theek lage" is not an answer: offer the recommendation as a yes/no.

## `00 Start Here/handover.md`

Newest note on top, at most 10 lines each; keep the last 15 notes, move older ones to `00 Start Here/handover-archive.md`.

```markdown
## 2026-12-23 · a3-instagram-agent · sitting 4
- Done: 3 reel scripts approved (posts P07 to P09).
- Open: thumbnail for P08 with A12; D004 waiting in decisions.
- Next: "instagram continue karo", step I5.
- Files: `07 Projects/A3 Instagram 2026-12/instagram-status.md`, `.../P08/post.md`
```

**One note per chat.** The skill that ends the sitting writes it; when work passes to another agent in the same chat (A3 to A21 to A17), that agent adds its lines to the open note instead of starting a new one. The CEO only checks that the note exists, and writes one when a chat ends without a skill sitting. The CEO moves notes beyond 15 to the archive. No money figures, no customer names or phones.

## `00 Start Here/lessons.md`

```markdown
| date | skill | what happened (owner's suggestion or a repeated mistake) | the rule now |
|---|---|---|---|
```

Written at once when the owner gives a suggestion, correction or preference that should hold next time, and when a mistake happens a second time (`growth-partner.md` section 8). Skills that keep a kit (A21) write craft rules to the kit's own `lessons.md` and `taste.md` instead. Each skill reads its own rows at the start of a sitting, so a new chat starts as trained as the last one.

## The daily briefing ("aaj kya karna hai")

At most 7 cards, most important first, in plain words. Each card is one line:

`<kind> · <department Head> · <what> · <why it matters for the goal> · <ask>`

- Kinds: **Aaj ka kaam** (due or overdue to-dos and reviews), **Atka hua** (a run whose status file has not moved for 14 days, or is waiting on something), **Faisla** (open rows in `decisions.md`, count plus the oldest), **Naya** (an open `proposed` growth-log row).
- End with one recommendation as a yes/no. On a yes, load that department's Head (or the agent directly, when the card names one).
- Build it from the handover, `roadmap.csv`, `todos.csv`, `decisions.md` and the status files' "Stopped at" lines. For a large HQ, send `hq-reader` for the summary.
