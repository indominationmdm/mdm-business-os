# FFmpeg cookbook

State as of 23 Dec 2026. Re-check facts marked [reported] or [to verify] online before relying on them.

> **What has been tested.** Tested on real footage in V01/V02 (Dec 2026, Mac): ffprobe intake, whisper-cli transcription with word timings, silencedetect, trim/atrim + concat, vstack split screen, pad/crop/scale, xfade, loudnorm/ebur128 measurement, volume + alimiter final gain, drawtext, HyperFrames check/render. Not yet tested: HDR-to-SDR tone-mapping (4.3), VFR-to-CFR (4.2), the arnndn/afftdn dialogue chain (5.6), sidechain ducking (5.7), scene detection (2.3), face-tracked reframing (5.5), librosa beat times (5.12), OTIO export, the Martin Riedl PKG (1.3) and every Windows step (1.4). Before using an untested recipe, run it on a 5 to 10 s sample, look at the output (frame, numbers, file), and fix this file if a command needs changing.

> **Installs happen once,** as one list at the one-time setup (`one-time-setup.md` step 2: Homebrew, FFmpeg full, Whisper models, Node 22, HyperFrames 0.10.6, Python, fonts), with what each is for and how big it is; **the owner answers any computer password or admin prompt**. Claude never types or stores a password. Anything not on that list is a new install, a hard stop for one yes.

> **Where files live.** Every command here runs after `cd "<work_path>"` (`03 Projects/<video-id>/` in the Studio), so `raw/...` is the video's raw folder (on Windows or an exFAT drive, the full `raw_path`) and `work/...`, `review/...`, `exports/...`, `fonts/` are inside work_path; before a render, copy `styles.ass`, `look.cube` and the chosen music, SFX and font files into `work/assets/` and `fonts/`.
> The Studio, HQ run folder and kit layouts, and their single list of files: `workflow-tools.md` 4.

> **Long renders.** Claude Code stops a foreground command at 10 minutes. Before any full render, time a 10 s test of the same command and estimate the full time. Any render over about 5 minutes runs in the background with `-progress work/analysis/render-progress.txt -nostats` added (inside work_path), and Claude reads that file to report progress. `-progress` empties its file each time it starts, so it never shares a file with the batch log (5.11).

> **Privacy on every output.** Phone files carry GPS location and device tags. Every review copy, export, WhatsApp cut and clip-pack file gets `-map_metadata -1 -map_chapters -1` (QC 7.8 checks it).

Why this matters: Claude cannot watch video. Everything it decides comes from metadata, frames, a transcript, audio measurements and shot data, and every render comes from a written edit list, so the same list always gives the same video. Targets (LUFS, safe zones, caption sizes) are set in the sound, colour and graphics references; this file covers *how*.

---

## 1. Install and check

### 1.1 Why Homebrew on a Mac (plain answer for the owner)
Homebrew is a free, trusted "app store for command-line tools". FFmpeg is not sold as a normal Mac app. Homebrew installs the **complete** FFmpeg (`ffmpeg-full`) with every part A21 needs, in one line, and updates it later with one line. The plain `ffmpeg` formula is now slim: it lacks libass (styled captions), freetype/harfbuzz (text and Hindi shaping), zimg (HDR to SDR) and whisper (transcripts) [checked 23 Dec 2026, formulae.brew.sh].

If the owner does not want Terminal at all, use the PKG in 1.3. It works for editing but may lack local transcripts.

