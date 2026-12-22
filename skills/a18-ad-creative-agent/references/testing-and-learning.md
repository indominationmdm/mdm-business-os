# Testing and learning (with A2)

A passed creative is worth testing; it is not a winner until the market says so.

## 1. The test set

- 3 to 5 creatives that are truly different (different emotion families, truth cards and scenes), for one offer and one room. **With a small budget, 2 or 3**, so each can reach the minimum spend.
- Meta's delivery uses creative variety to find different people, so genuinely different concepts act like different audiences. How Meta currently tests creatives (one ad set with several ads, its creative testing tool, or A/B tests) and how many creatives an ad set should hold are checked live on Meta's pages and with A2's `media-buying.md` before the plan is written, with the date.
- A2 names, builds and launches; the owner turns ads on and sets budgets. When A2 launches, each draft ad name becomes the real ad name, and the `concept_id` ↔ `ad_name` link is written in both `concept-log.csv` and A2's `ads-log.csv`.

## 2. Numbers fixed before launch (`test-plan.md`)

Written with A2 and approved by the owner before any money is spent:
- **the primary metric for the destination**: WhatsApp conversations started, form leads, registrations or purchases, and for the business the leads that turn into sales (A13);
- **the hook**: for video, 3-second views as a share of impressions (hook rate); for images and carousels, read from CTR (all) and outbound CTR together, since there is no view metric;
- **the timeline**, tied to A2's: an early stop only for clear losers within A2's early window; the concept read at A2's day-14 review, and decided at day 30;
- the minimum spend or result count before a creative is judged at all (from A2's `media-buying.md`); below it, the result is "not tested";
- the win and lose lines, from the backward math in A2's PRIVATE file (amounts stay there);
- what is not changed during the test (audience, budget, landing page), so the creative is what is tested;
- the end date of any date or capacity shown on an image.
No "let it run a bit more" after the line is reached.

## 3. Reading results (L sitting)

- Diagnose in funnel order with A2: people did not stop (the hook), stopped but did not click (the message or belief), clicked but did not act (the landing page or offer, not the creative), acted but did not buy (the follow-up).
- A creative that loses because of the landing page or the reply is not a losing idea; say so.
- A creative Meta gave too little spend to judge is **"not tested"**, never "lost"; it may go into the next test.
- Comments on live ads are read for new customer words (to `customer-truth.md`, without names).

## 4. The insight bank

One row per creative in `insight-bank.csv`: the truth card, the emotion, the lens, the room, the result, a **confidence** (high: clear result above the minimum spend; medium: a lean; low: little data), and **what we learned about the customer** ("this segment reacts to the daily loss more than to the dream"). Never "use this layout again". The next round starts from the insight bank and the truth cards, and must not repeat a concept-log scene. Low-confidence lines are tested again before they guide a round.

## 5. Fatigue and refresh

When A2 sees fatigue (frequency rising, click rate falling for the same creative, cost per result climbing, checked against A2's rules), start a new round at C2 with fresh ideas from the strongest truths. A refresh is a new idea, not the old one recoloured.
