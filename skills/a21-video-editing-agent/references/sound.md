# Sound: dialogue, music, SFX, loudness and music licensing

State as of 23 Dec 2026. Re-check facts marked [reported] or [to verify] online before relying on them.

Marks: [established] = agreed craft or official docs; [research] = studies; [reported, date] = trade or creator reports; [to verify] = test or confirm before use.

Used in: V2 (sound line per section, licence route; shown in the Approval 1 finishing plan), V3 (dialogue clean, rough music from the local library only), V4 (full mix, SFX, loudness), V5 (measure, licence record).

---

## 1. Sound planning rules

Sound is planned in V2, not added at the end. Viewers forgive soft picture sooner than bad audio; for phone talking-heads, dialogue cleanup is the biggest quality gain [established].

1. **Sound gives the picture its meaning (Chion, "added value").** The same shot reads proud, lonely or busy depending on the sound. *How:* for each section of the plan, write the one feeling the sound carries; choose music for it, never as "nice background" [established].
2. **Sound and image welded on the same frame (Chion, "synchresis").** A sound placed exactly on a visual event becomes part of that event. *How:* place every SFX on the frame of its event (caption appears, product lands, door shuts). Two or three frames late reads as an error; one frame early often reads tighter [established practice].
3. **Empathetic music only.** Music that ignores the emotion is a film device that confuses a business message [established].
4. **Design for sound (Randy Thom).** Leave space for sound: a held shot, a pause, the real sounds of the business. *How:* in V2 list where silence lands, where music turns, which real sounds (machine, kitchen, counter) are used [established].
5. **Two-and-a-half layers (Murch).** Words are decoded, music is felt, effects sit between. A listener follows about two to two-and-a-half layers of one kind before it turns to noise. *How:* never put sung lyrics under speech; under dialogue at most one music bed plus one ambience; SFX only in gaps or on visual hits [established].
6. **Sound map (Sonnenschein).** One row per section of the transcript: emotion, energy, music on/off, SFX moments, silence. This table goes into the finishing plan shown at Approval 1 [established].
7. **Mix order is fixed:** dialogue, then music, then effects, then ambience. Dialogue is the spine; everything else is set against it [established].

**Sound line per video type (for the plan in `edit-plan-V<n>.md`, shown at Approval 1):**

| | Reels / Shorts | YouTube long | Founder story | Business story |
|---|---|---|---|---|
| Dialogue | Upfront, compressed; breaths can be cut | Natural, steady over 5–20 min | Most natural; keep breaths and pauses | Owner and customer voices matched in tone |
| Music | Often beat-led, one track | Low bed or none under talk; music in intro, B-roll, chapter changes | Sparse arc; silence at the turning point | Score with a build; stems help |
| SFX | Accents on text, transitions, reveals | On graphics and chapter cards | Almost none; real sounds only | Real Foley and ambience, few designed SFX |

---

## 2. Dialogue rules

1. Every word must be clear on a phone speaker at medium volume in a noisy home or shop.
2. Protect the speech band, roughly 300 Hz to 4 kHz, from music (EQ dip in the music, or ducking).
3. Voices must not jump in level or tone across jump cuts and takes. Match tone (EQ) first, then level.
4. Put a 10–20 ms crossfade on every dialogue cut to remove clicks; this is the single home for that value, other files point here. Use J-cuts and L-cuts to hide edits at scene changes [established].
5. No edit point inside a word. Check every cut against the transcript's word timestamps.
6. Breaths: remove loud gasps, keep short breaths. Cutting all breaths is fine in a 15–45 s Reel and tiring in a 6-minute founder story.
7. **Never change what the owner meant by joining clips.** If a cut joins two phrases into a new claim, flag it in the review.

---

## 3. Cleaning phone audio

Usual problems: fan and AC rumble, traffic and horns, echo in tiled rooms, phone gain "pumping", wind, clipping, plosives, sibilance.

### 3.1 Chain order [established]

High-pass → de-clip / de-click (if needed) → noise reduction (one strong stage) → 50 Hz hum notches (if seen) → corrective EQ → compression → de-ess → tonal EQ → limiter → loudness normalisation (on the final mix only).

### 3.2 FFmpeg starting values (commands to test on first use)

Options were checked against the FFmpeg filter docs during research; none has been run on the owner's machine yet.

