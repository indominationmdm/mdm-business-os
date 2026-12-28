# AI models map: which AI does which editing job

State as of 23 Dec 2026. Re-check online before relying on it.

Which AI tool does which editing job, its cost, and how A21 keeps this current. The owner's decision (Dec 2026): **FFmpeg on the owner's computer is the base**; AI does only what it is clearly best at; **Magnific is the primary AI platform**. Higgsfield, Google Flow (Veo), Kling, Runway and new tools are watched, and suggested only when clearly better for a job.

Marks: [official] = the platform's own tool catalogue, cost tool or pricing page, read on the date · [reported, date] = leaderboard, trade article or third-party site · [derived] = worked out from official numbers · [to verify] = not confirmed.

**Money in this file:** Magnific prices are in credits, quoted with `simulate_cost` [official, 23 Dec 2026]. The rupee figures use about **₹0.045 per credit**, the Plus annual plan (₹2,250 a month for 600,000 credits a year, excluding tax) [derived]. The real rate depends on the owner's plan, so always quote in credits and give the rupees as "about". Credits are the owner's purchase.

---

## 1. The split: FFmpeg first, AI only where it wins

| Job | Who does it | Why |
|---|---|---|
| Cutting, joining, the radio edit, pacing | **FFmpeg** (local) | Frame-exact, free, private. Magnific's free `video_cut` and `video_concatenate` need an upload. |
| Captions (Hindi, Hinglish, English, Devanagari), lower thirds, end cards | **FFmpeg + libass**, `whisper-cli` transcript | Exact brand fonts and kit spellings. AI caption burners get Devanagari and names wrong. |
| Dialogue cleanup, loudness, ducking, music edit | **FFmpeg** (`arnndn`, `loudnorm`, sidechain) first | Free, good for most phone audio. |
| Colour, shot matching, the brand LUT | **FFmpeg** (`lut3d`, `zscale`) | Repeatable, uses the business's `look.cube` (Studio `07 Graphics & Assets/LUTs & Looks/`). Magnific grades at most 20 s a clip. |
| Reframing, speed, zooms, Ken Burns, final export, metadata removal, QC | **FFmpeg** | Free, no upload. The final file is never made on a cloud tool. |
| B-roll the shoot lacks, VFX, animating stills, background removal, relighting, upscaling, smooth slow motion, heavy noise under the voice, dubbing and lip-sync, music and SFX generation, "watching" long footage | **AI** (Magnific first) | No local tool does these well. |

**The rule: choose the cheapest route that meets the quality the video needs.**
1. Can FFmpeg do it well enough? Then FFmpeg (₹0, no upload).
2. If not: is there real footage, licensed stock (Magnific `stock_search`, Pexels) or a reshoot by the owner? Real footage builds more trust than AI.
3. If AI is still the answer: the Magnific model with the lowest cost per *usable* second that passes the 1-run test (section 3). A cheap model that needs four tries costs more than a good one that works the first time.
4. Another platform only when it is clearly better for this job, or clearly cheaper for the same quality; a platform not yet connected is a new service, so a hard stop for the owner's yes (sections 4 and 5).

---

## 2. The job map

All Magnific tools and models below come from Magnific's own catalogue tools (`video_models_list`, `video_modify_models_list`, `video_upscale_models_list`, `video_speak_models_list`, `video_vfx_list`), read on 23 Dec 2026 [official]. Credit figures come from `simulate_cost` the same day [official]. Rupees are about ₹0.045 per credit [derived]. "Needs clip" means Magnific prices it only after the clip is uploaded, so quote it with the uploaded clip before Approval 1 (an upload just for a quote is allowed under the `uploads` permission, never footage with patients or children).

**Rules for every row:** footage goes only to the online tools the `uploads` permission in `settings.md` names; any other tool is a hard stop. **Footage showing patients or children is never uploaded.** No AI-made customer, result, premises or team member is shown as real. AI is used only for `feeling` and `contrast` pictures, never `proof` (`filmmaking-broll.md` 3, `workflow-tools.md` section 8).

