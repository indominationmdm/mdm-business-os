# Quality checks (QC) before every review copy and the final export

State as of 23 Dec 2026. Re-check facts marked [reported] or [to verify] online before relying on them.

Claude cannot watch or hear the video, so QC works from the edit list (EDL), the transcript of its own render, extracted frames, `ffprobe` and FFmpeg measurements; the owner's phone checks (section 9) cover the rest. Commands: `ffmpeg-cookbook.md`. Targets: the reference files and the playbook for the type. [calibrate] = starting value to confirm on real footage.

## How to run it

1. **When.** Lines marked **V3** run before the rough-cut copy sent at Approval 1 (story, plus 5.1 spelling, 5.6 safe zones and 3.8 sync when the rough cut has captions). Lines marked V4 run on the finished copy sent at Approval 2; V5 lines on every exported final, after compression.
2. **On what.** The rendered file being sent, not the edit list alone.
3. **Record.** `review/qc-v<nn>.md` per version: line, measured value, pass or fail, fix. No version goes out with an open fail, unless the owner knowingly accepted it (their words recorded in `video-status.md`).
4. **Re-run** a group after any fix in it; re-run sound if the timeline changed.
5. **Tell the owner** only what matters, in plain words, with the timecode.
6. **Edit critic** (section 10): after each review-copy render, a separate review pass checks the render against the plan (A21's own on autopilot; approved in plan mode) and this file, at most 3 fix passes.
7. **Rules first:** before QC at V3 and V4, read the "Rules" section of the kit's `lessons.md` (`workflow-tools.md` 3.6). A fail that breaks a written rule is fixed first.
8. **Stop / Stay / Act** (`attention-emotion.md` 4): the three plain tests the owner understands are lines in this file: mute by 2 s (5.15), pause (2.14), act (1.14). At one-time setup they also ran on the owner's last 3 to 5 reels (`one-time-setup.md` step 5.4).

---

## 1. Story and meaning

| # | Check | How Claude checks | Pass rule | When |
|---|---|---|---|---|
| 1.1 | Order as approved | EDL order and render transcript vs the paper edit in `edit-plan-V<n>.md`, the plan (A21's own on autopilot; approved in plan mode) | Same order, or each change traced to a numbered review note | V3, V4, V5 |
| 1.2 | Joined sentences confirmed | Every sentence built from 2+ clips (one sentence spanning separate source ranges) vs the flagged-joins list | V3: every join is listed for the owner at Approval 1 with its original words; from V4: every join confirmed ("Approved: rough cut" or a numbered note; plan mode: the approved plan); none changes meaning (no dropped "not", condition or qualifier) | V3, V4, V5 |
| 1.3 | Claims confirmed | Every number, price, name, date, place, award and superlative in the transcript and on screen vs the confirm-with-owner list and `[Verified]` facts in `products.md`, `proof.md`, `brand-building.md` | All confirmed: at V3 the list goes to the owner with the rough cut at Approval 1; nothing unconfirmed reaches V5 | V3, V4, V5 |
| 1.4 | Hook paid off | Hook promise (and any A10 title or thumbnail promise) and payoff line, with timestamps | Payoff present; Reels in the final 20%; long video's promise confirmed within 5 to 10 s | V3, V4, V5 |
| 1.5 | Beat positions | Beat times vs the playbook grid | Inciting moment by about 20%; midpoint present; payoff where the playbook puts it | V3, V4 |
| 1.6 | No "and then" runs | Each bite-to-bite link labelled but, therefore or and then (`story-for-edit.md` 3.2) | No run of 2+ "and then"; no 3 same-charge bites in a row | V3, V4 |
| 1.7 | Radio edit, opening question | Transcript alone, in order; first-10% question vs last 10% | Makes sense with no picture; the ending answers it | V3, V4 |
| 1.8 | Next step | Last line and end card vs `sales-process.md` | One right next step, said (V3) and shown (V4, V5) | V3, V4, V5 |
| 1.9 | Length | `ffprobe` duration vs the plan | In range; Reel ≤ 179 s (a safety margin under the 3-minute limit in `platforms-now.md`); Short ≤ 179 s | V3, V4, V5 |
| 1.10 | No fakes, no false urgency | Urgency and scarcity words; stock or AI shots that could pass as real | Urgency confirmed true; no AI or stock shown as the business's real people, place or results | V3, V4, V5 |
| 1.11 | Health and other regulated businesses | The regulated-claims checker run again on the **final** transcript and every on-screen text (not only the plan) | No result, cure or guarantee claims; for physiotherapy, ASCI healthcare rules and the NCAHP Act 2021 respected (no claim beyond the profession's scope); no patient shown without written consent in `proof.md` | V3, V4, **V5** |
| 1.12 | No stalled stretch | P/N tag on the render's transcript (`editing-craft.md` 5.5) | No run without new information over about 20 to 30 s (YouTube long), 5 s (Reels, Shorts), 30 s (founder and business stories; planned emotion holds and the stillness bite excluded), unless kept on purpose with a reason in the plan [calibrate] | V3, V4 |
| 1.13 | Word-level match | The render's own local transcript diffed word by word against the paper edit in the plan (A21's own on autopilot; approved in plan mode), both normalised the same way (`ffmpeg-cookbook.md` 5.10.1) | No dropped, doubled or extra word, and no clipped first or last word of a line, unless the plan or a numbered review note explains it. A word Whisper only misheard (checked on the waveform and frames) is noted, not failed. Every other difference is fixed, re-rendered and re-checked before the copy is called done | V3, V4 |
| 1.14 | Act test | The last 15 s of the transcript and on-screen text; the end card | One ask only. On Reels and Shorts nothing comes after the ask except the planned end hold or end card. Two or more different asks fail | V3, V4, V5 |
| 1.15 | Industry rules line | Everything on screen and in the transcript vs the business's row in `industry-playbooks.md` | Everything the row requires is on screen where required (for example the RERA number, the mutual fund warning); nothing it forbids appears | V4, V5 |

## 2. Picture

| # | Check | How Claude checks | Pass rule | When |
|---|---|---|---|---|
| 2.1 | Cut reasons | Reason code on each EDL cut (`filler`, `gap`, `new-idea`, `emphasis`, `show`, `beat`, `emotion`, `cover`) | No cut without one | V4, V5 |
| 2.2 | Blinks, mouth shapes | 3 frames either side of each cut | Eyes open, mouth not mid-shape at the cut; else move it 2 to 6 frames | V4, V5 |
| 2.3 | Unintended jump cuts | Face box height ratio, same speaker, same angle | Outside 0.9 to 1.15, covered, or a deliberate jump cut the playbook allows (never at founder-story peaks) | V4, V5 |
| 2.4 | Punch-ins | Scale from the EDL; full-size frame for focus | At least 1.2x; from 1080p at most about 1.25x; from 4K up to about 2x; eyes at the same height | V4, V5 |
| 2.5 | 180-degree rule | Two-person and process scenes: facing and movement direction either side of cuts | Kept, or crossed by a shown move, head-on shot or cutaway; no mirrored shots with text or logos | V4, V5 |
| 2.6 | 30-degree rule | As 2.3, for B-roll or second angles of one subject | At least about 30° or one clear size step | V4, V5 |
| 2.7 | Eye trace | Subject position, last frame of A vs first of B | Jump under about one third of frame width, unless deliberate | V4 |
| 2.8 | Stale shots, zooms, ramps | Silence data, frame difference, EDL | No shot runs about 1 s past its last word or motion (except planned holds); no clip across a zoom; no speed ramp over speech | V4 |
| 2.9 | Black or frozen frames | `blackdetect=d=0.1:pix_th=0.10`, `freezedetect=n=-60dB:d=1` | None except planned fades and holds in the EDL, and the approved black-and-silence beat (`sound.md` 7.1) | V4, V5 |
| 2.10 | Reframing | Frames every 2 s and at each crop change, with the safe-box overlay | Face never cut off; eyes near the upper third; no main shot cropped from 1080p horizontal | V4, V5 |
| 2.11 | Watermarks | One frame per second, all four corners | No app, stock-site or competitor watermark or logo | V4, V5 |
| 2.12 | Burned timecode | Frames at start, middle, end | Present on review copies; **absent on finals**, which are rendered from the EDL, never from a review copy | V3, V4, V5 |
| 2.13 | Variety audit | Contact sheet at one frame every 2 s plus short-term loudness per window (`attention-emotion.md` 10.1) | No run of the same shot size and angle longer than about 20 s (YouTube long), 6 s (Reels), 40 s (founder story) (planned emotion holds, planned proof holds and the stillness bite excluded); no flat stretch in the mix (10.1: only together with a picture flag or a P/N stall) without a planned reason; each flag fixed with a size change, B-roll, graphic, music or tone change, never a random effect [calibrate] | V3, V4 |
| 2.14 | Pause test (One Job Rule) | Each frame of the variety-audit sheet, and every B-roll shot, graphic, document and inserted picture in the EDL, vs its job tag (`filmmaking-broll.md` 3: `proof`, `feeling`, `contrast`, `stay-on-face`, `cover`) | Every picture has one job tag; a picture with no job is cut, or tagged with a reason; every `proof` picture is real footage or a real asset of this business | V3, V4 |
| 2.15 | Benchmark side by side | The review copy's first 10 s and one middle stretch beside the kit's benchmark reel (`benchmark.md`), at the same height (`ffmpeg-cookbook.md` 5.10.2) | Each clear gap (hook clarity, pace, caption reading, sound, colour) noted with a fix or a reason. The benchmark is a yardstick, never a template to copy | V4 |

## 3. Sound

| # | Check | How Claude checks | Pass rule | When |
|---|---|---|---|---|
| 3.1 | Integrated loudness | `ebur128=peak=true` on the mix and the export | Reels/Shorts −14 to −12 LUFS; YouTube long and founder story −14 to −16; business story −14; ±1 LU of the chosen target | V4, V5 |
| 3.2 | True peak | Same | Target ≤ −1.5 dBTP; **fail above −1.0** | V4, V5 |
| 3.3 | Loudness range | Same | YouTube long 5 to 9 LU; founder story up to about 10 | V4, V5 |
| 3.4 | Dialogue steady | `framelog=info` short-term values in speech | Within about ±2 LU; no music intro louder than the voice after it | V4, V5 |
| 3.5 | Noise floor | `silencedetect` pauses, `astats` on them | Target −55 to −60 dBFS; fail above −50 | V4, V5 |
| 3.6 | Clipping | `astats` samples at peak, flat factor; waveform | No runs at 0 dBFS, no flat tops | V4, V5 |
| 3.7 | Over-cleaning, hum | `afftdn ... om=noise` during speech; spectrogram | Removed signal holds no speech; energy above 3 to 4 kHz present; no lines at 50/100/150 Hz | V4, V5 |
| 3.8 | Sync | Stream durations; a hard "p" or "b" frame vs its audio peak at start, middle, end of the longest clip | Durations within one frame; no visible offset. Checked at start, middle and end of **every** new render, not only the first; after a cut inside the timeline (a removed pause) also 2 s after the cut; picture and sound cut together in one command | V3, V4, V5 |
| 3.9 | Joins | 10 to 20 ms fades on every audio cut (EDL); peaks at joins; `astats` in gaps | No clicks; no digital silence (room tone under gaps), except under the approved black-and-silence beat, whose silence span matches its black span (`silencedetect` vs `blackdetect`) | V4, V5 |
| 3.10 | Ducking | Music vs voice short-term loudness; swell times vs emotional lines | Music 15 to 20 LU below voice (founder emotional passages 10 to 12); no lyrics under speech; no pumping; swells after the line | V4, V5 |
| 3.11 | Music ending | Last 5 s: waveform, the track's ending | Real ending on the last frame; a 2 to 4 s fade only if none exists, never over a word | V4, V5 |
| 3.12 | SFX | SFX times vs event frames and speech | On the event frame (one early is fine); below speech; not on every cut or word | V4 |
| 3.13 | Format, mono | `ffprobe`; `pan=mono`; `aphasemeter` | AAC-LC 48 kHz stereo, 256 to 320k (YouTube long 384k); fold-down loses under 3 dB | V5 |
| 3.14 | Cut edges on word boundaries | Every EDL edge vs the word timings and its gap grade (`editing-craft.md` 6.2.1); waveform at "check" edges | No edge inside a word; no edge in a gap under 150 ms without a written reason; every 150 to 400 ms edge has its waveform and frame-pair check noted; pads at least about 40 to 80 ms | V3, V4, V5 |

## 4. Colour

| # | Check | How Claude checks | Pass rule | When |
|---|---|---|---|---|
| 4.1 | HDR converted | `ffprobe` on every source used and the export | No `arib-std-b67`, `smpte2084` or bt2020 anywhere | V3, V4, V5 |
| 4.2 | Range and tags | Full-range sources (`yuvj420p`, `pc`) converted; export tags | bt709 primaries, transfer, space and `-color_range tv` | V5 |
| 4.3 | Basic correction | `signalstats` per second | No cast or exposure jump that distracts in review 1 | V3 |
| 4.4 | Skin hue | Face patch per person per scene, `atan2(Cr−128, Cb−128)` (`color.md` 2.4) | About 115 to 135° [calibrate]; never below about 115° | V4, V5 |
| 4.5 | Skin chroma, level | Same patch | Chroma within 10 to 15% of the hero shot; luma in that person's band [calibrate]; YMAX under about 225 | V4, V5 |
| 4.6 | Matching, neutrals | Face ΔE2000 and luma vs hero; white or grey patch | ΔE under 3 adjacent, under 5 across angles; luma within 5 code values [calibrate]; neutral Cb, Cr 128 ± 3 | V4, V5 |
| 4.7 | Look strength | Skin before and after the look | Hue moves ≤ 3 to 5°, chroma ≤ 10 to 15% | V4 |
| 4.8 | No lightening | Skin luma and chroma vs the corrected pass | No complexion change unless the owner asked for their own face (recorded in `video-status.md`) | V4, V5 |
| 4.9 | Blacks, banding | Waveform; full-size frames of walls and sky | Some true black; nothing important below about 10 IRE; no banding | V4, V5 |
| 4.10 | After compression | 4.4 and 4.5 on the export | Still passing | V5 |

## 5. Captions and graphics

| # | Check | How Claude checks | Pass rule | When |
|---|---|---|---|---|
| 5.1 | Spelling | Every caption and graphic vs glossary, spelling sheet, confirm list, caption proof | Names, products, prices and numbers exactly as approved | V4, V5 |
| 5.2 | Devanagari shaping | Conjunct line `क्षत्रिय श्रद्धा कि र्क ज्ञान हिंदी` once per machine and font; render log; frames at caption changes | Matras attached, i-matra before its consonant, reph on top, conjuncts joined; **any "font not found" warning fails** | V4, V5 |
| 5.3 | Reading speed | Characters per second per event | English and Roman Hinglish ≤ 17 cps; Devanagari ≤ 22 | V4 |
| 5.4 | Timing | ASS event times vs word timestamps | Each event ≥ 0.3 s; no overlap; within 2 frames of speech | V4, V5 |
| 5.5 | Line breaks | ASS text and word timings | At real pauses first (no caption spans a pause over about 0.3 s), then on meaning; ≤ 42 characters, ≤ 2 lines; words per screen per playbook; one script | V4 |
| 5.6 | Safe zones | Every `\pos`, margin and overlay x/y vs the box; overlay frames | 9:16 inside x 65 to 888, y 288 to 1248 (organic captions down to about y 1500, right 192 px clear); 16:9 inside 90% title-safe; YouTube end-screen areas clear in the last 20 s | V4, V5 |
| 5.7 | Legibility | Frames at 360 and 270 px wide; brightest shots | Readable; contrast about 4.5:1; never over mouth or eyes | V4, V5 |
| 5.8 | Brand | Fonts, sampled hex, logo ratio | At most two families; exact logo colour, not stretched; graphics after the grade; every colour and font on screen is from the business theme (`graphics-kit.md` 1). A colour outside the theme is removed (there is no approval route; a new colour needs an A12 brand-kit update) | V4, V5 |
| 5.9 | Motion | About 10 frames across each entry and exit (`motion-captions.md` 1.1) | Moves of about 10 frames; ease-out to land, ease-in to leave, no jump; nothing grows from zero size; no reading while moving; on Reels and Shorts a final hold after the ask of about 0.6 to 1.4 s, text cards keeping their reading time (`motion-captions.md` 6) [calibrate] | V4 |
| 5.10 | Names on screen | Lower thirds vs consent list | Every customer or staff name consented | V4, V5 |
| 5.11 | Claude's mute read | On-screen text only, in order | Carries the message and the next step | V4 |
| 5.12 | SRT | SRT vs burned captions and final timing | Next to each final; same words and times | V5 |
| 5.13 | Script words, spoken differences | Caption words vs the approved script (A3, A10, A18 or the founder story) and the render transcript (`motion-captions.md` 9.1) | Names, brand terms and spellings from the script; timings from Whisper; every line said differently on camera is listed, captioned as said, and shown to the owner | V4, V5 |
| 5.14 | Glyph coverage | Every character in the caption and graphics text vs the chosen fonts (`fc-query` or `fc-list`, `motion-captions.md` 9.1) | Every character covered (Devanagari letters, matras and virama, ₹, emoji if used); no fallback font in the render log | V4, V5 |
| 5.15 | Mute test by 2 s | Frames at 0, 1 and 2 s, on-screen text and picture only | Reels, Shorts and social cuts: the promise is readable with no sound by 2 s. The whole-video mute read stays 5.11 and 9.1 | V4, V5 |
| 5.16 | No unplanned screen furniture | One frame per second, all corners and edges | No corner labels, counters, timecodes, progress bars or fixed side boxes unless the plan lists them. The list-Reel "2/3" counter is planned signposting (`motion-captions.md` 6); the review-copy timecode is absent on finals (2.12) | V4, V5 |
| 5.17 | Graphics Kit rules | Frame sheet plus zoomed frames of small graphic details (rings, labels), not only the frame sheet | The rules in `graphics-kit.md` 3: nothing above 170 px; no card empty for more than 0.5 s; no caption repeating a heading on screen | V4 |
| 5.18 | Graphics draw the words | The V2 graphics list, frames at the start, middle and end of every graphic scene and join, and two frames 12 apart mid-scene (`motion-captions.md` 1.3) | Every graphic draws its phrase (the sound-off test) or is cut. Every join has its written reason, with no repeated wipe twice in a row. No held scene stands still. No 2 to 4 stray frames of a neighbouring shot at a cut. Nothing on screen is invented | V4 |

## 6. Technical

| # | Check | How Claude checks | Pass rule | When |
|---|---|---|---|---|
| 6.1 | Resolution | `ffprobe` | 1080×1920 or 1920×1080 (higher allowed for YouTube); review copies 720p or 540×960 | V3, V4, V5 |
| 6.2 | Constant frame rate | `r_frame_rate` = `avg_frame_rate`; `vfrdet` | Constant at the source's rate; never 25 converted to 30 | V3, V4, V5 |
| 6.3 | Codec, bitrate | `ffprobe` | H.264 High, yuv420p, faststart (HEVC only if chosen, `hvc1`); YouTube ≥ 8 Mbps 1080p30, 12 at 1080p60, 35 to 45 at 4K; Reels CRF 17 to 19, maxrate 15M | V5 |
| 6.4 | Review copy size | File size | Sent as a WhatsApp **document** or Drive link, never a normal WhatsApp video; document size limit [to verify]; Drive link when large | V3, V4 |
| 6.5 | File names | vs `workflow-tools.md` 3.4 (`<video-id>_review_v<nn>_TC.mp4`, `<video-id>_<platform>_V<n>.mp4`) | New version number; nothing called final before "Approved: final <video-id>"; no spaces or Devanagari; edit list beside it | V3, V4, V5 |
| 6.6 | Deliverable set | Exports vs the `versions` line in `settings.md` (`versions-and-formats.md`); durations | Every listed file and nothing unlisted: by default the master and its cover (plus SRT, frame options and chapter list for A10); ad ratios A18 asked for; an ad variant, WhatsApp Status cut, hook variants, Trial Reels or cut-downs only when settings or the owner ask; product-page videos within the size limit A16 or A1 gave; each within its platform limit | V5 |
| 6.7 | Cover | Cover file vs `versions-and-formats.md` 6 (the single home for cover rules) | A21 picked the cover; the 2 alternatives were shown at Approval 2 and any swap the owner made is used. A Reel without a cover is not delivered | V5 |
| 6.8 | Each version on its own | Technical and caption lines run on every version in its own ratio | Every version passes 5.6, 5.7, 6.1 to 6.3 in its own ratio | V5 |

## 7. Licences and consent

| # | Check | How Claude checks | Pass rule | When |
|---|---|---|---|---|
| 7.1 | `licences.csv` complete | Every track, SFX, stock clip, font and AI shot in the EDL vs the rows | One row each, columns `item,type,source,url,licence_or_plan,ai_tool_model,date,where_used` (licence or plan with its ID; `ai_tool_model` filled for AI rows). **No row, no delivery** | V4, V5 |
| 7.2 | Use allowed | Each where_used vs its licence | Epidemic plan name as recorded in the kit's `settings.md` (its single home); Creator = own channels only, no ad variant, no boosting, no client businesses; ads and client work only on Pro (or a plan confirmed to cover them) [checked 23 Dec 2026, epidemicsound.com/our-plans]; Meta in-app audio only from the Meta Sound Collection, added by the owner inside the Instagram app, never burned in; Meta Sound Collection on Meta only; YouTube Audio Library on YouTube only; no Pixabay items with logos; no film or label songs | V5 |
| 7.3 | Channels registered | Destination channels vs the channels recorded at setup in `settings.md` | Every destination channel is on the list (registered with the music library at setup); a new channel is a hard stop until it is registered | V5 |
| 7.4 | Consent | Each identifiable face, voice, name vs the consent lines in `05 Founder & Trust/proof.md` ("Consent: video, <written/verbal>, <uses: organic/ads/website>, <date>, signed form kept at <owner's place>") | Recorded, and its uses cover where this file goes (organic, ads, website); patients and children with written consent (a child's from a parent). A person without consent who moves in the shot: drop or crop the shot; tracked blur goes to the human editor (Resolve); such footage is never uploaded to any online tool | V3, V4, V5 |
| 7.5 | Private data | Frames of screens, invoices, phones, chats, and every document or archive shot (`filmmaking-broll.md` 4.4) | No customer names, phone or account numbers, addresses, patient data or other personal data readable at full size; blur is on the still before any motion | V4, V5 |
| 7.6 | AI label | AI shots, voice or face; C2PA or AI tags in AI-tool files (`exiftool`, `ffprobe`) | "Declare AI use: yes or no, because..." in the hand-off checklist; recreations labelled on screen | V5 |
| 7.7 | Originality | Clip log | No other creator's or competitor's clips | V4, V5 |
| 7.8 | No location or device metadata | `ffprobe -v error -show_entries format_tags -of json <file>` (or `exiftool -G -a <file>`) on the review copy, export, `_WA` cut and clip-pack files | No `location`, `com.apple.quicktime.location` (any `.ISO6709` or similar key), make or model tag; every command carried `-map_metadata -1 -map_chapters -1` (cookbook 6, 7.1, 7.4) | V3, V4, V5 |

## 8. Gate before sending

- **V3 copy (Approval 1):** all V3 lines pass (story, plus sync, HDR, basic colour, format, review-copy size and name, consent, no location metadata).
- **V4 copy (Approval 2):** all V4 lines pass; the owner gets the review sheet, the 2 alternative covers and the phone checks.
- **V5 finals:** all V5 lines pass on every file; phone checks answered; "Approved: final" recorded.
- **Every review copy:** the edit-critic list (section 10) is closed, or its open items are told to the owner with the review copy; the "Decisions I took without asking" list goes with it (`workflow-tools.md` 3.3).

## 9. The owner's phone checks (on the Approval 2 copy only)

The owner (or their editor) does these once, on their own phone, on the finished copy sent at Approval 2, and answers in the same message as their round 2 notes, in their language. Any problem comes back with a timecode and is fixed before V5.

| # | Check | How the owner does it | Pass |
|---|---|---|---|
| 9.1 | Mute test | Watch once with sound off | Message and next step clear from text and pictures alone |
| 9.2 | Small-screen test | Arm's length, normal brightness; also as a forwarded WhatsApp file | All text readable, faces clear, nothing under the app buttons |
| 9.3 | Speaker listen | Phone speaker, medium volume, normal room | Every word clear; music never too loud; no click, echo or robotic sound |
| 9.4 | Earphone listen | Ordinary earphones | Same answers; no hiss or hum the speaker hid |
| 9.5 | Colour | 50% and 100% brightness, indoors and daylight (ideally also a mid-range Android) | Faces natural; nothing too dark, orange, pink or grey. Never approved on a MacBook screen |
| 9.6 | Words and numbers | Read every name, price and number on screen | All correct |

## 10. The edit-critic pass (after each review-copy render, V3 and V4)

The checker sub-agent checks claims, consent and policy. The edit critic is a **second, separate** check of the cut itself, so Claude does not mark its own work. Method from the open-source video-use skill, in our words.

1. **Who:** a sub-agent with fresh context, or, where sub-agents are not available, a separate review pass that starts by re-reading only the inputs below, not Claude's own reasoning about the cut.
2. **Inputs** (`ffmpeg-cookbook.md` 5.10): `edit-plan-V<n>.md`, the plan (A21's own on autopilot; approved in plan mode), (breakdown, picks, joins), the render's own transcript, the edit list with gap grades, frames at every cut ±1.5 s and the first and last 2 s, the loudness numbers, the variety-audit sheets, and this file's lines for the round (V3 or V4).
3. **What it returns:** a list of issues, ranked by how much each hurts the goal, each with a **timecode**, what is wrong, which plan line or QC line it breaks, and the suggested fix. It also asks of every stretch: does every second earn its place? And: is any stretch **visually empty**, more than about 3 s of plain-background graphics or bare text cards with nothing to look at? Each such stretch gets a fix: a real asset or B-roll first, else a licensed `feeling` or `contrast` insert (AI only inside the approved budget). Saved as `review/critic-v<nn>.md`.
4. **Fix loop:** Claude fixes, re-renders and re-runs the critic **at most 3 times**. After the third pass, the remaining items go to the owner in plain words with timecodes, with the review copy; nothing is hidden.
5. **Timeline strip** (`ffmpeg-cookbook.md` 5.10) only for an item the critic marks unclear; never for the whole video.
6. The critic judges against the plan (A21's own on autopilot; approved in plan mode), not its own taste; a change of story is a note for the owner, not a fix.
7. **Seen twice, written once:** an issue the critic finds in two versions, or in two videos, becomes a dated rule in the "Rules" section of the kit's `lessons.md` (`workflow-tools.md` 3.6). The same mistake twice in one sitting means stop, write the rule, then continue (in a fresh chat if the sitting is long).

## Sources
1. FFmpeg filters documentation (ebur128, loudnorm, blackdetect, freezedetect, signalstats, silencedetect) — https://ffmpeg.org/ffmpeg-filters.html
2. EBU R128 loudness recommendation — https://tech.ebu.ch/publications/r128
3. YouTube Help, recommended upload encoding settings — https://support.google.com/youtube/answer/1722171
4. Instagram Help, Reels resolution and size — https://help.instagram.com/1038071743007909
5. Netflix, Hindi Timed Text Style Guide — https://partnerhelp.netflixstudios.com/hc/en-us/articles/115003196707
6. Netflix Backlot, Title Safe and Safe Action — https://backlothelp.netflix.com/hc/en-us/articles/4406208331923
7. Google Ads Help, vertical video safe zone — https://support.google.com/google-ads/answer/9128498
8. Aegisub, ASS override tags — https://aegisub.org/docs/latest/ass_tags/
9. Sharma, Wu and Dalal (2005), "The CIEDE2000 color-difference formula", *Color Research & Application*
10. Walter Murch, *In the Blink of an Eye*, 2nd ed. (2001); Edward Dmytryk, *On Film Editing* (1984)
11. YouTube Help, disclosing altered or synthetic content — https://support.google.com/youtube/answer/14328491
12. Epidemic Sound, which plan is right for you — https://www.epidemicsound.com/how-it-works/which-plan-is-right-for-you/