| Job | Filter and starting value | Trap |
|---|---|---|
| Rumble, handling | `highpass=f=80` (deeper voice), `f=100–120` (higher voice) | Above ~150 Hz the voice turns thin |
| Hiss above voice | `lowpass=f=12000` to `16000` | Only if hiss remains |
| Steady noise | `afftdn=nr=10:nf=-40:tn=1` | `nr` above ~15–20 dB sounds watery; check with `om=noise` (outputs only what was removed) |
| Neural denoise (free, local) | `arnndn=m=sh.rnnn:mix=0.8` | Feed it 48 kHz audio; `mix` 0.6–0.85 keeps natural tone |
| Gentle hiss | `anlmdn=s=0.0005` | Slow |
| Mains hum (India is **50 Hz**, not 60) | `equalizer=f=50:t=q:w=10:g=-30,equalizer=f=100:t=q:w=10:g=-20,equalizer=f=150:t=q:w=10:g=-15` | Only if hum lines show in the spectrogram |
| Clipping | `adeclip` | Mild clipping only; heavy clipping needs AI or a retake |
| Clicks, mouth noise | `adeclick` | |
| Mud, boxy tiled room | `equalizer=f=250:t=q:w=1.2:g=-3,equalizer=f=500:t=q:w=1.5:g=-2` | |
| Presence | `equalizer=f=3500:t=q:w=1:g=2`; air `highshelf=f=10000:g=1.5` | More than +3 dB turns harsh |
| Compression | `acompressor=threshold=0.1:ratio=3:attack=10:release=120:makeup=2` | Threshold is linear (0.1 ≈ −20 dBFS); aim for 3–6 dB gain reduction |
| Sibilance | `deesser=i=0.4:m=0.5:f=0.5` | **`i` defaults to 0, so the default deesser does nothing.** Always set `i` (0.3–0.5) |
| Uneven long take | `dynaudnorm=f=250:g=15:m=6` or `speechnorm` | Can lift breaths and noise in pauses |
| Gate | `agate=threshold=0.02:range=0.1:attack=5:release=200` | Makes background pump; prefer denoise |
| Peak safety | `alimiter=limit=0.89` (≈ −1 dBFS) | Then loudnorm |

Example voice chain to test:

```
ffmpeg -i voice.wav -af "highpass=f=90,arnndn=m=sh.rnnn:mix=0.8,equalizer=f=250:t=q:w=1.2:g=-3,acompressor=threshold=0.1:ratio=3:attack=10:release=120:makeup=2,deesser=i=0.4:m=0.5:f=0.5,equalizer=f=3500:t=q:w=1:g=2,alimiter=limit=0.89" -ar 48000 voice_clean.wav
```

What FFmpeg cannot do [established]:
- **No true de-reverb.** Echo needs an AI tool or a re-record. EQ cuts at 300–600 Hz only soften it.
- **No true de-plosive.** High-pass at 80–100 Hz removes most thumps; for a bad one, lower the first 20–40 ms of the word with `volume=...:enable='between(t,a,b)'`.
- **Wind distortion** needs AI or a retake.

**Do not over-clean.** Phones already run their own noise suppression. Stacking strong `afftdn` + `arnndn` + an AI tool gives an underwater or robotic voice. One strong denoise stage, then measure.

### 3.3 arnndn model choice

