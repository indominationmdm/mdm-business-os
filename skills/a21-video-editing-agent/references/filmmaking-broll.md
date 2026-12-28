# Film-making, footage judgement and B-roll

State as of 23 Dec 2026. Re-check facts marked [reported] or [to verify] online before relying on them.

Use this file in V1 (footage check), V2 (story plan, B-roll map, missing shots), the Approval 1 finishing plan and whenever the owner must shoot again. Claude cannot watch video: every check below works from `ffprobe` metadata, extracted frames, the transcript and FFmpeg measurements.

Evidence marks: [established] widely agreed craft or official docs; [research] studies; [reported, date] trade or creator data; [to verify] not confirmed.

---

## 1. Film grammar an editor judges in footage

### 1.1 Shot sizes [established]
From widest to tightest: extreme wide, wide, full (head to toe), medium long (mid-thigh), medium (waist), medium close-up (chest), close-up (face), extreme close-up (eyes, a stitch, a label).

- **Why:** each size answers one question. Wide = where. Medium = what is happening, body language. Close = who, and what they feel. Extreme close = detail, skill, texture.
- **Rule:** consecutive shots of the same subject must differ by at least one size step, or by about 30 degrees of angle (see `editing-craft.md`). Three or more same-size shots in a row feel flat.
- **By type:** Reels live in medium close-up and close-up (faces must read on a small screen). YouTube long uses medium and medium close-up for A-roll, with wides to breathe. Founder story uses a calm medium close-up plus close-ups at emotional peaks. Business story needs the full range, especially establishing wides of the place.
- **Claude check:** estimate face height as a share of frame height in extracted frames. Rough guide (heuristic, test on real footage): about 10 to 15% = medium, 25 to 40% = medium close-up, 50%+ = close-up. Flag runs of three or more same-size shots.

### 1.2 Angles [established]
- Eye level: neutral, honest. Default for founders.
- High angle: subject looks smaller, vulnerable.
- Low angle: power. Use sparingly for owners; it can read as arrogant.
- Top-down: process, food, hands at work. Excellent for vertical video.
- Over-the-shoulder / POV: puts the viewer in the work.
- Dutch tilt: unease. Rarely right for a business.
- **Common fault:** phone held at chest height pointing up at the owner, ceiling in frame. Lens should be at eye height or slightly above.

### 1.3 Camera movement [established]
Static, pan, tilt, push-in (rising importance), pull-out (reveal, ending), follow, handheld (urgency, intimacy), orbit, gimbal glide.
- Every move needs a reason: follow action, reveal, emphasise.
- A usable move holds 1 to 2 s still before and after, so the editor can cut in and out.
- **Claude check:** frame differences at the start and end of a moving clip; if the move starts on frame 1 and never settles, mark "cut inside the move only".

### 1.4 Composition [established]
1. Eyes on the upper third line. For horizontal interviews, subject on a vertical third, not dead centre. In 9:16 centre framing is usually right; keep eyes near the top third.
2. Headroom small: about 10 to 15% of the frame height above the head in a medium shot, 0 to 5% in a close-up, where a slight crop of the top of the head is normal [reported, one creator; calibrate]. Too much empty space above the head is the most common amateur fault.
3. Look room: more space on the side the person looks or moves toward.
4. Depth: foreground, midground, background layers (a jar soft in front, hands in the middle, shop behind). Subject 1.5 to 3 m from the wall.
5. Clean background: nothing growing out of the head, no bright window behind the face, no clutter that fights the brand.
- **Claude check:** draw a thirds grid on stills (`drawgrid`), judge eye line and headroom; measure brightness of the area behind the face to catch backlit windows.

### 1.5 Lens feel [established]
- Phone main lens is about 24 to 26 mm equivalent; ultra-wide about 13 mm; telephoto 2x to 5x about 48 to 120 mm.
- Wide lenses close to a face distort it. For a talking head, use 2x from 1 to 1.5 m, not 1x close up. Ultra-wide only for spaces.
- Portrait/Cinematic mode fakes background blur; hair and glasses edges often break. Check edges in frames before using.
- **Claude check:** lens and focal length from QuickTime metadata via `ffprobe` or `exiftool` [to verify per device].