| Job | Best Magnific tool / model now | Cost basis (credits) | Alternative outside Magnific, and when it is worth it | What to give the model | Honesty and consent |
|---|---|---|---|---|---|
| **B-roll and inserts** (text-to-video) | `video_generate`. **Muse Video 2** (720p, #1 on Arena) for value; **Gemini Omni 1.2 Flash** for 1080p; **Seedance 2.5 / 2.6** (Magnific's "best overall") for hero shots; **MiniMax H3 Max Turbo** for drafts | Per clip, by seconds and resolution: Muse 2 720p 375/5 s (about ₹17); MiniMax H3 Max Turbo 768p 200/5 s (₹9); Kling 2.5 1080p 325/5 s (₹15); Gemini Omni 1.2 Flash 1080p 1,000/5 s (₹45); Veo 3.1 Fast 1080p 800/8 s (₹36); Kling 4.0 1080p 1,400/5 s (₹63); Seedance 2.5 720p 2,200/5 s (₹99), 1080p 3,950/5 s (₹178); Seedance 2.6 1080p 5,600/5 s (₹252) | **Google Flow** (Veo 3.1 Lite, 720p): 50 free credits a day, 10 a clip [official]. Worth it for cheap generic shots when time allows (slow, Chrome). **Higgsfield**: Seedance 2.5 5 s quoted 35 credits at 720p, 80 at 1080p [official]; about ₹80 and ₹184 on Plus annual, so no cheaper [derived]. | The script line it covers, a short shot prompt (subject, action, camera, light), 9:16 or 16:9, length (keep to 3 to 5 s), a style frame or brand still as a reference | `feeling` and `contrast` pictures only (never `proof`): mood, process, concept, generic place. Never the business's own shop, product feature, customer or result shown as real. Label "AI" or "Recreation" on screen when it could pass as real. |
| **Animating a still** (image-to-video, a product photo or an old founder photo) | `video_generate` with `keyframes.start` = the photo. **Kling 2.5** (start and end frame control, best quality for the price) or **Muse Video 2**; **Kling 4.0** when motion must be very clean | Same as above, per second | **Kling** web app direct: reported 10 to 15 credits a second for Kling 4.0 [reported, Dec 2026]; no reason to leave Magnific, which carries Kling 2.5 to 4.5 Preview. | The real photo (owner's own, with consent of anyone in it), the movement wanted ("slow push in, steam rising"), length | An animated real photo of a person needs that person's consent. A founder's childhood photo animated is labelled "Recreation". Never animate a customer's photo into a fake testimonial. |
| **Changing something in real footage** (remove a sign, change a sky, restyle) | `video_modify`. **Kling 4.0** (Magnific's recommendation for video edits, 3 to 30 s); **Runway Aleph 2** when the frame must also change; Seedance 2.5 for up to 3 separate time ranges | Per source second: Kling 4.0 10 s = 3,300 (about ₹149); Aleph 2 10 s = 5,850 (₹263) | **Runway** direct: Aleph 2.0 at 28 credits a second [official, runway.com]. Same model, no reason to leave. | A clip cut to the model's length limit, one clear edit sentence, reference images if something new is added | Never remove or add things that change the truth (a crowd that was not there, a product that does not exist, a certificate). Removing a stranger's face or a vehicle plate is fine. |
| **Effects and VFX** (grain, bloom, motion blur, VHS, shake, anamorphic) | `video_vfx` (8 effects); `video_motion_shake` | Needs clip (max 20 s). Grain, vignette and blur are free in FFmpeg. | Higgsfield presets only for an exact trend look listed in the finishing plan. | Clip, effect, intensity | Style only. |
| **Background removal or replacement** | `video_remove_background` (`Portrait` model for people, `Matting` for hair); then FFmpeg composites the new background. Magnific's `green-screen-to-location` and `finish-a-vfx-shot` skills for harder shots | Needs clip (max 20 s, 512 frames) | **HeyGen** `create_background_removal` (connected) for long talking heads over 20 s. | The clip, the person on a plain wall works best; the new background (real photo of the business, or a neutral design) | A replaced background must not fake premises ("our new showroom"). A neutral or brand-colour background is always fine. |
| **Relighting** (a dark face, harsh window light) | `video_relight` (Beeble SwitchLight), 1 to 4 lights or copy the light of a reference image | 10 s about 2,955 (₹133); capped at 240 frames (8 to 10 s) | None. FFmpeg exposure and curves first: often enough for phone footage. | The clip, where the light should come from, or a still whose light to copy | Style only. Skin tone must stay natural (`color.md`). |
| **Upscaling** (old 720p clip, soft WhatsApp footage) | `video_upscale`. **Magnific Precision** for real footage (keeps faces true); **Topaz** (Starlight Precise 2.6, Proteus) for heavy restoration | Magnific / Precision to 1080p, 10 s about 4,297 (₹193, assumes 24 fps). Topaz is priced only on the real file. | Topaz desktop app if the owner already owns it. For still photos only, **Real-ESRGAN** offline (free, no upload) when credits are low or the owner does not want family photos uploaded, with face enhancement off (`workflow-tools.md` 6.6); Magnific stays the default. | The clip, target resolution, "realistic" preset, creativity 0 | Creative upscale invents detail: keep creativity 0 on faces and on text, so a person or a label is not changed. |
| **Frame rate and slow motion** | `video_speed` `speedFactor` is **free** (repeats frames); smooth slow motion = preset `slow_mo` or Topaz interpolation in `video_upscale` | Free; preset needs clip | FFmpeg `minterpolate` first (free, local). | Clip (60 fps if shot so), speed | None. |
| **Extending a shot** (B-roll 1 s too short) | `video_extend` (Seedance) | Needs clip | None | Clip, what happens next | Invented frames: B-roll only, never a person speaking or a product demo. |
| **Smoothing a jump cut** | `video_magic_cut` (generates frames across the join) | Needs clip | FFmpeg plain cut plus a B-roll cover (the craft answer, `editing-craft.md`) | The clips and the parts to cut out | **Never on a talking head to hide that words were removed.** The jump cut tells the viewer something was cut. A B-roll cover is the honest route. |
| **Voice cleanup** (fan, traffic, room echo) | `audio_clean_speech` (VEED, keeps quiet words, up to 30 min); `audio_isolate` (ElevenLabs) when music or a crowd is under the voice; `video_audio_isolate` to pull one named sound out of a clip | Clean speech 60 s = 120 (about ₹5); isolate 60 s = 240 (₹11) | Higgsfield `separate_stems`; ElevenLabs Voice Isolator direct. No need. | The extracted audio (WAV) only, not the video, which uploads less | Upload the audio, not the picture, when the picture shows people. Never upload audio of a patient consultation. |
| **Dubbing and lip-sync** (a Hindi video into English, or an English line into the owner's mouth) | `video_dubbing` (own voice, lips synced, captions, up to 240 s). **Its target languages do not include Hindi** (English, Spanish, Portuguese, Arabic, French, German, Japanese and others) [official, tool schema]. For a new line in the owner's voice: `video_speak` with **Veed Sync 2.0** (video, up to 300 s) or **Lip Sync 2.0** (up to 30 s) | Dubbing 60 s about 8,940 (₹402); Veed Sync 2.0 15 s = 2,100 (₹95); Omni Human 1.5 (photo to talking head) 15 s = 2,700 (₹122) | **HeyGen** (connected) `create_video_translation` for dubbing **into Hindi** and other Indian languages [to verify which Indian languages and quality]. Worth it only when a Hindi target is needed. No independent Hindi lip-sync benchmark exists; test the same clip on two tools [reported, Dec 2026]. | The talking clip, the target language, the approved translated script (checked by the owner) | **Voice and face of a real person only with that person's written consent**, for that use. Labelled as AI-dubbed where the platform asks. Never put words in a customer's or staff member's mouth. |
| **Music** | `audio_music_generate` (a track to a mood and length) or `video_music` (scores a clip and ducks it under speech) | Music 30 s = 80 (about ₹4); `video_music` needs clip | **Epidemic Sound** is the house music source (`sound.md`): real composers, stems, a clear licence. AI music only for a short bed when no Epidemic track fits, or on a Creator plan where an ad needs music. | Mood, tempo, length, where it must hit | Record model and date in `licences.csv`. Check the Magnific commercial AI licence on the plan [to verify which plans]. |
| **SFX** | `audio_sfx_generate` (one effect); `video_soundfx` (Mirelo SFX 2.0 reads the clip and adds matched sound; `mmaudio` at about a tenth of the cost, but it garbles speech) | One SFX 5 s = 25 (about ₹1); `video_soundfx` needs clip | Epidemic Sound SFX library first, it is already paid for. | Description ("steel shutter rolling up"), length; or the silent B-roll clip | None. Do not run `video_soundfx` on speech unless `preserveSpeech` is on. |
| **AI analysis of footage** ("find every shot of the shop counter", continuity, a rough count) | `video_analyze`: **Gemini 3.7 Flash** (about 22 credits a typical call) for search; **GPT-6.3 Astra** (about 100 credits per 30 s) for exact timing, lip-sync or counting; `video_split_shots` (free, paid plan) | About ₹1 to ₹5 a question; at most 300 s of footage per call | Higgsfield `video_analysis_create`; Gemini API direct. No need. | A cut clip under 300 s and one exact question | Local first: transcript, frames and contact sheets need no upload. Analysis only for long B-roll footage, never for talking-head decisions. |

**Free Magnific tools** (no credits): `video_cut`, `video_concatenate`, `video_zoom`, `video_speed` with `speedFactor`, `video_audio_mix`, `video_split_shots`, and every list tool and `simulate_cost` [official]. They still need an upload, so FFmpeg stays first.

**Three facts that change the cost** [official, Magnific `magnific_start`, 23 Dec 2026]:
1. **Relax mode** (free generations on Kling 2.5 and others) works only on the Magnific web app, **not through the connector**. Every connector run spends credits. If many cheap Kling 2.5 shots are needed, the owner can make them free in the web app, signed in themselves.
2. Credits on the annual plans are **valid for one year, with no monthly reset** [official, pricing page].
3. Check `account_balance` before quoting. A plan with too few credits needs a top-up by the owner before any AI job runs.

---

## 3. How A21 uses this in the sittings

**Standing rules (from `settings.md`, set at one-time setup):** `ai_budget_per_video` and `ai_budget_per_month` are the ceilings (they replace the old "no fixed per-video limit" rule); `uploads` names the tools footage may go to (never patients or children); `downloads` covers saving generations and licensed assets. Within them A21 does not ask again; anything outside them (budget crossed, a new tool, install, upload or service) is a hard stop.

**V0 to V3 (before Approval 1):** no paid AI job runs. A21 decides whether this video needs AI at all (most need none) and which jobs. An upload made only to get a cost quote ("needs clip" rows) is allowed before Approval 1 under the `uploads` permission (never footage with patients or children).

**The finishing plan at Approval 1:** every AI job gets one line in `edit-plan-V<n>.md`, shown with the rough cut:

> `AI-<nn>: <job>, <length>, <ratio>, <tool/model>, simulate_cost = <n> credits (about ₹<n>). Job tag: <feeling|contrast>. Label: <needed or not, and why>. Upload: <what, to which tool, or none>.`

1. **`simulate_cost` first**, with the real run's arguments, plus the 1-run test and one retry. Total in credits and about-rupees, within `ai_budget_per_video`.
2. Name the upload (what footage, to which tool) and any platform label (`platforms-now.md`).
3. The AI jobs sit on the plan's Make list ("Banana hai", `filmmaking-broll.md` 3) with their costs, next to the Find list of real material that AI never replaces. "Approved: rough cut <video-id>" covers that list.
4. **The AI style line** (once per business, from Alex's video-editing course, in our words): set at one-time setup, step 5.4. A21 derives it from `brand-kit.md` and `design-system.md` as one short line of look words (light, colour, texture, lens, era) and writes it in the kit's `settings.md` (`ai_style_line`). It is appended to **every** AI image and video prompt for this business, so the shots look like one family. It is never applied to photos or footage of real people (no restyling a person, `color.md` 3.2). It is shown at Approval 1 only if A21 changes it.

**V4 (running it, only after "Approved: rough cut"):** AI runs in V4 only.
1. **A 1-run test before any batch:** one clip, one model; check the frames for hands, faces, text, logos and anything wrong for Indian settings. Then run the rest.
2. Two failed tries: A21 switches to the next model or the free route (stock, FFmpeg) itself, within the budget, and reports it with Approval 2. A hard stop only if the next try would cross `ai_budget_per_video` or `ai_budget_per_month`. Never keep retrying the same model on the owner's credits.
3. Download into `work/assets/broll/` (or `music/`, `sfx/`); FFmpeg does the grade, captions and export, so AI shots match the real footage.

**Logging (every AI output, no exceptions):** one row in `licences.csv` with `ai_tool_model` filled, for example `magnific/muse-video-2/720p`. Also the date, the credits spent, `licence_or_plan` (e.g. "Magnific Plus, commercial AI licence") and `where_used` (timecode in the final). At V5 the AI-label note says, for each platform, whether the label is needed. Lessons ("Muse 2 good for food B-roll, bad with hands") go in the kit's `lessons.md`.

**Non-AI code routes** for inserts and overlays (HyperFrames, Huashu Motion packaging overlays, Anidoodle drawn inserts) and the offline Real-ESRGAN upscaler are in `workflow-tools.md` 6.6: no credits. HyperFrames is core (installed at setup); the others are new installs (a hard stop for one yes), and each has a fallback.

---

## 4. Model Pulse (monthly, or when a new model is announced)

Models change every few weeks. Kling went from 3.0 to 4.0 and a 4.5 Preview in 2026; Seedance went from 2.0 to 2.6. So A21 checks, the way Trend Pulse checks platforms. Run it at most once a month, or when the owner or a source names a new model. It is not run per video.

**What to check:**
1. **Magnific** (free): the five model lists, their `agentRecommendation` ranks, `simulate_cost` for the 3 models used most, and its changelog [to verify the URL].
2. **Higgsfield**: `models_explore`, `estimate_video_cost` (free quotes), the pricing page.
3. **Google Flow / Veo**: the Flow credits help page.
4. **Kling** and **Runway**: new models and credits per second.
5. **Trusted comparisons**: Arena and Artificial Analysis video leaderboards (blind votes). Vendor "best tools" blogs are not evidence.

**How to compare (only when a change could matter to this business):**
1. **Same test input**: one fixed prompt and one fixed still from the kit, the same length and ratio, for example a 5 s 9:16 shot of the business's product type, and one shot with an Indian face. The test costs credits, so it runs only within `ai_budget_per_month`; beyond it, a hard stop.
2. **Cost per usable second** = credits spent on all tries ÷ seconds actually used in an edit.
3. **Artefacts that matter for this ICP:** Indian faces and skin tones (no lightening); Indian settings, clothes, hands and food; **Devanagari and English text** in the frame (most models scramble it, so all text is added later by FFmpeg); logos and labels.
4. Speed and limits: generation time, max length, resolution.

**How to log:**
- `00 Start Here/growth-log.md`: one dated row per finding, with its source and cost.
- The kit's `settings.md`, section "AI models": the current pick per job, with the date chosen.
- This file's tables, with the new date at the top.

**A new tool or a new platform** (a new account, a new subscription, a new connector) is suggested with what it unlocks, its cost checked that day, and the free route. It is used **only after the owner's yes** (a hard stop). A new model inside Magnific for the same job needs no extra yes: it is listed with its cost in the finishing plan at Approval 1, within the AI budget.

**Leaders on 21 Dec 2026** [reported, Arena leaderboards, read 23 Dec 2026]:
- **Image-to-video:** 1 Muse Video 2 (Meta), 2 Seedance 2.6, 3 Gemini Omni 1.2 Flash, 4 MiniMax H3, 5 Kling 4.0.
- **Text-to-video:** 1 Muse Video 2, 2 Seedance 2.6, 3 Gemini Omni 1.2 Flash, then Gemini Omni 1.1 Flash and Kling 4.0.
- **All of these are inside Magnific**, so there is no reason today to leave it for B-roll.
- Upscaling and lip-sync have no neutral leaderboard of the same standing [reported]. For those, A21's own same-clip test decides.

---

## 5. Routes: connector vs Claude in Chrome

| Route | Platforms | Speed | How it works | Rules |
|---|---|---|---|---|
| **Connector (MCP)**, fast | Magnific (primary), Higgsfield, HeyGen | Fast; quotes and lists are free | Claude calls the tools directly: quote, run, wait, download | Every run spends credits; Relax and "unlimited" offers do not apply through MCP (Magnific and Higgsfield both say so [official]). |
| **Claude in Chrome**, slow | Google Flow (Veo), Kling web, Runway web, the Magnific web app for Relax mode, any tool without a connector | Slow: page by page | The owner opens the site and **signs in themselves**. Claude works in a new tab, types prompts, downloads results | Claude never types passwords or OTPs and never sees them. Claude never pays, subscribes, buys credits or accepts terms on the owner's behalf. If a login or payment screen appears, Claude stops and asks the owner. |

**The slow route is worth it for:** Google Flow's free credits (about 5 Veo 3.1 Lite 720p clips a day; non-subscribers may be refused video about 7:30 to 10:30 PM IST) [official]; free Relax-mode runs on the Magnific web app; a model with no connector that the Model Pulse found clearly better.

**Credits and plans** are the owner's purchase, made by the owner. A21 only says what a plan unlocks, its price checked that day, and the free route.

**Before using another platform, check** [to verify on the day]: commercial and ad rights on the plan; a watermark on free output (Kling free reportedly has one); invisible AI watermarks (Veo carries Google's SynthID). The `licences.csv` row records the plan name.

**Plan prices seen on 23 Dec 2026** (excluding tax):
- **Magnific:** Premium ₹910, Plus ₹2,250, Pro ₹5,512.50 a month billed yearly; 240,000, 600,000 and 1.5 million credits a year [official].
- **Higgsfield:** Starter $19 (270 credits a month), Plus $30 billed yearly (1,200), Ultra from $129 (3,000); credits expire each cycle [official].
- **Google Flow:** 50 free credits a day; AI Pro adds 1,000 a month, Ultra 10,000 or 25,000 [official]. Rupee prices [to verify].
- **Runway:** Standard $15 (625 credits), Pro $35 (2,250) [official].
- **Kling direct:** Standard about $10 for 660 credits [reported, Nov 2026].

---

## 6. Sources

1. Magnific connector catalogue and `simulate_cost` (`magnific_start`, `video_models_list`, `video_modify_models_list`, `video_upscale_models_list`, `video_speak_models_list`, `video_vfx_list`, `images_models_list`, tool descriptions), read 23 Dec 2026 [official].
2. Magnific pricing: https://www.magnific.com/pricing (read 23 Dec 2026).
3. Higgsfield pricing: https://higgsfield.ai/pricing.md (updated 23 Dec 2026); Higgsfield `estimate_video_cost` quotes, 23 Dec 2026.
4. Google Flow credits help: https://support.google.com/flow/answer/16526234
5. Google AI subscriptions after I/O 2026: https://blog.google/products-and-platforms/products/google-one/google-ai-subscriptions/
6. Runway pricing: https://runway.com/pricing.md (updated 23 Dec 2026).
7. Kling credits policy: https://kling.ai/docs/point-policy ; Kling pricing guide (third party): https://www.eesel.ai/en/blog/kling-ai-pricing
8. Arena image-to-video leaderboard (21 Dec 2026): https://arena.ai/leaderboard/image-to-video
9. Arena text-to-video leaderboard (21 Dec 2026): https://arena.ai/leaderboard/text-to-video
10. Artificial Analysis image-to-video leaderboard: https://artificialanalysis.ai/video/leaderboard/image-to-video
11. MarkTechPost, "Best AI video generation models 2026" (13 Nov 2026): https://www.marktechpost.com/2026/11/13/best-ai-video-generation-models-2026/
12. Magic Hour, "Best AI lip sync tools" (checked 15 Dec 2026, vendor-written): https://magichour.ai/blog/best-ai-lip-sync-tools
