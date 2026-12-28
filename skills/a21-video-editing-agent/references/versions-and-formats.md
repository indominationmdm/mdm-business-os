# Versions and formats: one edit, many uses

Version 1.0, 2026-12-28.

**The default is one version.** A21 makes exactly what the `versions` line in the kit's `settings.md` lists (written at one-time setup, step 4): a Reel = the master + its cover; an ad = the master in the ratios A18 asks for; YouTube = the master (+ Shorts only if A10 planned them). An ad variant, a WhatsApp Status cut (`_WA`, platform `whatsapp`), hook variants, Trial Reels and cut-downs are made only when `settings.md` or the owner asks for them for this video. Versions are made in V5, after "Approved: final <video-id>". Each version is a new export from the approved master's parts, never a re-edit of the story.

## 1. Hook variants (ads and Trial Reels, only when switched on)

- Only when hook variants are switched on in `settings.md` or the owner asks: A21 writes 2 or 3 openings for the same body, each changing **one thing**: the first line, the first picture, or the on-screen text. Named `H1`, `H2`, `H3` in the file name.
- The body after the hook is identical, so the test measures only the hook.
- Hooks come from the hook options A21 weighed for the finishing plan and did not pick. No new claims.
- Organic: A3 posts them as Trial Reels (`playbook-reels-shorts.md` 11). Ads: A18 judges them and A2 runs them.

## 2. Cut-downs (only when switched on)

| Length | Use | What stays |
|---|---|---|
| 6 s | Bumper ads, Stories | the hook picture plus the single promise; brand at the end |
| 15 s | Reels and Stories ads | the hook, one proof, the offer, the CTA |
| 30 s | In-feed ads, YouTube | the hook, the problem, the proof, the offer, the CTA |
| full | Organic | the approved master |

- Cut on word boundaries and keep sentences whole, by `editing-craft.md` 6.2.1.
- Every cut-down gets the honesty check: no line taken out of context, no claim made stronger by removing its condition.

## 3. Aspect ratios

| Ratio | Where | How |
|---|---|---|
| 9:16 (1080×1920) | Reels, Shorts, Stories, Status | the master |
| 4:5 (1080×1350) | Instagram and Facebook feed ads | Reframe: keep the face or product in the centre band. Captions move up into the frame. Graphics are re-laid out by the kit, not cropped |
| 1:1 (1080×1080) | Older placements, some marketplaces | only on request |
| 16:9 (1920×1080) | YouTube, LinkedIn, website | Built from the original 16:9 or 4K source when it exists. From vertical footage, a designed frame: blurred or brand background, face column, graphics beside it. Never a stretched picture |

**Reframing rules:**
- Track the subject by its face position per shot (from frames), with smooth crops (`ffmpeg-cookbook.md`).
- Recheck each ratio's safe zone (`motion-captions.md` 5).
- Ad placements carry their own safe areas: check Meta's current spec at V5.

## 4. Music for ads

Which plan covers ads, boosting and client work: `qc-checks.md` 7.2 (the plan name is in the kit's `settings.md`). If the plan does not cover an ad version, the ad version gets a different, properly licensed track.

## 5. Naming and hand-off

- File names follow `workflow-tools.md` 3.4: `<video-id>_<platform>_V<n>.mp4`. An extra version adds its length and hook before the version number: `<video-id>_<platform>_<length>_H<n>_V<n>.mp4`, for example `V02-founder-story_ad-4x5_15s_H2_V1.mp4`.
- Ads go to A18 with frames at 0, 1, 2 and 3 s (SKILL.md V5 hand-offs).
- Every version passes the technical and caption QC for its ratio (`qc-checks.md` 6.8).

## 6. Cover and thumbnail (every Reel, not optional; the single home for cover rules)

V4 makes the cover (`platforms-now.md` 1), and A21 picks it:
- 3 to 5 frame options, judged in the 3:4 grid crop next to the owner's last covers;
- text on the cover only in the central 3:4 area, in the brand's font and theme;
- A21 picks one and says why in one line; the 2 best alternatives are shown at Approval 2, and the owner may swap to one of them there.

For YouTube, frame options go to A10, which owns thumbnails. The cover is listed in the V5 QC record (`qc-checks.md` 6.7); a Reel without a cover is not delivered.
