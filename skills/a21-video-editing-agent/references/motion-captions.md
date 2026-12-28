# Motion, captions, text on screen and simple VFX

State as of 23 Dec 2026. Re-check facts marked [reported] or [to verify] online before relying on them.

Use this file in V2 (plan: caption script, style sheet, graphics list; shown in the Approval 1 finishing plan) and V4 (finishing: build and check captions and graphics). Evidence marks: [established] craft or official docs; [research] study; [reported, date] trade or vendor data; [to verify] test before trusting.

**Ground rule for every graphic: it needs a motive.** It explains, it emphasises, or it shifts the emotion. If it does none of these, cut it. The plain cut is still the best transition. [established]

---

## 1. Motion basics: easing and timing in frames

**Rule.** Nothing that moves position or scale moves at constant speed. Things entering ease out (fast start, soft landing); things leaving ease in (soft start, fast exit). [established; Thomas and Johnston's principles of animation, School of Motion]

**Why.** Real objects have mass; linear motion reads as mechanical and cheap.

**Working numbers** (30 fps: 1 frame ≈ 33 ms; 25 fps: 40 ms) [established craft range; exact values are convention]:

| Element | Entry | Exit |
|---|---|---|
| Caption word pop | 3 to 6 frames | cut or 2 to 3 frames |
| Lower third | 10 to 15 frames | 8 to 12 frames |
| Title or chapter card | 15 to 24 frames | about 70 to 80% of entry |
| Callout draw-on (arrow, circle) | 8 to 12 frames | 6 to 8 frames |
| Logo sting | 1.5 to 3 s total | — |

More rules:
1. Linear only for opacity fades, tickers and progress bars.
2. Overshoot on a pop: about 105 to 115%, settling to 100% over 2 to 4 frames. Premium or corporate brands: little or none.
3. Several elements entering: stagger 2 to 4 frames each, so the eye reads them in order. One thing asks for attention at a time.
4. Exit faster than entry.
5. Never make the viewer read text *while* it is moving.
6. Curves to start from: standard ease-out cubic-bezier (0, 0, 0.2, 1); emphasised decelerate (0.05, 0.7, 0.1, 1); emphasised accelerate for exits (0.3, 0, 0.8, 0.15). [reported, Material 3 values via secondary sources; to verify]

**By video type.** Reels and Shorts snappy; YouTube long medium, one consistent package; founder story slow fades that never compete with emotion; business story premium and restrained.

**How Claude does it.**
- ASS: `\t(t1,t2,accel,tags)`; accel below 1 gives ease-out, above 1 ease-in.
- FFmpeg expressions: ease-out cubic is `1-pow(1-t/T,3)` inside `overlay` or `crop` expressions.
- Check: extract about 10 frames across each graphic's entry and confirm the step sizes shrink towards the end and nothing jumps.

**Mistakes.** Every effect in one video; default "easy ease" everywhere; moves too slow for Reels.

### 1.1 Rules against "slop" motion
From the measured rules of the Motionmaxxing project (Apache 2.0), rewritten in our words. They were measured on Western launch films, so they are defaults that the owner's `taste.md` can override (a festive Indian brand may want warmer, slower holds) [reported; calibrate]:
1. A typical move takes about 10 frames, about a third of a second.
2. Things arrive by slowing into place (ease-out) and leave by speeding away (ease-in).
3. Nothing grows out of zero size: an element arrives slightly oversize and settles, or slides in from an edge.
4. Overshoot is rare and small.
5. Most entries are moves, not plain fades.
6. Cut on motion: a change lands while something is moving, not on a dead frame.
7. On Reels and Shorts, after the ask lands, the last moving beat holds about 0.6 to 1.4 s, then the video ends. Text cards keep their reading time (section 6), and YouTube end screens and the logo sting (section 8) keep their own lengths.
8. No screen furniture by habit: no corner brand labels, item counters, timecodes, progress bars or fixed side panels unless the plan lists them for a reason (QC 5.16). The list-Reel "2/3" counter (section 6) is planned signposting and stays.
9. One hero per frame: one element asks for attention at a time.

### 1.2 Depth, speed and word hits [reported, one creator's test of chat-directed AI motion editing, Dec 2026; method only]
Flat, one-speed motion is what makes AI motion graphics look cheap. Four rules for every Graphics Kit sequence:
1. **Speed with weight:** a move starts sharp and slows as it lands (section 1). On the fastest frames of a big move, add a light motion blur in the direction of travel (about 2 to 6 px), back to zero before it lands, so text is never read blurred. Small moves and caption pops get none.
2. **Depth by layers:** a hook, title or graphic sequence over a still or plate is built in 2 or 3 layers (background, graphic, foreground accent). A slow camera push-in (about 100 to 106% across the shot) with **parallax**: the background moves about half as much as the graphics in front, so the shot feels 3D. Never on a real person's face, and not on every shot: hooks, chapter openers and title cards only.
3. **Word-locked hits:** every graphic entry, highlight and on-screen word starts on the spoken word, set from the Whisper word time (section 9.1), never by eye, within the same 2 frames as captions (section 11). A hit half a second late reads as broken.
4. **One look across the sequence:** one font pair and the theme colours throughout. An effect that appears once and never again (a lone 3D flip, a stray gradient) is cut in the polish pass, not kept as "extra".

### 1.3 Graphics that draw the words [reported, two creators' published Claude editing skills for talking-head motion, studied Dec 2026; method only, their looks, art and scripts not copied]
These rules apply to every graphic scene on a talking head (Reels, Shorts, YouTube hooks). The punch-in limits stay in `editing-craft.md` 3.2, and the business theme stays in `graphics-kit.md`. When two rules clash, the order is: the owner's ask, then sync with the voice, then a clear face, then the business theme, then everything else.

1. **The sound-off test, per graphic.** For every phrase that gets a graphic, ask: what would the viewer see with the sound off? The graphic draws the phrase. "Everyone asks me one question" becomes a ringing phone and question marks. "Back then" becomes a year that winds back. "All day waiting" becomes a clock running from 9 to 5. "Five steps" becomes steps that open one by one on their words. A label that only repeats the word is the last choice. If a graphic draws nothing, it is decoration: cut it and stay on the face.
2. **Real is real.** Use the real post, app, review, product and the owner's own clips. Never draw a fake post, comment, number, logo or document. If an app has to be redrawn because there is no screenshot, keep it simple and say so in the finishing plan. When a real interface is shown, 4 to 8 true small details (time, file name, labels) make it believable, and three grey boxes make it look like a sketch.
3. **The person is fixed.** Never cover the eyes or the mouth. The person is at full size from the first frame of a shot and never pops, grows in or shrinks out: the graphics around them do the arriving. Never add a push on a cut-out head on top of a camera push, because the two multiply.
4. **Every join has a reason, written in the plan.** Each graphic join in the V2 graphics list names one of these reasons:
   - an object becomes the next world (a red phone becomes the red ground);
   - a wipe that belongs to the new scene;
   - the camera goes through something (a window, a lens, a screen);
   - the person stays and the world behind them changes;
   - the same place and size (one shape lands exactly where the last one was);
   - the camera follows a look or a movement;
   - a plain hard cut back to the face when the idea is finished.

   If no reason fits, reorder the scenes or cut to the face. Never use the same entrance or wipe twice in a row, and never fade between graphic scenes. Nothing leaves the frame empty before the next scene is there.
5. **A hold is never a still.** While a graphic scene is held, the camera keeps a slow eased move (never more than about 4 to 5% of the frame in one frame), the footage keeps playing, and something inside the hero keeps happening: a line being marked, a counter ticking or a word being typed. To check, compare two frames 12 apart in the middle of the scene. If the hero's outer corner moved less than about 1.5% of the frame width, the scene stands still.
6. **One hero, with size contrast.** The hero is clearly the biggest thing on screen, about 3 times the next item where the scene allows. Show screens and posts large and cropped by the frame edge, never as a small window in an empty middle. A group, such as three posts, counts as one hero: one item is readable, and the others sit behind it in depth.
7. **Type.**
   - At most three voices of type in a video: the big title, one accent plate in the theme colour, and the small captions.
   - Only the words a person would remember go big (up to about 5 of our own words next to the hero). Everything else said stays a small caption.
   - Captions sit at chest height or beside the head and never on the chin or mouth.
   - A title behind the person needs a clean cut-out (check the hair and hands), and the head must not hide a letter the word needs. Otherwise the title goes beside the person.
   - Motion blur (1.2) never touches type.
8. **Rhythm.**
   - A device works once. The second use must mean something (the same frame at the end as at the start), and a third use is a template.
   - After three fast scenes comes one calm one: the speaker close, with no title, for 1 to 2 s.
   - The offer and the call to action are said by the face alone, with no graphic competing.
   - One scene is clearly the strongest, usually past the middle, and the scene before it is quieter.
9. **Stills before motion.** Before animating, make one still per graphic scene and lay them out on one sheet. Judge each still as a thumbnail: is the hero big, and does it look like a slide? Redo the two weakest stills from scratch, not by nudging them. Frame 0 is the thumbnail: eyes open and something already happening.
10. **Generated shots come last.** They are an addition, after the edit works without them, inside `ai_budget_per_video` (`ai-models-map.md`).
    - Good uses: a vantage nobody could film, or a second angle of the speaker in the same place, clothes and light.
    - Never: the speaker in an invented past or costume, or text inside a generated picture.
    - The voice is always the recorded one.
    - Before use: remove repeated frames (they cause the stutter), and check the lips against the real take. Up to 0.08 s off is unseen. More than 0.12 s off means use a wider size, only the good part, or another take.
    - Never slow a clip below 0.8×.
    - Cut before the clip's last half second, which is its weakest part.
11. **The owner's words, translated into fixes** (used in review rounds, `workflow-tools.md` 3.2):

    | The owner says | The fix |
    |---|---|
    | "Khaali lag raha hai" (empty) | Add a real clip, photo or cut-out of what the words say, not decoration |
    | "Jhatke lag rahe hain" (jerky) | Longer, overlapping moves |
    | "Slow hai" | An accent on a strong word, before speeding anything up |
    | "Sasta lag raha hai" (cheap) | Remove effects, bold text and frames first |
    | "Scenes ka koi logic nahi" (no logic) | Go back to the join reasons (rule 4) |

---

## 2. Captions: style now

**What is current** [reported, Dec 2026, mostly caption-tool vendor blogs; directional only]:
- Word-by-word, or 2 to 3 words at a time synced to speech, is the norm for Reels and Shorts. Full-sentence static blocks look dated on short-form.
- The bold yellow all-caps "Hormozi" look is called saturated by some vendors; the named successor is cleaner: white or off-white base, one brand-colour highlight word, medium-bold, little motion. Verify in the Trend Pulse scan of the owner's niche (see `platforms-now.md`), not from vendor claims.
- Vendor watch-time uplift numbers (for example "+34%") have no published method. Ignore them.

**Why captions are the default.** Many viewers watch muted in public (Verizon–Publicis 2019 survey) and captions aid comprehension and memory (Gernsbacher 2015 review, contested for native speakers) [research]. No India study exists. Always caption Reels, Shorts and ads; keep founder-story captions quiet.

**Style table** (A21 working defaults for 1080×1920 and 1920×1080; test, these are not platform rules):

| Setting | Reels and Shorts | YouTube long (16:9) | Founder story | Business story |
|---|---|---|---|---|
| Words on screen | 1 to 4, one phrase | subtitle line ≤ 42 chars, ≤ 2 lines | 3 to 7 words, one line | social versions: 1 to 4, refined; 16:9 master: none or minimal, with an SRT |
| Animation | highlight word, small pop 3 to 6 frames | none | gentle fade | fade only |
| Size | font about 70 to 110 px in a 1920-high frame (about 6 to 8% of height for mid-range phones) | about 4 to 5% of height (45 to 55 px) | medium | small, refined |
| Weight | 700 to 900 | regular or medium | medium or semi-bold | light or regular brand font |
| Edge | 4 to 8 px outline, shadow or semi-transparent box | 2 to 3 px outline or box | soft shadow | shadow or scrim |
| Highlight | one meaning word per phrase, brand accent | none | rare, the emotional word only | none |
| Position | centre about 60 to 70% from top, inside safe box | bottom centre inside 90% title-safe | lower third | lower third or centre |

**Rules.**
1. **Break at real pauses first, then on meaning, not word count.** A caption chunk never runs across a pause of more than about 0.3 s in the word timings; the pause ends the chunk. Never split an adjective from its noun, a first name from a surname, or a verb from its helper ("kar raha hai" stays together). [established, Netflix line-break rules]
2. **Reading speed.** English and Roman Hinglish ≤ 17 characters per second; Devanagari Hindi ≤ 22 (Netflix Hindi guide; SDH up to 25). Max 42 characters per line, 2 lines. [established]
3. **Minimum on screen 0.3 s** per word or chunk, even if spoken faster; hold the last chunk of a sentence a little longer. [established convention]
4. **One highlight colour plus the base colour.** Highlight the number, the result or the pain, never filler.
5. **Numbers as digits** on social ("₹5 lakh", "3x"), unlike formal subtitling. [established for social]
6. **Emoji:** at most one on a key word every few lines; none for premium or B2B brands.
7. **YouTube long:** burned-in is optional; always upload an SRT too. Reels and Shorts: burn in, because in-app auto captions vary, especially for Hindi. **Business stories:** captions burned in on every social version (refined style, little motion); the YouTube or website master may stay clean with an SRT.
8. **Devanagari has no capitals.** "All caps" does nothing; emphasise with weight and size.
9. **Sync within 2 frames** of the word timestamps; word highlight makes any drift obvious.

**How Claude builds them.**
1. Transcript with word timestamps (section 9); when an approved script exists, its words aligned to those timings (9.1).
2. Correct against Business HQ: brand and product names, prices, numbers, people and places. The per-business vocabulary lives in the kit's `glossary.md` and `spelling.md` (`07 Projects/A21 Video kit/`).
3. Group into phrases (rules above), then write the ASS file (section 4).
4. Every on-screen price, number and name goes on the Approval 1 confirm list (the **caption proof**: text with timestamps), so the final render carries only confirmed text.

**Checks.** Script-check every event: characters per second, duration ≥ 0.3 s, position inside the safe box. Extract 6 to 10 frames at caption changes: clipped text, broken conjuncts, contrast on bright shots, caption over face or mouth. Scale a frame to 360 px wide and check it is still readable.

**Mistakes.** Captions over the mouth or under the app's buttons; the owner's own brand name misspelt; every word a different colour; rainbow captions.

---

## 3. Roman Hinglish or Devanagari: chosen from the ICP

There is no independent Indian study comparing the two. [to verify] It is set once at setup in `languages` in the kit's `settings.md`, from the ICP; per video A21 follows it:

| ICP | Caption script |
|---|---|
| Speaks and types Hinglish, city audience, roughly under 40 | Roman Hinglish |
| Hindi-first, tier-2 and tier-3, traditional, devotional, government or education | Devanagari |
| English-dominant speech, metro or B2B | English |

Notes:
- Most urban social users type Hindi in Roman script [reported, weak data]. Instagram added Devanagari fonts for Reels text (reported Nov 2025), so Devanagari is normal on-platform.
- Mixed script (Hindi in Devanagari, English words in Roman, as Whisper and Sarvam `codemix` output) is accurate but looks messy in big word-by-word captions. It suits YouTube subtitle-style captions.
- Never mix scripts inside one video's burned captions unless it is a deliberate subtitle style.
- Roman Hinglish: fix spellings once ("hai", "hain", "nahi", "kya") in the business's `spelling.md` in the kit folder (`07 Projects/A21 Video kit/`), and keep them. Names and brand terms go in the kit's `glossary.md`.
- Caption the speech as spoken. Do not turn Hinglish speech into formal Hindi.
- Netflix writes English words in Devanagari (वेरी सॉरी); that is formal subtitling, not social style.

**Regional languages.** When the ICP speaks Gujarati, Marathi, Punjabi, Bengali, Tamil, Telugu, Kannada or Malayalam, caption in that language and its own script, unless the ICP types it in Roman.
- **Transcription:** Whisper large-v3 handles these less well than Hindi. Check a sample, and for weak results use Sarvam or AI4Bharat models (online, only within `uploads` in `settings.md`: only if local fails, never for patients or children). Always proofread with the owner or a native speaker before the final.
- **Fonts:** a licensed font with the script's glyphs, glyph-checked like Devanagari (section 9.1). For example, the Noto Sans families (OFL): Gujarati, Gurmukhi, Bengali, Tamil, Telugu, Kannada, Malayalam. Mukta covers Devanagari and Latin only. The font goes into the business theme (`graphics-kit.md`).
- **Word groups:** these scripts render wider; drop to 1 or 2 words per group and check line breaks against the safe zone.
- **Mixed audiences:** burn one language in; give the other as an SRT on YouTube. Never two burned languages.

---

## 4. Devanagari rendering: ASS + libass + HarfBuzz

**The problem.** Devanagari needs shaping: conjuncts (क्ष, त्र, ज्ञ, श्र), the short i-matra that displays before its consonant (कि), reph (र्क), nukta, anusvara and chandrabindu placement. Without shaping, letters draw in typed order and break. FFmpeg tickets #8738 and #9200 show this exact failure on builds without HarfBuzz. [established]

**Rule.** Burn captions with the `subtitles` (or `ass`) filter, which uses libass with HarfBuzz shaping. Use `ffmpeg-full` (it ships libass 0.17.x, HarfBuzz, FreeType, fontconfig and whisper); the plain Homebrew `ffmpeg` formula cannot burn captions or draw text. [established, checked 23 Dec 2026] Use `drawtext` only for simple static labels, and only after the test line passes. [to verify on our build]

**Project fonts.** Copy font files into the project `fonts/` folder (from the Studio's `07 Graphics & Assets/Fonts/`, where only fonts that passed the glyph check (9.1) and are licensed for video are kept, `workflow-tools.md` 4.1) and always pass `fontsdir=`, so the render never depends on system fonts. All below are SIL Open Font License 1.1 on Google Fonts, free for commercial video:
- **Noto Sans Devanagari**: widest coverage, many weights; the safe default.
- **Mukta**: modern, friendly, 7 weights including ExtraBold; good for bold Reels.
- **Hind**: clean, 5 weights.
- Also: Baloo 2 (playful, heavy), Tiro Devanagari Hindi or Noto Serif Devanagari (premium serif).
- Mukta, Hind and Noto include matching Latin, so mixed text keeps the same weight and x-height. Many Latin brand fonts have no Devanagari: pair them with one of these.

**Render the conjunct test line first**, once per machine and once per new font or style:
`क्षत्रिय श्रद्धा कि र्क ज्ञान हिंदी`
Extract the frame and look: matras attached, i-matra before its consonant, reph on top, conjuncts joined. A libass "font not found" warning counts as a failure. If anything looks wrong, try `shaping=complex` in the filter. For a reference, render the same line in a browser with the same font and compare.

**Devanagari typography.**
- Line height about 1.3 to 1.5 times; the headline bar and matras need room.
- No letter-spacing (it breaks the headline bar). No italic, no faux bold.
- Outline above about 6 to 8 px fills the small counters; prefer a medium outline plus shadow, or a box.

### Commands to test on first use

```bash
# confirm the build has what we need
ffmpeg -hide_banner -buildconf | grep -E "libass|libharfbuzz|libfreetype|libfontconfig|whisper"

# burn an ASS caption file with project fonts
ffmpeg -i in.mp4 -vf "subtitles=caps.ass:fontsdir=./fonts" -c:a copy out.mp4

# pull frames around a caption change for checking (here 12.0 to 12.5 s)
ffmpeg -ss 12.0 -t 0.5 -i out.mp4 -vf fps=30 check_%03d.png
```

### ASS timing traps
1. Set `PlayResX: 1080` and `PlayResY: 1920` (or 1920/1080) in `[Script Info]` so style numbers equal pixels.
2. Colours are `&HAABBGGRR`: alpha, blue, green, red. Writing RGB order is the most common colour bug.
3. `\k` and `\kf` durations are **centiseconds**, running in sequence from the line start.
4. `\t(t1,t2,...)` times are **milliseconds from the event start**, not from each word. Mixing these units is the most common timing bug.
5. **Robust word pop: one ASS event per word state.** Each event shows the whole phrase with the current word styled (colour, `\fscx`/`\fscy` with `\t`) and its own start and end. Simpler and more reliable than stacking `\k` and `\t` maths.
6. Alignment numbers: 2 bottom centre, 5 middle centre, 8 top centre. Useful tags: `\pos`, `\an5`, `\fad(in,out)`, `\bord`, `\shad`, `\blur`, `\1c`, `\3c`, `\alpha`, `\fs`.
7. Adjacent events must not overlap by a frame, or two phrases flash together; check end of one ≤ start of next.

---

## 5. Safe zones

Platforms publish safe zones **for ads** only; organic Reels and Shorts carry the same overlays, so the ad numbers are the best reference. [established] Margins vary by guide; re-check against a current app screenshot each quarter.

**9:16 at 1080×1920:**

| Platform | Top | Bottom | Left | Right |
|---|---|---|---|---|
| Instagram and Facebook Reels | 14% (≈269 px) | 35% (672 px) | 6% (≈65 px) | 6% (≈65 px) |
| Reels ad with disclaimer | — | 40% (768 px) | — | — |
| YouTube Shorts | 288 px | 672 px | 48 px | 192 px (buttons) |

[reported, 2026: Meta Ads Guide and Google Ads safe-zone image via Socialync summaries]

**A21 default safe box (clears both): x 65 to 888, y 288 to 1248.** All key text, logos and faces go inside it. For organic-only style, a caption baseline may drop to about y = 1500, keeping the right 192 px clear. Check on the phone.

**Profile grid:** Reels show on the grid cropped to 3:4 (1080×1440), losing about 240 px top and bottom [reported, 2026; some guides say 4:5]. Cover text and face go in the central 3:4 area.

**16:9 at 1920×1080:** title-safe 90% (keep text ≥ 96 px from the sides and ≥ 54 px from top and bottom), action-safe 93% (SMPTE ST 2046-1; Netflix uses the same). Avoid the bottom strip where player controls appear on hover. **YouTube end screen:** video must be at least 25 s; up to 4 elements in the last 5 to 20 s; keep the last 20 s free of key graphics in the end-screen areas. [established]

**Claude check.** Make transparent safe-box overlay PNGs once (`drawbox`) for 9:16 and 16:9. Overlay on extracted frames to make a check image. Script-check every ASS `\pos` and margin, and every overlay x/y, against the box.

```bash
# commands to test on first use: draw the 9:16 safe box on a frame
ffmpeg -i frame.png -vf "drawbox=x=65:y=288:w=823:h=960:color=red@0.8:t=4" frame_safe.png
```

---

## 6. Lower thirds, titles, callouts and layouts

**Lower thirds.**
- Two lines at most: name (bold), then role or business (regular, about 60 to 70% of the name size).
- On 16:9, inside title-safe, baseline about 80 to 90% down the frame.
- Enter 10 to 15 frames after the speaker starts; never on a shot's first frame. Stay 4 to 6 s.
- Vertical: above the caption zone, or merged into the first caption.
- Show a customer's or employee's name only with their consent.

**Title and chapter cards.** Readable for at least 2 s plus 0.3 s per word. Brand font, lots of space. Chapter titles also go in the YouTube description. **Signposting** (chapter cards for long video, a small "2/3" corner counter for list Reels, the same short sound sting each time) is in `playbook-youtube-long.md` 9 and `playbook-reels-shorts.md` 9. A counter is a persistent small element (brand font, inside the safe box, top-left or top-right clear of Shorts buttons), changed on the frame the new item is said. Because it is planned signposting, the no-screen-furniture rule (1.1, rule 8) allows it.

**Hook text (Reels and Shorts).** A 3 to 7 word headline in the top-middle of the safe box for the first 1 to 3 s, matching the spoken hook. It can double as the cover text. [reported, common practice]

**Callouts** (arrow, circle, a number popping in): one at a time; it points to what is visible or being said *now*; on screen 1.5 to 3 s; draw-on 8 to 12 frames.

**Progress bars.** No published test shows they help. [to verify] Only for list and tutorial videos, never stories; thin (8 to 12 px), brand colour, away from the app's own bottom progress line.

**Punch-ins (digital zoom on talking heads).** [established]
1. Change scale by at least 1.2x between neighbouring cuts (100% to 120% or more), or the cut reads as a mistake.
2. Quality limit: from a 1080p source at most about 1.25x; from 4K into 1080 up to 2x. Check source resolution with `ffprobe` first. A 9:16 crop from 16:9 4K already uses most of the headroom.
3. After the zoom, eyes near the upper-third line; never crop the chin at the mouth.
4. Hard punch-in on the cut is cleanest; slow push-in 100 to 108% over 3 to 8 s for a founder-story emotional beat; snap zoom rarely. The impact punch with its zoom SFX and the slow push across a long talking stretch (5 to 10%, unnoticed) are in `editing-craft.md` 6.3.1, with the jitter-free command.
5. Frequency: Reels a visual change every 2 to 4 s; YouTube long every 5 to 15 s; founder story only where emotion turns. [reported]

**Speed ramps.** On B-roll and action only, never over speech. Clean slow motion needs a high-frame-rate source: 0.5x from 60 fps is clean, from 30 fps it stutters (FFmpeg `minterpolate` is slow and leaves artefacts). In FFmpeg, split into short segments with stepped `setpts` speeds; for smooth curved ramps, mark them in the edit sheet for the human editor in DaVinci Resolve. [established]

**Split screen and picture-in-picture.**
- Split screen for before and after, two options, or a reaction. In 9:16, top and bottom halves (1080×960 each), captions on the dividing line, inside the safe box.
- PiP speaker: 25 to 35% of frame width, top-left (Shorts: never right side), 2 to 4 px brand border or soft shadow. In a commentary layout the speaker keeps at least 40% of the frame. [reported]
- FFmpeg: `vstack`, `xstack`, `overlay`, `scale` plus `pad`, PNG masks for rounded corners.

### 6.1 Document and archive animation

For the owner's real bills, old photos, certificates and newspaper cuttings (what to collect and the honesty rules: `filmmaking-broll.md` 4.4). The look follows Vox and Johnny Harris's way of making archive move [own, observed]: a slow push-in, one highlight on the line that matters, a paper texture, a soft sound. Never fabricate a document; AI-made documents are never used as evidence.

**Order of work** (each step checked on a frame before the next):
1. **Blur private data on the still first**, so the blur moves with the paper. Box coordinates are read off a frame of the photo:
```bash
# blur one box (X,Y,W,H in the photo's pixels); gblur works on boxes of any size (boxblur=25 fails on boxes under about 100 px high)
ffmpeg -i work/assets/docs/doc01.jpg -filter_complex "[0:v]crop=W:H:X:Y,gblur=sigma=20:steps=3[b];[0:v][b]overlay=X:Y" -frames:v 1 work/assets/docs/doc01_safe.png
# two or more boxes in one pass: split, blur each crop, overlay in turn
ffmpeg -i work/assets/docs/doc01.jpg -filter_complex "[0:v]split=3[base][s1][s2];[s1]crop=W1:H1:X1:Y1,gblur=sigma=20:steps=3[b1];[s2]crop=W2:H2:X2:Y2,gblur=sigma=20:steps=3[b2];[base][b1]overlay=X1:Y1[t];[t][b2]overlay=X2:Y2" -frames:v 1 work/assets/docs/doc01_safe.png
```
   For account, phone or GST numbers a solid box (`drawbox=x=X:y=Y:w=W:h=H:color=black:t=fill`) is safer than a blur. Check the result at full size.
2. **Highlight and push-in** from the blurred still. The highlight is drawn first, in the photo's own pixels, so it stays on the line; it appears at 1.5 s. The still is then fitted into a large canvas of the video's shape (zoompan stretches anything of another shape) so the slow zoom neither distorts nor jitters:
```bash
# 6 s at the project rate (25 here); push from 100% to about 125%; highlight box HX,HY,HW,HH in the original photo's pixels
ffmpeg -loop 1 -framerate 25 -t 6 -i work/assets/docs/doc01_safe.png -filter_complex "[0:v]drawbox=x=HX:y=HY:w=HW:h=HH:color=yellow@0.35:t=fill:enable='gte(t,1.5)',scale=4320:7680:force_original_aspect_ratio=decrease,pad=4320:7680:(ow-iw)/2:(oh-ih)/2:color=white,setsar=1,zoompan=z='min(1+0.0017*on,1.25)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=25,format=yuv420p[v]" -map "[v]" -c:v libx264 -crf 17 -preset medium work/edit/doc01_push.mp4
```
   For a 16:9 video use `scale=7680:4320:force_original_aspect_ratio=decrease,pad=7680:4320:(ow-iw)/2:(oh-ih)/2:color=white` and `s=1920x1080`. If the highlight is far from the centre, aim the push at it instead of the centre (set `x` and `y` toward the highlight). A landscape document in a 9:16 frame sits on a paper-texture or blurred background (the blurred-pad layout in `ffmpeg-cookbook.md` 5.5) rather than being cropped so far that the key line is lost.
3. **Paper texture** (optional): a licensed texture image under the document at low opacity, logged in `licences.csv`; or light grain for old photos. Not on certificates, where clarity matters more.
4. **Sound:** one soft paper or page sound from the kit's SFX library on the entry, below speech; never a whoosh.
- **Timing:** 4 to 8 s per document, push speed about 100 to 125% over that time, the highlight on screen while the line about it is said; only one document moves at a time.
- **Checks:** blur still covers the data at every frame (first, middle, last at full size); the highlighted text is readable at 360 px wide; numbers and dates shown match the confirm-with-owner list; QC 7.5.

---

## 7. Green screen, simple VFX and what looks cheap

**Chroma key** [established, FFmpeg docs]:
- Use `chromakey` (YUV, suits filmed green); `colorkey` only for flat synthetic backgrounds.
- Start similarity about 0.10 to 0.15, blend about 0.05 to 0.10. Raise similarity until the fringe goes; lower it if hair or clothes vanish. Then `despill` (type green).
- Phone footage (4:2:0, noisy) keys poorly; an evenly lit smooth screen matters more than settings. A light `hqdn3d` before keying may help. [to verify on real clips]
- **Usually better: AI background removal** without a green screen (Magnific `video_remove_background`, HeyGen, Higgsfield) — paid, so listed with its cost in the Approval 1 finishing plan, inside `ai_budget_per_video`. Then match light and colour temperature to the new background and add a slight background blur.

```bash
# commands to test on first use: key a green-screen clip over a background
ffmpeg -i bg.mp4 -i fg_green.mp4 -filter_complex \
"[1:v]chromakey=0x00FF00:0.12:0.07,despill=type=green[fg];[0:v][fg]overlay=shortest=1" out.mp4
```

**Simple VFX that work:** subtle grain; gentle vignette; one light leak in a celebration piece; blur-to-sharp reveals; clean animated numbers or maps; text behind the person (needs an AI person matte). Screen replacement and tracked text go to the human editor.

**What looks cheap** [reported, wide editor agreement]: stock slide and spin transitions; overused zoom transitions; flame or anime overlays; glitch on serious brands; lens flares; bad key edges; more than 2 fonts; template lower thirds; rainbow captions.

**Honesty.** Realistic AI scenes, AI people, or a cloned voice saying new words need a platform AI label (see `platforms-now.md`). Never present AI people as real customers.

---

## 8. Brand kit to a motion style sheet, approved once

Turn the Business HQ brand kit into a motion style sheet once, at the one-time setup (with the business theme, `graphics-kit.md` 1). Every plan reuses it:

1. **Colours.** Primary (bars, backgrounds), accent (the single caption highlight and callouts), neutral (caption base, usually white or off-white), dark (outline, shadow). Caption text against its outline or box at least 4.5:1 contrast; pure brand red or yellow text with no outline fails on varied footage.
2. **Fonts.** At most two families: one display (titles, hook), one text (captions, lower thirds). If Hindi captions are planned, it must have Devanagari or be paired with Mukta, Hind or Noto Sans Devanagari.
3. **Logo.** Sting of 1.5 to 3 s (scale 96 to 100% with ease-out and fade, or a mask reveal) at the end of YouTube long and business stories. On Reels skip the opening logo (it costs the hook); handle in the closing frame; optional corner watermark at 60 to 80% opacity inside the safe box, top-left safest, only if listed in the finishing plan approved at Approval 1 (1.1 rule 8), and never in the same corner as a list-Reel counter. Never stretch or recolour the logo against the brand guide.
4. **Motion personality.** One of: calm or premium (slow ease-outs, no overshoot), friendly (small overshoot, rounded shapes), energetic (fast, more stagger). Use it for every graphic and across the series. **Picked once, at setup (`one-time-setup.md` step 5.4), show, don't ask:** render 3 short moving previews (3 to 5 s each, low resolution, the same lower third and caption line in each personality) and recommend the one that fits the speaker: their pace in words per second from the Whisper word timings, and their energy (loudness range, how much they move on the frames). A slow, calm speaker gets calm motion even in a loud niche. The pick is stored in the kit's `settings.md`, and every video reuses it without asking.
5. **Templates per business.** Save the ASS `[V4+ Styles]` block as `styles.ass`, and the caption style name in `settings.md`, in that business's kit folder (`07 Projects/A21 Video kit/`) for reuse. Built from its own brand kit; never shared between businesses.

**The style frame.** Render one still with caption (normal and highlighted word), lower third, title card and logo, in the chosen script and inside the safe box. The owner approves it once, at setup (stored in `settings.md`). Per video it is shown at Approval 1 only if the look changes. This one approval prevents most graphics revisions at Approval 2.

---

## 9. Transcription for captions

Captions, the cut list and B-roll timing all depend on word timestamps.

| Option | Strength | Script | Price (checked 23 Dec 2026) |
|---|---|---|---|
| **Local `whisper-cli` large-v3-turbo** with VAD — **the default** | Fast, small quality loss vs large-v3; no Hindi benchmark; private | Hindi in Devanagari, English mostly Roman, inconsistent | Free |
| Local whisper.cpp large-v3 with VAD | Good on clean Hindi; slower; can hallucinate on silence (VAD helps); private | same | Free; final captions when turbo accuracy is low |
| FFmpeg `whisper` filter | Same models inside FFmpeg | segment-level SRT or JSON only, no word highlight data | Free; needs `--enable-whisper` |
| AI4Bharat IndicWhisper | Hindi WER 13.6% avg on 7 benchmarks vs Google 23.9% (2023 paper); less tested on Hinglish | Devanagari | Free, MIT |
| **Sarvam Saaras v4** | Built for Indian code-mixing; modes `translit` (all Roman) and `codemix` (Hindi Devanagari, English Roman); use v4, not legacy v3 | chosen by mode | ₹0.49/min (₹0.59 with diarization); ₹100 free credit [reported]; word timestamps [to verify] |
| AssemblyAI STT-3.7 | Hindi–English code-switching (not on Universal-2) | mixed | $0.21/hour [reported] |
| Deepgram Nova-3 Multi, Google Chirp | no independent Hindi benchmark | mixed / Devanagari | $0.0052/min; $0.016/min [reported] |

**Method.**
1. **Default: local `whisper-cli` (whisper.cpp, comes with `ffmpeg-full`) with `large-v3-turbo`**, VAD and word timestamps. Footage never leaves the computer.
2. **Final captions:** if accuracy is low (many corrections, Hindi words wrong), re-run the caption passage with `large-v3`.
3. **Online engines** (Sarvam `translit` or `codemix`, about ₹0.5 for a 60 s Reel; AssemblyAI STT-3.7 as second choice) only within `uploads` in `settings.md`: only if local fails, and **never for footage showing patients or children**.
4. Always run Claude's correction pass against the kit's `glossary.md` and `spelling.md`.
5. **Measure accuracy on the owner's own voice** (no public Hinglish benchmark exists for stock Whisper): at the setup test video, hand-correct 60 s of the owner's speech, compute word error rate (wrong + missing + extra words ÷ words in the corrected text) for each engine tried, record the result and the chosen engine in the kit's `settings.md`, and use that engine for this owner. Re-test if the mic or setting changes.
6. Never "fix" a transcript in a way that changes what the owner meant.

### 9.1 Script words, Whisper timings, and the glyph check (V4)

From the subtitles skill in OpenAI's plugins repository, in our words.
1. **Script words, Whisper timings.** When an approved script exists (A3, A10, A18 or `founder-story.md`), the caption words come from the script, so names, brand terms, numbers and Hinglish spellings are right; the **timings always come from Whisper** on the video's own audio. Align line by line: match each script line to the transcript span that says it, then map script words onto Whisper's word times (same word count: one to one; otherwise spread the script words across that span's word times in order).
2. **Said differently on camera.** Where the owner said something other than the script (a different word, a dropped or added phrase, a different number), the caption follows **what was said**, because captions never change meaning, and the line goes on a "said differently" list with both versions and the timecode. A different number or claim also goes on the confirm-with-owner list. The owner sees the list on the Approval 2 review sheet (QC 5.13).
3. **Breaks at real pauses** (section 2, rule 1): a gap over about 0.3 s between words ends a caption chunk; then break on meaning within the 1 to 4 word or 42-character limits.
4. **Glyph check before burning.** List every distinct character in the caption and graphics text, then confirm the chosen font file covers each one. Devanagari letters, matras and the virama, the rupee sign ₹ (U+20B9), curly quotes and any emoji are the usual gaps. With fontconfig (installed with `ffmpeg-full` as a dependency; on Apple Silicon `/opt/homebrew/bin/fc-query` and `/opt/homebrew/bin/fc-list`, on Intel `/usr/local/bin/`; call the full path, because Claude's shell may not have that folder on PATH) [checked 23 Dec 2026 on the setup machine]:
```bash
# the font's coverage as Unicode ranges (look for 900-97f for Devanagari, 20b9 for ₹)
# a .ttc file holds several faces and prints one line per face: pick the face with -i <index> (0 = first)
/opt/homebrew/bin/fc-query -i 0 --format='%{charset}\n' fonts/Mukta-Bold.ttf > work/analysis/charset.txt
# fc-list sees only fonts installed on the computer, not the project fonts/ folder: use it to find an installed font
# that has ₹ and the parts of क्ष (क ् ष); ignore LastResort.otf (a placeholder font)
/opt/homebrew/bin/fc-list --format='%{file}\n' ':charset=20b9 0915 094d 0937' | grep -v LastResort | sort -u
# every character of the ASS captions checked against the charset; prints only what is missing, with its line
# (macOS awk cannot read hex, so this uses the perl that ships with macOS)
perl -CSD -ne 'BEGIN{open F,"<","work/analysis/charset.txt";my $cs=<F>;for my $x(split " ",$cs){my @p=split /-/,$x;push @r,[hex $p[0],hex $p[-1]]}} next unless s/^Dialogue:(?:[^,]*,){9}//; s/\{[^}]*\}//g; s/\\N/ /g; for my $c(split //){my $o=ord $c; next if $o<=32 or $seen{$o}++; my $ok=0; for my $q(@r){if($q->[0]<=$o&&$o<=$q->[1]){$ok=1;last}} printf "MISSING U+%04X %s in: %s",$o,$c,$_ unless $ok}' work/captions.ass
```
   Claude builds the character list from the ASS file at run time (in `work/`), checks each against the ranges (the command above), and lists any missing character with the line it is in. Graphics text (titles, lower thirds) is checked the same way. Apple's system fonts (Kohinoor, ITF Devanagari) are not copied into `fonts/` or a handoff pack; prefer open-licence fonts (Noto Sans Devanagari, Mukta, Hind) and log the font in `licences.csv`. A missing character is a fail (QC 5.14): pick a covering font from the kit or Google Fonts (`Noto Sans Devanagari` covers the most), or rewrite the text (digits instead of an unsupported sign). Coverage is not shaping: the conjunct test line (section 4) still runs for every new font or style.

---

## 10. Code-driven motion tools

| Tool | Use | Licence and price |
|---|---|---|
| **FFmpeg (ffmpeg-full) + ASS — the default for plain captions and simple overlays** | captions, labels, PNG overlays, crops and zooms, layouts, chroma key, grain, vignette, fades, `xfade`, whisper | Free (LGPL/GPL) |
| Motion Canvas | explainer animations and diagrams | MIT, free |
| Lottie | small animated icons and arrows | MIT player; each LottieFiles animation has its own licence |
| **HyperFrames 0.10.6 (pinned) + the Graphics Kit — the default for all motion graphics** (HeyGen) | HTML-to-video for animated charts, kinetic lower thirds, number cards, an animated end card, built through `graphics-kit.md`. Its timelines are GSAP timelines, so Claude follows the official **GSAP skills** (greensock/gsap-skills) when writing them: paused, seekable timelines, the right eases, no properties that force layout on every frame | Apache 2.0, no company-size limit, no render fee; local renderer only (a hosted route uploads); Node 22 and HyperFrames installed once at setup (`one-time-setup.md` step 2) |
| Huashu Motion | packaging a talking head with a transparent overlay (name plate, number cards, keyword captions, chapter cards) | MIT; optional; its "Made with" end tag switched off every time (`workflow-tools.md` 6.6) |
| Anidoodle | hand-drawn explainer inserts (a `feeling` or `contrast` picture, never `proof`) | Apache 2.0; optional (`workflow-tools.md` 6.6) |

**Rule.** Plain captions: FFmpeg + ASS. Every motion graphic: HyperFrames 0.10.6 through the Graphics Kit (`graphics-kit.md`), in the business theme, with the 1.1 motion rules. The other tools in the table are optional and used only if installed at setup; a new install is a hard stop (`SKILL.md`). Paid AI tools (Magnific, Higgsfield, HeyGen) only for a named effect, listed with its cost in the Approval 1 finishing plan and inside `ai_budget_per_video`. Smooth tracking, curved speed ramps and text tracked to surfaces go to the human editor via the DaVinci Resolve timeline and clip pack.

---

## 11. Checklist

**Setup once** (`one-time-setup.md`): `ffmpeg-full` build confirmed; whisper models plus VAD; Node 22 and HyperFrames 0.10.6; Graphics Kit theme and smoke test; project `fonts/`; conjunct test line passed; safe-box overlays made; motion style sheet, style frame and motion personality stored in `settings.md`.

**Plan, shown at Approval 1:** caption script from `languages` in `settings.md`; caption style per video type (from the kit's `settings.md` and `styles.ass`); every graphic listed with time, text, position, motive; on-screen prices, numbers and names on the confirm list; any paid tool with its cost inside the budget; cloud transcription only within `uploads` (never for patients or children).

**V4 checks:** the 1.1 motion rules and no unplanned screen furniture (QC 5.9, 5.16); the 1.2 rules (blur only on fast frames, parallax only where planned, every graphic hit on its word, no one-off effect); the 1.3 rules (every graphic passes the sound-off test, every join has its written reason, no held scene stands still, eyes and mouth never covered, no person popping or growing in); script words with Whisper timings and the "said differently" list; glyph coverage; phrases broken at pauses and on meaning; Hindi ≤ 22 cps; ≥ 0.3 s per event; one highlight word; sync ≤ 2 frames; all inside the safe box; frames checked at every caption and graphic; SRT exported; end-screen area clear.

## Myths
- "Captions add 80% completion": survey self-report, not a measured lift. The Facebook "+12% view time" has no primary source.
- "More zooms keep attention": past a point they tire viewers and look cheap.

## Sources
1. Aegisub, ASS override tags reference — https://aegisub.org/docs/latest/ass_tags/
2. FFmpeg filters documentation (subtitles, drawtext, whisper, chromakey) — https://ffmpeg.org/ffmpeg-filters.html
3. Homebrew, ffmpeg-full formula — https://formulae.brew.sh/formula/ffmpeg-full
4. Netflix, Hindi Timed Text Style Guide — https://partnerhelp.netflixstudios.com/hc/en-us/articles/115003196707
5. Netflix Backlot, Title Safe and Safe Action — https://backlothelp.netflix.com/hc/en-us/articles/4406208331923
6. Google Ads Help, vertical video safe zone — https://support.google.com/google-ads/answer/9128498
7. Socialync, Reels and Shorts safe-zone summaries — https://www.socialync.io/tools/safe-zones/instagram-reels
8. School of Motion (Joey Korenman), intro to the graph editor — https://www.schoolofmotion.com/tutorials/intro-to-the-graph-editor-in-after-effects/
9. Gernsbacher (2015), "Video captions benefit everyone", DOI 10.1177/2372732215602130
10. AI4Bharat, Vistaar and IndicWhisper — https://github.com/AI4Bharat/vistaar
11. Sarvam AI, speech-to-text output modes and pricing — https://docs.sarvam.ai , https://sarvam.ai/api-pricing
