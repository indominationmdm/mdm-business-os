# Attention, Emotion and Shareability

State as of 23 Dec 2026. Re-check facts marked [reported] or [to verify] online before relying on them.

Evidence marks: [established] = widely agreed craft or official platform docs; [research] = peer-reviewed study; [reported, date] = trade press or creator data; [to verify] = not confirmed from a primary source.

How to use this file: each section gives the rule, why, how Claude does or checks it without watching (frames, transcript, audio data, FFmpeg), the common mistakes, and differences by video type. Story structure lives in `story-for-edit.md`; this file covers how viewers attend, feel and share.

Platforms publish **no** benchmarks. Every percentage target below is a starting point; the owner's own channel median is the real baseline.

---

## 1. Orienting response and limited capacity

**Rule:** fast for energy, slow for meaning.

**Why:** any change (a cut, motion, a loud sound, a new face, a word on screen) triggers an automatic "what was that?" response that pulls mental resources to the screen. Annie Lang's Limited Capacity Model (LC4MP) says viewers have a fixed pool of those resources. Changes keep attention up, but when content is already hard (numbers, new ideas) and the pace is also fast, viewers overload and remember less. Cuts within the same scene help memory; cuts to unrelated material cost more and can hurt memory of what was just said. [research: Lang 2000; Lang et al. 1993]

**Rules:**
1. A change every few seconds keeps attention, but the change can be small: a punch-in (at least 1.2x; at most about 1.25x from a 1080p source, up to 2x from 4K), a related B-roll insert, an on-screen word, a sound cue.
2. When the speaker gives the key idea, a number or an instruction: hold the shot, fewer graphics, one caption line.
3. Prefer related cuts (same subject, new angle or size) over random stock. Every B-roll shot shows what is being said.
4. One new stimulus per beat. Do not stack a new shot, a loud whoosh, big text and a zoom at once.
5. Strongly negative, arousing content grabs attention early, then pushes viewers away if it stays intense.

| Type | Visual change rhythm [reported, creator practice 2025 to 2026] |
|---|---|
| Reel/Short | about every 1.5 to 3 s in the first 10 s, then the content's own rhythm |
| YouTube long | visual change every ~5 to 15 s on talking heads; a new idea or reveal every 30 to 90 s matters more |
| Founder story | fewer cuts; 3 to 8 s holds on a face at emotional moments; over-cutting kills sincerity |
| Business story | rhythm can follow the music; craft and product shots 2 to 4 s so the eye can read them |

**Claude checks:** list cut times with scene detection; compute average shot length per 10-second window; compare with the transcript. Flag (a) stretches with no visual change longer than the type's target, (b) dense-information sentences sitting under fast cutting.

**Mistake:** "faster is always better". Overload lowers memory and trust, especially for older and B2B viewers.

---

## 2. Where viewers look: faces and eye trace

**Rule:** decide where the eye is at every cut, and keep it there.

**Why:** in edited video, viewers' eyes cluster on the same spots at the same moments, mostly faces, eyes, hands and moving objects. Changing what viewers understood barely changed where they looked: the image controls the eye. Motion onset and faces are the strongest pulls. [research: Smith 2012; Loschky et al. 2015]

**Rules:**
1. **Eye trace across cuts:** keep the subject's eyes or the key object in about the same screen area on both sides of a cut.
2. **Cut on motion** (a hand move, a turn, a lift); motion hides the cut. [research/established]
3. **Face in frame 1** of Reels and in thumbnails when the person is the brand. Expressive, eyes visible, not tiny.
4. **One focal point per frame.** If text is the point, calm the background (blur, darken).
5. **Gaze leads attention:** viewers look where the on-screen person looks. Have the speaker look or point at the product when it appears.
6. Vertical framing: eyes around the upper third, centred, clear of the top UI and the bottom caption and UI zone.

By type: Reels, face plus movement in frame 1. YouTube long, thumbnail with a clear face and one object or 2 to 4 words. Founder story, the face is the story; consistent framing. Business story, hands at work, product moving, customer faces.