### 1.2 Mac: Homebrew `ffmpeg-full` (recommended)
1. Install Homebrew (official line from brew.sh; it may show a computer password or admin prompt, which the owner answers; it may also install Apple's Command Line Tools):
```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```
2. Follow the "Next steps" Homebrew prints (on Apple Silicon it adds `eval "$(/opt/homebrew/bin/brew shellenv)"` to `~/.zprofile`).
3. Install FFmpeg 9.1 full:
```bash
brew install ffmpeg-full
```
4. **Keg-only PATH step.** `ffmpeg-full` is keg-only: it is installed but not put on PATH, so typing `ffmpeg` finds nothing (or an older copy). Add it once:
```bash
# Apple Silicon (M1 to M5)
echo 'export PATH="/opt/homebrew/opt/ffmpeg-full/bin:$PATH"' >> ~/.zprofile
# Intel Mac
echo 'export PATH="/usr/local/opt/ffmpeg-full/bin:$PATH"' >> ~/.zprofile
source ~/.zprofile
```
5. Claude's own shell may not read `~/.zprofile`. Safest: call the full path in every command, e.g. `FF=/opt/homebrew/opt/ffmpeg-full/bin` and then `"$FF/ffmpeg"`, `"$FF/ffprobe"`.
6. Updating later: `brew upgrade ffmpeg-full` (a change to the setup install: ask once).

### 1.3 Mac: Martin Riedl PKG (no-Terminal option)
- Signed, notarised installers, native arm64 and Intel, release 9.1, from ffmpeg.martin-riedl.de [checked 23 Dec 2026]. Double-click to install.
- **Whisper gap:** whisper is not listed for these builds [to verify with `-buildconf`]. Then local transcripts need a separate whisper.cpp install (which needs Homebrew anyway). Sarvam or another online service only if local transcription fails and the `uploads` permission names it, and never for footage showing patients or children (1.6).
- Do not use evermeet.cx builds on Apple Silicon (Intel only, run under Rosetta).

### 1.4 Windows: Gyan full build
```powershell
winget install -e --id Gyan.FFmpeg
```
- Take the **full** build, not "essentials": whisper is only in full. Needs Windows 10 or later [checked 23 Dec 2026, gyan.dev, 9.1]. winget can lag gyan.dev [reported]. winget may show an admin prompt; the owner answers it.
- **After the winget install** the open chat does not see the new PATH yet: either call ffmpeg by its full path (find it with `where.exe ffmpeg` in a new terminal, or under `%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg_*\...\bin\`), or ask the owner to restart the chat.
- Claude Code on Windows runs commands in **Git Bash**, so `grep`, `tail` and `head` in this file work as written.
- Fonts: drawtext `fontfile` and ASS `fontsdir` point to the run's `fonts/` folder (`fontfile=fonts/NotoSans-Regular.ttf`), never a system font path. If a filter needs an absolute Windows path, escape the drive colon: `C\:/Users/...`.
- Windows Studio: `%USERPROFILE%\Videos\MDM Video Studio\<Business>\` (or `%USERPROFILE%\MDM Video Studio\<Business>\` when Videos is backed up by OneDrive), the video's work_path `03 Projects\<video-id>\` inside it. No `raw` link on Windows (Git Bash `ln -s` may copy the files): use the full `raw_path`.

### 1.5 Check the build (Claude runs this after every install)
```bash
ffmpeg -version | head -1                       # want 8.x or 9.x
ffmpeg -hide_banner -buildconf | grep -E "libass|libharfbuzz|libfreetype|libfontconfig|libzimg|whisper|libplacebo"
ffmpeg -hide_banner -filters | grep -E " (whisper|ass|subtitles|drawtext|zscale|tonemap|loudnorm|ebur128|xfade|vfrdet|silencedetect|sidechaincompress|arnndn|afftdn) "
```
Each missing item = a missing feature. Tell the owner in plain words and fall back:

| Missing | Effect | Fallback |
|---|---|---|
| libass / harfbuzz | No styled or Hindi captions | Install `ffmpeg-full`; or deliver SRT only |
| freetype / drawtext | No timecode on review copies, no text labels | Install `ffmpeg-full` |
| zimg / zscale | No HDR to SDR | libplacebo if present; or ask the owner to turn HDR off for shoots |
| whisper | No local transcript | Separate whisper.cpp install (`whisper-cli`); an online service only under the `uploads` permission (1.6) |

### 1.6 Transcription route and Whisper model
- **Default: local `whisper-cli`** (whisper.cpp, which comes with `ffmpeg-full`) with `large-v3-turbo`. Check it is there: `whisper-cli --help | head -3` (or the full path in the ffmpeg-full `bin/`) [checked 23 Dec 2026 on Hemant's Mac: Homebrew `ffmpeg-full` 9.1 installs `whisper-cli` in `/opt/homebrew/bin`; the model goes in `~/Models/whisper/`].
- **Final captions:** if the turbo transcript's accuracy is low (many glossary fixes, Hindi words wrong), re-run the caption passage with `large-v3` (about 3 GB, slower).
- **Online (Sarvam or any other):** only if local transcription fails and the `uploads` permission in `settings.md` names it (otherwise a hard stop), and **never for footage showing patients or children**. The chosen engine is written in the kit's `settings.md`.
- Model `ggml-large-v3-turbo.bin` (about 1.6 GB, downloaded at setup) from the whisper.cpp Hugging Face repo, stored once at `~/Models/whisper/`. `large-v3-turbo` is the usual speed and quality balance [established, whisper.cpp README].
- Optional VAD model (Silero, ggml format) to stop Whisper inventing words on silence [to verify file name].

---

## 2. V1: intake and analysis

Work from the video's work folder (`cd "<work_path>"`, see the top of this file) so filter paths stay short.

### 2.0 Before probing: files really on the disk, and room to work
- **iCloud / OneDrive placeholders.** A file that shows in Finder or Explorer may be only a cloud placeholder; ffprobe then fails or hangs. Make sure every raw file is downloaded first: Mac, "Download Now" in Finder or `brctl download "<path>"`; Windows OneDrive, right-click, "Always keep on this device".
- **Free disk space** before any copy or render: `df -h "<work_path>"` (Git Bash on Windows too). 4K HEVC phone footage uses about 350 to 400 MB per minute [reported].
- The Inbox sort makes **checked copies** into `raw_path` (`inbox_sort` permission); originals stay where they are, never moved or deleted (`workflow-tools.md` 4.3). One shared raw folder serves all videos from a shoot.

### 2.1 ffprobe every file
```bash
ffprobe -v error -show_entries format=duration,size,bit_rate:stream=index,codec_type,codec_name,profile,width,height,r_frame_rate,avg_frame_rate,pix_fmt,color_range,color_transfer,color_primaries,color_space,sample_rate,channels:stream_side_data -of json "raw/clip01.mov" > work/analysis/clip01_probe.json
```
Read [established]:
- **Rotation** in side data (90 or −90): the stored frame is landscape but displays vertical. FFmpeg auto-rotates; do all frame maths on the displayed size.
- **VFR**: `r_frame_rate` ≠ `avg_frame_rate` suggests variable frame rate. Confirm:
```bash
ffmpeg -i raw/clip01.mov -vf vfrdet -an -f null - 2>&1 | grep -i vfr
```
  A VFR ratio above 0 means convert to CFR (section 4.2).
- **HDR**: `color_transfer` = `arib-std-b67` (HLG, iPhone default) or `smpte2084` (PQ/HDR10); `color_primaries=bt2020`; side data "DOVI configuration record" = Dolby Vision. Convert before editing (4.3).
- **Range**: `color_range=pc` or `yuvj420p` = full range; convert with `scale=in_range=full:out_range=tv`.
- **Audio**: 44.1 vs 48 kHz, channels, a second audio track (lav app, dual mic). **iPhone files can carry several audio tracks** (for example a spatial or extra mic track). Note each audio stream's index from the probe and pick the right one; every later command then maps streams explicitly: `-map 0:v:0 -map 0:a:<index from ffprobe>` (in a filter graph, `[0:a:<index>]` instead of `[0:a]`).
- Codec (HEVC is heavy on old laptops: make proxies) and resolution (a 4K source allows a sharp 9:16 crop).
- **Location and device tags**: `ffprobe -v error -show_entries format_tags -of json "raw/clip01.mov"` shows `location` / `com.apple.quicktime.location.ISO6709` and the phone model. They are stripped from every output (`-map_metadata -1 -map_chapters -1`).

Disk space before rendering: 2.0.

### 2.2 Frames and contact sheets with timestamps
```bash
# Spot frames every 2 s, small
ffmpeg -i raw/clip01.mov -vf "fps=1/2,scale=480:-2" work/analysis/frames/c01_%04d.jpg

# Contact sheet: 20 moments, 5 s apart, time burned on each
ffmpeg -i raw/clip01.mov -vf "fps=1/5,scale=320:-2,drawtext=text='%{pts\:hms}':x=6:y=6:fontsize=20:fontcolor=white:box=1:boxcolor=black@0.6,tile=5x4" work/analysis/sheets/c01_sheet_%03d.jpg

# One exact frame
ffmpeg -ss 00:01:23.400 -i raw/clip01.mov -frames:v 1 -q:v 2 work/analysis/frames/c01_0123400.jpg
```
- If drawtext cannot find a font, add `fontfile=fonts/<font file>.ttf` pointing to the run's `fonts/` folder (same on Mac and Windows), never a system font path.
- 320 to 480 px wide is enough for framing, faces, exposure, logos and safe zones, and keeps token use low. Full size only to check focus or text legibility.
- On VFR sources, check that sheet timestamps match source time [to verify].

### 2.3 Scene (shot) detection: B-roll and multi-shot footage only
```bash
ffmpeg -i raw/broll01.mp4 -vf "select='gt(scene,0.3)',showinfo" -fps_mode vfr -f null - 2> work/analysis/broll01_scenes.txt
grep -o "pts_time:[0-9.]*" work/analysis/broll01_scenes.txt
```
- 0.3 to 0.4 for hard cuts; 0.1 to 0.2 catches soft changes but adds false hits.
- PySceneDetect handles camera motion better: `scenedetect -i raw/broll01.mp4 detect-adaptive list-scenes save-images`.
- Talking heads are usually one continuous shot: cut from the transcript and silences instead.

### 2.4 Transcript with word timestamps
```bash
# Clean analysis audio
ffmpeg -i raw/clip01.mov -vn -ac 1 -ar 16000 -c:a pcm_s16le work/analysis/c01_16k.wav

# Default: local whisper-cli (whisper.cpp) with large-v3-turbo, full JSON with token times
whisper-cli -m ~/Models/whisper/ggml-large-v3-turbo.bin -f work/analysis/c01_16k.wav -l hi -ojf -of work/analysis/c01_words

# Quick segment-level SRT with the FFmpeg whisper filter (needs whisper in the build)
ffmpeg -i work/analysis/c01_16k.wav -af "whisper=model=$HOME/Models/whisper/ggml-large-v3-turbo.bin:language=hi:queue=15:destination=work/analysis/c01.srt:format=srt" -f null -
```
- **Route (1.6):** `whisper-cli` with `large-v3-turbo` is the default; `large-v3` for final captions if accuracy is low; Sarvam or any online service only if local fails and the `uploads` permission names it, never for footage showing patients or children.
- `whisper-cli` gives token times for word-by-word captions and tight cuts; one word per segment is `-ml 1 -sow -osrt` [checked 23 Dec 2026]. For Hindi, `-sow` is required: `-ml 1` alone splits Devanagari into single characters. Names and places can be misspelt (for example a city name), so every transcript is corrected against the kit's `glossary.md` before captions.
- Filter options: `model` (required), `language` (auto by default), `queue` (default 3 s; 10 to 20 is more accurate on files), `destination`, `format` (text, srt, json), `max_len`, `use_gpu`, `vad_model`, `vad_threshold` [established, FFmpeg filter docs]. The filter gives **segment** timing only, not reliable word timing.
- `language=hi` writes Devanagari. For Roman Hinglish captions, Claude transliterates (an online `translit` service only under the `uploads` permission, as above). Names and brand terms come from the kit's `glossary.md` and `spelling.md` (`07 Projects/A21 Video kit/`); the owner approves spellings.
- Checks on the transcript: a hook in the first 3 s, filler words, repeated takes (chosen by the best-take method in `story-for-edit.md` 1), words per minute, long pauses.

### 2.4a The packed transcript and the cache (V1)
All clips go into one file, `transcript/takes-packed.md` in the HQ run folder (format in `story-for-edit.md` 1). Before transcribing, read each clip's size and modified time and compare with that clip's header in the packed file; transcribe only new or changed clips.
```bash
# Size in bytes and modified time (Mac); compare with the clip header in takes-packed.md
stat -f "%z %m" "raw/clip01.mov"
# Windows Git Bash and Linux
stat -c "%s %Y" "raw/clip01.mov"
```
- Same size and time: reuse; note "cached" in `clip-log.md`. Different, or no header yet: run 2.4 for that clip and rewrite its block.
- The word-timing JSON per clip (`c01_words.json`) is kept beside it in `transcript/`; the packed file is what Claude reads for story decisions.
- A pickup recording or a re-sent original gets a new take id, never overwrites an old block.

### 2.5 Silences (natural cut points)
```bash
ffmpeg -i work/analysis/c01_16k.wav -af silencedetect=noise=-35dB:d=0.35 -f null - 2>&1 | grep silence_ > work/analysis/c01_silences.txt
```
Set `noise` about 10 dB above that clip's measured noise floor (2.6), not a fixed value.

### 2.6 Loudness, noise floor, clipping, pictures of the sound
```bash
# Integrated loudness, LRA, true peak (summary at the end)
ffmpeg -i raw/clip01.mov -af ebur128=peak=true -f null - 2>&1 | tail -15

# Per-moment loudness log (every 100 ms), to find loud or quiet sections
ffmpeg -hide_banner -nostats -i raw/clip01.mov -map 0:a -af ebur128=framelog=info -f null - 2> work/analysis/c01_ebur.txt

# Noise floor: measure RMS on a known pause (times from 2.5)
ffmpeg -ss 10.2 -t 1.5 -i raw/clip01.mov -af astats -f null - 2>&1 | grep -E "RMS level dB|Peak level dB|Number of samples at peak|Flat factor"

# Spectrogram (hum lines at 50/100/150 Hz, hiss fog, sibilance) and waveform images
ffmpeg -i work/analysis/c01_16k.wav -lavfi showspectrumpic=s=1600x800:legend=1 work/analysis/c01_spec.png
ffmpeg -i raw/clip01.mov -lavfi showwavespic=s=1600x400:split_channels=1 -frames:v 1 work/analysis/c01_wave.png
```
Reading: noise floor above about −45 dBFS in pauses is audibly noisy; target after cleanup −55 to −60. Many samples at peak or a high flat factor = clipping. India's mains hum is **50 Hz**.

### 2.7 Exposure and colour numbers (quick intake)
```bash
ffmpeg -i raw/clip01.mov -vf "fps=1,signalstats,metadata=print:file=work/analysis/c01_stats.txt" -f null -
```
Per second: YMIN, YLOW, YAVG, YHIGH, YMAX, UAVG, VAVG, SATAVG. Flags exposure drift, clipped highlights, crushed blacks and colour casts. The face-patch skin check and scope images are in the colour reference.

---

## 3. Plan support (no full renders yet)

### 3.1 Safe-zone overlay PNGs (make once per project)
```bash
# 9:16 universal safe box: x 65 to 888, y 288 to 1248
ffmpeg -f lavfi -i "color=c=black@0.0:s=1080x1920,format=rgba" -vf "drawbox=x=65:y=288:w=823:h=960:color=red@0.8:t=4" -frames:v 1 work/assets/graphics/safe_916.png
# 16:9 title-safe 90% and action-safe 93% at 1920x1080
ffmpeg -f lavfi -i "color=c=black@0.0:s=1920x1080,format=rgba" -vf "drawbox=x=96:y=54:w=1728:h=972:color=yellow@0.8:t=3,drawbox=x=67:y=38:w=1786:h=1004:color=red@0.8:t=2" -frames:v 1 work/assets/graphics/safe_169.png
# Check any frame against it
ffmpeg -i frame.jpg -i work/assets/graphics/safe_916.png -filter_complex "[0:v]scale=1080:1920[b];[b][1:v]overlay" -frames:v 1 frame_safe.jpg
```

### 3.2 Style check frame (internal)
Render one frame of the planned look (caption style, lower third, logo) over a real frame, using the same ASS and overlay commands as V4 (sections 5.4 and 5.3) with `-frames:v 1`. This is A21's own check before finishing; the owner already saw the theme at setup, and the look shows in the Approval 2 copy.

---

## 4. V3: prepare sources, then cut

### 4.0 Rules for every command in sections 4 to 7

- **zsh trap (macOS default shell):** inside a double-quoted filter, `$A:e`, `$A:r`, `$A:h` and `$A:t` (and `$VAR:c…`) are zsh modifiers, so `trim=start_frame=$A:end_frame=$B` breaks (`$A:e` becomes "extension of A"). Always write `${A}` with braces in filter strings.
- **Cut inside a finished timeline** (removing a pause after graphics and mix are done): cut picture and sound in one command with `trim`/`atrim` + `concat`, add 12 ms audio fades at the joint, and place the cut where the music is silent or on a hit so it does not jump.
- **Streams mapped explicitly** when a source has more than one audio track (iPhone, 2.1): `-map 0:v:0 -map 0:a:<index from ffprobe>`, and `[0:a:<index>]` inside filter graphs. Without it FFmpeg picks one track by its own rules, which may be the wrong mic.
- **Generation loss.** Each lossy re-encode softens the picture. Either keep intermediates lossless or mezzanine, `-c:v libx264 -crf 0 -preset ultrafast` or `-c:v prores_ks -profile:v 3` (ProRes 422 HQ, in `.mov`), or skip intermediates and make **one final render from the edit list** from the sources (4.5). Lossless and ProRes files are large (ProRes 422 HQ at 1080p is roughly 1.5 to 2 GB per minute, at 4K about four times that [reported]): check free space first (2.0) and send them to the Bin after V5 (as one listed batch, after the owner's yes; the Bin always needs a yes).
- **Intermediates use `-preset medium`**; `slow` only on the final export.
- **Long renders** run in the background with `-progress` (see the top of this file).

### 4.1 Proxies (analysis and slow laptops only; finals read originals)
```bash
ffmpeg -i raw/clip01.mov -vf "scale=-2:540" -c:v libx264 -crf 28 -preset veryfast -g 30 -c:a aac -b:a 96k work/proxies/clip01.mp4
```
Keep the same base name as the original so an editor can relink.

### 4.2 VFR to CFR
```bash
ffmpeg -i raw/clip01.mov -map 0:v:0 -map 0:a:0 -vf fps=<source_rate> -fps_mode cfr -c:v libx264 -crf 17 -preset medium -af aresample=async=1 -c:a aac -b:a 256k -ar 48000 work/fixed/clip01_cfr.mp4
```
- `0:a:0` is the first audio track; use the index chosen in 2.1. For an intermediate kept lossless, swap the video options for `-c:v libx264 -crf 0 -preset ultrafast` (4.0).
- `<source_rate>` is the clip's own nominal rate (25 or 30, from ffprobe). Keep the source frame rate; 25 fps is fine (it is the flicker-safe rate under India's 50 Hz lights). Never convert 25 to 30.
- Then **check sync at the end of the longest clip**: compare video and audio durations with ffprobe, and look at a frame on a hard "p" or "b" against its audio peak. Conversion sometimes still drifts [reported, community].

### 4.3 HDR to SDR (iPhone HLG, Android PQ)
```bash
ffmpeg -i raw/clip01.mov -map 0:v:0 -map 0:a:0 -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=w=1920:h=-2:t=bt709:m=bt709:r=tv,format=yuv420p" -c:v libx264 -crf 17 -preset medium -c:a copy work/fixed/clip01_sdr.mp4
```
- **Scale to delivery size in this pass** (the 32-bit float chain is slow at 4K): `w=1920:h=-2` for a horizontal source going to 1080p (for a vertical source, `w=1080:h=-2`). Keep the full 4K only when the plan needs crop room (9:16 from horizontal, punch-ins); then expect a long render (background, `-progress`).
- Test `npl` 100, 200 and 400 on a 5 s sample; compare face brightness. `mobius` is an alternative operator, kinder to faces.
- libplacebo route (Vulkan build; uses Dolby Vision metadata): `libplacebo=tonemapping=bt.2390:colorspace=bt709:color_primaries=bt709:color_trc=bt709:format=yuv420p` [reported; a too-dark regression was reported in some versions].
- Verify: ffprobe must now show `bt709` for transfer, primaries and space. Faces often come out a little dark and flat; correct afterwards.
- If a clip is both VFR and HDR, do both in one pass (add `fps=<source_rate>` at the start of the chain and the audio options from 4.2).
- Prevention: ask the owner to turn **HDR Video off** in iPhone Camera settings for business shoots [check current iOS wording].

### 4.4 The edit list (EDL JSON) Claude writes
One file per version, `work/edit/edl_v03.json`. Fields per segment: `n` (order), `source` (file), `in` and `out` (seconds, snapped to frames), `purpose` (hook, problem, proof…), `transcript` (the line said), `broll` (optional: file, in, start on timeline, duration), `text` (on-screen text id), `edge_gap_ms` and `edge_grade` (clean, check or avoid, with `reason` for avoid; `editing-craft.md` 6.2.1), `notes`. Plus project fields: fps, size, platform, music cues. Claude generates the filter script from it; it never hand-types a long graph.

**Frame snapping:** `t_snapped = round(t × fps) / fps` (at 30 fps, multiples of 0.0333 s). Video and audio segments then match.

**Word boundaries first:** every `in` and `out` is first placed on a word boundary from the word timings (never inside a word), graded by the silence gap (400 ms or more clean; 150 to 400 ms only after a waveform and frame-pair check; under 150 ms avoided; `editing-craft.md` 6.2.1), then frame-snapped. Each segment's edit-list entry carries the gap in ms and its grade.

**Pads from transcript times:** start 2 to 4 frames before the first syllable; end 4 to 8 frames after the last (never less than about 40 to 80 ms, because transcript times drift; never into the neighbouring word). Then check the cut on a frame pair (last frame of A, first of B) for a blink or a mouth mid-shape.

### 4.5 Frame-accurate cutting
- **Never use `-c copy` for editorial cuts.** It cuts on keyframes only (every 1 to 2 s on phones), so cuts start early, freeze or desync. Copy is only for rough splitting or rewrapping.
- A single exact segment (re-encode):
```bash
ffmpeg -ss 12.467 -i work/fixed/clip01_cfr.mp4 -t 5.733 -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k -ar 48000 work/edit/seg_010.mp4
```
- **The whole edit in one render from the sources** (one encode, no generation loss, sync kept). Pattern for each segment, then concat:
```text
[0:v]trim=start=12.467:end=18.200,setpts=PTS-STARTPTS[v0];
[0:a]atrim=start=12.467:end=18.200,asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st=5.718:d=0.015[a0];
[0:v]trim=start=40.100:end=47.333,setpts=PTS-STARTPTS[v1];
[0:a]atrim=start=40.100:end=47.333,asetpts=PTS-STARTPTS,afade=t=in:d=0.015,afade=t=out:st=7.218:d=0.015[a1];
[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]
```
  (afade out `st` = segment length − 0.015.) Save the graph as `work/edit/filtergraph_v03.txt` and run:
```bash
ffmpeg -i work/fixed/clip01_cfr.mp4 -/filter_complex work/edit/filtergraph_v03.txt -map "[v]" -map "[a]" -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 256k -ar 48000 work/edit/v03_cut.mp4
```
  `-/filter_complex <file>` is the FFmpeg 7+ way to read a graph from a file; older builds used `-filter_complex_script` [to verify on the installed build].
- The 10 to 20 ms audio fades on every cut remove clicks at jump cuts.
- More sources: add more `-i` inputs and refer to them as `[1:v]`, `[2:a]`…

### 4.6 Concat demuxer (only for Claude's own matching renders)
```bash
# list.txt lines: file 'seg_010.mp4'
ffmpeg -f concat -safe 0 -i work/edit/list.txt -c copy work/edit/joined.mp4
```
Works only if every file has the same codec, size, fps, timebase and audio format. Otherwise use the concat filter (4.5).

---

## 5. V4: fine cut

### 5.1 Crossfades
```bash
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0:v][1:v]xfade=transition=fade:duration=0.4:offset=5.6[v];[0:a][1:a]acrossfade=d=0.4[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -c:a aac -b:a 256k out.mp4
```
`offset` = length of clip A − duration (here A is 6.0 s). Both inputs need the same size, fps and pixel format. For business videos keep to `fade`/`dissolve` and plain cuts; flashy wipes look template-made.

### 5.2 B-roll over talking audio
```text
[1:v]trim=start=3:end=7,setpts=PTS-STARTPTS+5/TB,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920[b];
[0:v][b]overlay=enable='between(t,5,9)':eof_action=pass[v]
```
The A-roll audio continues; B-roll plays on the timeline from 5 s to 9 s. Add the B-roll's own ambience or SFX quietly if it helps.

### 5.3 Logo, PNG lower thirds, other overlays
```text
[2:v]scale=160:-1,format=rgba,colorchannelmixer=aa=0.8[logo];
[v][logo]overlay=65:300[v2]
```
Use transparent PNGs. Keep logos and text inside the safe box (3.1); top-left is safest on 9:16.

### 5.4 Captions: ASS burned in (libass)
1. Claude writes `work/edit/captions_v03.ass` from the word timestamps and the brand kit, starting from the kit's `styles.ass` (`07 Projects/A21 Video kit/`) when it exists. Key points [established, Aegisub tag reference]:
   - `[Script Info]` with `PlayResX: 1080` and `PlayResY: 1920` (or 1920 × 1080) so numbers are pixels.
   - Colours are `&HAABBGGRR` (alpha, blue, green, red), not RGB.
   - `\k` durations are in **centiseconds**, in sequence from the line start; `\t(...)` times are **milliseconds from the event start**. Mixing these up is the most common timing bug.
   - Most reliable word highlight: **one event per word state** (the whole phrase shown, the current word styled), each with its own start and end.
   - Devanagari: no capitals, no letter-spacing, outline under about 6 to 8 px, line height about 1.3 to 1.5×.
2. Put the font files in the video folder's `fonts/` and always pass `fontsdir`:
```bash
ffmpeg -i work/edit/v03_cut.mp4 -vf "ass=work/edit/captions_v03.ass:fontsdir=fonts:shaping=complex" -c:v libx264 -crf 18 -c:a copy work/edit/v03_caps.mp4
```
3. **Devanagari test (first job per machine and per font):** an ASS file with one line of conjuncts (क्षत्रिय श्रद्धा कि र्क ज्ञान हिंदी), rendered to one frame:
```bash
ffmpeg -f lavfi -i color=c=black:s=1080x1920:d=1 -vf "ass=work/edit/devanagari_test.ass:fontsdir=fonts:shaping=complex" -frames:v 1 work/analysis/devanagari_test.png
```
   Look at the frame: matras attached, the short i-matra before its consonant, conjuncts joined. Treat a libass "font not found" warning as an error.
4. Always deliver an `.srt` as well (YouTube upload, accessibility, handoff).
5. drawtext is fine for simple static labels only; test the conjunct line with it too before using it for Hindi.

### 5.4a HyperFrames (graphics) — tested on V02
The Graphics Kit's motion graphics (`graphics-kit.md`) render with HyperFrames, pinned at 0.10.6 and installed at setup.
```bash
# Node 22 on PATH first (only if Node came through nvm; Homebrew node@22 needs its own PATH line from setup)
export PATH="$HOME/.nvm/versions/node/$(ls "$HOME/.nvm/versions/node" | grep '^v22' | tail -1)/bin:$PATH"
cd "<work_path>/work/hf"                      # the project folder the kit's write() made
npx --yes hyperframes@0.10.6 check            # must report no errors before any render
npx --yes hyperframes@0.10.6 render -o "<work_path>/work/edit/v04_graphics.mp4"
```
- The Graphics Kit writes the compositions with the main video as `assets/main.mp4`, so the render is the composited video (main picture plus graphics), not a separate overlay.
- Never tween `fontSize` (or `letterSpacing`, `width`, `height` of text): `check` flags it and it stutters. Swap two elements with `tl.set(..., {display})` instead.
- After every render, make a frame sheet at each graphic's start, middle and end (2.2) and a zoomed frame of small details, and look at it before the copy goes on (`graphics-kit.md` 3).

### 5.5 Reframing 16:9 to 9:16
```text
# Static centre crop (speaker stays centred)
crop=ih*9/16:ih,scale=1080:1920

# Crop window that moves per segment (x from face positions Claude read on frames)
crop=w=ih*9/16:h=ih:x='if(lt(t,10),420,if(lt(t,20),700,656))':y=0,scale=1080:1920

# Blurred-background pad (wide shots that cannot be cropped)
split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2
```
- crop's x is evaluated per frame, so expressions can move it [to verify smoothness]; keep moves few and smooth, with a dead zone so the frame does not twitch.
- A 1080p source cropped to 9:16 is a 608 px wide window upscaled: soft. A 4K source stays sharp.
- Face-tracked crops: MediaPipe (Python) per frame, smoothed path. Connected option: Higgsfield `reframe` (credits, within the AI budget and the `uploads` permission; otherwise a hard stop).
- Never cut off the speaker's face; check frames against the safe box.

### 5.6 The audio chain (dialogue)
Order: high-pass → de-click/de-clip if needed → **one** noise-reduction step → hum removal → corrective EQ → compression → de-ess → limiter → loudness.
```text
highpass=f=80,
afftdn=nr=10:nf=-40:tn=1,
equalizer=f=250:t=q:w=1.2:g=-3,
acompressor=threshold=0.1:ratio=3:attack=10:release=120:makeup=2,
deesser=i=0.4:m=0.5:f=0.5,
alimiter=limit=0.89
```
- High-pass 80 Hz for male voices, 100 to 120 Hz for female; above 150 Hz makes the voice thin.
- `afftdn` above about 15 to 20 dB `nr` sounds watery. Check what it removes with `om=noise` (the removed signal should contain no speech).
- Neural alternative instead of afftdn: `arnndn=m=work/assets/sh.rnnn:mix=0.8` (GregorR models; feed 48 kHz). A/B `sh` and `bd` on the first clip of a new owner and record the winner in the kit's `settings.md`.
- Hum (only if the spectrogram shows it): `equalizer=f=50:t=q:w=10:g=-30,equalizer=f=100:t=q:w=10:g=-20,equalizer=f=150:t=q:w=10:g=-15`.
- Mild clipping: `adeclip`. Clicks: `adeclick`. Uneven long takes: `dynaudnorm=f=250:g=15:m=6`.
- No real de-reverb, wind or crowd removal in FFmpeg. Use Magnific `audio_clean_speech` (set `targetLufs`, its default is −19) or `audio_isolate`, or ElevenLabs Voice Isolator, on a 30 s test first, within the AI budget and the `uploads` permission (otherwise a hard stop).
- Do not stack strong cleaners; phones already denoise.

**Room tone under jump cuts:** cut the quietest 1 to 3 s of the owner's own footage (silencedetect at about −45 dB, d=1) to `roomtone.wav`, then loop it under the dialogue:
```bash
ffmpeg -i dialogue.wav -stream_loop -1 -i roomtone.wav -filter_complex "[1:a]atrim=duration=<len>,volume=1.0[rt];[0:a][rt]amix=inputs=2:normalize=0[a]" -map "[a]" dialogue_rt.wav
```

### 5.7 Music ducking
```text
[1:a]volume=0.5[m];
[0:a]asplit=2[voice][sc];
[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400:makeup=1[duck];
[voice][duck]amix=inputs=2:normalize=0[mix]
```
- `amix` lowers every input by default: always `normalize=0` (or `weights`) and set levels yourself.
- Attack 5 to 30 ms, release 300 to 800 ms; short release pumps.
- More control (closer to hand-riding): a volume curve from the word timestamps, e.g. `volume='if(between(t,4.2,11.8),0.18,0.6)':eval=frame`, with `afade` ramps of 150 to 300 ms.
- Check with `ebur128=framelog=info`: music sits about 15 to 20 LU below the voice while speaking.

### 5.8 Two-pass loudness on the final mix
```bash
# Pass 1: measure
ffmpeg -i work/edit/v04_mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | tail -14
# Pass 2: apply, with the measured numbers
ffmpeg -i work/edit/v04_mix.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=<input_i>:measured_TP=<input_tp>:measured_LRA=<input_lra>:measured_thresh=<input_thresh>:offset=<target_offset>:linear=true" -ar 48000 work/edit/v04_mix_norm.wav
```
loudnorm works at 192 kHz inside, so always set `-ar 48000` on output. Targets per video type are in the sound reference.

**Final gain, the V02 lesson:** a single linear `loudnorm` pass landed the V02 final at −15 LUFS, short of the −14 LUFS integrated, −1.5 dBTP target. What hit it (−14.3 LUFS, −1.5 dBTP): measure with `ebur128=peak=true`, apply the measured difference as plain gain, then a limiter:
```bash
ffmpeg -i work/edit/v04_mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12     # read I and the true peak
ffmpeg -i work/edit/v04_mix.wav -af "volume=<xdB>,alimiter=limit=0.83" -ar 48000 work/edit/v04_mix_norm.wav   # x = −14 minus the measured I
```
Measure the result again with `ebur128=peak=true`; integrated within about 0.5 LU of −14 and true peak at or under −1.5 dBTP passes.

### 5.9 Basic colour moves (details in the colour reference)
```text
eq=contrast=1.05:gamma=1.03:saturation=1.05
curves=master='0/0.02 0.25/0.22 0.5/0.5 0.75/0.78 1/0.98'
split[a][b];[b]lut3d=file=work/assets/look.cube:interp=tetrahedral[l];[a][l]blend=all_mode=normal:all_opacity=0.4
```
Measure with signalstats before and after. Creative LUTs at 20 to 50% for business content [to verify blend syntax]. `look.cube` is the business LUT from the Studio (`07 Graphics & Assets/LUTs & Looks/look.cube`), copied into `work/assets/` for the render.

### 5.10 After every render: measure, then the edit critic (V3, V4)
Never report a render as done from the command alone. Before it, write the expected length, size and frame rate in the plan notes; after it, probe the file (7.3 commands) and compare. Then gather the inputs for the edit-critic pass (`qc-checks.md` 10):
1. The render's own transcript (2.4 on the render's audio, local `whisper-cli`), to compare with the approved breakdown.
2. The edit list with each edge's gap grade (4.4).
3. Frames at every cut, ±1.5 s (`-ss` at cut time −1.5, `fps=2`, `-t 3`), and the first and last 2 s. Tile each cut's 6 frames into one 6×1 sheet (`tile=6x1`). From the second pass, only the cuts changed since the last pass or flagged by QC 3.14.
4. Loudness numbers (`ebur128=peak=true` summary and `framelog=info`, with `-map 0:a`), because Claude cannot listen.
5. The variety-audit sheets (`attention-emotion.md` 10.1).

**Timeline strip, only where a decision is unclear** (an ambiguous pause, two similar takes, a cut the critic doubts): one image of a 3 s span with a filmstrip, the waveform and the words under it. Not for the whole video.
```bash
# 3 s from S at 4 frames per second = 12 frames, 160 px each = 1920 px wide; words for the span (from takes-packed.md) written to strip_words.txt first
ffmpeg -ss S -t 3 -i work/edit/v03_cut.mp4 -filter_complex "[0:v]fps=4,scale=160:-2,tile=12x1[strip];[0:a]showwavespic=s=1920x160:colors=white[wave];[strip][wave]vstack=inputs=2,pad=iw:ih+60:0:0:black,drawtext=fontfile=fonts/<caption font>.ttf:textfile=work/analysis/strip_words.txt:x=10:y=h-48:fontsize=24:fontcolor=white[out]" -map "[out]" -frames:v 1 work/analysis/strip_S.png
```
Use the caption font that passed the glyph check (`motion-captions.md` 9.1): a Latin-only font shows Hindi words as empty boxes. For 9:16 the frames are taller (160×284); the strip stays 1920 wide, so the command works unchanged [checked 23 Dec 2026, FFmpeg 9.1, 16:9 and 9:16].

### 5.10.1 Word-level match against the paper edit (QC 1.13, V3 and V4)
1. Transcribe the render's audio locally (2.4, `whisper-cli` with word timings).
2. Take the approved paper edit's lines from `edit-plan-V<n>.md`, in order, as plain words.
3. Normalise both the same way: Unicode NFC, lower case, punctuation and । removed, numbers written as they are said, the kit's `spelling.md` applied to both; for Devanagari also ँ→ं, the nukta removed, ी→ि and ू→ु (Whisper writes गलतियां for गलतियाँ and खरिदना for खरीदना, which are not edit errors). Diff in one script: take the paper edit's words from `takes-packed.md` (the same Whisper engine and language flag as the render's transcript), never from a Roman Hinglish script, which would fail every word.
4. Claude writes the small helper at run time in `work/analysis/`, never in the HQ or the plugin, using Python's standard `difflib` (nothing to install). It reads the render's `-ojf` JSON (`transcription[].text` and `offsets.from`/`to` in ms, with `-ml 1 -sow` for one word per entry, empty entries dropped) and runs three passes, listing each difference with its render timecode:
   - (a) a `SequenceMatcher(autojunk=False)` diff of the two word lists: `delete` = dropped, `insert` = extra, `replace` = changed;
   - (b) every render word equal to the word before it, when the paper edit has no such pair, is "doubled", whatever pass (a) said (a doubled word next to a spelling change is otherwise hidden inside a "changed" block);
   - (c) inside each "changed" block, a paper and render word pair with similarity ratio ≥ 0.7 is a "near" suspect: likely a transcript-only spelling, checked on the waveform.
   [checked 23 Dec 2026 on a Hindi test render with one word dropped, one doubled and one added: all three found, one near-spelling flagged, no false fails]
5. For the first and last word of every line, use Whisper's times only to find the word: they can be 0.2 to 0.4 s off at edges. Judge the edge with `silencedetect=n=-35dB:d=0.2` on ±0.5 s around each cut and the frame pair (QC 3.14). A word cut inside its sound, or one Whisper returns as a fragment, is "clipped".
6. Record the result under line 1.13 in `review/qc-v<nn>.md`. A difference the plan or a numbered note explains is marked "planned"; a Whisper mishearing confirmed on the waveform is marked "transcript only". Everything else is fixed in the EDL, re-rendered, and the match runs again before the copy is called done.

### 5.10.2 Side by side: trial variants and the benchmark (QC 2.15)
Bring each input to the same frame rate, height and pixel shape first (`fps=30,scale=-2:960,setsar=1`; without `fps`, a 30 fps and a 25 fps input give a broken 150 fps timebase), then `hstack=inputs=2` (or 3), with a `drawtext` label on each and the audio of one input only. Trial variants: the first 10 s of each. Benchmark: the first 10 s and one middle stretch (`-ss` before that input's `-i`). [checked 23 Dec 2026, FFmpeg 9.1: 3 inputs at 30 and 25 fps gave 1620×960 at 30 fps]
```bash
ffmpeg -t 10 -i work/edit/A.mp4 -t 10 -i work/edit/B.mp4 -t 10 -i <benchmark file> -filter_complex "[0:v]fps=30,scale=-2:960,setsar=1,drawtext=fontfile=fonts/<font>.ttf:text='A':x=20:y=20:fontsize=40:fontcolor=white:box=1:boxcolor=black@0.6[a];[1:v]fps=30,scale=-2:960,setsar=1,drawtext=fontfile=fonts/<font>.ttf:text='B':x=20:y=20:fontsize=40:fontcolor=white:box=1:boxcolor=black@0.6[b];[2:v]fps=30,scale=-2:960,setsar=1,drawtext=fontfile=fonts/<font>.ttf:text='Benchmark':x=20:y=20:fontsize=40:fontcolor=white:box=1:boxcolor=black@0.6[c];[a][b][c]hstack=inputs=3[v]" -map "[v]" -map 0:a:0 -map_metadata -1 -c:v libx264 -crf 26 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart review/sbs_v<nn>.mp4
```

### 5.10.3 Changed parts only (with review 2)
Besides the full review-2 copy, render a short clip of only the stretches that changed since review 1: each changed range from comparing the two versions' edit lists (`edl_vNN.json`), turned into times on the **new version's output timeline** (by adding up the EDL segment lengths), with about 1 s of handle either side, joined in order, each opening with a 1 s card showing its note number from `review-notes.md`. Same small review-copy settings (section 6). The burned timecode of each part is offset by its start (`%{pts\:hms\:<start>}`), so it shows the full copy's time, not 0. The cards carry silent audio with the same rate and channels as the parts, so the concat demuxer can join without re-encoding. [checked 23 Dec 2026, FFmpeg 9.1: frames showed the right v04 times]
```bash
# one card and one part per changed range (S = start, D = length, N = note number); then list them in order in parts.txt
ffmpeg -f lavfi -i "color=c=black:s=540x960:r=30:d=1" -f lavfi -i "anullsrc=r=48000:cl=stereo" -t 1 -vf "drawtext=fontfile=fonts/<font>.ttf:text='Note N':x=(w-tw)/2:y=(h-th)/2:fontsize=60:fontcolor=white" -c:v libx264 -pix_fmt yuv420p -c:a aac -ar 48000 -ac 2 work/analysis/card_N.mp4
ffmpeg -ss S -t D -i review/<v04 copy>.mp4 -map 0:v:0 -map 0:a:0 -map_metadata -1 -vf "scale=540:-2,fps=30,drawtext=fontfile=fonts/<font>.ttf:text='%{pts\:hms\:S}  v04 changed':x=20:y=20:fontsize=26:fontcolor=white@0.85:box=1:boxcolor=black@0.5" -c:v libx264 -crf 26 -preset veryfast -pix_fmt yuv420p -c:a aac -ar 48000 -ac 2 work/analysis/part_N.mp4
ffmpeg -f concat -safe 0 -i work/analysis/parts.txt -c copy -movflags +faststart review/<name>_v04_changed.mp4
```
For a 16:9 copy use `s=1280x720` for the cards and `scale=1280:-2` for the parts.

### 5.11 Overnight background batch
Long local jobs (a full-length final, a set of cut-downs, exports for several platforms) may run overnight in the background, like any long render (top of this file, `-progress`):
- runs under the `batches` permission in `settings.md` (no question); a job list in `work/analysis/batch.md`, written before starting and listed in the report;
- a batch log `work/analysis/batch-progress.txt`, one dated START, DONE or FAILED line per item, so the next sitting sees what finished (ffmpeg's own `-progress` goes to `work/analysis/render-progress.txt`; it empties its file on every start, so the two never share a file);
- the runner is a short loop Claude writes at run time in `work/analysis/` (never in the HQ or the plugin): for each item, append START, run the command, append DONE, or append FAILED and stop. Run it in the background as `caffeinate -i -s zsh work/analysis/<runner>` (keeps the Mac awake on power only while the batch runs) [checked 23 Dec 2026: a missing input stopped the batch at that item, and later items did not run];
- local work only: no uploads, AI credits, installs or downloads inside the batch beyond what `settings.md` and the approved finishing plan cover;
- `caffeinate` (built into macOS) is covered by the `batches` permission; the batch stops at the first failure instead of retrying;
- the next sitting opens by reading `batch-progress.txt` and running the 7.3 checks on every finished file.

### 5.12 Beat and onset times for music sync
Method and fallback: `sound.md` 7.4. librosa is not in the setup install, so the first time it is a new install (a hard stop for one yes, name, source, size and licence stated, `workflow-tools.md` 6.6); then Claude writes a short helper at run time in `work/analysis/` that loads the track with librosa, finds the tempo, beats and onsets, and writes `work/analysis/beats.json` (times in seconds). Call with keyword arguments: `librosa.beat.beat_track(y=y, sr=sr, units='time')` and `librosa.onset.onset_detect(y=y, sr=sr, units='time')`. The tempo comes back as a one-element array even for mono audio, so write `float(np.atleast_1d(tempo)[0])` and the times as plain lists (`.tolist()`), or the JSON write fails [checked against the librosa source, 23 Dec 2026]. The times are snapped to the frame grid in the EDL. Without librosa, the FFmpeg-only RMS method in `sound.md` 7.4 is the route. Always confirm the downbeat on a waveform image.

### 5.13 Story moves from the v1.5 class notes (where the commands live)
All tested on synthetic media with FFmpeg 9.1 (23 Dec 2026):
- Slow push on a long talking stretch and the impact punch, jitter-free with `perspective`: `editing-craft.md` 6.3.1.
- The photo-stack match cut with one tick per photo: `editing-craft.md` 4.1.
- Music riding by keyframes: `sound.md` 5.2. SFX distance (pitch, highs, level) and stereo panning with a mono-safe check: `sound.md` 6.1.
- The black-and-silence beat (the stillness variant, `sound.md` 7.1), inside the one-graph render of 4.5: segment A ends on the hard moment, then black picture and true silence for 1.5 s, then segment B.
```text
[0:v]trim=0:3,setpts=PTS-STARTPTS,tpad=stop_mode=add:stop_duration=1.5:color=black[va];
[0:a]atrim=0:3,asetpts=PTS-STARTPTS,afade=t=out:st=2.99:d=0.01,apad=pad_dur=1.5[aa];
[0:v]trim=3:6,setpts=PTS-STARTPTS[vb];[0:a]atrim=3:6,asetpts=PTS-STARTPTS,afade=t=in:d=0.01[ab];
[va][aa][vb][ab]concat=n=2:v=1:a=1[v][a]
```
Check: `blackdetect=d=0.1:pix_th=0.10` and `silencedetect=n=-60dB:d=0.5` report the same span (desk test: black 3.00 to 4.52 s, silence 3.00 to 4.52 s); QC 2.9 and 3.9 accept only this planned span.

---

## 6. Review copies with burned timecode

```bash
ffmpeg -i work/edit/v03_caps.mp4 -map 0:v:0 -map 0:a:0 -map_metadata -1 -map_chapters -1 -vf "scale='if(gt(iw,ih),1280,540)':-2,drawtext=fontfile=fonts/NotoSans-Regular.ttf:text='%{pts\:hms}  v03':x=20:y=20:fontsize=26:fontcolor=white@0.85:box=1:boxcolor=black@0.5" -c:v libx264 -crf 26 -preset veryfast -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 128k -movflags +faststart "review/<video-id>_review_v03_TC.mp4"
```
- `fontfile` points to a font in the run's `fonts/` folder (any Latin font there; same command on Mac and Windows). `-map_metadata -1 -map_chapters -1` removes GPS location and device tags.
- Corner, about 50% box, never on a face. The version label matches the file name (`workflow-tools.md` 3.4).
- Scene thumbnails for the review sheet: one frame per scene start (from the EDL), each labelled with its number, then tiled:
```bash
ffmpeg -ss 4.2 -i review.mp4 -frames:v 1 -map_metadata -1 -vf "scale=270:-2,drawtext=fontfile=fonts/NotoSans-Regular.ttf:text='03':x=8:y=8:fontsize=28:fontcolor=white:box=1:boxcolor=black@0.6" work/analysis/scene_03.jpg
ffmpeg -i work/analysis/scene_%02d.jpg -vf "tile=4x3" review/review_sheet_v03.jpg
```
- Finals never carry the timecode. Render finals from the edit list, not from review copies.

---

## 7. V5: export and QC

### 7.1 Export settings per platform

| Deliverable | Frame | FPS | Video | Audio |
|---|---|---|---|---|
| Reels / Shorts master | 1080×1920 | Source frame rate, constant (25 is fine; never convert 25 to 30) [Instagram 25 fps penalty: to verify] | H.264 High, yuv420p, CRF 17 to 19, maxrate 15M | AAC-LC 48 kHz stereo 256 to 320k |
| YouTube long | 1920×1080 (1440p/4K if the source allows) | As recorded | H.264 High, closed GOP of half the frame rate, 2 B-frames, at least 8 Mbps at 1080p30, 12 Mbps at 1080p60, 35 to 45 Mbps at 4K | AAC-LC 48 kHz stereo 384k |
| Ad variant (only when the `settings.md` versions list it) | As master | As master | No captions, no music (stems kept) | As master |
| WhatsApp Status cut (`whatsapp`; only when the `settings.md` versions list it) | about 720×1280 | As master | H.264, 2 to 4 Mbps; Status length limit: a 90 s limit is reported rolling out, check in the app on the day [reported] | AAC 128k |
| Review copy | 720p or 540×960 | As master | CRF 26, burned timecode | AAC 128k |

Every export and review copy carries the bt709 tags and `-color_range tv` (limited range), so players and platforms do not shift the levels, and `-map_metadata -1 -map_chapters -1`, so no GPS location or device tags leave the machine (QC 7.8). Finals over about 5 minutes of render time run in the background with `-progress work/analysis/render-progress.txt` (top of this file).

```bash
# Reels / Shorts
ffmpeg -i master_in.mov -map 0:v:0 -map 0:a:0 -map_metadata -1 -map_chapters -1 -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 18 -maxrate 15M -bufsize 30M -preset slow -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 256k -ar 48000 -ac 2 -movflags +faststart "exports/<video-id>_instagram_V1.mp4"

# YouTube long (source frame rate kept; -g = half the rate: 15 at 30 fps, 12 at 25 fps)
ffmpeg -i master_in.mov -map 0:v:0 -map 0:a:0 -map_metadata -1 -map_chapters -1 -c:v libx264 -profile:v high -pix_fmt yuv420p -preset slow -b:v 10M -maxrate 12M -bufsize 20M -g 15 -bf 2 -flags +cgop -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 384k -ar 48000 -ac 2 -movflags +faststart "exports/<video-id>_youtube_V1.mp4"

# WhatsApp Status cut, only when listed in the settings.md versions (from the final master; split into segments if longer than the Status limit the app shows on the day)
ffmpeg -i exports/<video-id>_instagram_V1.mp4 -map 0:v:0 -map 0:a:0 -map_metadata -1 -map_chapters -1 -vf "scale=720:1280" -c:v libx264 -profile:v high -pix_fmt yuv420p -b:v 3M -maxrate 4M -bufsize 8M -preset slow -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 128k -ar 48000 -ac 2 -movflags +faststart "exports/<video-id>_whatsapp_V1.mp4"
```
- YouTube row: Google's official upload settings [established]. Instagram: 9:16, at least 720 px, High profile, 4:2:0, 48 kHz stereo; no official bitrate cap [established, Instagram Help]. Instagram Help lists 30 fps as a minimum, but A21 keeps the source rate and never converts 25 to 30; whether Instagram penalises 25 fps is [to verify]. Reels length limits are reported differently; check in the app on the day.
- HEVC files are 30 to 50% smaller, but Instagram and WhatsApp re-encode anyway; H.264 is the safe default. If HEVC is used, add `-tag:v hvc1`.

### 7.2 Thumbnails and SRT
```bash
ffmpeg -ss 00:00:03.2 -i exports/<final>.mp4 -frames:v 1 -q:v 2 -map_metadata -1 exports/thumb_01.jpg
```
Frame options for A10 (open eyes, clear expression) and the chapter list go to A10, which owns titles and thumbnails; the Reel cover follows `versions-and-formats.md` 6 (the single home for cover rules). Deliver the `.srt` next to each final.

### 7.3 Final QC (run on every exported file)
```bash
ffprobe -v error -show_entries stream=codec_name,profile,width,height,r_frame_rate,pix_fmt,color_range,color_transfer,color_primaries,sample_rate,channels:format=duration -of json exports/<final>.mp4
ffmpeg -i exports/<final>.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12
ffmpeg -i exports/<final>.mp4 -vf "blackdetect=d=0.1:pix_th=0.10,freezedetect=n=-60dB:d=1" -an -f null - 2>&1 | grep -E "black_start|freeze_start"
```
```bash
# No location or device tags (QC 7.8): the output must show no location / com.apple.quicktime.location* / model keys
ffprobe -v error -show_entries format_tags -of json exports/<final>.mp4
```
Pass when: no location or device tags; size, fps (the source's rate), codec, bt709 tags and limited (`tv`) range are right; loudness within ±1 LU of target; true peak on target at ≤ −1.5 dBTP, and **fail above −1.0 dBTP**; no unplanned black or frozen frames; duration matches the plan; a frame check shows no burned timecode, text inside the safe box, captions spelled as approved.

### 7.4 Clip pack for a human editor
Render each EDL segment as its own file with re-encode (4.5, single segment), adding `-map 0:v:0 -map 0:a:<index> -map_metadata -1 -map_chapters -1` to each command, named `010_hook.mp4`, `020_...` in timeline order, plus the full SRT and the edit sheet. For example:
```bash
ffmpeg -ss 12.467 -i work/fixed/clip01_cfr.mp4 -t 5.733 -map 0:v:0 -map 0:a:0 -map_metadata -1 -map_chapters -1 -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 256k -ar 48000 handoff/clips/010_hook.mp4
```
Original media sent with a Resolve timeline keep their tags; tell the owner that phone originals carry location, so they go only to the editor they trust, never to a public link. The Resolve OTIO/FCPXML timeline is written in Python with `opentimelineio`, not FFmpeg (see `workflow-tools.md`).

### 7.5 Sending
Send finals as a WhatsApp **document** or a Drive link, never as a normal WhatsApp video (it recompresses).

---

## 8. Common mistakes
- Plain Homebrew `ffmpeg` instead of `ffmpeg-full`, then captions and Hindi fail.
- Forgetting the keg-only PATH step, so an old or missing `ffmpeg` runs.
- `-c copy` for editorial cuts.
- Editing VFR or HDR phone clips without converting first.
- `amix` without `normalize=0`.
- One-pass loudnorm on a short Reel, or forgetting `-ar 48000` after it.
- Writing ASS colours in RGB order; mixing `\k` centiseconds with `\t` milliseconds.
- No `fontsdir`, so the render silently uses a fallback font without Devanagari.
- Rendering finals from review copies (timecode burned in, double compression).
- Unquoted paths with spaces or `&` (`07 Projects`, `MDM Video Studio`, `Hooks & Openings`).
- Forgetting `-map_metadata -1 -map_chapters -1`, so the shop's or home's GPS location goes out with the video.
- Letting FFmpeg pick the audio track on an iPhone file with several tracks.
- Running a long render in the foreground (stopped at 10 minutes) instead of in the background with `-progress`.
- Probing an iCloud or OneDrive placeholder that is not downloaded yet.
- Chains of lossy intermediates (each re-encode softens the picture).
- Re-transcribing clips that have not changed (check the cache in 2.4a).
- A cut edge inside a word, or in a gap under 150 ms (4.4).
- Saying "done" before probing the written file (5.10).
- `zoompan` for a slow push on video (it wobbles in whole pixels); use `perspective` (5.13). A looped photo with `-loop 1` and no `-t` never ends.

## Sources
1. FFmpeg filters documentation: https://ffmpeg.org/ffmpeg-filters.html
2. FFmpeg 8.1 filter docs mirror (whisper, drawtext, subtitles): https://ayosec.github.io/ffmpeg-filters-docs/8.1/
3. Homebrew formulae `ffmpeg` and `ffmpeg-full`: https://formulae.brew.sh/formula/ffmpeg-full
4. Homebrew install: https://brew.sh
5. Martin Riedl FFmpeg builds: https://ffmpeg.martin-riedl.de
6. Gyan.dev FFmpeg builds for Windows: https://www.gyan.dev/ffmpeg/builds/
7. whisper.cpp README: https://github.com/ggml-org/whisper.cpp
8. PySceneDetect: https://scenedetect.com
9. Aegisub ASS override tags: https://aegisub.org/docs/latest/ass_tags/
10. GregorR rnnoise models: https://github.com/GregorR/rnnoise-models
11. YouTube recommended upload encoding settings: https://support.google.com/youtube/answer/1722171
12. Instagram Help, Reels resolution and size: https://help.instagram.com/1038071743007909