### 1.6 Screen direction and coverage [established]
- Keep the camera on one side of the line between two people, or of a movement direction (180-degree rule; details in `editing-craft.md`).
- A product moving along a line keeps moving the same way across cuts unless a head-on shot resets it.
- Good coverage overlaps action between shots (the same pour in wide and close), so the editor can cut on action. Props, hand positions, liquid levels and wardrobe must match.

---

## 2. Lighting checks

[established] (Blain Brown; In Depth Cine). Claude cannot relight footage; it judges it, decides what grading can fix, and suggests a reshoot at Approval 1 only when it cannot (a shoot list hard stop if the footage is unusable).

| Check | Good | Fault | What Claude measures |
|---|---|---|---|
| Direction | Window or light at about 45 degrees to the face | Window behind the person (silhouette); overhead tubes (dark eye sockets) | Face region much darker than frame average |
| Quality | Soft, large source | Bare bulb, noon sun, hard shadows | Visual check on frames |
| Colour | One colour temperature per scene | Window daylight (about 5600 K) mixed with yellow bulbs (about 3200 K): two-colour face | `signalstats` UAVG/VAVG far from 128; vectorscope PNG |
| Exposure | Face within its skin band in `color.md` 2.3 (bands marked [calibrate]); darker skin correctly sits lower | Clipped skin or sky (cannot be recovered); very dark faces (noise) | `signalstats` YAVG, YMAX, YHIGH per frame, face patch against the `color.md` 2.3 bands |
| Flicker | Steady brightness | Pulsing or rolling bands under LED/tube light | Rhythmic per-frame YAVG oscillation |

Rules:
1. India mains is 50 Hz. Shooting 30 or 60 fps under LED or tube light can flicker; 25/50 fps or shutter 1/50 or 1/100 avoids it [established; reported].
2. Mixed colour sources: tell the owner to switch one off. Grading cannot fully fix a two-colour face.
3. Values above are rules of thumb, not standards. Judge skin by eye on frames too, and never "correct" dark skin toward lighter.

Commands to test on first use:
```bash
# per-frame brightness, clipping and colour averages
ffmpeg -i clip.mp4 -vf "signalstats,metadata=print:file=stats.txt" -f null -
# vectorscope image from one frame for a colour-cast check
ffmpeg -ss 5 -i clip.mp4 -frames:v 1 -vf "format=yuv444p,vectorscope=mode=color3" scope.png
# try to reduce mild flicker (reshoot if strong)
ffmpeg -i clip.mp4 -vf "deflicker=size=5:mode=pm" -c:a copy out.mp4
```

---

## 3. A-roll and B-roll

[established] (documentary and news practice; B&H Explora).
- **A-roll:** the story track. Owner to camera, interview, customer testimonial.
- **B-roll:** supporting pictures. Process, product, place, people, details, old photos, screen recordings.

What B-roll does: shows what is said, hides cuts in the A-roll, controls pace, adds proof, carries emotion and brand look.