**Claude checks:** extract the frames on both sides of each cut and compare face position; flag jumps larger than about a third of the frame width. Check key text sits inside the 9:16 safe box: x 65 to 888, y 288 to 1248 on 1080×1920 (details in `motion-captions.md` 5; platform guides vary). [established]

**Myth:** "viewers notice every cut". Most well-motivated cuts go unnoticed ("edit blindness", Smith and Henderson 2008). [research; exact figures to verify]

---

## 3. Curiosity gap and open loops

**Rule:** open a specific gap early that this video can close, and close it clearly.

**Why:** Loewenstein's information-gap theory: curiosity is the feeling of a gap between what we know and want to know, strongest when people know some of the answer. Kang et al. (2009) found curiosity peaks at moderate confidence, activates reward areas, and improves memory of the answer; a 2023 replication held. [research] The brain also predicts constantly: a small, meaningful surprise grabs attention; constant randomness does not. [established]

**Zeigarnik myth:** creators claim unfinished things are remembered better, so open loops "stick". A 2025 meta-analysis (Ghibellini and Meier) found **no reliable memory advantage** for unfinished tasks. What held up is the urge to resume an interrupted task (the Ovsiankina effect). Honest version: an open question keeps people watching because curiosity is rewarding, not because of a memory trick. [research]

**Rules:**
1. Open the gap in the first seconds: result before method, a question the viewer half-knows, a "before" with the "after" hidden.
2. The gap must be closeable by this video. An unclosed gap feels like a cheat, and on YouTube may count as clickbait (section 9).
3. Long videos: stack loops; open the next before closing the current ("but that created a bigger problem").
4. Pay off clearly: a visual reveal, a hold, a music lift.
5. Pitch the question at moderate difficulty: not so obscure nobody cares, not so obvious they already know.
6. Partial payoffs keep trust. Holding everything to the end frustrates.

By type: Reel, one gap, paid off in the last 3 to 5 s. YouTube long, a promise in the first 30 s, chapters as smaller loops. Founder story, the low point teased first, then told in order. Business story, process curiosity ("what happens before your order reaches you").

**Claude checks:** mark the first question or promise in the transcript and its payoff, with timestamps. Flag no gap in the first ~5 s (Reel) or 30 s (long); flag any hook, title or thumbnail promise without a matching payoff line. For long videos, list every open and close pair.

---

## 4. Hooks and the first-3-seconds check

**What platforms measure** [established, official]:
- **YouTube Shorts:** "Viewed vs swiped away". Since 31 Mar 2025, Shorts views count every start or replay; the older measure is called "engaged views".
- **Instagram Reels:** "Skip rate" (share of views skipped within the first 3 s) plus a retention chart, rolled out Nov to Dec 2025.
- **YouTube long:** the "Intro" key moment, the share still watching at 30 s. YouTube's advice: the first 30 s must match the title and thumbnail.
- **Meta ads:** brand lift appears even from under 3 s of viewing, so brand and key message early help recall. [research, platform-commissioned]

Creator targets (about 70 to 80% "viewed" on Shorts; 60 to 70% at 30 s on long; over 60% 3-second hold on Reels as working) are [reported] only.

