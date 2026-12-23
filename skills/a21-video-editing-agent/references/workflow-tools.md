# Workflow, folders, handoff and tools

State as of 23 Dec 2026. Re-check facts marked [reported] or [to verify] online before relying on them.

How A21 runs a video like a professional post-production house, where files live, how a human editor takes over, and which tools to use, buy or avoid. FFmpeg commands are in `ffmpeg-cookbook.md`.

Marks: [established] = agreed craft or official docs · [research] = study · [reported, date] = trade article, vendor or creator data · [to verify] = not confirmed.

---

## 1. Why gated stages [established]

Film and agency post (Hollyn's *Film Editing Room Handbook*, the Frame.io Workflow Guide) runs in fixed stages. Each ends in a sign-off ("gate"). A decision made at a gate is not reopened later without a change.

- **Why:** a change costs more the later it comes. A story change after colour and mix means redoing the colour, mix, captions and export.
- **The three layers, settled in this order:**
  1. **What the video says** (story, order, length). Settled at the plan and the rough cut.
  2. **How it feels** (pacing, music, colour, text, words on screen). Settled at the fine cut.
  3. **Technical finish** (mix, loudness, grade, specs). Done after lock, with no owner review needed.
- **Lock** means the timing stops changing. Sound, colour and captions are built on a locked timeline.
- Every review is of a **numbered version**. Every note carries a **timecode**.

---

## 2. The sittings V0 to V6

| Sitting | Pro name | What A21 does | Owner's job | Gate (owner's words recorded) |
|---|---|---|---|---|
| **V0 Kaam ki samajh** | Creative brief, scope | Reads Business HQ (brand kit, ICP, founder story, offer). Asks what it needs (goal, platform, length, CTA, must-include, must-avoid, language and caption script, deadline), at most 3 questions per message, so V0 may take several messages. Writes the Kaam ki samajh, including the review rules (section 3). | Answer, send raw files | "Haan, yahi samajh hai" |
| **V1 Footage and Trend Pulse** | Ingest, logging, selects, research | Probes every file, fixes VFR/HDR, makes proxies, frames, contact sheets, transcript, silence and loudness data. Marks best takes. Flags noise, shake, bad framing, missing B-roll. Runs Trend Pulse (Apify, public data) on what works now in the owner's niche once per series or when the last one is over 30 days old; a quick platform-rules check every sitting (`platforms-now.md`). | Re-shoot or send more only if A21 asks | None (internal), unless a re-shoot is needed |
| **V2 Edit plan** | Paper edit, treatment | The hook, the story order as timecoded transcript lines, length, B-roll per section, music mood, caption style, graphics style frame, list of paid tools (with cost) if any, licence and consent needs. | Read once, reply in one go | **"Approved: edit plan V<n>"**, the biggest gate |
| **V3 Rough cut** | Assembly to rough cut | Builds the approved order with plain cuts. No music polish, no grade, captions optional. Writes the pickup sheet if the cut shows a gap (3.5). Runs the edit-critic pass before sending (`qc-checks.md` 10). | Watch for **story only**; record pickups if asked | Review 1 notes, then "Story OK" |
| **V4 Fine cut** | Fine cut, then lock | Pacing, B-roll, captions, music, SFX, colour, graphics, end card. | Watch for **feel and words** (spellings, prices, names) | Review 2 notes, then **"Lock"** |
| **V5 Delivery** | Finishing, QC, delivery, archive | Loudness, final colour, safe zones, exports per platform (plus the WhatsApp Status cut `_WA`), SRT, frame options and chapter list for A10 (titles and thumbnails are A10's), `licences.csv`, handoff pack if a human editor will touch it. Archive. | Download, post | **"Approved: final <video-id>"** |
| **V6 Results** | Post-mortem | Reads results at 48 hours and 7 days (views, retention, shares, saves, comments, leads). Writes what to keep or change for the next video. | Send screenshots if no data connector | None |

**Hard rules**
1. No rough cut before "Approved: edit plan V<n>" is recorded. No fine cut before "story OK". No finishing before "lock".
2. Each approval goes in `video-status.md` with the date and the owner's exact words ("Approved: edit plan V<n>", "Approved: final <video-id>").
3. If the owner skips V2 ("bas bana do"), A21 still writes the plan, sends it, and says that skipping it usually costs an extra round.

**By video type**
- **Reels/Shorts:** V3 and V4 may merge into one review when the V2 plan was detailed and the reel is under 60 s. Still two rounds total. Deliver a master plus a no-captions, no-music ad variant.
- **YouTube long:** keep V3 separate; structure problems only show at full length. A chapter list comes out of V2.
- **Founder story:** the V2 paper edit *is* the real edit. Owners are attached to their own lines, so agree on the lines before cutting. Never join clips in a way that changes what the owner meant.
- **Business story:** V2 needs a shot list for missing B-roll (customers, workplace, product, process) and a consent line for every identifiable customer or staff member.

---

## 3. Review rounds, notes and revision limits

### 3.1 What goes in the Kaam ki samajh (V0) [reported, PremiumBeat; Vidpros]
Write these in plain words, not fine print:
1. **Two review rounds are included.** Round 1 = story (order, what stays, what goes, length). Round 2 = feel and words (music, pace, colour, captions, spellings, small trims).
2. **All notes for a round come in one message** (text or voice notes, sent together). Notes sent drop by drop start a new round.
3. **What counts as new work, not a revision:** a new message or offer, a new audience, new footage, a new platform format not in the plan, or a timing change after lock.
4. **After lock**, any timing change re-opens finishing and counts as an extra round. A21 says this out loud before asking for the lock.
5. The planned length ("Reel 45 to 60 s") and the delivery list (which files, which platforms).
6. **A "new story" after review 2 is a new job**, not a third round. A21 then:
   1. asks **once** what missed: the hook, the message, or the audience;
   2. writes a new `edit-plan-V<n+1>.md` and goes back to V2, reusing the V1 analysis (no re-probing or re-transcribing);
   3. restarts the two review rounds for the new plan, and states the time it will take before starting;
   4. keeps all old files and versions (nothing moved or overwritten);
   5. writes the lesson (what the first plan missed) in `results.md`, and in the kit's `lessons.md` if it applies to future videos.

### 3.2 How a good note looks [established, Frame.io practice]
- A note has a **timecode (mm:ss)**, **what is wrong**, and **what is wanted**.
- "Music thoda slow" is a feeling. A usable note is "0:42 to 0:55, music low energy, want more upbeat".
- A21 numbers every note and answers each with **done**, **done differently, because…**, or **needs your choice**.

### 3.3 The WhatsApp review sheet
Owners will not open Frame.io. A21 sends, in one WhatsApp message or Drive folder:
1. **The review copy**: 720p (or 540×960 vertical), small file, with a burned **timecode and version label** in a corner (cookbook, "Review copies"). Final files never carry it.
2. **The numbered review sheet**: each scene with number, start time, one-line description, and a thumbnail (a contact sheet image with scene numbers works well).
3. **Two or three focused questions** for this round only (round 1: "Is the order right? Is anything missing or extra?"; round 2: "Spellings, prices, names correct? Music feel OK?").

The owner replies by scene number or by voice note naming times. Claude transcribes voice notes, turns them into numbered notes in `review/review-notes.md` under the round's heading ("Round 1 (story), v03", "Round 2 (feel and words), v04"), **reads them back for a "haan"**, then acts. Send the review file as a WhatsApp **document** (or a Drive link) so it is not recompressed.

### 3.4 Version naming [established]
- Pattern: `BRAND_TYPE_SHORTTITLE_v03_FC_2026-12-23.mp4`
- Stage codes: `PLAN`, `RC` (rough cut), `FC` (fine cut), `LOCK`, `FINAL`.
- Platform suffix on finals: `_IG916`, `_YTS916`, `_YT169`, `_AD916` (ad variant), `_WA` (WhatsApp Status cut), `_PDP` (product-page video for a Shopify or website shop).
- Never reuse a version number. Never "final_final". `FINAL` only after the lock gate.
- Each version has its edit list file next to it (`edl_v03.json`) and the notes it answers, so any version can be rebuilt exactly.
- No spaces or Devanagari in file names Claude renders.

### 3.5 Pickup recordings (V3)
When the rough cut needs 1 to 5 pickup lines (`story-for-edit.md` 1), A21 sends one pickup sheet in the same message as the review copy, so recording does not add a round.
1. **The sheet:** each line numbered, with the timecode it goes at, why it is needed in one plain sentence, the line in the owner's words, and how to say it (calm or energetic, the same pace as the main take).
2. **Recording, for the owner:** the **same phone, the same room and spot, the same distance** (or the same clip-on mic) as the main shoot; fans and AC in the same state as that day; the phone's own camera or voice-memo app, 3 takes per line with a 2-second pause before each, then 20 to 30 s of silence in the room. Sent as a **document** (AirDrop, cable, Drive, or WhatsApp Desktop as a file), never as a WhatsApp voice note or video message (both are compressed). Files go to `raw/pickups/<video-id>/` (so a shared raw folder keeps each video's pickups apart) with new take ids.
3. **Matching, by Claude** (commands to test on first use): transcribe locally and pick the best take (`story-for-edit.md` 1); run the same cleanup chain as the main dialogue (`ffmpeg-cookbook.md` 5.6); compare the two spectrograms (`showspectrumpic`) and add a gentle EQ step so the pickup's low and high bands sit like the main take; lay the main shoot's room tone under it (`ffmpeg-cookbook.md` 5.6, room tone); match short-term loudness to the neighbouring lines within about 1 LU (`ebur128=framelog=info`, then `volume`). If it is a picture take, match colour to the hero shot (`color.md`).
4. **When the match fails** (a different room, a clearly different voice): cover the line with B-roll so the face does not jump, or ask once for a re-record. A cloned voice instead of a recording only with the owner's written yes in a `proof.md` consent line, for lines the owner approved word for word, declared as the platform requires.

