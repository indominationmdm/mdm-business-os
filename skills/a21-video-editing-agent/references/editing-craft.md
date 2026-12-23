# The editing craft: cuts, rules, pacing, talking heads

State as of 23 Dec 2026. Re-check facts marked [reported] or [to verify] online before relying on them.

Use this file in V2 (edit plan, pace targets), V3 (rough cut: story) and V4 (fine cut: timing, punch-ins, J/L cuts). Claude cannot watch the cut: it judges with word-level transcripts, extracted frames either side of each cut, silence and loudness data, and scene detection on its own render. The owner's eyes and ears in the two reviews are the final test.

Evidence marks: [established] widely agreed craft or official docs; [research] studies; [reported, date] trade or creator data; [to verify] not confirmed.

---

## 1. Murch's Rule of Six

Walter Murch, *In the Blink of an Eye* (2nd ed. 2001) [established]. An ideal cut satisfies six things at once, weighted:

| # | Criterion | Weight | The question |
|---|---|---|---|
| 1 | Emotion | 51% | Is the cut true to what the viewer should feel now? |
| 2 | Story | 23% | Does it move the story forward? |
| 3 | Rhythm | 10% | Is it at a rhythmically right moment? |
| 4 | Eye trace | 7% | Does it respect where the viewer is looking? |
| 5 | 2D plane | 5% | Does it keep screen direction (left/right)? |
| 6 | 3D space | 4% | Does it keep where people are in the room? |

- **Why:** emotion alone outweighs the other five combined. Viewers forgive a mismatched hand if they are moved; they never forgive a perfect cut that feels dead.
- **Rule:** when all six cannot be met, give them up from the bottom: 3D space first, then 2D, then eye trace, then rhythm, then story. Never emotion.
- The percentages are a teaching device (Murch presents them half-playfully). Use them as an order of priority, not maths. Some editors argue eye trace deserves more weight on small screens [reported, 2018]; for 9:16 that argument is stronger.
- **By type:** Reels: rhythm and eye trace matter more in practice than 3D space. YouTube long: story clarity carries most cuts. Founder story: emotion dominates; keep the take where the voice breaks even if framing drifts. Business story: emotion plus music rhythm; keep 2D/3D continuity in process shots.
- **Claude check:** emotion is approximated, then confirmed by the owner. (a) Mark emotional beats in the transcript: pauses, laughter, loudness drops, words like "tab", "us din", "maa", "pehli baar". (b) Between takes of one line, prefer more pitch and loudness variation and fewer fillers, then confirm in frames that eyes are open and the expression fits the words. (c) Story is checked against the approved V2 plan.

### 1.1 Blink theory
Murch noticed actors tend to blink where he felt a cut should come. His idea: a blink is the mind's punctuation between thoughts, and a cut does the same job [established].
1. Cut at the end of a thought, not inside it: a clause or sentence end, or just after a key word lands.
2. Cut near (typically just before) where a fully engaged speaker would blink, not during the blink [reported].
3. Never end or start a shot on a half-closed-eye frame.
- **Claude check:** extract 3 frames before and after each cut; if eyes are closed or half-closed, move the cut 2 to 6 frames. Place cuts at clause ends from word timings.
- **Myth:** "always cut on a blink". The blink marks where a thought ends; it is not a trigger.

---

## 2. Dmytryk's seven rules, as checks

Edward Dmytryk, *On Film Editing* (1984) [established]. Summarised in our words, each with the check Claude runs.

| # | Rule | Claude's check |
|---|---|---|
| 1 | Never cut without a positive reason. | Every cut in the edit list carries a reason code: `filler`, `gap`, `new-idea`, `emphasis`, `show`, `beat`, `emotion`, `cover`. No code, flag it. |
| 2 | When unsure of the frame, cut long rather than short. | Rough cut (V3) leaves a few extra frames at each end; tighten only in V4. |
| 3 | Cut in movement where possible. | Prefer cut points with high frame-difference on both sides (gesture, head turn, hand reach). |
| 4 | Fresh beats stale. | Flag any shot running more than about 1 s past its last word or end of visible motion (silence detection plus frame difference). |
| 5 | Begin and end scenes on continuing action. | Reels and Shorts start mid-sentence or mid-action on the strongest line; no "Hello doston", logo or greeting first. |
| 6 | Cut for values, not matches. | When a better performance has a continuity mismatch, the performance wins. Note the choice in the edit sheet. |
| 7 | Substance first, then form. | Effects, transitions and graphics come after the story works as a radio edit. |

Rule 1 is the cure for "cut every two seconds because it's a Reel": every cut in a Reel still needs a reason.

---

