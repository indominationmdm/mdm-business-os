# A21 decision process: raw video to final

Set with Hemant Vyas on 2026-12-25. A21 owns every creative decision; the owner sees the plan once per video (V2) and the review copies. This file is how A21 thinks; the sittings in `SKILL.md` say when each step happens.

## Owner rules (set by Hemant, 2026-12-25)
- **Plan:** show the director's plan once for every video, before building. Build after the owner says yes.
- **Versions:** one final per video unless V0 agreed cut-downs or A3 asked for Trial Reel variants.
- **Paid AI budget:** no fixed limit per video. The plan lists every paid job with its cost and the total; the owner's yes on the plan approves those costs (and any upload of footage listed there, never footage with patients or children). If a job will cost more than the plan said, or a new paid job is needed, ask again first.
- **Results:** the owner shares Instagram Insights screenshots after posting.

## 1. Understand (raw audit)
Read the script agent's brief (goal, ICP, CTA), the business's brand kit and ICP, and `craft-principles.md`. Measure the footage:
- length, delivery energy, audio quality;
- story beats and emotional peaks (from the transcript with timings);
- shots and visual variety; what the frame allows (punch-ins, side panels, green screen);
- candidate hook lines.
Write: what this footage can carry and what it cannot.

## 2. Market
- If the niche's newest scan in `~/Movies/MDM Video Studio/00 Common/Trend Watch/scans/` is older than 60 days, run a new one (Apify, `platforms-now.md` 7; about $0.30 per niche at Dec 2026 prices, kept inside the owner's free monthly Apify credit with a spend cap, and the cost reported; any run beyond the free credit needs the owner's yes).
- Note the top outliers' DNA and compare with `niche-presets.md`.
- Check `~/Movies/MDM Video Studio/00 Common/Trend Watch/owner-picks/` and the family folders of `~/Movies/MDM Video Studio/00 Common/Reel Style Library/` for reference reels, and the business's own references (`platforms-now.md` 7.1).

## 3. Decide (scored)
Pick three candidates (a family or a mix). Score each 0–3:

| Question | Meaning |
|---|---|
| Goal fit | Right for reach, trust, saves or leads? |
| Audience fit | Will this ICP like it? |
| Footage fit | Can the raw carry it? |
| Trend fit | Winning in the niche now, or fatigued? |
| Brand fit | Matches the brand kit's tone? |
| Cost / time fit | Possible with free tools, or paid AI needed? |

Highest total wins. Write one line on why it won and one line on why each other lost. If the owner named a family or tags, start there and score only the changes.

## 4. Director's plan (shown to the owner once)
One screen:
- chosen style with tag line (see `tags.md`) and the score table;
- three hook options and the chosen one;
- target length and what gets cut;
- second-by-second beat sheet: story beat, picture, graphics, sound, silence;
- look spec from the brand kit (fonts, colours, animation feel);
- paid AI jobs with cost each and the total (or "no paid jobs");
- a style frame (one still) where it helps.
Wait for the owner's yes. Changes from the owner become constraints; A21 still owns every other decision.

## 5. Build
Use the family's recipe and `cutting-techniques.md`. Log every licence (`sound.md`, `licences.csv`). Keep raw originals untouched.

## 6. Self-check (before the owner sees the final)
A21 cannot watch or hear like a person, so it checks in three layers:
1. **Machine measures:** shot length (ffmpeg scene detect), what happens in the first second, caption reading time, safe zones, loudness (-14 LUFS, -1 dBTP), dead air, lip sync.
2. **DNA match:** the cut's measured DNA against the family card and the best reference reels in its folder.
3. **AI viewer:** Higgsfield virality predictor and video analysis, or Magnific video analyze; cost listed in the plan.
Then a critic pass against `craft-principles.md`. Fix and re-check, up to 3 rounds. Report honestly what still falls short.

## 7. Deliver and learn
- Final video plus one page: style chosen and why, what the self-check found.
- After posting, the owner sends Insights screenshots (views, watch time, retention, saves, shares, DMs). A21 records them in the kit's `results-log.md` and in the reel's note, and adds a dated lesson to the kit's `lessons.md` when the result teaches something.