**Hook types** (methods, not templates) [reported 2025 to 2026, creator consensus]:
1. **Visual:** something moving or striking in frame 1 (the result, a transformation, the product in action). Works sound-off.
2. **Verbal:** the first spoken line states the payoff, a claim the video proves, a mistake to avoid, or a question.
3. **Text:** 3 to 7 words on screen in frame 1 saying what the viewer gets. Agrees with the spoken hook without repeating it word for word.
4. **Pattern interrupt:** something unexpected for the niche, only if it connects to the point.
5. **Proof-first:** show the outcome (customer reaction, finished product, the number), then go back.
6. **Identity call-out:** name the viewer ("if you run a shop in a tier-2 city"). Strong for business owners, because relevance is their filter.
7. **Outlier fact** (from Saif's teaching, in our words): the one true fact that makes this person's story unusual, often their age joined to a striking event or a late or early start. Age works because it is personal and everyone feels time passing [reported, one editor's experience; calibrate at V6]. An option, never a default: only when the fact is true and confirmed (QC 1.3), the owner is comfortable saying it on screen (age, illness and money are personal; ask), and it is not stretched to sound more dramatic than it was.
8. **Photo-stack opener:** the owner's own real photos from then to now, faces lined up, a few frames each, cut as one burst under the first line (method and command in `editing-craft.md` 4.1). An option for founder and story Reels with real photos.

On mute, the text hook must state the promise by about 2 s (QC 5.15); a photo-stack or outlier-fact opener still carries its 3 to 7 word text line inside the safe box.

The strongest openings combine visual, verbal and text, all saying the same promise in the first 1 to 2 s.

**Rules:**
1. Frame 1 is the hook. No fade from black, logo sting, title card, "hi guys" or breath before content on Reels and Shorts.
2. Start mid-action or mid-sentence that already carries meaning.
3. The hook must be true to the body.
4. Frame 1 must read as a still; it is often the preview or cover.
5. YouTube long: first 30 s confirm the promise, glimpse the best part, start.

**The first-3-seconds check** (Claude runs this on every Reel, Short and social cut):

| Check | Pass |
|---|---|
| Frames at 0, 0.5, 1, 2, 3 s | face or meaningful motion present |
| Frame 0 | readable as a still; text hook in safe zone |
| Frame difference 0 to 1 s | real motion or change |
| First 8 to 10 spoken words | contain a claim, question or payoff |
| Audio start | speech or meaningful sound within ~0.3 s; no dead air |
| Agreement | visual, text and spoken hook make one promise |
| Payoff | promise answered in the video, timestamp noted |

After publishing: compare skip rate or viewed-vs-swiped with the channel's median.

**Stop / Stay / Act** (from Alex's video-editing course, in our words): three plain words for the owner. **Stop:** does the opening stop the thumb (this section)? **Stay:** does every part earn the next second (section 5, 10.1)? **Act:** is there one clear ask, and does the video end right there? Three tests check them, on every cut, and at the first video also on the owner's last 3 to 5 reels (SKILL V1), so the owner sees their own pattern before the edit:
1. **Mute test:** with no sound, is the promise readable on screen by 2 s? (QC 5.15; the whole-video mute read is QC 5.11 and 9.1.)
2. **Pause test:** stop on any frame of the contact sheet: what job is this picture doing? (QC 2.14, the One Job Rule in `filmmaking-broll.md` 3.)
3. **Act test:** one ask only; on Reels and Shorts nothing after it but the planned end hold (QC 1.14).

For the past-reels run the owner shares the files or screen recordings, with their yes; the files go to the Studio's `01 Reference Library/Reference Videos/` with the prefix `own_` (`workflow-tools.md` 4) and stay there as the owner's own; nothing is deleted. The result is a short list in `video-status.md` of what each test shows. No score.

**Myth:** "you have 3 seconds because attention spans are 8 seconds". The 3-second figure comes from how feeds count views and from swipe behaviour. People watch two-hour films; they skip irrelevant openings.

---

## 5. Retention: drop-off causes and the dip-to-transcript method

The retention graph shows the share still watching at each moment. Shapes: an early cliff (first 5 to 30 s), a slow slide, flat sections (good), bumps (rewatches), sudden dips (exits or skips). [established, YouTube Help]

**Common drop-off causes** [established craft + reported creator analysis]:
1. Hook or thumbnail does not match the first 30 s.
2. Long intros, greetings, "before we start, subscribe".
3. Repetition, tangents, setup without payoff, "and then" transitions.
4. Energy drops: low audio, a long static shot, dull B-roll.
5. Audio problems (noise, echo, low level) drive exits faster than soft picture.
6. Signalling the end early ("so, to wrap up"); viewers leave before the CTA.
7. Reels: an unsatisfying ending gives no rewatch.

**Fixes in the edit:** cut repeated points; move the strongest moment earlier; add a re-hook before predicted dips (around 25 to 35% into long videos is a common soft spot [reported]); put the CTA inside the content, not after "that's it"; keep loudness steady (targets in the sound reference).

**Before publishing (V4): predicted-dip list.** From the transcript: repeats, tangents, long setups, end-signals. From data: shots longer than the type's target with no change; loudness dips; silence gaps over ~0.7 s in talking heads.

**After publishing (V6, 48 hours and 7 days): dip-to-transcript method.**
1. Ask the owner for: skip rate and retention chart (Reels), viewed vs swiped (Shorts), Intro % and retention graph (long), plus sends, saves, comments. Screenshots are fine.
2. Read each dip and spike timestamp off the graph.
3. Map it to the delivered edit's transcript line and to a frame at that time.
4. Name the likely cause from the list above.
5. Write one lesson per dip into the video's `results.md` and the kit's `lessons.md` (`07 Projects/A21 Video kit/`), and apply it in the next V2 plan.
6. Judge against the channel's own median, never internet benchmarks.

**Shape → cause → fix (V6).** Name the shape first, then find its cause on the transcript line and the frame at that moment, then write the fix for the next V2 (`workflow-tools.md` 3.6):

| Shape on the graph | Usual cause | Fix for the next video |
|---|---|---|
| **Early cliff** (a big drop in the first 1 to 3 s on Reels and Shorts, the first 30 s on long) | Unclear or slow opening; a cheap or unreadable frame 0; a hook that does not match the cover or title | A stronger first frame and first line (section 4); the promise readable on mute by 2 s; the run-up cut |
| **Middle drop** (a dip or a slide after the hook held) | Nothing new for too long (P/N stall, sameness, 10.1); the picture not matching the words; a tangent or a repeat | Cut or tighten the stretch; a picture with a job on the exact word (`filmmaking-broll.md` 3); a size, B-roll or music change with a reason; a re-hook before the predicted dip |
| **Weak end** (watching holds but few saves, sends, comments or enquiries; or a drop just before the ask) | No ask, several asks, or the end signalled early ("to wrap up") | One ask inside the content, then end (QC 1.14); no sign-off |

One graph is a hint, not a verdict. A fix becomes a dated rule in `lessons.md` when its cause is clear on the line, or when the same shape shows on two videos [calibrate]. The next V2 checks the plan against those rules.

### Commands to test on first use

```bash
# Cut list (scene changes) for shot-length analysis
ffmpeg -i cut.mp4 -vf "select='gt(scene,0.3)',showinfo" -f null - 2> scenes.txt

# Frames for the first-3-seconds check
for t in 0 0.5 1 2 3; do ffmpeg -ss $t -i cut.mp4 -frames:v 1 hook_$t.png; done

# Dead air at the start and gaps in talking heads
ffmpeg -i cut.mp4 -af silencedetect=noise=-35dB:d=0.3 -f null - 2> silence.txt

# Loudness over time, to find energy dips
ffmpeg -i cut.mp4 -af ebur128 -f null - 2> loudness.txt

# Small-screen test: frame at 270 px wide, as seen in a WhatsApp forward
ffmpeg -ss 1 -i cut.mp4 -vf scale=270:-1 -frames:v 1 small_1s.png
```

---

## 6. Emotions, graded by evidence, and music's role

| Idea | Evidence | Editing meaning |
|---|---|---|
| Context changes how a face is read | [research] Ekman's basic emotions are influential but debated; Barrett argues faces are read through context | Surrounding shots, words and music shape what a face means |
| Kuleshov effect | [research] real but modest: Prince and Hensley 1992 failed to replicate; Mobbs 2006, Barratt 2016 found it; Calbi 2017 mainly for fear | Context shots help, but a neutral face will not become joyful from a cut. Combine with a genuine expression, words and music |
| Emotional contagion | [research] people catch felt emotion (Hatfield et al. 1994); the Facebook 2014 study effect was tiny and ethically criticised | Protect the owner's real smile, laugh and pause; effects cannot fake warmth |
| Mirror neurons | overclaimed for humans (Hickok 2009, 2014) | Say "empathy"; the advice to show faces clearly stands for other reasons |
| Elevation (Haidt 2003) | [research] | Kindness and virtue on screen; strong in founder and customer stories; drives sharing |
| Awe (Keltner and Haidt 2003) | [research] | Scale, impressive craft, big numbers made visual; high-arousal positive, highly shared |
| Nostalgia (Sedikides, Wildschut) | [research] | Old photos, first shop, family; raises connectedness; strong in founder stories |
| Humour, "benign violation" (McGraw and Warren 2010) | [research] | Works in Reels; risky in serious brand films; must fit brand voice |
| Anger, anxiety | spread well, but damage brand trust | Use recognisable "problem tension" (frustration), never outrage |

**Music's role.** Juslin and Västfjäll list mechanisms by which music moves people: reflex to loud or sudden sounds, rhythmic entrainment, learned associations, contagion, imagery, personal memories, and musical expectancy. [research] Practical rules:
1. Tempo and mode set arousal and mood: fast and major for upbeat; slow, minor or sparse for reflective. A tendency, not a law. [established]
2. Builds and drops placed on story beats work through expectancy.
3. Known songs carry nostalgia, but licensing decides; use the Epidemic Sound library, and check the plan covers ads and client use before any ad use.
4. Music swells **after** the emotional line, never before it.
5. A 0.5 to 1 s music drop before a key line is a strong interrupt.
6. Duck music under speech (values in the sound reference).

**Claude checks:** label each section's intended emotion and arousal (low or high, positive or negative) and build an emotion curve; it needs variation and a peak near the climax (the crest-and-trough check in `sound.md` 7.0 reads the same map). Check music tempo (track metadata or onset analysis) and loudness against intended arousal. Check a face is visible and readable at the key emotional lines.

**Mistake:** melodrama. Music or slow motion heavier than the line earns. Indian audiences love warmth and mock overdone sentiment.

---

## 7. Honest persuasion

**Cialdini's seven principles** (*Influence*, 2021 ed.): reciprocity, commitment, social proof, authority, liking, scarcity, unity. [established; some underlying studies have mixed replication]

| Principle | Honest use in the edit | Never |
|---|---|---|
| Social proof | real customers on camera; real reviews as screenshots with permission; real crowds | fake numbers, staged testimonials, AI "customers", added applause or crowd sound where there was none (`sound.md` 6.1) |
| Authority | show credentials visually: years, certificates, workshop, process; lower-third with role and years | "I am the best expert" with no proof |
| Liking | the owner human: a smile, a small slip left in, local language | over-polish that makes a small business feel corporate |
| Unity | "we": same city, community, struggle; strong in regional markets | borrowed identities |
| Reciprocity | give one genuinely useful thing before the ask | bait-and-switch value |
| Scarcity | only real limits (batch size, real dates), confirmed by the owner | false urgency (a dark pattern; section 9) |
| Commitment | small CTA (save, comment a word) before a big one | engagement bait |

**Fast and slow thinking (Kahneman).** First impressions in feeds are fast and automatic: faces, motion, clarity, fluency. Make the first seconds effortless (simple words, one idea, readable captions); bring numbers and comparisons later, with visuals. **Caution:** the social-priming research in *Thinking, Fast and Slow* did not replicate well, and Kahneman admitted relying on underpowered studies. Do not build rules on "subtle cues make people buy". [research]

**Claude checks:** scan the transcript for claims with no proof visual (flag where one is needed), for scarcity or "only today" phrases (owner confirms they are true), and for testimonials (consent noted in the plan).

---

## 8. Shareability

### STEPPS (Jonah Berger, *Contagious*, 2013) [established]
- **Social currency:** sharing makes the sharer look good (insider info, impressive facts).
- **Triggers:** tied to things people meet often (festivals, morning tea, GST deadline, exam season).
- **Emotion:** high-arousal feelings get shared.
- **Public:** visible use spreads.
- **Practical value:** useful tips get forwarded; the most reliable lever for business owners.
- **Stories:** the message rides inside a story.

### Arousal (Berger and Milkman 2012)
Across about three months of New York Times articles plus experiments: high-arousal emotions (awe, anger, anxiety, amusement) raised sharing; low-arousal sadness lowered it; positive content was shared more overall. [research] It was US news shared by email in 2008: it supports the direction, not exact sizes for Indian Reels.

### Sends, saves, comments [reported, 2025 to 2026]
- **Sends per reach** (DMs, WhatsApp): Instagram's head has called sends one of the most important Reels signals, especially for reaching non-followers. Driven by "this is about you/us", practical value, humour, awe.
- **Saves:** reference content (steps, lists, price guides).
- **Comments:** a clear question or a debatable point; identity.
- **Likes:** weakest signal.
- Blog claims such as "a send counts 3 to 5 times a like" are not confirmed by Instagram. [to verify]

Rule: design each video for **one primary action** and edit toward it, for example a "save this" list frame held long enough to screenshot.

### WhatsApp forwarding (India)
Reuters Digital News Report 2025 (India, English-speaking online sample): YouTube 55%, WhatsApp 46%, Instagram 37% for news; WhatsApp is also named most often as a source of false information. [research/survey; likely understates regional use] No strong study on how Indian SME Reels get forwarded was found. [to verify]

Rules:
1. The video must make sense **out of context**: without the caption, the profile or the platform. Forwards travel to family and business groups alone.
2. Readable at small size after re-compression: big text, clear audio.
3. Brand name visible in-frame at least once in the first and last 5 s.
4. Key information in the centre (Status crops).
5. Burn captions in; forwarded files lose platform captions.
6. Look real, not like an ad or a rumour: real faces, real place, the owner's name and city.
7. Keep regional language and Hinglish; they signal "this is for us".

**Claude checks:** write a one-line "why would someone send this?" answer tagged with one STEPPS lever; none means flag at V2. Run the 270 px downscale frame test and the out-of-context read (frames plus on-screen text only).

---

## 9. Sound-off viewing and caption reading

**Evidence:** the well-known figures are old feed data: about 85% of Facebook feed videos watched without sound (c. 2016, secondary reports); a 2019 Verizon Media/Publicis survey found 69% of US consumers watch with sound off in public. Reels and Shorts are largely sound-on by design, but much viewing happens in public or late at night. [reported, older; current Indian share to verify] Captioned feed ads were reported to raise view time about 12%. [reported, older] Captions also help with noisy phone audio, accents, second-language viewers and deaf viewers.

**Rules:**
1. Captions on every Reel, Short and social cut, burned in (business stories included); SRT uploaded for YouTube long, and the YouTube or website master of a business story may stay clean with an SRT.
2. Reels and Shorts: 1 to 4 words on screen at a time, one phrase; high contrast; inside the safe box. (Founder-story and 16:9 subtitle styles are in `motion-captions.md` 2.)
3. Highlight the key word instead of animating every word.
4. Reading speed: English and Roman Hinglish at or under 17 characters per second; Devanagari at or under 22 (standard subtitling guidance; Netflix Hindi guide).
5. Caption what was said, in the language spoken; English subtitles as an option.
6. The story must work sound-off (text hook plus visual proof) and be better sound-on.
7. Close-ups and medium close-ups beat wide shots on phones; text at least about 5% of frame height in vertical. [established design practice; to verify per platform]
8. Keep important visuals away from the bottom, where thumb and UI sit.

**Claude checks:** SRT timing against speech segments from silencedetect; characters per second per caption; downscaled readability; **mute test**: read only the on-screen text in order and confirm it carries the core message.

---

## 10. Pattern interrupts

A break in a predictable stream (a hard cut to silence, a zoom, a location change, a sound stop, a graphic) works through the orienting response and prediction error. Repeated identical interrupts become a new pattern and lose force (habituation). [research]

Rules: use one when the pattern has settled (about every 15 to 40 s in Reels, at section changes in long videos), and only to mark a new idea. Flag the same effect used more than about 3 times in 30 s. Silence is a strong interrupt.

**Claude checks:** list every effect and SFX event from the plan; check each aligns with a transcript section change.

### 10.1 The variety audit (before the V3 copy and on V4)

From Mario Joos's teaching [reported, interviews]: drop-off comes from sameness (the same shot size, the same angle, the same energy) more than from a slow cut rate. The cure is variety with a reason, not effects.

**Picture.** A contact sheet of the render at one frame every 2 s, with the time on each frame:
```bash
# 30 frames per sheet = 60 s of video per sheet; 9:16 renders tile 10x3 at 216 px wide if preferred
ffmpeg -i cut.mp4 -vf "fps=0.5,scale=320:-2,drawtext=text='%{pts\:hms}':x=4:y=4:fontsize=16:fontcolor=white:box=1:boxcolor=black@0.6,tile=6x5" variety_%02d.png
```
(If drawtext cannot find a font, add `fontfile=fonts/<font>.ttf`.) Claude labels every frame: shot size (wide, medium, close, extreme close), angle or camera position, and kind (A-roll, B-roll, graphic, document). Flag a run of the same size and angle longer than about **20 s in YouTube long, 6 s in Reels and Shorts, 40 s in a founder story** (face-led by design) [calibrate against V6].

**Sound.** Short-term loudness of the full mix every 100 ms:
```bash
ffmpeg -hide_banner -nostats -i cut.mp4 -map 0:a -af ebur128=framelog=info -f null - 2> variety_loudness.txt
# then read the S: values; per 10 s window note the range (max minus min)
```
Flag a **flat stretch** only when it coincides with a picture flag above or a P/N stall (QC 1.12, 2.13): the short-term range stays under about 3 LU for more than about 60 s (YouTube long), 15 s (Reels and Shorts) or 90 s (founder and business stories) with no music change, pause, drop-out or new voice [calibrate]. A steady, well-mixed talking head alone is not a flag. This is a flag for the edit, not a level fault: dialogue stays steady (QC 3.4), so the fix is never to push the voice up and down; it is a music change, an SFX on a real event, a pause, a drop-out, a second voice, or a calm "to" passage after an energetic "toward" one.

**Fixes, in order:** change shot size (punch-in or out at least 1.2x), insert a B-roll line that has a job (`filmmaking-broll.md` 3), a graphic or document shot, a music or tone change. Never a random zoom, whoosh or effect to "add energy". Write each flag and its fix in `review/qc-v<nn>.md` (QC 2.13).

### 10.2 Reference reels for this business

How the owner's chosen reference reels are analysed into the kit's `references/reference-notes.md` (hook, first 3 s, pacing, shot types, captions, sound, look, structure, CTA, why it works for this ICP) is in `platforms-now.md` 7.1. Analysis only: patterns inform this business's own edit, nothing is copied.

---

## 11. Clickbait and dark patterns to avoid

### Platform rules [established, official; recheck current text]
- **YouTube (India first, Dec 2024):** "egregious clickbait", where the title or thumbnail promises what the video does not deliver (especially news and current events), is removed; at first without strikes. Misleading-metadata and spam policies also apply. Enforcement data after 2024 was not found. [to verify]
- **Instagram (2024, extended 30 Apr 2026):** accounts that mostly repost others' content lose recommendations. Adding a border, watermark, subtitles or a credit does not make it original; meaningful own commentary or voiceover does. Other apps' watermarks are reported to cut reach. [reported]
- **Meta:** engagement bait ("comment YES", "tag 10 friends") is demoted. [established]
- **Disclosure:** YouTube's "altered or synthetic content" disclosure and Meta's "AI info" labels for realistic AI content; ASCI rules for paid and influencer content.

### India law
The Central Consumer Protection Authority's Guidelines for Prevention and Regulation of Dark Patterns (Nov 2023) treat patterns such as **false urgency**, basket sneaking, confirm-shaming and **disguised advertisements** as unfair trade practices. In video, the relevant ones are false urgency ("only 2 left", "offer ends tonight" when untrue) and ads disguised as content. [established; confirm the current text before advising owners on compliance]

### Rules for A21
1. Every hook, title and thumbnail promise is paid off in the video; checked line by line with timestamps.
2. No fake numbers, fake urgency, fake testimonials, fake before/after, AI "customers" shown as real.
3. No manufactured outrage or fear about health or money.
4. No reaction faces that do not match the content; no arrows or circles pointing at nothing.
5. Paid promotion disclosed; realistic AI content labelled.
6. Own or licensed footage only; reused clips carry meaningful commentary.
7. Explain to the owner: trust is a small business's long-term asset; one misleading viral video can cost repeat customers.

**Claude checks:** compare title, thumbnail text and hook with the transcript (each promise answered, with the timestamp); scan captions for urgency and scarcity words and get owner confirmation; flag stock or AI footage that could pass as real customers.

---

## 12. Myths

| Myth | What the evidence says |
|---|---|
| "Attention span is 8 seconds, less than a goldfish" | Traced to a 2015 Microsoft Canada marketing report citing Statistic Brain; the BBC (2017) found no study behind it |
| "Zeigarnik: open loops are remembered better" | 2025 meta-analysis: no memory advantage; the urge to resume does exist |
| "Mirror neurons make viewers feel what they see" | Overclaimed; empathy involves many systems |
| "Kuleshov: a cut can turn any face into any emotion" | Real but modest and uneven |
| "Subtle primes make people buy" | Many social-priming studies failed to replicate |
| "Faster cuts always mean higher retention" | Pace helps arousal; overload hurts understanding of dense content |
| "85% watch with sound off" (applied to Reels) | Old Facebook-feed figure; short-form is largely sound-on; caption anyway |
| "A DM send counts exactly 3 to 5 likes" | Not confirmed by Instagram |
| "The algorithm wants X% retention" | No platform benchmark; use the channel's own baseline |
| "Angry content always wins" | It spreads but damages trust; awe and practical value spread and are safer |
| "Stories release oxytocin, so viewers buy" | Contested research; do not use as an argument |

---

## Sources

1. YouTube Help, "Measure key moments for audience retention" — https://support.google.com/youtube/answer/9314415
2. YouTube Help, Shorts analytics, viewed vs swiped away — https://support.google.com/youtube/answer/12220281
3. Social Media Today, Instagram adds retention insights for Reels — https://www.socialmediatoday.com/news/instagram-adds-retention-insights-reels/758464/
4. Instagram Creators, "Rewarding original creators" — https://creators.instagram.com/blog/rewarding-original-creators-on-instagram
5. Google India blog, enforcement against egregious clickbait (Dec 2024) — https://blog.google/intl/en-in/products/platforms/strengthening-enforcement-against-egregious-clickbait-on-youtube/
6. Berger and Milkman, "What Makes Online Content Viral?", *J. Marketing Research* 2012 — https://faculty.wharton.upenn.edu/wp-content/uploads/2011/11/Virality.pdf
7. Annie Lang, Limited Capacity Model (LC4MP), *J. Communication* 2000 — overview https://en.wikipedia.org/wiki/LC4MP
8. Loschky, Smith et al., "What would Jaws do? The tyranny of film", *PLoS ONE* 2015 — https://pmc.ncbi.nlm.nih.gov/articles/PMC4659561
9. Kang, Loewenstein et al., "The wick in the candle of learning", *Psych. Science* 2009 — https://www.cmu.edu/dietrich/sds/docs/loewenstein/WickCandleLearning.pdf
10. Ghibellini and Meier, Zeigarnik and Ovsiankina meta-analysis, 2025 — https://ideas.repec.org/a/pal/palcom/v12y2025i1d10.1057_s41599-025-05000-w.html
11. Reuters Institute Digital News Report 2025, India — https://reutersinstitute.politics.ox.ac.uk/digital-news-report/2025/india
12. Robert Cialdini, *Influence* (2021 ed.); Jonah Berger, *Contagious* (2013); CCPA Guidelines for Prevention and Regulation of Dark Patterns (Nov 2023)
