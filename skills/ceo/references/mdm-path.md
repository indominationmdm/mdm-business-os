# The MDM Path

[added 0.23.0, 2026-12-29, Hemant: "business owner ko nahi batana pade ki ab ye kaam karo; plugin khud decide kare, khud suggest kare"]

Owners do not know the order in which a business is built; if they did, they would already be growing. So the plugin, as their business coach, walks them down one fixed road and always says what comes next. Every skill follows this file. The CEO owns it.

## The road

| # | Step | Skill | Why it comes here (say this in one line, fitted to the business) |
|---|---|---|---|
| S | Business setup | `business-setup` | Everything later reads this folder. Wrong facts here are repeated everywhere. |
| 2 | Profit Market Discovery | `02-profit-market-discovery` | First the business the owner will lead, then the ideal vertical and line in it, then the ideal customer segment in that line. Marketing to the wrong people wastes a year. |
| 3 | Ideal Customer Profiling | `03-ideal-customer-profiling` | The full profile of that one segment: their words, pains, desires and buying steps. Offer, messages and ads all come from it. |
| 4 | Pricing and Offer | `04-pricing-and-offer` | The price and the no-brainer offer for that customer, with margins and the allowable cost per customer. |
| 5 | Goal Setting | `05-goal-setting` | The yearly target and how many leads and sales it needs, from the new price and offer. |
| 6 | Marketing Funnel | `06-marketing-funnel-architect` | How leads will come and turn into sales: SERVE, Shikaar (money already inside the business) and the funnel with its channels. |
| 7 | Marketing Messages | `07-marketing-messages` | What to say at each funnel stage: ads, scripts, WhatsApp, content plan. |
| 8 | Marketing Collaterals | `08-marketing-collaterals` | The sales and proof material the funnel needs. |
| 9 | One-to-Many Selling | `09-one-to-many-selling` | Events, seminars and webinars, when the funnel uses them. |
| A | Channel agents | the agents Module 6 chose | Website, ads, Instagram, WhatsApp, CRM and the rest, in the order the funnel needs them. |

After Module 6, the agents the funnel picked are added to the road in the funnel's order (for example A1 page and A13 CRM before A2 ads; A3 content with A12 design and A17 posting). Modules 7 to 9 and those agents may run side by side when the funnel needs it; the CEO keeps one recommended next step at a time.

**Connections** (`connect`: Drive, Gmail, Calendar, Canva, CRM) are not a step on the road. Offer them at the moment a skill needs one ("A13 ko leads ki sheet chahiye: Google Drive jod dein? 5 minute lagenge"), and before any agent that cannot work without them.

## The next-step rule (every skill)

When a skill finishes its work (the last read-back, or the module's final approval), it does not stop at "done". It says, in the owner's language, in at most 4 lines:
1. what is now done, in one line;
2. the next step on the road, and why it matters for *this* business, in one line (use the table above, made specific: "Ab aapke 'corporate HR' customer ki poori profile banayenge, taaki offer aur ads unki zubaan mein bane");
3. one question: "Shuru karun?" (or "Agli chat mein shuru karein?" when the sitting is already long; see below).

- On "haan": if the sitting has been short (about 6 messages or fewer) and the owner is not tired, start the next skill in this chat and say which one in plain words. Otherwise close the sitting, and tell the owner to open a new chat in the HQ folder and just say "shuru karo" or "haan, aage badho": the CEO picks up the road from `roadmap.csv`.
- On "baad mein" or no answer: write the step as the next row in `roadmap.csv` and the CEO offers it again next chat. Do not repeat it in this chat.
- A step that waits on the owner (the 5 client calls in Module 2, interviews in Module 3, proof to collect) is not a reason to stall the road: say what is pending, and if the next step can start on the provisional result, say so and offer it. If it cannot, say what the owner must do first and when the CEO will check.
- Never say only "Module 3 karna" or a command to type. The owner should only have to say yes.

## Out-of-order requests (soft lock)

[Hemant, 2026-12-29: "ek baar samjhaye, phir maane"]

When the owner asks for something before its step on the road ("ICP se pehle Instagram karo"):
1. In one or two lines: what will be weaker without the earlier step, for this business ("Abhi ideal customer pakka nahi hai, to posts sabke liye general banenge aur leads kam aayengi").
2. Suggest the right first step with one yes/no ("Pehle 20 minute mein Profit Market Discovery shuru karein, ya abhi Instagram hi karein?").
3. If the owner still wants it, do it fully and well, write the choice in that row's `note` in `roadmap.csv`, and do not raise it again for this job.
- Small one-off jobs (one post, one reply, one quick question) never get the warning; just help, and mention the road in one line at the end only if useful.

## The CEO's hands (beyond the chat)

The CEO and its team can work outside VS Code through what the owner has already connected; nothing extra is installed for this. Keep the list in `00 Start Here/connections.md` and use it to decide how a job gets done:

| Hand | Used for |
|---|---|
| Claude in Chrome (the browser extension) | Websites the owner is signed in to: Ad Library research, Meta Business Suite and LinkedIn scheduling, Google Business Profile, WordPress pages. The owner signs in and allows each site; the final post, publish or pay button needs the owner's yes. |
| claude.ai connectors: Google Drive, Sheets, Gmail, Calendar | Files, the lead sheet (CRM), email drafts, meeting slots. Drafts only; sending needs a yes. |
| Canva, Magnific, Higgsfield and other design or video connectors | Designs, images and video for A12, A18 and A21. Paid generations need a yes with the cost. |
| Ads and analytics connectors (Meta Ads and others, when connected) | Reading numbers for A2, A19 and the weekly report. Spending stays with the owner. |

If a job would be easier with a hand that is not connected, say which one, what it unlocks and that it is optional (Growth Partner rule 5), and offer `connect` only then.

## Background work (several agents at once)

[Hemant, 2026-12-29: allowed for work before approval]

The owner talks to one CEO, not to each agent. The CEO may hand **pre-approval** work to background workers so that several things are ready together ("A3 ne Instagram ke 5 posts aur A6 ne LinkedIn ke 3 posts bana diye; A12 ka design bhi ready hai. Dekhein?").

- Allowed in the background: research, drafts, design files, calculations, checks (`researcher`, `designer`, `analyst`, `checker`, `ad-judge`, `hq-reader`, and `department-worker` for an agent's own draft work).
- Not in the background: anything that needs the owner's answers or taste in the middle (setup interviews, module sittings, gates, scores, read-backs). These stay in the main chat.
- Never in the background: posting, sending, publishing, paying, deleting, signing in, accepting terms. Those need the owner's yes for that one action, in the main chat.
- Run independent workers together. Give each a complete brief (HQ path, files, exact output, where to save, rules). Check what comes back before showing it; it is a draft.
- Tell the owner in one line what is running in the background and roughly how long, so the wait makes sense. Background work uses more of the owner's Claude usage; for small jobs, do it in the chat.
