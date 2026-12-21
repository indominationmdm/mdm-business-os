<!-- Source: Hemant Vyas / VBC, "Trend_to_Content_Strategy_Template.xlsx" (Trend-to-Content Engine, November 2026), Drive. The sheets' text is copied as written below the adapter note; sheet layouts were turned into lists and tables. The workbook's empty rows and its spreadsheet formulas are not copied; the weighted-total formula is stated in its own words in "Scoring method". -->

# How this text is used inside the skill

- Hemant built this engine for a marketing-education channel, so "Marketing relevance" there means a founder, sales or marketing lesson. **In this skill it means relevance to this business's ICP and offer**: would the ideal customer care, and is there a natural bridge to what the business sells or teaches? A trend with no honest bridge is skipped ("No forced angles").
- The engine's two scheduled tasks (a researcher, then a strategist) are optional. This skill runs both stages inside sitting T, by hand, with web search. Setting up a scheduled task needs the owner's yes, and the skill says what it will do and how often before creating it.
- "Shared Google Drive storage" becomes the run folder: `trends/<YYYY-MM-DD>.md` (the day's Trend Log, Scorecard and Top Picks) and the master `ideas-bank.csv`.
- Totals are computed by script, never by hand. The score is used for **every idea in the ideas bank**, trend-based or not, so ideas are ranked the same way. For an evergreen idea (not a trend), "Trend momentum" is scored on how often the ICP asks or searches for it, and the evidence is that source (customer-words, FAQs, comments), not a news link.
- The publication gate stays: an idea goes into the calendar only if its facts are verified and its relevance is 7 or more. 80 or more is high priority, 65 to 79 is "consider", below 65 is parked. Never content built on a person's death, an accident or a tragedy, even if the owner asks. Religion, politics or a named person's controversy only with the owner's explicit yes after the brand-safety check. Never mock or name a competitor. (The same rule is in SKILL.md.)

---

# START HERE: Trend-to-Content Engine | Daily Operating Guide

| | |
|---|---|
| PURPOSE | Use this as the output template for your second Claude Cowork scheduled task. |
| Stage 1 | Trend researcher produces a dated, verified report in shared Google Drive storage. |
| Stage 2 | Content strategist reads the verified report and generates 2–3 distinct content angles per suitable trend. |
| Output | Populate Trend Log, Idea Scorecard and Top Picks; keep dated daily archives. |
| Scoring | Score seven factors 1–10; weighted total is calculated by formulas in Idea Scorecard. |
| Gate | Do not treat an unverified trend or an unsupported marketing connection as ready for publication. |
| Truthfulness | The 0–100 score is an editorial prioritization heuristic, NOT a statistical prediction of virality. |
| No forced angles | Skip trends where the marketing/founder/sales connection is contrived. |
| Sources | Paste original source links and separate verified facts from interpretations. |
| Format | Each idea should contain a hook, distinct point of view, talking points, and standalone script prompt. |
| Best workflow | Ask Claude to create a fresh daily file from this structure and append approved ideas to a master file. |
| Reminder | Two scheduled tasks are time-separated, not automatically chained on completion. |

## Scoring method

- Weighted total = SUM(each 1–10 rating × its assigned weight) / 10.
- Recommended gate: Verified source + Marketing relevance >= 7 + Total score >= 80 for highest priority.
- Scores only rank editorial hypotheses; review retention, shares and performance after publishing.

# Trend Log (columns)

Date (IST) · Trend topic · Category · What happened (verified) · Why trending / signal · Primary source URL · Extra source URL · Stage · Evidence status · Reported time (IST) · Notes

# Idea Scorecard: Daily Content Opportunity Scorecard

Score inputs 1–10; formula calculates weighted total. Source verification is a separate publication gate.

Columns: Date (IST) · Trend topic · Trend category · Source URL(s) · Fact / evidence summary · Content idea / angle · Unique point of view · Hook / first line · Target audience · Content format · What to cover (3–5 points) · Marketing bridge · Mass appeal (20) · Marketing relevance (20) · Originality (20) · Shareability (15) · Hook curiosity (10) · Momentum (10) · Production ease (5) · Total / 100 · Evidence status · Priority · Copy-ready script prompt · Creation status · Notes / risks

# Top Picks (columns)

Rank · Content angle · Trend · Total / 100 · Why selected · Strongest hook · Script prompt / link · Status (ranks 1 to 10)

# Scoring Guide

Important: Weights below total 100. These ratings are editorial judgments, not probability estimates.

| Editorial dimension | Weight % | What a 10 means | What a 1 means | Evaluation rule |
|---|---|---|---|---|
| Mass appeal | 20 | Familiar to general Indian viewers, even non-marketers | Only a narrow technical group would care | Avoid overestimating mass appeal due to your own feed |
| Marketing relevance | 20 | Natural and valuable founder/sales/marketing lesson | Connection feels forced | Mark below 7 if analogy is weak |
| Originality | 20 | Distinct mechanism or surprising, defensible angle | Generic observation repeated everywhere | Not just "what X teaches us" |
| Shareability | 15 | Strong reason to forward, discuss or tag someone | Little conversation or identification value | No manufactured outrage |
| Hook curiosity | 10 | Clear high-interest opening with honest payoff | Weak or misleading opening | No invented claims |
| Trend momentum | 10 | Current, rising, cross-verified engagement | Old, declining or unclear relevance | Unknown evidence lowers confidence, not fabricated numbers |
| Production ease | 5 | Can produce quickly with accessible public evidence | Requires inaccessible footage, uncertain claims or extensive review | Prefer timely execution |
| TOTAL WEIGHT | 100 | | | |

SCORE RANGE: 1–100 only if all seven ratings given.

PRIORITY LOGIC: VERIFIED + marketing relevance >= 7 + score >= 80 = HIGH PRIORITY. 65–79 = CONSIDER.

Publication safety / brand reputation review is still required even for a high-scoring idea.
