# Versions and formats: one edit, many uses

Version 1.0, 2026-12-28. Added in skill 1.9. Agreed at V0 (target length and versions), planned in V2, made in V5 after the master is approved. Each version is a new export from the locked master's parts, never a re-edit of the story.

## 1. Hook variants (ads and Trial Reels)

- 2 or 3 openings for the same body, each changing **one thing**: the first line, the first picture, or the on-screen text. Named `H1`, `H2`, `H3` in the file name.
- The body after the hook is identical, so the test measures only the hook.
- Hooks come from the V2 hook variants the owner did not pick. No new claims.
- Organic: A3 posts them as Trial Reels (`playbook-reels-shorts.md` 11). Ads: A18 judges them and A2 runs them.

## 2. Cut-downs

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

The Epidemic Sound **Creator** plan covers the owner's own channels only: no ads, no boosted posts, no client work. Any ad version needs the Pro plan or a track licensed for ads, recorded in `licences.csv` (`sound.md` 9.5). Otherwise the ad version gets a different, properly licensed track.

## 5. Naming and hand-off

- `<video-id>_<platform>_<ratio>_<length>[_H<n>]_V<v>.mp4`, for example `V02_meta_4x5_15s_H2_V1.mp4`.
- Ads go to A18 with frames at 0, 1, 2 and 3 s (SKILL.md V5 hand-offs).
- Every version passes the technical and caption QC for its ratio, and gets its own review copy before "Approved: final".

## 6. Cover and thumbnail (every Reel, not optional)

V5 makes the cover (`platforms-now.md` 1):
- 3 to 5 frame options, shown in the 3:4 grid crop next to the owner's last covers;
- text on the cover only in the central 3:4 area, in the brand's font and theme;
- the owner picks one.

For YouTube, frame options go to A10, which owns thumbnails. The cover is listed in the V5 QC record; a review copy without cover options is not a finished V5.