Rules:
1. Cover a cut with B-roll, then return to the face for key credibility and emotional lines. Trust is built on the face; do not bury the founder under stock footage.
2. Literal B-roll (says "hand-stitched", shows hand-stitching) for clarity. Lateral B-roll (says "it was a hard year", shows an empty shop at night) for emotion. Business videos need mostly literal, real B-roll; stock metaphors look generic.
3. Typical on-screen B-roll length (practice ranges, not rules): Reels 1.5 to 4 s; YouTube long and brand films 3 to 6 s; slow founder moments 5 to 10 s. **Proof is held as long as the story needs it** (from Saif's teaching): a strong `proof` shot that is the story's main event (the real moment the claim is about) may run 10 to 20 s, even in a Reel, instead of being squeezed to a few seconds by habit; it stays only while the action in it keeps moving the story (each moment a P in the P/N test, `editing-craft.md` 5.5). Mark it in the plan's Notes as a **planned proof hold**, so the variety audit (QC 2.13) treats it like a planned emotion hold. Show the proof right after the problem it answers.
4. Keep the B-roll's natural sound low under the voice (about 20 to 30 dB below dialogue) for life.
5. Match white balance and exposure of A-roll and B-roll so they feel like one world.
6. Real footage first, then free stock (Pexels, Pixabay), then Magnific stock. AI-generated shots only for `feeling`, `contrast` or `cover` pictures (the One Job table below), each listed with its cost in the Approval 1 finishing plan and inside `ai_budget_per_video`, labelled where platforms require, and never shown as the business's real work, customers or results.

Share of face vs B-roll by type:

| Type | Face (A-roll) on screen | B-roll role |
|---|---|---|
| Reels/Shorts | Varies; B-roll cuts every 1 to 3 s over continuous voice is common | Pace, proof, hook images |
| YouTube long | About 60 to 80% face | Examples, screen recordings, hiding jump cuts |
| Founder story | Face-led (the person is the story) | Old photos, old places, family, early product |
| Business story | 20 to 50% face | B-roll led (50 to 80%), interview voice over it |

**Claude execution (the B-roll map): the One Job Rule.** Method from the B-Roll Finder skill's idea of routing each beat instead of keyword-matching, and the "no job, no picture" rule from Alex's video-editing course, both in our words. From the transcript, tag every sentence with its job before choosing any shot. Every picture that goes on screen (B-roll, graphic, document, inserted photo, AI shot or drawn insert) carries the job tag of its line. A picture with no job is cut (QC 2.14).

| Job tag | What the picture does | Allowed pictures |
|---|---|---|
| `proof` | Backs a claim about this business: a product, the place, a process, a number, a result, a customer, a review, an award | **Only real footage and assets of this business:** the owner's footage, `06 Assets/assets-index.md`, `05 Founder & Trust/proof.md` (reviews and screenshots with permission), real documents (4.4). Never stock, never AI, never a drawing. A text or number graphic may restate a fact confirmed in QC 1.3, never dressed as a real document. No real asset means `MISSING`: a Find-list line (a suggestion at Approval 1), never a stand-in |
| `feeling` | Sets a mood, or shows an idea or a general situation, not a fact about this business | Own footage first; then licensed stock, an AI shot (`ai-models-map.md`) or a drawn insert, with its licence row in `licences.csv`, labelled where the platform requires, never looking like this business's premises, staff, customers or results |
| `contrast` | Puts two things side by side so the point lands: a problem and its fix, then and now, the wrong way and the right way | As `feeling`. But a before and after of **this business's own result** is `proof` (real only), and no patient before-and-after at all |
| `stay-on-face` | Emotion or credibility that needs the face | No cutaway |
| `cover` | Only an edit point to hide | Any allowed shot that matches the neighbouring line's job |

Stock, AI and drawn pictures are allowed only for `feeling`, `contrast` and `cover` pictures; the One Job tags are the same in every file of this agent.

Then build the table: timecode, sentence, role, needed shot, available clip (from frame labels) or `MISSING`, source and licence. It goes into the On screen column of the breakdown in `edit-plan-V<n>.md`.
- **On the exact word:** a cutaway starts on the first frame of the word it supports (from the word timings, frame-snapped), or up to 2 frames before; it ends at a clause end or on motion, never mid-word. A shot of the product lands on the product's name, not a sentence later.
- **Choose the shot by what the line means in this story** (from Saif's teaching): the picture that shows this owner's real want or moment, not the prettiest or most generic shot that fits the words. If the owner says the dream was the mountains, the shot is their own mountain footage, not a stock waterfall run.
- **Shared cultural references, without film clips:** the audience's common reference points (a famous film scene, a festival moment, a cricket memory) can be evoked by **recreating the feeling** with the owner's own footage or licensed stock (a similar framing, light or moment), or by licensed in-app audio the owner adds inside the app (`sound.md` 9.3). **Do not** cut clips from Bollywood or other films, TV, or other creators into a business video as B-roll, even a few seconds: it is a copyright risk and an originality problem (`sound.md` 9.2, `platforms-now.md` 1).
- **Every name and date said** (a person, a place, a year, the first shop) gets its real photo or document when one exists (4.4), tagged `proof`. A new person who is not on camera (a parent, a first customer) can get a face card with their real photo, name and relation (`motion-captions.md` 6), only with their consent, or the owner's yes for someone who has died. Both are options A21 decides per video, not fixed rules.
- **The Find list and the Make list** (in the Approval 1 finishing plan): from the map, two short lists. **"Dhoondhna hai"** (find): the real shots, photos and documents the owner must send or shoot, including every `proof` line marked `MISSING`; these are never replaced by AI or stock, and are offered as suggestions. **"Banana hai"** (make): the AI shots, graphics and drawn inserts, each with its cost in credits (about rupees) or "free (FFmpeg)", inside `ai_budget_per_video`. "Approved: rough cut" approves the Make list and its costs; nothing on it runs before that.
- **The business's taste file:** read `07 Projects/A21 Video kit/taste.md` before every plan and every B-roll map. It holds this owner's likes and dislikes as short rules, grouped under pace, captions, music, colour, motion and B-roll, each with the date and where it came from (the setup taste input, an Approval 1 or Approval 2 note, a V6 lesson). Add a rule only from the owner's own words or their Approval 1 or 2 notes; no customer names. When a rule and a plan disagree, the rule wins unless the owner changes it.

---

## 4. The 5 P's method and the five-shot sequence

### 4.1 The 5 P's of business B-roll
A synthesis of common documentary and brand practice (not a named published method):

| P | What to cover | Examples |
|---|---|---|
| Process | How it is made or done | Cutting, cooking, stitching, packing, consulting |
| Product | Hero shots, details, in use | Label facing camera, texture, product in a hand |
| People | Owner at work, team, customers (with consent), reactions | Staff laughing, customer receiving the order |
| Place | Exterior, signboard, interior, neighbourhood | Shutter opening, street, counter, workshop |
| Proof | Real evidence | Reviews on screen, awards, boxes leaving, busy counter, WhatsApp orders with numbers blurred |

**Hands at work** is the single most valuable B-roll for Indian SMEs: it shows skill and care without anyone having to perform. Shoot top-down and side-on, close and extreme close, 2 to 3 repetitions.

**Claude check:** label every clip with its P, size, angle, orientation, usable seconds, shake and exposure. A P with no usable clip goes on the missing list.

### 4.2 The five-shot sequence
Michael Rosenblum's method, taught by journalism schools (Andrew Lih, Videomaker, Envato Tuts+) [established]. For one action:
1. Close-up of the **hands**: what is happening.
2. Close-up of the **face**: who is doing it.
3. **Wide**: where it is happening.
4. **Over the shoulder**: links doer and action.
5. **Unusual angle**: low, top-down, through an object.

Sources differ on order (some start with the wide). Hands-first is easier for owners to remember. Each shot 10 s or more, steady, no zoom. Five shots of one action make a complete mini-scene that can be cut in any order and at any rhythm. This is the unit for every owner brief.

### 4.3 Shooting habits that make editing possible [established]
- Hold every shot 8 to 10 s. Owners usually send 2 s clips, which cannot be cut.
- No zooming while recording; walk closer or change lens between takes.
- Repeat actions 3 times (wide, medium, close) so the editor can cut on action.
- Shoot entrances and exits (empty frame, person enters; person leaves).
- Shoot the place empty and with people.
- Keep sound on for every clip.
- Exteriors in the first or last hour of sunlight; avoid noon.

**Claude check:** clip duration via `ffprobe`; clips under 4 s are "cutaway only"; never use a clip across a zoom.

### 4.4 Documents, old photos and archive as proof
The way Vox, Johnny Harris and Dhruv Rathee's team make paper move [own and observed], fitted to an SME: often the strongest proof is on paper, and moving it slowly makes it watchable instead of an archive dump.
- **What to look for, then suggest on the Find list at Approval 1** (V1 gaps): the first bill book or first invoice, the old shop or first stall photo, the first order slip, the loan or lease letter, certificates and registrations (GST, FSSAI, ISO, trade licence), awards, newspaper cuttings, old product packaging, early WhatsApp orders. Only what the story actually uses.
- **How to capture:** a scan if the owner has one; else a phone photo flat, in daylight from a window, phone parallel to the paper, no flash, no glare, the whole page in frame, 2 or 3 shots. Old photos the same way, never re-photographed off a phone screen.
- **Privacy first:** before any motion, blur every phone number, account or GST number not meant to be public, address, customer name, signature and patient detail on the still (`motion-captions.md` 6.1). The blur sits on the still, so it moves with the paper. QC 7.5 checks it at full size.
- **Never fabricate.** Only real documents of this business. No AI-made, re-typed or "cleaned up" document is ever shown as evidence. AI may restore an old photo (scratches, fading) only as a Make-list job approved with "Approved: rough cut", and gets an on-screen label if the restoration changes content (a face, text, a background).
- **Motion and highlight** (slow push-in, a highlight on the key line, a paper texture, one soft sound): `motion-captions.md` 6.1. Each document shot is a `proof` line in the B-roll map, and every number or date it shows goes on the confirm-with-owner list.

---

## 5. Art direction and brand fit

[established] (production design practice; Bruce Block, *The Visual Story*). Every frame should say the brand.

1. **Set:** real place, tidied. Remove plastic bags, wires, random calendars, competitor products, personal clutter, clashing signage. Keep things that prove authenticity: tools, raw material, certificates, a worn workbench. Indian SMEs gain from "real, tidied", not a fake studio.
2. **Props:** brand-coloured items in the background (packaging, mugs, plants); hero product clean, label to camera, fingerprints wiped.
3. **Wardrobe:** solid mid-tones. Avoid fine stripes and checks (moiré on phones), pure white (clips), pure black (loses detail), other brands' logos. Brand colour or a complementary one. Same outfit across shoot days for continuity; photograph it.
4. **Palette:** 2 to 3 brand colours plus neutrals. Warm skin against a cool or neutral wall separates well. Similar colours feel calm; contrast feels energetic (Block).
5. **Brand fit by position:**
   - Premium: fewer, cleaner elements, more empty space, slower movement, softer light.
   - Mass or value: busy, warm, crowded, energetic, real customers.
   - Heritage or family: warm tones, old photographs, textures.
6. **Signature visual:** one recurring element per brand (a colour, a ritual shot, a place) helps memory; "sameness" is a reported 2025 weakness of Indian brand content [reported, 2025-26, trade press].

**Claude execution:** read the Business HQ brand kit and ICP first. Extract dominant colours from frames and compare with brand colours; flag clashes. Write a pre-shoot art direction card: what to remove, what to wear, which props to place.

Commands to test on first use:
```bash
# 8-colour palette of one frame for brand-colour comparison
ffmpeg -ss 10 -i clip.mp4 -frames:v 1 -vf "palettegen=max_colors=8:reserve_transparent=0" palette.png
```

---

## 6. Storyboard and shot list of missing shots

[established] (Steven Katz, *Film Directing Shot by Shot*; StudioBinder).

For documentary-style business video the working order is:
1. Transcript.
2. Paper edit (story beats with timecodes from the transcript).
3. B-roll map (section 3).
4. Shot list of missing shots.
5. Storyboard, at least for the hook and key sequences.

**Why:** planning finds missing shots before cutting, and the owner sees the visual story only at the two autopilot approvals (the rough cut with its finishing plan, then the final). That is how revisions stay at two rounds.

**Shot list for the owner** (simplified from StudioBinder's industry columns):

| # | What | Where | Size (wide / medium / close) | Vertical or horizontal | Seconds | Sound needed | Done |
|---|---|---|---|---|---|---|---|

**Storyboard as a contact sheet:** chosen frames from the owner's own footage in order, with timecode, plus text cards for gaps (`MISSING: hands packing box, top-down, 10 s`). Vertical boards for Reels, with the safe zone marked and the first 1 to 3 s hook frame as its own board. AI stills may be used only as planning sketches labelled "reference only", never presented as real footage.

Commands to test on first use:
```bash
# contact sheet: one frame every 2 s, 4x3 grid, with timecode
ffmpeg -i clip.mp4 -vf "fps=1/2,scale=270:-1,drawtext=text='%{pts\:hms}':x=5:y=5:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.5,tile=4x3" -frames:v 1 sheet.png
# frames at scene changes
ffmpeg -i clip.mp4 -vf "select='gt(scene,0.3)',scale=360:-1" -vsync vfr scene_%03d.png
```

---

## 7. Vertical 9:16

1. **Native vertical vs crop** [established; reported, 2026]: a 9:16 crop from 4K UHD (3840x2160) is about 1215x2160, still above 1080x1920 delivery, so one 4K horizontal master can feed both formats. A crop from 1080p horizontal is about 608x1080 and looks soft; do not use it for main shots. Shoot native vertical when the content is mainly Reels.
2. **Safe zone** [reported, 2026; not an official Meta spec]: on 1080x1920 keep faces, key text and logos inside the safe box **x 65 to 888, y 288 to 1248** (the same box in every A21 file; details in `motion-captions.md`). Organic captions may drop to about y 1500 with the right 192 px clear. Ads may need a tighter zone. Re-check Meta's guide or the in-app preview.
3. **Composition:** eyes about one-third from the top (about 600 to 700 px) so the face sits above the caption zone. Vertical subjects suit the frame (a person standing, doors, shelves, pouring). Top-down process shots work very well. Avoid wide group shots.
4. **Reframing 16:9 to 9:16:** follow the face per shot, not a fixed centre crop.

Commands to test on first use:
```bash
# safe-zone preview box on a 1080x1920 frame
ffmpeg -i reel.mp4 -ss 3 -frames:v 1 -vf "drawbox=x=65:y=288:w=823:h=960:color=red@0.8:t=4" safe.png
# reframe 4K horizontal to vertical with crop centre X chosen per shot from face position
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih:X:0,scale=1080:1920" out.mp4
```

---

## 8. Phone settings and ingest checks

### 8.1 Frame rate and 50 Hz India [established]
- 24 fps: film motion. 25 fps: India/PAL standard, flicker-safe under 50 Hz light. 30 fps: social default, flicker risk indoors in India. 50/60 fps: smoother, allows 2x slow motion. 120/240 fps: slow motion, needs strong light.
- **A21 default:** 25 fps for all indoor shooting under artificial light; 50 fps for B-roll that may be slowed; 30 fps acceptable outdoors in daylight.
- iPhone: Settings > Camera > Record Video > Show PAL Formats gives 25 fps [reported].
- Android: many "Pro video" modes offer 25 fps; some models lack it in the stock camera [to verify per device]. Fallback: Blackmagic Camera app (free) on supported phones, or 30 fps with shutter 1/50 or 1/100.
- Timeline rate = the A-roll's rate. Do not mix 24/25/30 without conforming; 30 to 25 conversion can stutter.

### 8.2 Shutter [established]
Shutter about 1/(2 x fps): 1/50 at 25 fps, 1/60 at 30. Auto mode in daylight uses very fast shutters (choppy motion). For owners this is optional; flicker avoidance indoors matters more.

### 8.3 Variable frame rate (VFR) [reported]
Phones record variable frame rate. Editing VFR causes audio drift and stutter. If `r_frame_rate` and `avg_frame_rate` differ, convert to constant frame rate before any edit.

### 8.4 HDR off [established; reported, Nov 2025]
iPhones record HDR (Dolby Vision HLG, 10-bit) by default. Mixed HDR and SDR clips look inconsistent; HDR shown on SDR screens or by tools that ignore the metadata looks washed out or too bright. Instagram iOS added proper Dolby Vision support in Nov 2025 (Meta Engineering); Facebook, WhatsApp, many Android viewers and editing apps may still mishandle it [to verify]. **Rule:** the shoot card asks owners to turn off HDR Video (`color.md` 4.5). When HDR arrives, tone-map to SDR Rec.709 and check frames by eye. Deliver SDR.

### 8.5 Rotation
Phones store rotation as metadata. FFmpeg auto-rotates by default; some tools do not. Read it before cropping or reframing.

### 8.6 Other
- 4K at 25/30 for B-roll (room to crop and reframe); 1080p acceptable for talking heads when storage is short.
- HEVC is the normal phone format. ProRes or Log only for skilled shooters (huge files, needs grading).
- Tap-and-hold to lock focus and exposure so brightness does not pump.
- Wipe the lens; lint is the top cause of hazy phone video.
- Stabilisation: phone stabilisation (iPhone Action mode, Android Super Steady) in good light; tripod or a wall for static shots; post-stabilisation crops 5 to 15%.
- A cheap wireless lav mic matters more than any camera setting (see the sound reference).

Commands to test on first use:
```bash
# ingest report: size, rates, colour, rotation, duration, audio
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,avg_frame_rate,color_transfer,color_primaries:stream_side_data=rotation:format=duration -of json clip.mov
# VFR to CFR at the clip's own nominal rate (25 or 30, from ffprobe); same command as ffmpeg-cookbook.md 4.2
ffmpeg -i clip.mov -vf fps=<source_rate> -fps_mode cfr -c:v libx264 -crf 17 -preset medium -af aresample=async=1 -c:a aac -b:a 256k -ar 48000 clip_cfr.mp4
# HDR (HLG/PQ, bt2020) to SDR Rec.709: use the command in ffmpeg-cookbook.md 4.3
# shakiness measure (needs libvidstab)
ffmpeg -i clip.mp4 -vf vidstabdetect=result=shake.trf -f null -
```
HDR signs in `ffprobe`: `color_transfer` = `arib-std-b67` (HLG) or `smpte2084` (PQ), `color_primaries` = `bt2020`.

### 8.7 Ingest checklist (every clip, V1)
1. `ffprobe`: resolution, rotation, VFR, HDR, duration, audio present.
2. Convert VFR to CFR at the project rate; tone-map HDR to SDR.
3. Extract frames (one per 2 s plus scene changes); label P, size, angle, orientation, usable seconds.
4. `signalstats`: flag underexposed, clipped, colour-cast, flickering clips.
5. Shake check; plan stabilise or drop.
6. Clips under 4 s are cutaway only.

---

## 9. Shoot guide for the owner

How the agent briefs an owner to shoot missing shots. Send **one batched brief** per round, in the owner's language (Hindi, Hinglish or English), not a stream of small requests.

### 9.1 What the brief contains
1. **Phone setup card (one time):** 4K 25 fps (or 1080p 25); HDR Video off; lens wiped; grid on; 1x or 2x lens only, no digital zoom; tap-and-hold to lock focus and exposure; orientation stated per shot.
2. **Numbered shot list:** at most 8 to 12 shots, grouped by place so one visit covers them. Use the table in section 6.
3. **Per shot:** what, size (close, medium, wide), angle (top-down, eye level), vertical or horizontal, "hold 10 seconds, don't move", repeat the action 3 times, keep sound on, nobody looks at the camera unless asked.
4. **Five-shot rule for each task:** hands, face, wide, over the shoulder, one creative angle.
5. **Light card:** face the window; switch off yellow bulbs when daylight or tube lights are on; no window behind people; exteriors in morning or evening.
6. **Art direction card:** what to clean or remove, what to wear, which products or props to place.
7. **Sound:** keep the phone close or use the lav mic; record 30 to 60 s of room silence in each location.
8. **Documents and old photos** the story needs, with how to photograph them (4.4).

### 9.2 Consent and privacy
- Customers and staff agree to be filmed before the shot; the consent line and its format are in `SKILL.md` "Rules for every edit" (patients and children: written consent, a child's from a parent).
- No customer names, phone numbers, invoices, screens with personal data or faces of people who did not agree. Frame them out, or do not shoot them. A person without consent who moves through the shot means the shot is dropped or cropped; tracked blur is a job for the human editor in Resolve, and such footage is never uploaded to any online tool.
- No staged "customers" presented as real customers, no invented results.

### 9.3 Sending originals (footage in)
- Claude opens the Studio's Inbox, `<studio_path>/02 Raw Footage/00 Inbox - naya footage yahan/` (default `~/Movies/MDM Video Studio/<Business>/...`, Windows `%USERPROFILE%\Videos\MDM Video Studio\<Business>\...`), in Finder or Explorer, and the owner puts the files there. Claude sorts a checked copy into the shoot folder, which becomes `raw_path` (`workflow-tools.md` 4.3); this is a standing permission (`inbox_sort` in `settings.md`), non-destructive, and the originals are never moved, changed or deleted.
- Ways to send: AirDrop, a cable, Google Drive, or WhatsApp Desktop as a **document/file**, never as a normal WhatsApp video (it is heavily compressed) [established].
- If clips already came compressed through WhatsApp, asking for the originals is one of the Approval 1 suggestions (a hard stop only if the clips are unusable). Meanwhile use the clips, note "soft" for them in `intake.md`, and do colour matching only (no heavy grading or punch-ins on them).
- Owners never drop footage in the HQ's `08 Inbox`; footage goes only to the Studio's `02 Raw Footage/` Inbox.
- Do not edit, filter or trim clips in the phone before sending.
- Keep the original file names.

### 9.4 On arrival
Claude runs the ingest checklist (section 8.7) and replies once, batched: which shots are accepted, which need a retake and why (one line each). No second partial round unless a retake also fails.

### 9.5 When the owner cannot shoot more
Plan around scarcity rather than wait: reuse and reframe from 4K, use stills and old photos (filmed flat in even light), screen recordings, free stock for generic context, and say clearly in the edit plan which beats will be weaker without the real shot.

### 9.6 Pre-shoot test clip: the Footage Checker (V0 or V1)
Before a real shoot (a founder story, a business story, or any shoot from V0 or V1's gap list), ask the owner for one **10-second test clip** from the exact spot, with the same phone, light and mic, saying one line in a normal voice, sent as a document (9.3). Claude checks:
1. **Headroom and framing** on a still with the thirds grid (1.4): about 10 to 15% above the head in a medium shot, 0 to 5% in a close-up [reported, calibrate]; eyes near the upper third; the eyes and mouth inside the 9:16 safe box (the top of the head may sit above it, since the box starts at 15% of the height). Overlay for the still (tested, FFmpeg 9.1):
   ```bash
   ffmpeg -ss 5 -i work/analysis/testclip.mp4 -frames:v 1 -vf "drawgrid=w=iw/3:h=ih/3:t=2:c=white@0.6,drawbox=x=0:y=ih*0.05:w=iw:h=3:c=yellow:t=fill,drawbox=x=0:y=ih*0.10:w=iw:h=3:c=lime:t=fill,drawbox=x=0:y=ih*0.15:w=iw:h=3:c=lime:t=fill,drawbox=x=65:y=288:w=823:h=960:c=red@0.8:t=4,scale=540:-2" work/analysis/headroom.png
   ```
   Yellow line 5%, green lines 10% and 15%, red the safe box (a horizontal clip needs its own box).
2. **Light** (section 2): exposure on the face, no window behind, no mixed yellow and white light, no flicker under tube lights.
3. **Mic** (`sound.md` 3.5): speech level, the noise floor on the pause, echo, fan or AC hum (`ffmpeg-cookbook.md` 2.6).
4. **Background** (1.4, section 5): nothing growing out of the head, clutter, private data in view, brand fit.

Then **one batched fix list** (at most 5 lines, the most important first) in the owner's language, and a second test clip only if a fix was big. It is advice; it never blocks the shoot.

---

## 10. What is working now (re-check live)

[reported, 2025-26; Indian trade press, not hard data]. Refresh with the Trend Pulse (once per series, or when the last one is more than 30 days old; `platforms-now.md` 7).
- Founder-led, behind-the-scenes content (the workshop, packing orders, family) keeps winning on trust for small and D2C brands.
- Realness over polish for small-town audiences: clean and intentional, not glossy.
- Episodic series and story arcs instead of one-off reels: plan wardrobe and place continuity across episodes.
- Long and short together: a YouTube hero film with Reels cut-downs. Shoot 4K with dual-orientation framing.
- Region-specific edits from one shoot: shoot B-roll without text baked in.
- AI visuals are common in Indian ads [reported]; for SME trust content real footage stays the core.

## Myths
- "Cinematic needs 24 fps." Under 50 Hz lights 25 fps is safer and looks nearly the same.
- "Portrait mode makes it cinematic." It often breaks on hair and glasses; real distance from the wall works better.
- "You need 3 to 5x more B-roll than you use." A vendor rule of thumb; real SME shoots have far less. Plan for scarcity.

## Sources
1. Blain Brown, *Cinematography: Theory and Practice*, Routledge: https://www.routledge.com/Cinematography-Theory-and-Practice-For-Cinematographers-and-Directors/Brown/p/book/9781032953366
2. Joseph V. Mascelli, *The Five C's of Cinematography*, Silman-James (1965).
3. Steven D. Katz, *Film Directing Shot by Shot*, Michael Wiese Productions (2019 ed.).
4. Bruce Block, *The Visual Story*, Focal Press/Routledge.
5. StudioBinder, camera shots guide: https://www.studiobinder.com/blog/ultimate-guide-to-camera-shots/ and shot list template: https://www.studiobinder.com/blog/shot-list-template/
6. Videomaker, five-shot B-roll method: https://www.videomaker.com/how-to/shooting/composition/this-method-will-leave-you-shooting-b-roll-like-the-pros/
7. Envato Tuts+, visual storytelling with the five-shot method: https://photography.tutsplus.com/tutorials/visual-storytelling-with-the-5-shot-method-for-video-sequences--cms-24457
8. B&H Explora, improving documentary B-roll: https://www.bhphotovideo.com/explora/video/tips-and-solutions/how-to-improve-your-documentary-b-roll
9. Apple Support, ProRes and Log on iPhone: https://support.apple.com/109041
10. Meta Engineering, Dolby Vision on Instagram iOS (Nov 2025): https://engineering.fb.com/2025/11/17/ios/enhancing-hdr-on-instagram-for-ios-with-dolby-vision/
11. StudioBinder, vertical video: https://www.studiobinder.com/blog/vertical-video/
12. AdaptlyPost, social media safe zones 2026: https://adaptlypost.com/en/blog/social-media-safe-zones-2026-complete-guide