## 3. Invisible editing and continuity

[established; Dancyger; O'Steen, *The Invisible Cut*] The classical style: establishing shot, then closer; shot/reverse shot; eyeline matches; match on action; consistent screen direction; the 180 and 30 degree rules. The viewer follows the story and does not notice the cuts.

**Why it works** [research]: Tim Smith's Attentional Theory of Cinematic Continuity (2012): viewers see detail only where they look; continuity cues (motion, gaze, pointing, sound) steer attention across the cut so the new shot matches expectation. In Smith and Henderson (2008), viewers missed many cuts ("edit blindness"): about a quarter of same-scene cuts went unnoticed, about a third when the cut fell on sudden motion. A later study suggests continuing audio across a match-action cut drives much of the effect [research; full text to verify].

**Takeaway:** continuous sound is one of the strongest hiders of a cut. Keep room tone continuous, use J/L cuts, let music run across picture cuts.

**When to break it:** Thelma Schoonmaker has spoken of leaving visible bumps to jolt the audience [reported]. On social platforms visible jump cuts are expected grammar. Choose on purpose:
- Founder story and business story: invisible.
- Reels and many YouTube talking heads: visible but rhythmic.

### 3.1 The 180-degree rule [established]
Imagine a line through two people talking, or along a movement. Keep the camera on one side, so A always looks screen-right and B screen-left, and a walker keeps the same direction.
- To cross legitimately: show the camera move across, cut to a neutral head-on shot, or cut away and return.
- Matters for A21 in: two-person interviews (owner and interviewer, owner and customer), process shots (product moving along a line), walking shots.
- **Never mirror** a shot to "fix" direction if it contains text, logos or a known face asymmetry; mirroring reverses text.
- **Claude check:** in frames, which way each speaker faces and looks across cuts; movement direction from object position over a few frames.

### 3.2 The 30-degree rule and size change [established]
When cutting between two shots of the same subject, change angle by at least about 30 degrees or change shot size clearly. Otherwise it reads as an unintended jump cut. ("$30 rule" in some notes means this 30-degree rule.)
- A digital punch-in passes if the size change is clearly visible. At least 1.2x; from a 1080p source at most about 1.25x, from 4K up to 2x [reported; minimum not measured by any primary source]. Smaller looks like a glitch; bigger softens 1080p unless the source is 4K.
- **Claude check:** face box height ratio between consecutive shots of the same speaker. Ratio about 0.9 to 1.15 with the same angle = unintended jump cut. Fix: punch to at least about 1.2x, cover with B-roll, or keep it as a deliberate jump cut where the type allows.

### 3.3 Cutting on action [established]
Cut during a movement (a turn, standing up, a hand reaching, a door opening); the movement carries the eye across. Match on action: the action begun in shot A finishes in shot B from another size or angle.
1. Cut about one-third to two-thirds through the motion, not at its start or end.
2. Many editors repeat 1 to 4 frames of the action at the start of the incoming shot, because the eye loses the first frames while re-orienting [reported; to verify].
3. Business films: hand reaches (wide) then grabs (close); pouring, cutting, stitching, typing, opening a shutter.
4. Talking heads: a head turn, gesture or lean forward is a natural punch-in point.
- **Claude check:** frame-difference (motion) energy around each candidate cut; prefer points with motion on both sides.

### 3.4 Eye trace [established; research]
The path the viewer's gaze follows within and across shots. If the point of interest in shot B sits where the eye was at the end of shot A, the cut is smooth. Eye-tracking studies show most viewers look at the same places, mostly faces, eyes, moving objects and text, and gaze tends to jump to the centre and to faces just after a cut.
1. Keep the speaker's eyes at the same screen position across punch-ins (upper third; centred horizontally in vertical video).
2. Captions where the eye already is (just below the face, not at the bottom edge) and in the same zone across cuts, inside platform safe zones.
3. Cutting to B-roll: put its key element near where the face was, or use motion to pull the eye.
4. A deliberate jump across the frame creates energy; use it on purpose (hook, beat drop).
- **Claude check:** subject position in the last frame of A and the first frame of B; distance as a share of frame width. Large jumps flagged unless marked deliberate.

### 3.5 Kuleshov effect, honest use
Lev Kuleshov's experiments (about 1918 to 1921) intercut a neutral face with different images; audiences reportedly read hunger, grief or desire into the same face. The original footage is lost [established as concept].
- **What research says** [research]: Prince and Hensley (1992) found no effect in a weak single-trial design; Mobbs et al. (2006, fMRI) and Barratt et al. (2016) found a real effect; Calbi et al. (2017) found it clearly for fear, weaker elsewhere. Fair summary: real but modest and context-dependent, strongest on fairly neutral faces. It does not turn any face into any emotion.
- **Use:** choose reaction shots by what sits next to them. A quiet listening face of the owner followed by an old photo of the first shop reads as nostalgia. A customer's smile right after the product is used implies the product caused it.
- **Honest limits:** never use juxtaposition to imply a false claim (a result the product does not deliver, a customer reaction that was not to this product). This is also an ad-policy risk.
- **Claude check:** planned in the edit plan (which shot follows which); confirm in frames that the face used is fairly neutral and does not contradict the meaning.

---

## 4. Cut types

Frame counts assume 25 or 30 fps; frames = seconds x fps. Durations are craft norms and starting points, not standards; tune by speech rhythm and the owner's review.

| Cut | What it is | When | A21 rules of thumb |
|---|---|---|---|
| Hard cut | Picture and sound change on one frame | Default; 90%+ of cuts | On a clause end or on motion; 10 to 40 ms audio crossfade against clicks |
| Jump cut | Same shot, same angle, time skips | Remove fillers and dead air; Reels and YouTube energy | Rhythmic and consistent; eyes open both sides; avoid at founder-story emotional peaks |
| Punch-in | Same shot scaled up at the cut | Hide a jump cut; emphasis | At least 1.2x; at most about 1.25x from 1080p; up to 2x from 4K for 1080p delivery; land exactly on the stressed word (two frames late reads as a mistake); alternate in and out, do not keep climbing |
| Axial cut | Closer or farther on the same axis | Sudden emphasis, reveal | At least one clear shot size |
| J-cut | Next shot's sound starts before its picture | New speaker, new section, into B-roll | Dialogue lead about 6 to 12 frames at 30 fps (0.2 to 0.4 s) [reported, single vendor source]; scene changes with ambience or music 0.5 to 2 s |
| L-cut | Outgoing sound continues over the next picture | B-roll or reaction while the speaker continues | A few frames up to 1 to 3 s over B-roll; the most common split edit |
| Match cut | Shapes, motion, colour, sound or idea matched | Then/now, problem to solution, hand to product | Align the matched element within about 5 to 10% of frame width; one or two per film (a photo stack, 4.1, counts as one) |
| Smash cut | Abrupt change of mood or loudness | Contrast, comedy, shock; Reels hooks | Pair with a sudden audio change |
| Cutaway | To B-roll, reaction or detail, then back | Hide jump cuts, illustrate, cover bad framing | Often 1.5 to 4 s in talking-head work; place over the audio edit |
| Insert | Close detail within the scene | Show what the speaker refers to | Hold to read any text: about 1 s plus 0.3 s per word [to verify] |
| Cross-cutting | Alternating two lines of action | Before/after, then/now, two customers | Shorten the alternations toward the payoff |
| Montage | Short shots compressing time or building an idea | Growth years, a day in the business, making the product | To music; 0.5 to 2 s per shot; build to a peak, resolve on a held shot |
| Dissolve | A fades into B | Time passing, memory, founder flashbacks | 12 to 30 frames (0.5 to 1 s); rare in Reels; overuse looks amateur |
| Fade to black/white | Picture fades to a colour | Start, end, chapter break, after a heavy line | 0.5 to 2 s; gives the viewer a breath |
| Whip pan | Fast pan with blur used as the cut | Energetic transitions | Cut on the blurriest frame; about 6 to 12 frames of blur; template whips look cheap |
| Hidden cut | Cut masked by an object, darkness or a push | Fake one-takes, smooth B-roll flow | Cut where the mask fills the frame most |
| Sound bridge | Audio links two scenes | Chapters, music-led films | Music or ambience 0.5 to 2 s before the picture change |

**A real camera move beats a digital one.** When the footage has a real zoom-out, pan or reveal that does the job, use it instead of a cut or a digital zoom; and where a plain photo or a plain cut says it, keep it plain (from Saif's teaching).

### 4.1 The photo-stack match cut (an opener option)

From Saif's teaching, in our words: the owner's own photos from childhood to now, each held a few frames, with the face in the same place and at the same size in every photo, so the years flick past like one face ageing. It works as a hook under the first line or as the "who I was" beat.
1. **Real photos only,** the owner's own, in true order; never AI-made or AI-aged faces. Anyone else clearly in a photo needs consent, or is cropped out. Tag the beat `proof` if a line states a fact the photos back (an age, the years), else `feeling` (`filmmaking-broll.md` 3); it is real material either way and goes on the Find list.
2. **Timing:** about 7 frames per photo (0.28 s at 25 fps), 5 to 12 photos, so the burst lasts about 2 to 3 s. Match the photos' brightness first (`color.md`) so the burst does not flicker; strong light-to-dark jumps stay at 3 or fewer in any second (the photosensitivity guideline, WCAG 2.3.1), so give a very different photo more frames.
3. **Alignment:** Claude reads each photo's face centre (FX, FY, in the photo's pixels) and face width from a frame check, picks a scale S per photo so the faces come out the same width, and places every face centre on one screen point inside the safe box (here 540, 760).
4. **Sound:** one soft shutter or tick per photo, from the kit's SFX library, low under the voice. This one burst is a single designed moment, so it is not the "SFX on every cut" mistake (`sound.md` 6); once per film.
5. The text hook still reads by 2 s on mute (`attention-emotion.md` 4).

Command (tested on synthetic photos, FFmpeg 9.1: 21 frames out, 7 per photo, faces on the same point; extend the pattern for more photos):
```bash
# per photo: scale by S, pad so the crop never leaves the picture, crop so the face centre lands on 540,760; exactly 7 frames
C(){ echo "scale=round(iw*$1/2)*2:-2,pad=iw+2160:ih+3840:1080:1920:color=black,crop=1080:1920:round($2*$1)+1080-540:round($3*$1)+1920-760,setsar=1,fps=25,trim=end_frame=7,setpts=PTS-STARTPTS"; }
ffmpeg -loop 1 -framerate 25 -t 0.4 -i p1.jpg -loop 1 -framerate 25 -t 0.4 -i p2.jpg -loop 1 -framerate 25 -t 0.4 -i p3.jpg -i work/assets/sfx/tick.wav -filter_complex "\
[0:v]$(C S1 FX1 FY1)[c0];[1:v]$(C S2 FX2 FY2)[c1];[2:v]$(C S3 FX3 FY3)[c2];[c0][c1][c2]concat=n=3:v=1:a=0,format=yuv420p[v];\
[3:a]asplit=3[t0][t1][t2];[t1]adelay=280:all=1[d1];[t2]adelay=560:all=1[d2];\
[t0][d1][d2]amix=inputs=3:duration=longest:normalize=0,apad=whole_dur=0.84,volume=-12dB[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 17 -preset medium -c:a aac -ar 48000 -ac 2 work/edit/photostack.mp4
```
- Replace S1, FX1, FY1 and so on with the measured numbers. The `-t 0.4` on each looped photo keeps the inputs finite; without it the command never ends.
- The tick delays are the photo starts in ms (frames × 40 at 25 fps); `apad=whole_dur` = photos × 0.28 s. At 30 fps use `fps=30` and 7 frames = 0.233 s.
- Check: `ffprobe -count_frames` shows photos × 7 frames; frames at each photo start show the face on the same point.

---

## 5. Pacing and rhythm

### 5.1 Vocabulary [established; Karen Pearlman, *Cutting Rhythms*, 3rd ed. 2025]
- **Timing:** the exact frame of a cut and how long a shot holds.
- **Pacing:** the rate of cuts and of new information across a passage.
- **Trajectory phrasing:** shaping movement energy from shot to shot.
- **Tension and release:** rhythm builds and releases tension; syncing cuts to speech, music or motion locks the viewer in.
- **Three rhythms:** physical (movement in frame), emotional (rise and fall of feeling), event (rhythm of story events).

### 5.2 What the data says
- James Cutting and colleagues measured popular films 1935 to 2010: shots got shorter; shot-length patterns moved toward a 1/f structure thought to match natural attention rhythms [research]. Reported average shot length fell from about 8 to 10 s in the 1960s to about 3 to 4 s by the mid-2000s [reported; exact values to verify].
- Cutting (2016): popular films run slower at the opening, faster at the complication, slower in development, fastest at the climax, slower in the epilogue [research].
- **Lesson:** good pace breathes. Vary shot length, accelerate toward the payoff, slow down for meaning.
- **YouTube 2024 shift** [reported, 2024]: MrBeast said his team slowed videos and focused on story, and views rose; one analysis counted about 38 cuts in a sampled minute (2023) versus 23 (2024). What matters is the speed of new information, not the speed of cutting. The "cut every 3 to 5 s" rule has no primary source.

### 5.3 Starting pace by video type
Heuristics synthesised from the above. Validate against reference videos from the owner's niche (scene detection) and the owner's own analytics in V6.

| Type | Visual change (cut, punch, B-roll, graphic) | New information | Pause between sentences | Notes |
|---|---|---|---|---|
| Reels / Shorts (15 to 90 s) | First change within 1 to 2 s, then about every 1.5 to 4 s | Every few seconds | 0.1 to 0.25 s | No intro; start on the strongest line; one held beat (0.5 to 1 s) before the payoff |
| YouTube long (5 to 20 min) | About every 4 to 10 s in talking-head sections; faster in the first 30 to 60 s | About every 10 to 15 s [reported] | 0.2 to 0.4 s | Vary by section; slow for key explanations; sound bridges at chapters |
| Founder story (4 to 7 min) | About 5 to 12 s per shot average, with B-roll and photos | Per story beat | Natural; emotional pauses 1 to 3 s kept | Emotion first; allow silence; cover jump cuts at peaks |
| Business story | B-roll 1.5 to 4 s; montage 0.5 to 2 s | Per beat of the brand message | VO and music driven | Cut on beats and motion; end on a held shot of people or product |

### 5.4 Measuring pace
- Cut list: Claude's own edit list, or scene detection on a render or reference video (threshold 0.25 to 0.4; punch-ins score low, so use the edit list for own work).
- Average and median shot length, spread per minute, longest static stretch; plot shot length over time to see whether the pace breathes.
- Words per minute from the transcript (Hindi/Hinglish conversational rate often around 130 to 170 wpm [to verify]); mark idea boundaries for information density.
- Pauses longer than the type's target from `silencedetect`.

**Music sync (detail in the sound reference):** cut on bars or phrases for calm films, beats for energy; many editors cut 1 to 2 frames before the beat so the picture seems to land on it [reported; to verify]. Big moments on the downbeat after a build.

Commands to test on first use:
```bash
# cut timestamps by scene detection (reference videos, renders)
ffmpeg -i in.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2> scenes.txt
# pauses longer than 0.3 s; set the noise floor near the room tone
ffmpeg -i in.mp4 -af "silencedetect=noise=-35dB:d=0.3" -f null - 2> silences.txt
```

### 5.5 Progressive information: the P/N tag (V1 tag, V2 plan, V3 check)
From Mario Joos's teaching [reported, interviews]: pace is the rate of new information, not the rate of cuts. A fast-cut stretch where nothing new is learnt still loses viewers; a calm stretch where every sentence moves the story holds them.
1. **Tag every sentence** of the transcript (in `takes-packed.md`, then the breakdown's P/N column): **P** = new information or a story move (a new fact, a turn, a step, a reveal, a stake raised, the payoff); **N** = nothing new (a repeat, an aside, a joke that does not move the point, throat-clearing, a second example of the same thing).
2. **Measure stalls** from the word timings: the longest run of consecutive N time. Flag:
   - YouTube long: any stretch of more than about **20 to 30 s** with no P;
   - Reels and Shorts: any stretch of more than about **5 s** with no P;
   - founder and business stories: more than about 30 s, **not counting** a planned emotion hold or the stillness bite (those are deliberate and tagged as such in the plan).
   These are starting values to calibrate against the owner's V6 retention graphs [calibrate].
3. **Fix in this order:** cut the N sentence; tighten it to its one new part; move a later P earlier; or keep one N beat per section on purpose (a laugh that makes the owner likable) and say why in the plan.
4. **Not the same as re-hooks:** the 60 to 120 s re-hook rule (`story-for-edit.md` 7) is about planned structural turns; the P/N check is sentence by sentence. Both run.
5. **Claude check (V3, QC 1.12):** re-run the tag on the render's own transcript; every flagged stall is cut, tightened or explained.

---

## 6. Talking-head method

Most A21 work. [established practice; Larry Jordan; PremiumBeat; documentary method]

### 6.1 Order of work
1. **Transcript with word timings**: default local `whisper-cli` (whisper.cpp) with `large-v3-turbo`; `large-v3` for final captions if accuracy is low; Sarvam or any online service only after the owner's yes, never for footage showing patients or children (`motion-captions.md` 9). Check accuracy against the kit's `glossary.md`. Pick the best take of each repeated line. Mark the story spine from the approved V2 plan.
2. **Radio edit:** assemble the audio story first, like a podcast. If it works with eyes closed, it will work with pictures.
3. **Remove fillers and dead air** by word timings (6.2).
4. **Hide the cuts**, in order of quality: (a) B-roll or a photo over the audio edit; (b) punch-in or punch-out at the cut; (c) a clean jump cut where the type allows; (d) morph/frame-blend only for tiny cuts with little head movement, checked for warping (quality on noisy phone footage is untested).
5. **Fine timing:** punch-ins, J/L cuts, pause lengths by type.
6. Then sound, colour, captions and graphics (other references).

### 6.2 Filler and gap removal by word timings
- Fillers to cut: "um", "uh", "matlab", "basically", "toh", "you know", "na", "haan", "ki" used as filler, false starts, repeated words, long breaths. Build the list per owner and language from their own transcript; the same word can be meaning, not filler. Read the context before cutting.
- Gaps: shorten pauses longer than the target to the target length; do not remove them to zero (keeps speech human).
- Breaths: in founder stories leave some natural breaths; in Reels remove almost all. Keep the breath before a sentence if cutting it makes the start sound clipped.
- Never clip the end of a word; leave a few frames of tail.
- Audio join: 5 to 20 ms crossfade at each join; cut on silence or a zero crossing where possible.

### 6.2.1 Where a cut may land: word boundaries graded by the silence gap
From the open-source video-use skill's craft notes, in our words. **No cut edge ever sits inside a word.** Each candidate edge is snapped to a word boundary from the word timings, then to a frame (`ffmpeg-cookbook.md` 4.4), and graded by the silence gap between the last word kept and the next word:

| Gap between the words | Grade | What Claude does |
|---|---|---|
| 400 ms or more | Clean | Cut in the gap; the default |
| 150 to 400 ms | Check | Look at the waveform of that span (a breath or a tail may sit in it) and the frame pair either side (blink, mouth shape); cut only if both are clean |
| Under 150 ms | Avoid | Do not cut here; find another boundary, cover with B-roll and an L-cut, or keep the words. Only with a written reason in the edit list |

- **Pads:** transcript word times drift by tens of milliseconds, so every edge keeps at least about **40 to 80 ms** of air beyond the word (roughly 1 to 2 frames). The cookbook's default pads (2 to 4 frames before the first syllable, 4 to 8 frames after the last) already exceed this and stay the default; a pad never reaches into the neighbouring word, which is why gaps under 150 ms are avoided.
- **Speaker change:** leave about 400 to 600 ms of air when the next line is a different person, unless a J-cut overlaps them on purpose.
- **Reactions stay:** a laugh or a reaction is often the beat; it is not "silence" to be removed.
- **QC 3.14** checks every edge of the render against these grades.

### 6.3 Punch-ins
- Alternate two or three framings: 100%, about 120 to 130%, and about 150% for emphasis only on 4K sources.
- Tight framing for emphasis, emotion and punchlines; back to wide for a new section.
- Keep eyes at the same height across framings (crop around the face position measured per segment).
- Land on the stressed word. Check sharpness at delivery size.

### 6.3.1 Impact punch and the slow push (moving zooms)

From Saif's teaching, in our words; both keep the punch-in numbers above.
- **Impact punch:** at the one moment of impact in a story (the fall, the hit, the reveal), a fast zoom to **at least 1.2x** over about 4 to 8 frames (from 1080p at most about 1.25x), with one zoom or whoosh SFX whose loudest point sits on the end of the move (`sound.md` 6). Once or twice per film, only on a real event in the footage; never a "random zoom to add energy" (`attention-emotion.md` 10.1), never inside the stillness bite. Not in a founder-story film, which keeps no snap zooms (`playbook-founder-story.md` 5): there a hard punch-in on the cut does this job (`motion-captions.md` 6 keeps snap zooms rare).
- **Slow push on long talking stretches:** when one A-roll shot must run about 10 to 20 s or more (YouTube long, founder story, a long Reel answer), a continuous push of about 5 to 10% over the whole stretch, slow enough that nobody notices it, so the frame never sits dead. Not on Reels with cuts every few seconds. The founder story's 100 to 108% push over 3 to 8 s on an emotional beat (`playbook-founder-story.md` 5) is the short form of the same move.
- **The cut after a push:** a slow push ends between 1.05x and 1.1x, so never cut from it back to the same angle at 1.0x (that is the 0.9x to 1.15x framing jump of 6.6). Cut to B-roll, another angle, or a framing at least 1.2x apart.
- **No jitter:** FFmpeg's `zoompan` places the frame in whole pixels, so a very slow push wobbles, even on a 4x upscale (desk test at 8% over 20 s: the image stepped backward on 144 of 450 frames). Use `perspective` with per-frame evaluation, which moves by fractions of a pixel (desk test: steady forward motion on every frame, never more than 0.15 px per frame, no backward step). The document push in `motion-captions.md` 6.1 moves about 0.5 px a frame, fast enough that `zoompan` stays acceptable there (desk test: one small backward step in 150 frames); if it ever looks uneven, the same `perspective` move works on a looped still.

Commands (tested on synthetic 1080×1920 25 fps clips, FFmpeg 9.1; render each push on its own trimmed segment, because `in` counts that segment's frames from 1):
```bash
# slow push: +8% over D seconds toward the face point FX,FY (pixels of the 1080x1920 frame); FPS = the project rate
FX=540; FY=700; FPS=25; D=20
Z="(1+0.08*clip((in-1)/(${FPS}*${D}),0,1))"
ffmpeg -i work/edit/seg_12.mp4 -vf "perspective=x0='${FX}-${FX}/${Z}':y0='${FY}-${FY}/${Z}':x1='${FX}+(W-${FX})/${Z}':y1='${FY}-${FY}/${Z}':x2='${FX}-${FX}/${Z}':y2='${FY}+(H-${FY})/${Z}':x3='${FX}+(W-${FX})/${Z}':y3='${FY}+(H-${FY})/${Z}':interpolation=cubic:eval=frame" -c:v libx264 -crf 17 -preset medium -c:a copy work/edit/seg_12_push.mp4
# impact punch: same command with a fast curve, 1.22x reached over N frames, then held
N=6; Z="(1+0.22*clip((in-1)/${N},0,1))"
```
- The face point stays still on screen while the frame grows around it, and the frame never leaves the picture.
- Check: frames at the start and end of the push (`-ss`), the face point in the same place, and sharpness at delivery size; QC 2.4 reads the end scale from the EDL.

### 6.4 Room tone
- Every gap is filled with the location's own background sound, never digital silence, or the cut becomes audible.
- Best: the owner records 30 to 60 s of silence in the same room with the same phone at the shoot.
- Fallback: lift room tone from natural pauses, loop with crossfades under gaps. Denoise before cutting so the tone is consistent.

### 6.5 J and L cuts in talking heads
- L-cut into B-roll: the owner keeps talking while the picture moves to the proof.
- J-cut into a new section or speaker: hear them first, then see them.
- Defaults: start at 6 to 12 frames for dialogue leads, 0.5 to 2 s for section changes, then tune by ear and in the owner's review.

### 6.6 Checks at every cut
- Edge on a word boundary, graded clean or checked (6.2.1); none inside a word.
- Frames either side: eyes open, no framing jump between 0.9x and 1.15x scale.
- Loudness: momentary loudness should not jump sharply across a dialogue cut (a few LU at most [to verify threshold]).
- No clicks: check peaks around joins.

Commands to test on first use:
```bash
# keep two ranges and join with a short audio crossfade (times from word timings)
ffmpeg -i a.mp4 -filter_complex "\
[0:v]trim=start=1.20:end=6.85,setpts=PTS-STARTPTS[v0];[0:a]atrim=start=1.20:end=6.85,asetpts=PTS-STARTPTS[a0];\
[0:v]trim=start=7.40:end=12.10,setpts=PTS-STARTPTS[v1];[0:a]atrim=start=7.40:end=12.10,asetpts=PTS-STARTPTS[a1];\
[v0][v1]concat=n=2:v=1:a=0[v];[a0][a1]acrossfade=d=0.015[a]" -map "[v]" -map "[a]" out.mp4
# punch-in 1.25x around a face centre (FX,FY measured from a frame), back to 1080x1920
ffmpeg -i seg.mp4 -vf "crop=iw/1.25:ih/1.25:FX-iw/2.5:FY-ih/2.5,scale=1080:1920" seg_punch.mp4
# frame just before and just after a cut at T for an eyes-open check
ffmpeg -ss T-0.08 -i out.mp4 -frames:v 1 before.png
ffmpeg -ss T+0.04 -i out.mp4 -frames:v 1 after.png
```
Note: the crossfade overlaps the two audio pieces slightly, so audio becomes a few ms shorter than video per join; at scale, build the edit as one filter graph or a per-join pad and test sync on first use.

### 6.7 Common mistakes
Removing every breath (robotic, "AI-sounding"); clipping sentence ends; random punch-ins without reason; punch-ins that soften 1080p; digital silence in gaps; leaving a preamble ("pehle subscribe kar lo") at the top; uniform cut rate; cutting fast to hide thin content.

---

## 7. Joined sentences need the owner's approval

Documentary editors join parts of different sentences ("frankenbites") to make a thought clear. For A21 this is a trust rule:

1. Any sentence built from two or more separate clips is listed in the edit sheet with the original words and timecodes of each part and the joined result.
2. The owner approves every such sentence, in V2 if planned or in V4 if it arises in the fine cut. No approval, no join.
3. Never create a claim (a number, a promise, a result, a customer statement) the owner or the speaker did not make, and never change meaning by joining or by reordering.
4. The same applies to customer and staff clips: their words keep their meaning, and their consent covers the use.
5. Removing fillers and pauses inside one continuous sentence is normal editing and does not need this approval, unless removing words changes the meaning (e.g. dropping "not" or a condition).

---

## 8. Documentary and interview practice (founder and business stories)

[established; Dancyger; Hullfish interviews; Sam Pollard and Schoonmaker interviews]
1. Know the material completely: log and transcribe everything, pull selects, group them by theme.
2. Structure is found in the edit: the best opening is often not where the interview starts.
3. Founder story selects by beat (origin, struggle, turning point, lesson, today, invitation), radio edit, then B-roll and photos chosen with Kuleshov logic, music last.
4. Business story: owner, staff and customer bites cross-cut with process B-roll; match cuts between process steps; montages to music; sound bridges between chapters.
5. Let moments breathe: hold on the face after the words end at emotional peaks (the emotion hold, 8.1).
6. Cut long first, then remove. Rough cuts usually lose a large share of length by the fine cut.
7. Screenings: the owner watches the rough cut (V3) and marks only three things: wrong, boring, missing.

### 8.1 The emotion hold
From Tony Zhou's teaching (*Every Frame a Painting*): emotions take time, and the eyes tell the editor when the feeling has landed. Trimming to the last word kills the feeling.
1. **Where:** only on lines tagged emotional in the plan (a hard memory, a parent's sacrifice, the turning point, a customer's thanks). Never on a Reel hook, and not in list or explainer passages.
2. **How long:** stay on the face about **1.5 to 3 s** after the emotional line ends.
3. **Where to cut:** at the first eye change after the line: a look down, a blink after a held gaze, a look away, a breath before speaking again. Not when the words stop.
4. **How Claude finds it:** the line's last word end from the word timings (T); frames every 0.1 s for 3 s after it: `ffmpeg -ss T -t 3 -i clip.mp4 -vf "fps=10,scale=480:-2" hold_%02d.jpg`. Read the eyes frame by frame; the out-point is the frame before the first clear change. If the eyes never change in 3 s, cut at about 2 s.
5. **Sound under it:** room tone stays; music, if any, does not swell until after the hold (music swells after the line, `sound.md` 7.1). No caption on the silent hold.
6. **Checks:** the hold is listed in the plan's Notes column; QC 2.8 (stale shots) treats a planned hold as allowed; the owner hears it in the radio edit or sees it in review 1.

**Stage map:** selects and transcript, radio edit, rough cut (V3, story only, cut long), fine cut (V4, timing, punch-ins, J/L, B-roll, pace check), lock, then sound, colour, captions, graphics.

## Myths
- "Every cut must be invisible." Murch values rightness, not invisibility; social grammar accepts visible jump cuts.
- "Cut every 2 to 3 (or 3 to 5) seconds." Blog heuristics; no study of top Reels supports a fixed rate. Information pace matters more.
- "Kuleshov lets you create any emotion." The effect is modest and works best on neutral faces.
- "Murch's percentages are a formula." They are an order of priority.

## Sources
1. Walter Murch, *In the Blink of an Eye*, 2nd ed. (2001): https://en.wikipedia.org/wiki/In_the_Blink_of_an_Eye_(Murch_book)
2. No Film School, Murch's Rule of Six: https://nofilmschool.com/2016/11/6-rules-good-cutting-according-oscar-winning-editor-walter-murch
3. Edward Dmytryk, *On Film Editing* (1984), summary at ProVideo Coalition: https://www.provideocoalition.com/seven_rules_for_film_and_video_editors/
4. Tim J. Smith, "The Attentional Theory of Cinematic Continuity" (2012): https://ualresearchonline.arts.ac.uk/id/eprint/21187/
5. Smith and Henderson, "Edit Blindness" (2008): https://doi.org/10.16910/jemr.2.2.6
6. Karen Pearlman, *Cutting Rhythms*, 3rd ed., Routledge (2025): https://www.routledge.com/9781138856516
7. Cutting, DeLong and Nothelfer, attention and shot-length structure (2010): https://pmc.ncbi.nlm.nih.gov/articles/PMC3485803
8. Psychonomic Society summary of Cutting (2016), pace across film acts: https://featuredcontent.psychonomic.org/gone-with-the-rosebud-what-movies-are-really-like/
9. Barratt et al., Kuleshov effect replication, *Perception* (2016): https://pubmed.ncbi.nlm.nih.gov/27056181/
10. Calbi et al., Kuleshov effect and fear contexts, *Frontiers in Psychology* (2017): https://www.frontiersin.org/articles/10.3389/fpsyg.2017.01684/full
11. Gigazine, MrBeast slowing retention editing (2024): https://gigazine.net/gsc_news/en/20240403-retention-editing-beastification-may-be-end
12. Larry Jordan, one-camera editing techniques: https://larryjordan.com/articles/better-one-camera-editing-techniques/
