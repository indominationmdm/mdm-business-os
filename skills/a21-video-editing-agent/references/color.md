# Colour: correction, grading, skin, HDR and brand look

State as of 23 Dec 2026. Re-check facts marked [reported] or [to verify] online before relying on them.

Marks: [established] = agreed craft or official docs; [research] = studies; [reported, date] = trade or creator reports; [to verify] = test or confirm before use. **[calibrate]** = a number that must be checked on real owner footage before A21 treats it as a hard threshold.

Used in: V1 (metadata, HDR, range), V3 (basic correction), V4 (matching, look, skin), V5 (tags, final measurement); the owner's phone check is part of the Approval 2 review sheet. Claude works from `ffprobe` metadata, still frames, `signalstats` numbers and rendered scope images.

---

## 1. Correction vs grading, and the order

- **Correction** makes the picture right and consistent: exposure, neutral white balance, sensible contrast and saturation, shots that match. **Grading** is the creative look on top [established].
- Why: a look laid on uncorrected, mismatched shots makes the mismatch bigger.
- For business content about 80% of the value is correction. Owners notice "my face looks grey / orange" far more than a cinematic palette. Keep the look light.

**Order of steps** (Van Hurkman; Cullen Kelly's colour-managed version) [established]:

1. Input transform: know what the footage is (SDR Rec.709, HLG, PQ/HDR10, Dolby Vision, Apple or Samsung Log) and bring it to SDR Rec.709. HDR tone-mapping happens here, before anything else.
2. Light denoise on dark phone footage (contrast amplifies noise): `hqdn3d=2:1.5:3:3` (light) or `nlmeans` (slower, better).
3. Exposure and contrast: black point, white point, face level.
4. White balance on a neutral object.
5. Saturation, after balance (saturation exaggerates any cast).
6. Shot matching to the hero shot.
7. The look, one per video, at controlled strength.
8. Secondaries: few, targeted. If many are needed, the primaries are wrong (Kelly).
9. Output: convert, tag as Rec.709, measure, check on a phone.

Mistake: balancing before contrast (balance shifts when contrast changes); saturating before balancing.

---

## 2. Scopes as numbers

Colourists trust scopes because eyes adapt to casts in seconds [established]. For Claude the scopes are the main sense.

### 2.1 Metadata first (commands to test on first use)

```
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,pix_fmt,color_range,color_space,color_transfer,color_primaries,width,height,r_frame_rate:stream_side_data -of json in.mov
```

### 2.2 Whole-clip statistics over time

```
ffmpeg -i in.mp4 -vf "fps=1,signalstats,metadata=print:file=stats.txt" -f null -
```
Per second: YMIN, YLOW (10th percentile), YAVG, YHIGH (90th), YMAX, UAVG, VAVG, SATAVG. Use for clipping (YMAX at the ceiling for many frames), crushing (YLOW near 16), casts (UAVG/VAVG far from 128 on neutral scenes), exposure and colour drift within a take (flicker, auto-exposure jumps). Sample every 2–5 s on long takes, never one frame only.

### 2.3 Levels (8-bit limited range)

Black = code 16, white = 235; `code ≈ 16 + IRE × 2.19` (10 IRE ≈ 38, 50 ≈ 126, 70 ≈ 169, 90 ≈ 213) [established].

| Target | Value |
|---|---|
| Deepest blacks | 0–5 IRE (code 16–27); some true black gives depth; a large area pinned at 0 is crushed |
| Highlights | 90–100 IRE (213–235); speculars may touch 100; **faces never clip** (face patch YMAX below about 225) |
| Face, light wheatish skin | about 55–70 IRE **[calibrate]** |
| Face, medium brown | about 45–60 IRE **[calibrate]** |
| Face, deep brown | about 35–50 IRE **[calibrate]** |

The old "skin at 70 IRE" broadcast rule is outdated and wrong for most Indian faces. The real rule: skin looks like that person's skin in good light, with texture, and the face is the brightest important thing in a talking-head frame or close to it.

### 2.4 Face patch: the skin check

Claude views a frame, picks a rectangle on cheek or forehead (no eyes, beard, glasses glare, shadow or shine), then:
```
ffmpeg -ss 12.0 -i in.mp4 -vf "crop=80:80:540:620,signalstats,metadata=print:file=-" -frames:v 1 -f null -
```
From UAVG (Cb) and VAVG (Cr):
- **Skin hue angle** = `atan2(Cr−128, Cb−128)` in degrees, counter-clockwise from +Cb. This matches the vectorscope layout where the **skin tone line is about 123°**. Target band about **115–135°** **[calibrate]**. Compute this yourself; do not trust `signalstats` HUEMED/HUEAVG, whose angle convention differs [to verify].
- **Skin chroma** = `sqrt((Cb−128)² + (Cr−128)²)`. Keep within about 10–15% of the hero shot for the same person. Very low (under about 8) = grey/ashy risk; very high = orange/red risk **[calibrate]**.
- **Skin luma** = patch YAVG, against the bands above.

Skin of every ethnicity sits near the skin line when lit and balanced well; what differs between people is brightness and saturation, not hue [established, industry consensus; Boris FX notes skin often sits a few degrees clockwise of the line].

### 2.5 Neutral patch

Crop a white wall, paper or grey shirt: Cb and Cr should both be 128 ± about 3. Cb above 128 = bluish; Cr above 128 = reddish; both below = greenish-yellow.

### 2.6 Shot matching by ΔE

Convert face-patch averages to CIELAB and compute ΔE2000. A difference of about 2–3 is near the just-noticeable level [research, Sharma, Wu & Dalal 2005]. Targets: face ΔE **< 3** for adjacent shots, **< 5** for different angles; face luma within about 5 code values of the hero **[calibrate]**.

### 2.7 Scope images Claude can view (commands to test on first use)

Waveform parade in IRE:
```
ffmpeg -ss 12 -i in.mp4 -vf "format=yuv444p,waveform=display=parade:components=7:graticule=green:scale=ire" -frames:v 1 wf.png
```
Vectorscope:
```
ffmpeg -ss 12 -i in.mp4 -vf "format=yuv444p,vectorscope=mode=color3:graticule=color:colorspace=709" -frames:v 1 vs.png
```
FFmpeg's vectorscope has no skin-line overlay; rely on the computed angle, or draw a 123° line onto the PNG with FFmpeg's `drawbox`/`drawtext` tools [to verify method].

A **grading sheet** (frame + waveform + vectorscope stacked with `split`, `scale`, `hstack`/`vstack`), before and after, is both Claude's check and a clear proof image for the owner in V4.

In the RGB parade, a neutral object has R, G and B at the same height; a higher blue trace in the highlights means cool highlights, fixed in `colorbalance` rh/gh/bh.

---

## 3. Indian skin

Skin is a memory colour: viewers know what it should look like and notice errors at once [established, Van Hurkman]. In a founder story the owner's face is the product.

### 3.1 Failure table [established colourist practice; India-specific sources are blog-level]

| Failure | Looks like | Usual cause | Fix |
|---|---|---|---|
| Grey / ashy | Dull, sick; worst on deep brown skin and the shadow side | Over-cooling, teal shadows, cold LED, global desaturation, blue lifted blacks | Warm shadows/mids slightly (`colorbalance` rs +0.02–0.05, bs −0.02–0.04); restore with `vibrance`, not global saturation; keep teal out of skin |
| Orange | Fake tan, "filter" | Uncorrected warm tube/tungsten light plus a saturation boost; teal-orange LUTs; phone beauty mode | Fix white balance on a neutral first; then lower orange/yellow only (`selectivecolor` or `huesaturation` on reds/yellows) |
| Pink / magenta | Sunburnt, "fairness filter" | Overshoot while removing a green tube-light cast; Western-built LUTs | Pull magenta back (`colorbalance` gm/gh slightly +); hue angle not below about 115° |
| Yellow-green / sallow | Ill, jaundiced | Fluorescent or cheap LED green spike, phone auto white balance | A little magenta in mids; check the neutral patch |
| Flat | Face like a sticker | Too little contrast, soft HDR tone-map, lifted grey blacks | Gentle S-curve; keep a true black somewhere |
| Shine / clipped forehead | White patches | Over-exposure, HDR highlights clipped in conversion | Lower highlights with a curve shoulder; tone-map with roll-off; face YMAX below about 225 |
| Lightened | Skin made fairer than reality | Taste, beauty filters | **Never by default** (see 3.2) |

### 3.2 The fairness rule

**Never lighten a person's skin unless the owner explicitly asks.** It is a sensitive cultural issue and changes who the person is. Brighten a face with exposure and light, not by changing complexion. If the owner asks, do only what they asked, say clearly what was changed, and never apply it to staff or customers without their consent.

### 3.3 Expert rules

1. Correct the light, not the skin: balance on a neutral object, then check that skin landed near the line. Skin is never the white-balance reference [established].
2. Prefer primaries to skin keys; key skin only when a look would otherwise break it (Kelly) [established, expert opinion].
3. Keep variation in the face (warmer cheeks, cooler shadows); uniform skin looks plastic.
4. Deep brown skin needs more care in the shadows: do not crush, keep warmth when cooling the rest.
5. Many commercial LUTs are tuned on lighter skin and push Indian skin pink or grey. Test any look on real Indian faces [reported].
6. Phone beauty and smoothing modes change skin before A21 gets it; smoothing cannot be undone. Do not add more.

### 3.4 By video type

- **Founder story:** skin truth first; warm, intimate, slightly softer contrast. Archive photos can be warmed or desaturated to signal the past; the present-day owner stays natural.
- **YouTube long:** comfortable natural skin for 10–20 minutes; consistency across shoot days matters more than style.
- **Reels / Shorts:** faces slightly brighter, a touch more vibrance, still on the line.
- **Business story:** many complexions in one film. Balance on the light and neutrals, then check each person's hue angle; never fix one person by pushing another.

---

## 4. Phone HDR

### 4.1 The problem

Since iPhone 12, iPhones record HDR by default (Dolby Vision 8.4 on HLG, BT.2020, 10-bit HEVC). Many Android flagships record HDR10 or HDR10+ (PQ) when that setting is on [established/reported]. Put into an SDR edit without conversion, it looks washed out, grey and flat, or neon next to SDR posts. Mixing HDR clips with SDR graphics or B-roll makes graphics dim or clips blown out.

### 4.2 Detection (ffprobe)

| Field | Means |
|---|---|
| `color_transfer=arib-std-b67` | HLG (iPhone, some Android) |
| `color_transfer=smpte2084` | PQ / HDR10 / HDR10+ |
| `color_primaries=bt2020` | Wide gamut |
| side data "DOVI configuration record", `dv_profile=8`, `dv_bl_signal_compatibility_id=4` | iPhone Dolby Vision 8.4 |
| `bt709` | SDR. If unknown/unspecified: check `pix_fmt` and look at a frame |

### 4.3 Default: deliver SDR

- Meta keeps HDR uploads and makes an SDR version for non-HDR devices [established, Meta Engineering 2023]; Instagram iOS preserves iPhone Dolby Vision since Nov 2025 [reported]. An **edited** video (several phones, text, B-roll) is far more consistent as SDR Rec.709, and most Indian viewers on mid-range Android get SDR anyway.
- **A21 rule:** detect HDR in V1, tone-map every HDR clip to SDR Rec.709 before editing, deliver SDR. HDR delivery only as a deliberate choice for a single iPhone clip with minimal graphics. This is a safe choice, not a platform rule.
- Never cut HLG/PQ and Rec.709 raw on one timeline: every cut looks like a lighting change.

### 4.4 Conversion (commands to test on first use)

Needs an FFmpeg build with `zscale` (libzimg); check the installed `ffmpeg-full` with `ffmpeg -filters | grep zscale` [to verify].

CPU chain, HLG and PQ: the command (with scaling in the same pass) is in `ffmpeg-cookbook.md` 4.3, its single home. Notes on its settings:
- `npl` starts at 100; if the face comes out dark, test 200 and 400 on a 5 s sample and pick by face luma **[calibrate]**.
- `hable` = filmic, keeps highlight detail, a bit darker (Meta's choice); `mobius` = keeps in-range contrast, often kind to faces; `reinhard` = brighter, flatter.
- `desat` defaults to 2.0; `desat=0` stops highlight desaturation and is usually better for skin.
- After conversion faces are often slightly dark and flat. Expected: follow with normal primary correction.

Quality chain if the build has libplacebo with Vulkan [reported, 2026; to verify]: the filter is in `ffmpeg-cookbook.md` 4.3. It can use Dolby Vision metadata for a better per-scene map. One version was reported to make HDR10 too dark; compare with the zscale result.

Apple's own HDR rendering may not match a plain zscale conversion; accept a natural SDR look and correct it rather than chase the Photos-app look [reported, 2025].

**Verify:** after conversion `ffprobe` must show `bt709` for transfer, primaries and space. If it still shows `smpte2084` or `arib-std-b67`, the clip was not converted or is mislabelled.

### 4.5 Ask owners to turn HDR video off (shoot guide)

- iPhone: Settings → Camera → Record Video → **HDR Video off**. ("Most Compatible" format also forces H.264 SDR but loses some 4K60 options.)
- Samsung: Camera → Settings → Advanced video options → **HDR10+ video off**.
- Other Android: look for "HDR video" or "10-bit video" [menu names vary; to verify per phone].
- Also: lock exposure on the face; avoid mixing tube light and window light on one face.

---

## 5. Matching different phones to a hero shot

Owners send clips from several phones plus WhatsApp forwards. iPhones lean warm-neutral; Samsung brighter and more saturated; many Chinese brands boost saturation and smoothing; WhatsApp re-encodes and may strip tags [established/reported].

Method:
1. Normalise first: HDR → SDR, fix range, one frame rate and resolution.
2. Choose the **hero shot**: the best-looking, most-used angle (usually the main talking head).
3. Match in this order: black level → white level → face level → white balance → saturation → skin hue.
4. Match on something shared: the same face, wall or shirt. Never on the background alone.
5. Adjacent shots must match tightly; shots minutes apart can be "close enough".

How Claude does it: measure face and neutral patches on each clip; compute differences to the hero in Y, Cb, Cr and chroma; correct with `eq`/`colorlevels` (levels), `colorbalance`/`colortemperature` (balance), `eq=saturation`/`vibrance` (chroma); re-measure until face ΔE < 3 and luma within about 5 code values **[calibrate]**.

Advanced [to verify]: a per-clip 3D LUT that maps the clip's colour distribution to the hero's (colour-transfer method, Reinhard et al. 2001), saved as `.cube` and applied with `lut3d` at limited strength, then re-check skin. Paid fallback: Magnific `video_color_transfer` only if FFmpeg matching fails, listed with its cost in the Approval 1 finishing plan and inside `ai_budget_per_video`; it runs only after "Approved: rough cut".

Mistakes: matching saturation before balance; making every phone look like the worst one; expecting detail from a WhatsApp forward (match its colour, accept its softness).

---

## 6. Range and tagging traps

1. **Full vs limited range.** Some Android phones and screen recordings are full range (`yuvj420p` or `color_range=pc`). Read wrongly, blacks crush and whites clip, or blacks turn grey. Fix: `scale=in_range=full:out_range=tv` (or zscale `rin=full:r=tv`) [established].
2. **Untagged output.** Always tag delivery files: `-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv`. Players guess untagged files differently [established].
3. **Mac gamma shift.** QuickTime and some Mac apps show Rec.709 brighter and flatter than phones. An owner reviewing on a MacBook may ask for changes that make the phone version worse. **Final colour approval is always on a phone** [established].
4. **Banding.** Smooth walls and skies band in 8-bit after compression. Work in 10-bit or float inside the chain (`yuv420p10le` intermediate or `gbrpf32le`); avoid strong pushes on flat walls.

---

## 7. Log and LUT basics

### 7.1 Log

- Log records a very flat, grey image to keep highlight and shadow detail; it must be converted with the right technical transform first [established].
- Phones: Apple Log (iPhone 15 Pro and later) [established]; Samsung Log on recent Galaxy flagships [reported, 2025]. The makers publish official log → Rec.709 LUTs; download only from the maker.
- Rules: identify it (metadata, or very grey low-contrast frames); apply the maker's technical LUT at 100%; then normal primaries; never put a creative LUT straight on log.
- For owners, log is usually not recommended (precise exposure, huge files, an extra step). Only for a planned brand film with a skilled shooter.

### 7.2 LUTs

- A 3D LUT (`.cube`, usually 33³ or 65³) maps input colours to output colours. It is global: no masks, no face protection [established].
- Technical LUTs convert spaces; creative LUTs add a look and expect a specific, properly exposed input.
- Apply: `lut3d=file=look.cube:interp=tetrahedral`. Creative looks at 20–50% strength by blending with the original:
```
split[a][b];[b]lut3d=file=look.cube[l];[a][l]blend=all_mode=normal:all_opacity=0.4
```
(both inputs in the same pixel format; syntax to test on first use).
- **Generate a LUT per business** (once, at the setup test video, from the business theme; `one-time-setup.md` step 6): render a Hald identity (`haldclutsrc`), run it through the correction-and-look chain, save it, and apply with `haldclut` (or write a `.cube`). Save it as `look.cube` in that business's MDM Video Studio (`07 Graphics & Assets/LUTs & Looks/look.cube`, its one home, `workflow-tools.md` 4) so every future video uses the same look; copy it into the video's `work/assets/` for each render.

### 7.3 LUT licensing

- Free LUT packs carry very different licences: CC0, CC BY, "commercial use, no redistribution", single project, personal only.
- Using a licensed LUT inside a video is usually fine under commercial use; **bundling LUT files inside the plugin or handing them to clients is redistribution** and needs an explicit clause [established].
- **Rule:** never bundle third-party LUTs. Use maker-published technical LUTs (downloaded by the owner, used not redistributed) and generate creative LUTs per business. A LUT A21 generated may go into the DaVinci handoff for that business's own editor.

**Myths:** "a LUT is a grade" (correction still comes first); "cinematic LUT = cinematic video" (light, framing and story do that); "one LUT for every clip" (only after matching).

---

## 8. FFmpeg colour filters: starting values

Starting points for 8-bit Rec.709 phone footage. Measure before and after every move (commands to test on first use).

| Filter | Use | Starting values |
|---|---|---|
| `eq` | Brightness, contrast, saturation, gamma | contrast 1.02–1.10; brightness ±0.01–0.05; saturation 1.00–1.15 (0.85–0.95 to calm a Samsung/Xiaomi clip); gamma 0.9–1.1 for face mids |
| `curves` | Tone shape | Gentle S: `master='0/0.02 0.25/0.22 0.5/0.5 0.75/0.78 1/0.98'`; avoid `strong_contrast` on faces |
| `colorlevels` | Black and white points | Clean a hazy HDR conversion: raise input black 0.02–0.04 |
| `colorbalance` | Shadows / mids / highlights colour | Casts ±0.02–0.08; skin-friendly mids rm +0.02, bm −0.02; cool highlights only for a look bh +0.02–0.04 |
| `colortemperature` | White balance in Kelvin | ±300–1000 K from 6500, `mix` 0.3–0.7, `pl` 0.5–1. Which direction is warmer: test on a frame and record [to verify] |
| `selectivecolor` | Adjust colour ranges | Orange skin: lower yellow in reds/yellows 0.02–0.06; green tube cast: a little magenta in whites/neutrals |
| `huesaturation` | Hue/saturation on chosen colours | Loud red shirt or backdrop −10 to −30% [to verify exact behaviour] |
| `vibrance` | Saturation that spares saturated colours | intensity 0.1–0.25, kinder to skin than global saturation |
| `colorchannelmixer` | Channel mixing | Rare: a strong single-channel cast |
| `lut3d` / `haldclut` | Apply LUT | Technical 100%; creative 20–50% via blend |
| `zscale` / `tonemap` / `libplacebo` | HDR → SDR | Section 4 |
| `hqdn3d` / `nlmeans` | Denoise before grading | Light, dark clips only |
| `signalstats`, `waveform`, `vectorscope` | Measure | Section 2 |

Chain order inside one filter graph: tone-map/range → denoise → levels/curves → balance → saturation/vibrance → selective fixes → look LUT (blended) → format and tags.

---

## 9. Brand look from the brand kit, without hurting skin

A brand's colour lives mostly in wardrobe, backdrop, props and graphics, and only lightly in the grade. A grade that pushes everything to the brand colour pushes skin too [established].

1. Read the brand kit in Business HQ: primary and secondary colours, mood (warm/traditional, clean/clinical, premium/dark, bright/energetic).
2. Turn mood into tone first: contrast (soft or crisp), black level (deep or slightly matte), saturation (restrained or vivid), white temperature (warm or neutral-cool).
3. Turn brand colour into a small nudge: teal/blue brand → slightly cooler shadows; saffron/gold brand → slightly warmer highlights. `colorbalance` ±0.02–0.04.
4. Protect skin: re-measure the face after the look. Skin hue may move no more than about 3–5°, chroma no more than about 10–15% **[calibrate]**. If more, lower the strength or restore reds/yellows with `selectivecolor`/`huesaturation`.
5. Save the look as the business's LUT, `<studio_path>/07 Graphics & Assets/LUTs & Looks/look.cube` (section 7.2), built once at the setup test video from the business theme, and note its strength and source chain in the HQ kit's `settings.md`. Per video it is reused; a changed look is named in the Approval 1 finishing plan.
6. Composite graphics **after** the grade with exact brand hex values, so the logo colour stays true.

By type: Reels and YouTube series need the strongest consistency (the feed is a wall of videos); brand films may carry a slightly stronger look; founder stories lean natural-warm whatever the brand colour.

---

## 10. Current vs dated looks (Dec 2026)

Trend reports are blog and colourist commentary, not data [reported, 2025–2026]. In V1 Trend Pulse, sample frames from 10–20 current Reels by Indian businesses in the owner's niche rather than trusting a global trend.

**Current and natural for SME content:** clean whites; true but not crushed blacks; skin on the line with healthy saturation; mild warmth; soft highlight roll-off; calmer background saturation so the face stands out; a small nudge toward the brand. "Film feel" comes from soft roll-off and gentle contrast, not heavy LUTs.

**Dated, avoid by default:**
- strong teal-orange on talking heads (Indian skin goes orange, shadows grey-blue);
- crushed blacks (detail vanishes in daylight; compression blocks shadows);
- heavy matte with no true black (looks like an HDR mistake);
- over-saturated "filter" colour and heavy vignettes;
- bleach-bypass or gritty desaturated looks for owners (cold, unfriendly);
- heavy grain overlays on Reels (turns to mush after compression).

---

## 11. Phone viewing in daylight

Viewers watch on small, bright, auto-brightness screens, often outdoors or under tube lights, many on budget LCD phones, after heavy compression [established].

1. Faces slightly brighter than a cinema grade (upper half of the skin bands).
2. Moderate contrast; nothing important below about 10 IRE.
3. Neither crushed nor grey blacks; keep a small true black.
4. Large flat areas (walls, sky) not highly saturated: they band and block.
5. Separate the face by brightness, not only colour, so it still stands out on a cheap screen.
6. White text on bright footage needs a shadow or box. On HDR iPhones, SDR white text can look grey next to HDR video: one more reason to deliver SDR.
7. By type: Reels brightest and cleanest, first frame readable at once; YouTube long slightly gentler and checked for over-saturated skin on a TV; founder story and brand film a little more cinematic, still phone-safe.

**Owner's phone check (part of the Approval 2 review sheet).** Claude cannot see the result on a real phone. The owner watches the finished review copy (or a 10 s sample) on their phone (ideally also a mid-range Android) at 50% and 100% brightness, indoors and in daylight, and answers:
1. Does the face look natural, like the person?
2. Is anything too dark?
3. Is anything too orange, pink or grey?

---

## 12. What Claude can and cannot judge

- **Can:** detect HDR and range problems; measure exposure, clipping, casts, skin hue and chroma, shot differences; make before/after sheets; build per-business LUTs.
- **Needs a human:** the look on a real phone, taste ("too warm for our brand?"), some flicker. Ask owners with stills, never with scopes.

**Human-editor handoff:** the DaVinci Resolve timeline can carry the business LUT and notes. For the clip pack (VN, InShot, Edits), write correction as plain steps plus target stills, because those apps' sliders do not map to FFmpeg values.

---

## 13. Calibration to do on real footage

1. Face luma bands and skin chroma limits: collect 20–30 owner-approved stills of Indian faces (light to deep), measure them, set A21's thresholds from that data.
2. Skin hue band 115–135° and the 3–5° look limit: confirm on the same set.
3. `npl` for iPhone HLG (100 / 200 / 400), chosen by face luma.
4. ΔE targets (< 3 adjacent, < 5 other angles) against what owners actually notice.
5. `colortemperature` direction and `huesaturation` behaviour on a test frame; record results here.
6. Whether the installed FFmpeg has `zscale` and `libplacebo`, and whether libplacebo output is too dark.

---

## 14. Checklist

**V1 ingest:** `ffprobe` every clip; flag HDR, DOVI, full range, log; tone-map HDR to SDR (verify bt709 tags); fix range; unify frame rate; shoot guide says HDR off.
**V3 rough cut:** basic primaries so the owner reviews story, not colour problems.
**V4 fine cut:** per-second `signalstats`; hero shot; face and neutral patches; correct in order; match (ΔE, luma); look at 20–50%; skin re-check; no lightening; grading sheet for the owner.
**V5 delivery:** graphics after the grade with brand hex; output yuv420p tagged bt709/bt709/bt709/tv; re-measure the final file (compression shifts saturation); owner's phone check answered on the Approval 2 review sheet.

---

## Sources

1. Alexis Van Hurkman, *Color Correction Handbook*, 2nd ed. (Peachpit) — https://www.pearson.com/en-us/subject-catalog/p/Van-Hurkman-Color-Correction-Handbook-Professional-Techniques-for-Video-and-Cinema-2nd-Edition/P200000000661/9780321929662
2. Cullen Kelly, colourist articles and *The Grade School* — https://mixinglight.com/author/cullen-kelly
3. Mixing Light, Skin Tone Essentials — https://mixinglight.com/color-tutorial/skin-tone-essentials
4. FFmpeg filters documentation — https://ffmpeg.org/ffmpeg-filters.html
5. Meta Engineering, HDR video on Reels (2023) — https://engineering.fb.com/2023/07/17/video-engineering/hdr-video-reels-meta/
6. Meta Engineering, Dolby Vision on Instagram iOS (Nov 2025) — https://engineering.fb.com/2025/11/17/ios/enhancing-hdr-on-instagram-for-ios-with-dolby-vision/
7. Kdenlive docs, vectorscope I and Q lines — https://docs.kdenlive.org/en/tips_and_tricks/scopes/vectorscope_i_and_q_lines.html
8. Adobe, correct skin tones in Premiere Pro — https://helpx.adobe.com/lt/premiere-pro/how-to/correct-skin-tones.html
9. dev.to, FFmpeg HDR to SDR tone mapping (2026) — https://dev.to/masonwritescode/ffmpeg-hdr-to-sdr-tone-mapping-that-doesnt-look-washed-out-2026-24ie
10. The Post Village, mistakes grading dark skin tones — https://thepostvillage.squarespace.com/blog/common-mistakes-beginners-make-when-grading-dark-skin-tones-davinci-resolve-18-tutorial
11. Sharma, Wu & Dalal (2005), "The CIEDE2000 color-difference formula", *Color Research & Application*
12. Uppbeat, free LUTs for client work: licences compared — https://uppbeat.io/blog/motion-graphics/free-luts-and-motion-graphics-sites-for-client-work-6-options-compared