---

## 4. Project folder layout

Video files are large, so they live **outside** the Business HQ and outside any synced folder (iCloud, OneDrive, Google Drive). Only the small files sit in the HQ.

**A. Raw and work files (on the computer's own disk):**

```
~/Movies/MDM Video Work/<business>/<video-id>/          (Windows: %USERPROFILE%\Videos\MDM Video Work\<business>\<video-id>\)
  raw/                       originals, read-only, never modified (raw_path); pickups/<video-id>/ for pickup recordings
                             one shoot used by several videos: one shared raw folder, referenced by each video
  work/
    fixed/                   CFR and HDR-to-SDR copies (if needed)
    proxies/
    analysis/                probe.json, frames/, sheets/, silences.txt, loudness.json, progress.txt
    assets/                  music/, sfx/, broll/, logo/, graphics/, look.cube (copied from the kit)
    edit/                    edl_vNN.json, filtergraph_vNN.txt, timeline_vNN.otio, captions_vNN.ass
  review/                    review copies BRAND_..._v03_RC_..., v04_FC_... (burned timecode)
  exports/                   platform masters, WhatsApp Status cut (..._WA), .srt, frame options for A10
  handoff/                   Resolve timeline (OTIO, FCPXML), clip pack, edit sheet
  fonts/                     brand and Devanagari font files (passed as fontsdir and fontfile)

~/Movies/MDM Video Work/<business>/kit-media/       the kit's audio, shared by all videos of this business
  music/<mood>/              licensed tracks by mood (index and licences in the HQ kit, sound.md 9.9)
  sfx/<type>/                licensed sounds by type
```

`raw_path` and `work_path` are written as **absolute paths** in `video-status.md`, and every command runs after `cd "<work_path>"`.

**B. The HQ run folder (small files only):**

```
07 Projects/A21 Video <YYYY-MM>/
  video-log.md                 one line per video: id, type, stage, "Stopped at"
  <video-id>/                  V<nn>-<short-name>, e.g. V01-diwali-offer-reel, V02-founder-story
    video-status.md            expert line, raw_path, work_path, music plan name, Kaam ki samajh,
                               decisions, approvals in the owner's exact words, "Stopped at"
    brief.md                   V0
    intake.md, clip-log.md     V1 ("soft" noted for clips that came compressed)
    transcript/                takes-packed.md (all clips, cached by size and modified time), <clip>_words.json, .srt
    trend-pulse.md             V1
    edit-plan-V<n>.md          V2, with style-frame.png
    review/                    review-notes.md (one heading per round), qc-v03.md, qc-v04.md, critic-v03.md, critic-v04.md, pickup sheet
    licences.csv               one row per music track, SFX, stock clip, font and AI item
    results.md                 V6
```

**C. The business's kit (once per business, reused by every video):**

```
07 Projects/A21 Video kit/
  glossary.md                  names, products and brand terms
  spelling.md                  Roman Hinglish and Devanagari spellings the owner approved
  settings.md                  chosen transcription engine, arnndn model, loudness target, caption style
  look.cube                    the business LUT
  styles.ass                   the caption and lower-third style block
  lessons.md                   what worked and what to change, carried from video to video
  broll-taste.md               the owner's B-roll likes and dislikes as short dated rules (filmmaking-broll.md 3)
  music-library.md             index of licensed music and SFX by mood, with each file's path (sound.md 9.9)
  music-licences.csv           one row per library item (the audio files sit outside the HQ, below)
  references/reference-notes.md  5 to 10 analysed reference reels and their common patterns (platforms-now.md 7.1)
```
Reference reel files themselves stay outside the HQ, in `~/Movies/MDM Video Work/<business>/references/`, and go to the Bin after analysis (owner's yes).

Rules:
1. Claude never writes into `raw/`. All renders read `raw/` or `work/fixed/`.
2. **Footage in:** Claude opens `raw_path` in Finder or Explorer; the owner sends files by AirDrop, cable, Google Drive, or WhatsApp Desktop as a "document". Owners never drop footage in `08 Inbox`. Clips that already came compressed through WhatsApp: ask once for originals, else use them, note "soft" in `intake.md`, colour match only (`filmmaking-broll.md` 9.3).
3. **iCloud and OneDrive placeholders:** before probing, make sure the files are really downloaded ("Download Now" in Finder, or `brctl download "<path>"` on a Mac; "Always keep on this device" in OneDrive). **Check free disk space before any copy.** 4K HEVC phone footage uses about 350 to 400 MB per minute [reported]. Originals are **moved** to `raw_path` only after the owner's yes, and a large shoot is never duplicated.
4. Every asset in `work/assets/` and every font in `fonts/` gets a row in `licences.csv`, columns `item,type,source,url,licence_or_plan,ai_tool_model,date,where_used` (`ai_tool_model` filled for AI shots).
5. Paths contain spaces (`07 Projects`, `A21 Video`, `MDM Video Work`): always quote them in commands.
6. **Archive at V5:** keep raw, exports, edit lists/OTIO, transcripts, `video-status.md`, review notes and QC records, and `licences.csv`; kit lessons go into `lessons.md`. Proxies, frames, `work/fixed/` and temporary renders can be regenerated: list them, and after the owner's yes **move them to the Bin as one listed batch**. Claude never deletes files outright and never touches `raw/`.
7. The archive lets a Reel cut-down be made from a founder story months later without re-analysis.

---

## 5. Handoff to a human editor

Owner decision: **DaVinci Resolve timeline plus a clip pack. CapCut is not recommended.**

### 5.1 Resolve timeline [established, OTIO docs; Resolve manual]
- Claude writes the timeline as **OpenTimelineIO (OTIO)** from the same edit list it renders from. Resolve (18.5 and later, free version included) imports OTIO, FCPXML, FCP7 XML, AAF and EDL via File → Import → Timeline.
- Send **OTIO first, FCPXML as the second file**. FCP7 XML (`fcp_xml` adapter) is the fallback for Premiere.
- Send the **original media folder with original file names**. Resolve often imports media **unlinked**; the editor relinks by pointing at the folder [reported, Blackmagic forum 2026].
- Avoid EDL (CMX3600) for phone footage: it needs reel names and source timecode phone files lack, and carries one video track [established].
- Writing OTIO needs Python with `opentimelineio` (one-time install, owner's yes first).

### 5.2 The clip pack (works in any app: VN, InShot, Instagram's Edits, Resolve)
1. **Numbered, pre-trimmed segments** rendered in order: `010_hook.mp4`, `020_problem.mp4`… (gaps of 10 so inserts fit).
2. **SRT captions** for the whole timeline (most apps import SRT).
3. **Edit sheet** (`edit-sheet.md` or a Google Sheet): number, timeline time, clip, what plays over it (B-roll), text on screen, music cue, SFX, notes.
4. Music and SFX as separate files with their licence lines.

### 5.3 Why not CapCut [reported, multiple 2026 sources]
- Blocked in India since June 2020 (Section 69A IT Act), reportedly still blocked in 2026.
- No official XML/FCPXML timeline import found. Its in-app music library splits personal and commercial tracks, a common licence trap.
- So A21 makes no CapCut handoff. The handoff is always the Resolve timeline plus the clip pack (5.1, 5.2), saved in `handoff/`. Never ship CapCut library music.

---

## 6. Tools

Prices checked 23 Dec 2026 unless marked. INR approx at about ₹92 per US$, **excluding 18% GST** unless stated. Re-check on the day before telling the owner to buy.

### 6.1 Free starter kit (₹0, every owner starts here)
| Tool | What it unlocks | Note |
|---|---|---|
| **FFmpeg 9.1** (Mac: Homebrew `ffmpeg-full`, or Martin Riedl PKG; Windows: Gyan full build) | All cutting, captions, audio, colour, exports, analysis | Install steps in the cookbook. Claude asks first; the owner answers any computer password or admin prompt. |
| **whisper.cpp** (`whisper-cli`) with `large-v3-turbo` model | **Default transcription**: local (no upload), with word timing; `large-v3` for final captions if accuracy is low | Comes with `ffmpeg-full`; or `whisper-cpp` separately. Engine recorded in the kit's `settings.md` |
| **Python 3** with `opentimelineio`, `scenedetect`; optional `faster-whisper`/WhisperX, `mediapipe` | OTIO handoff, shot detection, word timestamps, face-tracked reframing | Install only when a job needs it, owner's yes |
| **Node + Remotion** | Animated captions, lower thirds, end cards as code | Free for companies of **up to 3 people**; larger pay $25/seat/month [checked, remotion.dev]. Ask team size. |
| **Pexels, Pixabay** | Free B-roll and photos | Commercial OK, no credit. Pexels: no bad-light use of identifiable people, no implied endorsement. Pixabay: **no commercial use of content showing recognisable logos/trademarks**. Indian-context footage is thin. |
| **Mixkit, Coverr** | More free footage and SFX | Mixkit: some clips are "Restricted" (personal only), check each. Coverr free needs credit. |
| **YouTube Audio Library** | Free music | Treat standard-licence tracks as **YouTube-only**. |
| **Google Fonts** (Noto Sans Devanagari, Mukta, Hind) | Devanagari and Latin captions | SIL OFL, free for commercial video |
| **DaVinci Resolve (free)** | Human-editor handoff target | No external scripting in free 21.1 |
| **WhatsApp + review sheet** | Reviews | Frame.io Free (2 members, 2 GB, 2 projects) for bigger jobs |
| **Apify free tier** ($5/month usage) | Trend Pulse | Connected; quote cost before each run |

### 6.2 Paid kit, in priority order
| # | Tool | Price (date) | What it unlocks | Licence notes |
|---|---|---|---|---|
| 1 | **Epidemic Sound** (chosen by the owner) | Owner reports about **₹600 a month** (Dec 2026). A third-party site reports Creator ₹199/mo and Pro ₹299/mo billed yearly [reported, not on the official page] | Music with stems and 15/30/60 s cutdowns, SFX, channel safelisting, official MCP connector (beta; API key in Claude Code) | **Creator** = own channels only, no digital ads, no client work, 1 channel per platform. **Pro** = ads, client work, 3 channels per platform [checked 23 Dec 2026, epidemicsound.com/our-plans]. The plan name is recorded in `video-status.md`; on Creator there is no ad variant, no boosting and no work for client businesses. Register every channel. |
| 2 | **Sarvam Saaras v4** (speech-to-text, optional) | ₹0.49/min (about ₹30/hour), ₹0.59/min with speakers; ₹100 free credit [checked, sarvam.ai] | Hindi and Hinglish transcripts; `translit` mode gives all-Roman Hinglish, `codemix` gives Hindi in Devanagari plus English in Roman | Not the default (local `whisper-cli` is). Only after the owner's yes for cloud upload, and **never for footage showing patients or children**. Word timestamps [to verify]. |
| 3 | **Magnific** (connected) | Premium ₹910/mo, Plus ₹2,250/mo, Pro ₹5,512.50/mo (annual, excl. tax) [checked] | Freepik stock search and download (default paid stock), AI image/video B-roll, music, SFX, speech clean-up (`audio_clean_speech`), voice isolation, upscale, frame extraction, video analysis | Commercial AI licence included; stock items have their own licence, read each. Quote credits with Magnific's cost tool first. |
| 4 | **ElevenLabs Starter** | $6/mo (about ₹550); Creator $22 [checked] | Commercial SFX and music generation, Voice Isolator, Scribe transcripts with word timestamps (about $0.20/hour API) | **Free tier is not for business use.** Commercial licence starts at Starter. |
| 5 | **DaVinci Resolve Studio** (optional) | $295 one-time (about ₹27,000) | Native MCP for Claude Code (21.1, Sep 2026), Python scripting, Smart Reframe, Voice Isolation, AI noise reduction | Only when volume grows or a human editor joins [reported, CineD Sep 2026] |
| 6 | **Storyblocks** (optional) | Essentials ₹1,400/mo, Unlimited ₹2,000/mo, Small Business ₹2,670/mo (annual) | Lots of B-roll | After cancelling, downloads **cannot go into new projects** (Individual/Small Business) |
| 7 | **Submagic** (optional) | Starter ₹799/mo, Pro ₹1,999/mo | Fast trendy animated captions, API minutes | A21 can do the same free with ASS or Remotion |
| 8 | **Frame.io Pro** (optional) | $15/member/month (about ₹1,380) | Frame-accurate comments on a version stack | Only with several reviewers or agency clients |

### 6.3 Already connected (use per job, owner's yes and a cost quote first)
| Connector | Use in A21 |
|---|---|
| **Magnific** | Stock, AI B-roll, music, SFX, speech clean-up, upscale, `video_analyze`, `video_extract_frames`, `video_split_shots` |
| **Higgsfield** | AI video (Kling, Seedance and similar), `reframe` to 9:16, upscale, `separate_stems` (voice from shop music), SFX search, `video_analysis_create`. "Unlimited" works only on the website, not through MCP, so MCP use always spends credits. Commercial rights not on the pricing page: check the ToS [to verify]. |
| **HeyGen** | Filler-word removal, background removal, translation and lip-sync dubbing. Digital twins need the person's consent. Quote with its cost tool. |
| **Canva** | Title cards, brand-kit assets, simple motion (thumbnails are A10's) |
| **Apify** | Trend Pulse: public top Reels and YouTube videos in the niche (hooks, length, captions, audio). Keep runs to 50 to 200 items; about $2.30 per 1,000 items on Apify's Reel scraper. Public data only. |

### 6.4 Tools that can "watch" footage, only by upload
Claude cannot watch video; locally it sees frames, transcripts and measurements. These tools analyse moving video, but **only after the owner's footage is uploaded to a third party**, so each needs the owner's yes:
- Magnific `video_analyze`, Higgsfield `video_analysis_create` (connected).
- Gemini API video understanding (about 1 frame per second, MM:SS questions) and Twelve Labs (free 600 indexing minutes, then about $0.042/min) [reported, Dec 2026]. Not connected.

Use them for searching long footage ("every shot of the shop counter"), not for cut decisions on talking heads, where the transcript is better. Never upload footage showing customers who did not consent, or any footage showing patients or children.

### 6.5 What to avoid
1. **CapCut**: never suggested for editing, handoff, captions or music (India block, licence traps, no XML import). It appears in A21 only on this "avoid" list and in the reason given in 5.3.
2. **Sora**: OpenAI announced on 24 Mar 2026 that the app, site and API are shutting down [reported, Axios/TechCrunch]. Do not plan around it.
3. **FFmpeg MCP servers**: not needed. Claude Code runs FFmpeg directly; an MCP layer adds an unreviewed dependency.
4. **evermeet.cx** FFmpeg builds on Apple Silicon Macs: Intel only, run through Rosetta.
5. **Free tiers without commercial rights** (ElevenLabs Free, Kling free, app-library music not marked commercial).

---

## 7. Licence gate (before V5 delivery)

1. Every music track, SFX, stock clip, font and AI shot has a row in `licences.csv` (`item,type,source,url,licence_or_plan,ai_tool_model,date,where_used`), and each `where_used` is allowed by its licence.
2. Business videos get boosted as ads, so the licence must cover **commercial use and ads**, not only "social".
3. Subscription libraries (Storyblocks, Envato, Epidemic): note the plan and date of download; after cancelling, new projects cannot use old downloads on most plans.
4. Pixabay content with a visible brand logo is not usable commercially.
5. If anything is unclear, swap the asset rather than guess.

## 8. AI footage honesty rules

1. AI B-roll is for **illustration only**: mood, concepts, processes, metaphors, generic places.
2. **Never** generate a fake customer, testimonial, review, result, premises, product feature, team member, award or past event and present it as real.
3. An AI re-enactment of the founder's real story is labelled on screen ("Recreation" or the owner's language equivalent).
4. Turn on platform disclosure for realistic synthetic content: YouTube's "altered or synthetic content" setting, Meta's "AI info" label [established]. India's MeitY synthetic-content labelling rules and ASCI ad guidance: check the current text before stating legal requirements [to verify].
5. No voice or face cloning without the person's written consent.
6. Prefer the business's real footage. Ten real seconds of the shop builds more trust than AI polish.
7. Never join clips so that the owner seems to say something they did not mean. No customer names, phone numbers or faces without consent.

---

## 9. Common mistakes
- Cutting before the plan is approved, then re-cutting after round 1.
- Letting notes drip in over days; every message becomes a new round.
- Sending finals through WhatsApp chat (recompressed) instead of as a document or Drive link.
- Shipping music from a plan that does not cover ads, then boosting the post.
- Calling a version "final" before lock.
- Uploading owner footage to an analysis tool without asking.
- Handing a human editor an XML without the original media folder.

## Sources
1. Frame.io Workflow Guide and Insider blog: https://workflow.frame.io , https://blog.frame.io
2. Norman Hollyn, *The Film Editing Room Handbook* (Peachpit)
3. PremiumBeat, "How to stop video revision requests": https://www.premiumbeat.com
4. OpenTimelineIO docs: https://opentimelineio.readthedocs.io
5. Blackmagic, DaVinci Resolve 21 manual; CineD on Resolve 21.1 (Sep 2026): https://www.cined.com
6. Epidemic Sound pricing and plan guide: https://www.epidemicsound.com/pricing
7. Sarvam API pricing and STT output modes: https://sarvam.ai/api-pricing , https://docs.sarvam.ai
8. Magnific pricing: https://magnific.com/pricing
9. ElevenLabs pricing: https://elevenlabs.io/pricing
10. Pexels licence https://www.pexels.com/license ; Pixabay licence summary https://pixabay.com/service/license-summary/
11. Remotion licence: https://www.remotion.dev/docs/license
12. YouTube Help, disclosing altered or synthetic content: https://support.google.com/youtube