Models come from the GregorR rnnoise-models set (download once to `~/Models/rnnoise/`, copy the chosen model into the video's `work/assets/` for a render, record the source):
- `sh` (speech in recording noise): the default for talking-heads.
- `bd` (voice, including laughter, in recording noise): try for lively interviews and customer clips.
- `lq` (voice in general noise): noisier, outdoor-like recordings.
- `cb` / `mp` (general signal): not for dialogue.

The model README names no best choice [to verify]. At the setup test video (`one-time-setup.md` step 6), A/B `sh` and `bd` on 30 seconds, compare the noise floor and the owner's ear in that review, and save the winner in the business's kit file `07 Projects/A21 Video kit/settings.md` (with the loudness target used).

### 3.4 When AI cleanup is better

Use AI only after the free FFmpeg pass, and only when one of these is true:
- echo or room reverb, wind, horns, people talking nearby, music playing in the shop;
- noise is louder than or as loud as the voice;
- after FFmpeg cleanup the noise floor in pauses is still above about −50 dBFS.

Rules: the job is listed with its cost in the Approval 1 finishing plan, inside `ai_budget_per_video`, and runs only after "Approved: rough cut" (a new or higher cost needs a new yes). Test 30 seconds first, compare, then process the whole file. If the AI voice sounds artificial, mix back 10–30% of the FFmpeg-cleaned version.

| Tool | Notes [reported, Dec 2026] |
|---|---|
| Magnific `audio_clean_speech` (connected) | Keeps quiet and distant words; up to 1,800 s; `strength` 0–1 (default about 0.874). **`targetLufs` defaults to −19:** set it, or re-normalise the final mix afterwards. Check cost with Magnific's cost tool first |
| Magnific `audio_isolate` | Needs at least 4.6 s; strips music too |
| ElevenLabs Voice Isolator | Strips everything but the voice, including wanted ambience; add room tone back |
| Adobe Podcast Enhance Speech v2 | Free tier has daily limits; Premium adds strength control; 60–80% sounds natural, 100% can sound fake |
| Higgsfield `separate_stems` (connected) | Splits voice from a song playing in the shop |

Files leave the computer: only within `uploads` in `settings.md`, never footage with patients or children, never a person without a consent line.

### 3.5 Prevention (goes into the shoot guide)

Wireless lav mic clipped 15–20 cm below the chin; fans, AC and TV off for the take; soft room (curtains, sofa, bed) instead of a tiled room; phone in airplane mode; 30 seconds of room tone at each location; mic out of the wind; send one test clip before the full shoot [established].

---

## 4. Loudness

### 4.1 Targets

| Delivery | Integrated | True peak | Notes |
|---|---|---|---|
| Default (all web) | **−14 LUFS** | **≤ −1.5 dBTP** | Extra 0.5 dB guards against overs from AAC encoding [established practice] |
| Reels / Shorts | −14 to −12 LUFS | ≤ −1.5 dBTP | Louder (−9) gains nothing on YouTube and adds distortion [reported; creators disagree] |
| YouTube long, founder story | −14 to −16 LUFS | ≤ −1.5 dBTP | LRA 5–9 LU (founder story up to ~10) |
| TV / OTT spot | −23 LUFS (EBU R128) or −24 LKFS (ATSC) | −1 / −2 dBTP | Only if an owner runs a broadcast spot |

- YouTube turns loud uploads down and does not turn quiet ones up; about −14 is observed, not published [reported, Nov 2026].
- Meta publishes no target; −14 is the safe working value [reported, Nov 2026].
- Dialogue short-term loudness steady (±2 LU); a music-only intro never louder than the voice after it.
- A "−5 standard" heard in an editing class (unclear in its transcript) is **not** a target here: −5 LUFS would be far too loud and would be turned down and distorted. Keep the table above.

### 4.2 Measuring (commands to test on first use)

```
ffmpeg -i final.mp4 -af ebur128=peak=true -f null -
```
Read I (integrated), LRA and true peak from the summary. `ebur128=framelog=info` prints momentary and short-term loudness every 100 ms (`framelog=verbose` prints nothing at FFmpeg's default log level [checked 23 Dec 2026, FFmpeg 9.1]; add `-map 0:a -nostats` so only the audio is decoded); parse it to find sections that are too loud or too quiet.

### 4.3 Two-pass loudnorm, on the final mix only

Balance the tracks first, then normalise the finished mix (never each track).

Pass 1, measure:
```
ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -
```
Pass 2, apply with the measured values:
```
ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true -ar 48000 mix_norm.wav
```
Traps:
- loudnorm defaults are broadcast values (I −24, TP −2, LRA 7). Always set them.
- loudnorm works at 192 kHz inside; set `-ar 48000` on output.
- If the input is too dynamic it **silently switches to dynamic mode**, which can pump. Re-measure; if I or the sound is off, compress or limit the voice earlier and redo.

---

## 5. Music under voice: ducking and room tone

### 5.1 Levels [established practice; working ranges]

- Under continuous speech, music sits about **15–20 LU below the voice** (short-term). Explainers lower; emotional founder-story passages can rise to about 10–12 LU below.
- In gaps longer than about 1 s, bring music up 6–10 dB, and back down 150–300 ms before the next word.
- A 2–4 dB dip in the music at 1–4 kHz while speech plays clears the voice without burying the music.
- Instrumentals or "no vocals" stems only under speech.

### 5.2 Ducking (commands to test on first use)

Sidechain version (same graph as `ffmpeg-cookbook.md` 5.7; input 0 is the voice, input 1 the music):
```
[1:a]volume=0.5[m];
[0:a]asplit=2[voice][sc];
[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400:makeup=1[duck];
[voice][duck]amix=inputs=2:duration=first:normalize=0[mix]
```
- The voice is used twice (once as the sidechain key, once in the mix), so it must be split with `asplit`; a filter output can feed only one input.
- `duration=first` ends the mix with the voice, so a longer music file does not run past the last word.
- Attack 5–30 ms, release 300–800 ms (short release pumps).
- **`amix` normalises by default** (it lowers each input by the number of inputs). Always set `normalize=0` (or `weights`) and set levels yourself.

Transcript-driven version (closer to hand-riding, no pumping on breaths): build speech on/off spans from word timestamps and drive `volume='if(between(t,a,b),0.18,0.6)':eval=frame`, with `afade` on the music around each change.

**Riding the music through the whole film (keyframes)** (from Saif's teaching, in our words): ducking is only part of the job. Ride the music's level all through, like keyframes on a timeline: down under each line, up in gaps and after an emotional line (the swell after the line, 7.0), up where a part of the track goes thin, down before a drop-out. Claude writes the keyframes as a list of (time, dB) points from the word timings and the emotion map, and turns them into one curve with straight ramps between points:
```bash
# keyframes: -20 dB to 4 s, ramp to -8 dB by 5 s, hold to 9 s, ramp back to -20 dB by 10 s (tested, FFmpeg 9.1: measured -20, -14 mid-ramp, -8 dB)
K="if(lt(t,4),-20,if(lt(t,5),-20+12*(t-4),if(lt(t,9),-8,if(lt(t,10),-8-12*(t-9),-20))))"
ffmpeg -i work/audio/music_cut.wav -af "asetnsamples=n=480,volume='pow(10,(${K})/20)':eval=frame" work/audio/music_ride.wav
```
- `asetnsamples=n=480` makes the level update every 10 ms, so ramps are smooth with no zipper sound.
- Ramps of 150 to 300 ms around speech, longer (1 to 2 s) for emotional swells. The 15 to 20 LU under-voice range (5.1) still holds while anyone speaks; QC 3.10 checks it.

### 5.3 Room tone

- A silent gap after a jump cut or a removed "umm" sounds like the audio broke [established].
- Find the quietest 1–3 s of the owner's own footage (`silencedetect=n=-45dB:d=1`), loop it with `aloop` under the whole dialogue at its natural level, and crossfade edits over it. Better: the owner's 30 s room-tone recording.
- After AI cleanup add a very low ambience (−55 to −60 dBFS) so the voice is not in a vacuum.
- Under B-roll use the real sound of the place; else library ambience that sounds Indian (no American sirens).

---

## 6. SFX and Foley

**Foley** in business videos mostly means sweetening B-roll: the pour of chai, a box click, a sewing machine, a printer feed. It makes products feel touchable [established].

| SFX | Job | Placement |
|---|---|---|
| Whoosh | Sells a fast transition or zoom | Loudest point on the cut or the peak of motion; 0.3–1 s |
| Riser | Builds to a reveal | 1–4 s, ends exactly on the reveal; resolve with a hit or silence |
| Hit / impact | Marks a key number or reveal | On the frame the text appears; 3–6 dB below dialogue peaks |
| Pop / click / tick | Captions, icons, checkmarks | One per element, soft |
| Literal sounds (typing, shutter, register, ding) | Illustration | Only if it is on screen |
| Ambience bed | Place, realism | Low, continuous, crossfaded |
| Drop-out | Emphasis before the key line | 0.3–1 s of near silence before the big statement: one of the strongest tools |

**Density by type:** Reels: up to one accent every 2–4 s in fast styles, matched to brand tone. YouTube long: on graphics and section changes. Founder story: almost none beyond real sounds. Business story: real Foley and ambience, few designed SFX.

**When SFX sound cheap** [reported, editor forums, 2024–2026]: on every cut or caption word (it reads as "template"); louder than speech; meme sounds (vine boom, airhorn) for a serious brand; cartoon sounds in founder struggle, health, finance or luxury; a whoosh with no motion; stock sounds everyone recognises.

**Brand sound:** decide once per business (soft and organic, or punchy and tech) and store it in the brand kit. A 1–3 s sonic logo on the end card can help recall [established marketing practice].

### 6.1 SFX realism, movement and honesty

From Saif's teaching, in our words, checked against the rules above.
1. **A missing real sound may be added** when the event really happened and the phone did not catch it (a parachute opening far away, a shutter coming down behind glass). It is sound design, not a fake, as long as the event is real.
2. **Distance:** a far sound is quieter and duller, with fewer highs. Lower its level, cut its highs, and, as a creative choice, drop its pitch a little so it reads as bigger and farther; add a light ambience bed of the place under it.
3. **A raw burst before silence:** where the music ends into a stillness or a black beat, let the raw sound of the moment (wind, the crowd, the machine) come up full for about 1 to 2 s first, then cut to the silence. The contrast makes the silence land (method and limits in 7.1, earned stillness).
4. **Cheers and crowd sounds only when they fit the truth:** a library cheer may stand in for a real cheer the mic missed (the owner really shouted, people really clapped). Never a crowd, applause or "customers" reacting where there were none, and never laughter on a line that got none: that is fake social proof (`attention-emotion.md` 7). Low and short, under any speech.
5. **Panning with movement:** when the subject moves across the screen (right to left), its SFX may move with it in the stereo field, the way a real sound reaches one ear first. Only SFX move; dialogue stays in the centre and music stays as mixed. Keep the move inside about 80/20 (never hard left or right) and use gains that always add up to 1, so a phone playing in mono hears the same level all through (QC 3.13).
6. **Density stays as above:** these are for real events in the story, not accents on every cut.

Commands (tested on synthetic audio, FFmpeg 9.1):
```bash
# distance: pitch down about 2 semitones with the length kept (rubberband), highs cut, 8 dB quieter (tested: 440 to 391 Hz, length unchanged)
ffmpeg -i work/assets/sfx/open.wav -af "rubberband=pitch=0.89,lowpass=f=3500,volume=-8dB" work/audio/open_far.wav
# pan a mono SFX from right (0.6) to left (-0.6) over 2 s; L and R gains add up to 1, so the mono fold-down level never changes
POS="(0.6-1.2*clip(t/2,0,1))"
ffmpeg -i work/assets/sfx/whoosh.wav -filter_complex "[0:a]aformat=channel_layouts=mono,asetnsamples=n=240,asplit=2[l][r];[l]volume='(1-${POS})/2':eval=frame[L];[r]volume='(1+${POS})/2':eval=frame[R];[L][R]join=inputs=2:channel_layout=stereo[a]" -map "[a]" -c:a pcm_s24le work/audio/whoosh_pan.wav
```
- Without `rubberband` in the build, `asetrate=48000*0.89,aresample=48000` lowers the pitch too but makes the sound about 12% longer; re-place it on its event frame.
- `t` counts from the SFX file's start; for a move that starts later in the file, write `clip((t-T0)/D,0,1)`. Then place the panned SFX on the timeline with `adelay` as usual.
- Mono check on the panned file: `pan=mono|c0=0.5*c0+0.5*c1` and `ebur128` give the same loudness as the same SFX centred (desk test: −31.9 LUFS both), and `aphasemeter` stays positive (gains only, no phase change).

---

## 7. Music: choice, beats, endings

### 7.0 The emotion map comes before any track

From Hayden Hillier-Smith's teaching: decide the feelings first, then find music for them; never start from a track you like.
1. **Write the map** from the line-by-line breakdown (`story-for-edit.md` 1): one feeling per section ("doubt", "grit", "relief", "pride"), with its energy (low, rising, high) and where music is off. This is the feeling column of the sound map (section 1, rule 6). **Crest and trough** (from Saif's teaching): across sections the energy should rise and fall, not run flat. A common true-story shape: high (the hook, the proof) → low (the backstory) → near silence (a pause or the earned stillness, if any) → high (the push for the goal) → calm (the goal reached) → high again (the viewer's turn, `story-for-edit.md` 2.7, and the close). A shape to check against, never a template: the real story decides where the peaks fall, and the emotion curve check in `attention-emotion.md` 6 and the flat-stretch check (QC 2.13) read the same map.
2. **One pick per feeling:** A21 shortlists 2 to 3 tracks for each feeling, first from the business's own mood library (9.9), then from Epidemic Sound by mood and tempo within the plan on record, and **picks one cue per feeling** with one line of why. At Approval 1 each pick is named with its preview link. Trending audio is reference only, never a candidate.
3. **One cue per feeling, changed at a real turn:** a short video usually keeps one track whose own build matches the map; a long video, and a story Reel of about 60 s or more with real turns, may use one cue per feeling (Saif's 2:20 story Reel used four), changing at chapter or story turns, never mid-thought. **Break a track where the story turns** instead of stretching one file over a change it does not fit: end it on a bar or phrase (7.3), into a hard cut, a drop-out or the next cue. Every cue is licensed and has its own `licences.csv` row.
   - **No music at the start when the footage is already intense:** if the opening's own sound carries it (a real fall, a crowd, a machine), let the raw sound play and bring music in at the first calmer turn. The hook still has meaningful sound within about 0.3 s (the first-3-seconds check, `attention-emotion.md` 4).
4. **Montages and music-led sections:** lock the track first, find its bars and phrases (7.4), and cut the picture to **4- and 8-bar phrases**: shot changes on bar starts, section changes on phrase starts, the reveal on the downbeat after a build. Talking-head sections still follow speech (7.2).
5. **Check:** each music peak sits after its emotional line; the feeling of each section in the map matches the track's mode and tempo (7.1 table). The map and A21's pick per feeling (with its preview link) go in the Approval 1 finishing plan; nothing is downloaded before "Approved: rough cut".

### 7.1 Choose by emotion and tempo [established craft; tempo is a guide]

| BPM | Feel | Typical use |
|---|---|---|
| 60–80 | Reflective, sincere | Founder struggle, trust |
| 85–105 | Warm, explaining | YouTube long, services |
| 110–130 | Energetic | Reels, launches, offers |
| 130+ | Hype | Gyms, events |

- Match the speaker's pace; fast music under slow speech feels wrong.
- Sparse piano or strings for struggle; plucks and light percussion for progress; full drums for the win. Indian instruments can root a brand; avoid tourism-ad cliché.
- Under speech (especially fast Hindi or regional speech) use simple beds with little melody in 1–4 kHz: pads, low piano, rhythm.
- **Energy curve follows the story.** Founder story: soft or no music on the hook → sparse under the struggle → drop out at the lowest point or turning line → build under the turnaround → full at the resolution → clean ending under the CTA.
- **Earned stillness, chosen by video type** (from Hayden Hillier-Smith's teaching): in a founder story the single most serious moment may drop music, effects and jump cuts completely, once per film, so the return of the music feels earned (method in `playbook-founder-story.md` 7). **Black and silence** (from Saif's teaching) is one way to play the stillness: right after a hard, sudden moment (an accident, a death, a shutdown), cut the picture to black and the sound to full silence for about 1 to 2 s, often after a short raw-sound burst (6.1), then come back on the face or the next turn. It is the film's one stillness, not an extra one, and is shown the same way, inside the rough cut at Approval 1. True digital silence is allowed only under this black span; everywhere else gaps keep room tone (5.3, QC 3.9). A trailer-style teaser is the opposite case: no dead air at all (`playbook-business-story.md` 11). Reels keep only the short 0.3 to 1 s drop-out (section 6); a story Reel may make that one drop-out a 0.5 to 1 s black-and-silence beat after its hard moment, once.
- Long YouTube: change track at chapter changes; one loop for 12 minutes tires the ear [reported].

### 7.2 Cutting picture on bars and phrases

- At 120 BPM: beat 0.5 s, bar (4/4) 2 s, 8-bar phrase 16 s. Music moves in 4- and 8-bar phrases; phrase changes are where story changes belong [established].
- Cut on downbeats for strong moments, off-beats for energy; vary lengths (2, 2, 4 beats) so it is not mechanical.
- A visual action on the beat (clap, door shut, product down) beats a plain cut on the beat.
- Talking-heads: speech rhythm wins; do not force cuts to the beat. Beat-sync B-roll montages, intros and music-led Reels.

### 7.3 Editing the music itself

- Cut at bar starts, ideally phrase starts, on the same beat in both pieces; crossfade 20–80 ms (a hard cut on a drum hit often hides best).
- Shorten by removing whole bars or phrases, never half a bar.
- **The real ending:** back-time the track so its own ending lands on the last frame, then find an earlier join point. A plain fade-out feels unfinished. Fade (2–4 s) only when no ending exists, and never fade over a word.
- Use the library's stems and cutdowns (15, 30, 60 s versions) before hand-editing.

### 7.4 Finding beats (no ears)

1. Library metadata first (Epidemic lists BPM; stems and cutdowns are pre-cut).
2. FFmpeg-only method: print RMS energy per short window, then compute an onset curve and tempo in Node:
```
ffmpeg -i track.wav -af "asetnsamples=n=1024,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level:file=rms.txt" -f null -
```
3. **librosa (optional):** method 2 (FFmpeg only) is the default and needs nothing else. Only if librosa was installed at setup, Claude may write a short helper at run time in the work folder that finds tempo, beats and onsets and writes `beats.json`; the times are snapped to the frame grid in the EDL (`ffmpeg-cookbook.md` 5.12). `aubio` only if already installed.
4. Always confirm the grid: the downbeat is the hard part. Render a waveform image of a few seconds and check predicted beats sit on drum hits.

### 7.5 Trending audio on Reels

- No proven reach penalty for original or trending audio [reported, Jul 2026, to verify].
- For a business, "trending" means trending sounds inside the Meta Sound Collection, or a trend's **format and rhythm** set to licensed music of similar feel. The hook is usually the format, not the song. TikTok trend tools do not reflect India.

---

## 8. How Claude checks audio without hearing it

1. **Loudness:** `ebur128` summary and `framelog=info` (I, LRA, true peak, short-term per section).
2. **Noise floor:** find pauses with `silencedetect=n=-45dB:d=0.5`, then `astats` on those spans (via `atrim`). After cleanup aim for about −55 to −60 dBFS; above −45 is audibly noisy.
3. **Clipping:** `astats` peak level and samples at peak; runs of samples at 0 dBFS mean clipping.
4. **Spectrogram image** (`showspectrumpic=s=1600x800:legend=1`): horizontal lines at 50/100/150 Hz = hum; bright 5–8 kHz bursts on "s" = sibilance; grey fog = hiss; nothing above 3–4 kHz = over-processed or poor audio.
5. **Waveform image** (`showwavespic=s=1600x400:split_channels=1`): level consistency, ducking shape, flat tops (clipping), gaps.
6. **Transcript with word timestamps:** SFX on key words, ducking spans, no cut inside a word.
7. **Before/after:** compare noise floor and loudness of original and cleaned files; check the `afftdn ... om=noise` output carries little energy during speech (if it does, cleanup is eating the voice).
8. **Delivery check:** 48 kHz stereo, AAC 256–320 kbps (192 minimum), I = target ±1 LU, true peak on target at ≤ −1.5 dBTP (fail above −1.0 dBTP), mono fold-down (`pan=mono`) loses less than 3 dB and the voice stays, `aphasemeter` shows no phase problem.

**Owner's listening check (part of the Approval 2 review sheet).** Claude cannot hear, so the owner or editor listens on a phone speaker and on earphones and answers three questions:
1. Is every word clear?
2. Is the music ever too loud?
3. Any click, echo or robotic sound?

Any "no / yes" answer: note the timecode and fix before delivery.

---

## 9. Music licensing

Most important legal part of A21. Decide the licence route in V2, **before** choosing any track.

### 9.1 Words owners confuse [established]

- *Copyright-free*: no copyright (public domain, CC0). Rare for good music.
- *Royalty-free*: still copyrighted; you pay once or subscribe, and the licence terms (platforms, channels, ads, clients) still apply.
- *Creative Commons*: CC0 = anything; CC BY = credit required; CC BY-NC = no commercial use, and a business video is commercial.
- *Content ID claim* is not a *copyright strike*. A claim takes revenue, blocks or mutes; a strike is a takedown (three end a channel). Licensed music can still be claimed; disputes take up to 30 days.

**Myths, all false for business use:** "15 seconds is fine", "credit makes it legal", "I bought the song", "it's in Instagram's library so my business can use it", "short bits of music from YouTube don't get flagged on Instagram" (one editor's experience at most; detection is not permission, and a notice can come later). India has narrow fair dealing (Copyright Act s.52), not US-style fair use; brand promotion is not covered [established].

### 9.2 Indian cases [reported, 2026]

- *Sony Music v Pep Technologies* (mCaffeine), Bombay High Court: an **ad-interim injunction** on 3 Dec 2026, not a final ruling (next hearing 20 Jan 2027). The court restrained the company, at this early stage, from using Sony's songs taken from a platform's in-app library in its commercial promotion. The case is still open.
- *Zee v Nykaa* (Delhi High Court, pending): 12 promotional Reels allegedly used Zee songs; damages sought around US$200–210k.
- *Sony Music v Myntra*: reported ₹5 crore suit over 21 songs in ads.
- Labels (T-Series, Saregama, Sony, Zee, Tips) send notices to brands and agencies.

**Rule:** never use Bollywood, film or label songs, or Instagram's personal music library, in business promotion. Tell the owner in one simple line why: an Indian court has already stopped a brand from doing this (an interim order in Dec 2026, case still open), and one notice can cost more than years of licensed music. If the owner insists on a film song, the legal route is a commercial licence (for example Hoopr, India) [reported, 2025; to verify].

**Also do not:**
- strip the vocals or dialogue out of a film song or film scene with an AI stem tool to use the music underneath: the music is still the label's copyright;
- cut film or TV clips into the video as B-roll (`filmmaking-broll.md` 3).

To borrow the shared feeling of a famous film, recreate it with the owner's footage and a licensed cue of a similar mood.

### 9.3 Meta Sound Collection: only on Meta

This section is the single home for in-app audio rules; other files point here.

- Business accounts see the Meta Sound Collection (14,000+ tracks). Commercial use, including ads, is allowed **only on Meta's apps** [reported, 2026]. A Reel with this music must not be reposted to YouTube or a website.
- **In-app audio only from the Meta Sound Collection, added by the owner inside the Instagram app** at posting time. A21 never burns it into the file, never downloads it, and never uses film or label songs from the app. A21 delivers the Reel without that track (and tells the owner the level to set it to).
- Switching to a creator account to get the big library does not make brand use legal.
- Reels with licensed in-app music generally cannot be boosted as ads [reported].

### 9.4 YouTube Content ID and Shorts [established, YouTube Help]

- **A Short longer than 1 minute with any active Content ID claim is blocked worldwide.** A Reel repurposed as a 1–3 minute Short with a claimed track will simply not play.
- For 1–3 minute Shorts: zero third-party claimed music.
- YouTube Audio Library: free; standard-licence tracks need no credit; CC tracks need credit in the description. Use only on YouTube until its terms for other platforms are confirmed [to verify].
- Register (safelist) every channel the business uses with the music library **before** uploading.

### 9.5 Epidemic Sound: the chosen source

This section is the single home for the Epidemic plan rules; other files point here.

- Owner's decision: Epidemic Sound for music and SFX. The plan name and price are in `settings.md` (`music`).
- Plan terms [checked 23 Dec 2026, epidemicsound.com/our-plans]:
  - **Creator:** own channels only, **no digital ads, no client work**, 1 channel per platform.
  - **Pro:** ads and client work allowed, 3 channels per platform.
- **Rule:** the plan name (Creator or Pro) is recorded in `video-status.md` for every video. On **Creator** there is no ad variant, no boosting of the post, and no videos for client businesses (any business other than the account holder's own). Ads, boosting or client work need Pro; check the account page shows Pro before planning them.
- If A21 makes videos for several businesses from one account, each business beyond the account holder's own is client work (Pro), and its channels count toward the 3 per platform.
- Use Epidemic's stems, cutdowns and BPM data; register each business's YouTube and Instagram channels with Epidemic.
- Keep the download licence/certificate for each track.

**The Epidemic Sound connector** (connected at setup) is the route for Epidemic music:
- `SearchRecordings`: search by term, mood, BPM, duration, vocal type (use `NO_VOCALS` under speech). Its preview link lets the owner hear A21's pick per feeling at Approval 1 before anything is downloaded.
- `EditRecording` (with `PollEditRecordingJob` and `DownloadRecordingEdit`): makes a version of a track at an exact length, up to 5 minutes. It can keep a chosen region at a chosen time (`requiredRegionsAtOffsets`), for example the drop landing on the reveal, and can make a loopable version. Use it instead of hand-cutting loops when one track carries a section.
- `DownloadRecording`: the full mix or one stem (bass, drums, instruments, melody). Stems let the music thin out under dense speech.
- `SearchSoundEffects` and `DownloadSoundEffect` for SFX.
- Downloads: after "Approved: rough cut", the cues named in the finishing plan are downloaded under `music` and `downloads` in `settings.md`; a replacement within the plan on record is also allowed under `music` and named on the Approval 2 sheet. Keep the `ES_` file name. Each item gets a row, with its Epidemic id and the plan name, in **both** the kit's `music-licences.csv` and the video's `licences.csv`.
- The plan terms above still decide what is allowed (Creator: own channels, no ads).

### 9.6 Free sources and their limits

| Source | Limit |
|---|---|
| Meta Sound Collection | Meta apps only |
| YouTube Audio Library | YouTube only until verified; CC tracks need credit |
| Pixabay Music / SFX | Free commercial licence, but some tracks are in Content ID and can be claimed; keep the licence page; not for a brand name or trademark [reported, 2026] |
| Freesound | Per-file licence; use CC0 or CC BY only (keep the credit); never CC BY-NC |
| Uppbeat, Mixkit, Bensound | Free tiers often need credit or exclude ads [to verify each] |

### 9.7 AI music status [reported, 2026]

- Suno and ElevenLabs Music: free plans non-commercial; paid plans allow online commercial use with conditions. Udio: downloads disabled since its 2025 settlement [to verify].
- Connected tools (Magnific `audio_music_generate`, HeyGen `create_music`, Higgsfield `generate_audio`): terms not yet reviewed [to verify once per platform].
- AI music may not be copyrightable, so the business may not be able to stop copies. Use it only when Epidemic has nothing suitable, with the owner's yes, and record the terms.

### 9.8 Licence record rule

For every video, keep `licences.csv` in that video's folder (`V<nn>-<short-name>/`), one row per music track and SFX (the same file also holds stock clips, fonts and AI items). Every music and SFX item also has its row in the kit's `music-licences.csv` (9.9); both files are kept:

```
item,type,source,url,licence_or_plan,ai_tool_model,date,where_used
```

- *item*: title and ID as the library shows it.
- *type*: music, sfx (and, for the other rows, stock, font, ai).
- *source*: e.g. Epidemic Sound, Meta Sound Collection, Freesound.
- *url*: the track's or file's page.
- *licence_or_plan*: plan or licence type, plus certificate or licence ID and any required credit text.
- *ai_tool_model*: the AI tool and model, if the item was AI-made; otherwise blank.
- *date*: download or licence date.
- *where_used*: platforms and placements (Instagram organic, Meta ad, YouTube, website).

No row, no delivery. This is the first thing a Content ID dispute or a legal notice asks for. Before V5, check that every audio item in the timeline has a row and that each "where_used" is allowed by its licence.

### 9.9 The business's music and SFX library (index in the kit, files in the Studio)

Licensed tracks and sounds that suit this business, chosen once and reused across its videos, so the brand sounds the same and each video does not start a new search.

**Where:** the small files in the HQ kit `07 Projects/A21 Video kit/`, the audio in the business's MDM Video Studio (`studio_path` in the kit's `settings.md`, outside the HQ and any synced folder, `workflow-tools.md` 4):
- `music-library.md` (HQ kit): the index, one table per mood, with each file's full path;
- `<studio_path>/05 Background Music/<mood>/`: the music files, in these mood folders: `Calm`, `Hopeful`, `Emotional`, `Motivational`, `Energetic`, `Cinematic`, `Corporate`, `Playful`, `Suspense & Dramatic`. The owner (or Claude, with the owner's yes) may add a mood folder; it is then added to the index. The emotion map's feelings (7.0) are matched to these moods, for example grit or drive to `Energetic` or `Motivational`, doubt or tension to `Suspense & Dramatic`, pride or a win to `Motivational` or `Cinematic`, relief to `Hopeful` or `Calm`;
- `<studio_path>/06 Sound Effects/<type>/`: `Whooshes & Transitions`, `Impacts & Hits`, `Risers & Drops`, `Ambience` (real recorded ambience of this business's own place is the best ambience), `Clicks & UI`, `Nature & Real World`;
- `music-licences.csv` (HQ kit): one row per item in the standard columns `item,type,source,url,licence_or_plan,ai_tool_model,date,where_used`, where `where_used` lists the video ids that used it.

**Owner drops.** The owner may drop a track or a sound into the right folder at any time. The drop-in check at the start of each sitting finds it (`workflow-tools.md` 4.3): Claude adds its index row and its licence row, asking the owner for the source and plan if they are not known. An item whose licence is unknown is marked "licence unknown: not used" in the index, gets no licence row until the owner gives its source and plan, and is never used in any video before that.

**Index fields per item** in `music-library.md`: item (title and library ID), mood, BPM and key if the library gives them, stems and cutdowns available (15, 30, 60 s), the feeling it suits in this brand, where it fits (founder story, Reels, YouTube chapter changes, end card), the plan it was downloaded under, and notes from use ("worked under fast Hindi speech", "too bright for clinic content"). No customer names.

**Rules:**
1. Only licensed sources: Epidemic Sound within the plan on record (Creator: own channels only, no ads, no boosting, no client businesses; Pro for those), Freesound CC0 or CC BY with the credit kept, AI music only with its terms recorded and the owner's yes (9.7). Meta Sound Collection and trending audio never enter the library: in-app audio is added by the owner inside the Instagram app; trending audio is reference only.
2. An item downloaded under Creator is marked "Creator: no ads, no client work" in the index; it is never picked for an ad variant or for another business.
3. Before reusing an item in a new video, check the subscription is still active and the use is allowed [to verify the library's current terms after cancelling]; copy its row into that video's `licences.csv` with `where_used` filled, and add the video id to the kit row.
4. The library belongs to this business only. It is never copied into another business's kit (that would be client work, and the plan may not cover it).
5. The brand sound decided in section 6 (soft and organic, or punchy) is recorded in the brand kit (section 6); the library holds the matching files and the sonic logo file, if any.
6. Grow it from the per-video cue picks, V6 lessons and the owner's own drops; new downloads within the plan on record are allowed under `music` in `settings.md`. An item no longer wanted moves to `08 Archive/Unused Assets/` with the owner's yes, its rows kept and marked "archived".

---


## Sources

1. Michel Chion, *Audio-Vision: Sound on Screen* (Columbia UP) — https://en.wikipedia.org/wiki/Empathetic_sound (concept summary)
2. Randy Thom, "Designing a Movie for Sound" — http://filmsound.org/articles/designing_for_sound.htm
3. Walter Murch, "Dense Clarity – Clear Density" — https://transom.org/2005/walter-murch/
4. David Sonnenschein, *Sound Design: The Expressive Power of Music, Voice and Sound Effects in Cinema* (book)
5. FFmpeg filters documentation — https://ffmpeg.org/ffmpeg-filters.html
6. GregorR, rnnoise-models — https://github.com/GregorR/rnnoise-models
7. Fora Soft, "LUFS targets per platform 2026" — https://www.forasoft.com/learn/audio-for-video/articles-audio/lufs-targets-per-platform-2026
8. YouTube Help, Music eligibility for Shorts — https://support.google.com/youtube/answer/13486873
9. Instagram Help, Sound Collection — https://help.instagram.com/402084904469945
10. Mondaq, Zee v Nykaa and music on Instagram — https://www.mondaq.com/india/licensing-syndication/1790610/zee-v-nykaa-india-what-every-brand-and-their-counsel-needs-to-know-about-music-on-instagram
11. Upstox, Bombay HC on business use of Instagram songs — https://upstox.com/news/business-news/latest-updates/can-businesses-use-instagram-songs-in-promotional-reels-bombay-hc-clarifies-copyright-rules/article-204980/
12. Epidemic Sound, which plan is right for you — https://www.epidemicsound.com/how-it-works/which-plan-is-right-for-you/
