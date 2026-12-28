# One-time setup: the Video Studio (S0)

Matches skill 1.12 (2026-12-28). Install once and decide the standing rules once, so every video after that is repeat work.

**Why.** The Business HQ already holds the business, the ideal customer, the offer, the proof and the brand. So after one setup, A21 works on **autopilot** (`SKILL.md`, "Autopilot"): the owner drops footage, approves the rough cut with A21's finishing plan and suggestions, and approves the final. Everything that needs a yes is asked **once, here**, as standing permissions in the kit's `settings.md`, never again per video.

**When.** Once per business on a computer, before its first video (or when "video continue karo" finds no `settings.md` with `setup: done`). About two sittings. If the owner drops footage first, run the setup and edit that footage as its test video.

**How to ask.** One numbered list per step with the recommendation, one yes for the whole list. The owner types every password, OTP and admin prompt; Claude never sees them.

## Step 1. Is the HQ ready? (required agents first)

A21 decides on its own only when the HQ gives it the facts. Check, and send the owner to the agent that fills the gap before going on:

| Needed | File | If missing, run first |
|---|---|---|
| Business, products, claims allowed | `01 Business/`, `02 Products & Offers/products.md` | business-setup |
| Ideal customer, their words and language | `03 Customers/ideal-customer-profile.md`, `customer-words.md` | Module 3 / A9 |
| Brand colours, fonts, logos | `04 Brand Kit/design-system/design-system.md` | A12 (a brand kit file alone is enough to start, marked provisional) |
| Proof with consent lines | `05 Founder & Trust/proof.md` | business-setup |
| Goal and the number to watch | Module 5 goals (number only in PRIVATE) | Module 5 |
| Next step after a video (WhatsApp, call, form) | `01 Business/sales-process.md` | business-setup |
| Content plan (what each video is for) | A3 / A10 / A18 folders | A3 for Reels, A10 for YouTube, A18 for ads (A21 can still edit without them: see `SKILL.md`, Autopilot, step 1) |

## Step 2. Install everything once (one yes for the list)

Show the list with sizes, then install in this order, checking each:

| Tool | For | Mac | Windows |
|---|---|---|---|
| Homebrew | installer for the rest | brew.sh line (`ffmpeg-cookbook.md` 1.2) | winget (built in) |
| FFmpeg full (libass, HarfBuzz, zimg, whisper) | cutting, captions, sound, colour, export | `brew install ffmpeg-full` + PATH step | Gyan full build (`ffmpeg-cookbook.md` 1.4) |
| Whisper model large-v3-turbo (and large-v3 for final captions) | local transcripts with word timings | `ffmpeg-cookbook.md` 1.6 | same |
| Node.js 22 LTS | runs HyperFrames (graphics) | `brew install node@22` | `winget install OpenJS.NodeJS.LTS` |
| HyperFrames (pinned version, now 0.10.6) | motion graphics in the brand theme | first `npx --yes hyperframes@0.10.6 --version` caches it | same |
| Python 3 | runs the Graphics Kit and small build scripts | comes with the Command Line Tools; check `python3 --version` | `winget install Python.Python.3.12` |
| Fonts | brand fonts (licensed) + a Devanagari font (Mukta or Noto Sans Devanagari, OFL) | into `07 Graphics & Assets/Fonts/` | same |

Then the build check (`ffmpeg-cookbook.md` 1.5) and `node --version`, `python3 --version`. Every version goes in `settings.md`.

## Step 3. Connect the services (the owner signs in)

| Service | Job | Plan to choose |
|---|---|---|
| Magnific (main AI platform) | AI B-roll, inserts, upscale, AI viewer | the owner's plan; balance read with `account_balance` |
| Epidemic Sound | licensed music and SFX, exact-length edits | **Pro** if the videos will ever run as ads or for clients; Creator covers own organic channels only |
| Apify | niche trend scans and the Craft Pulse | free monthly credit is enough to start |
| Optional: Higgsfield, HeyGen | jobs where they clearly beat Magnific (`ai-models-map.md`) | only if the owner already has them |

Connectors are added in Claude's settings by the owner (the `connect` skill guides). Write each plan name, and the channels the music licence covers (registered or safelisted with Epidemic now, once), in `settings.md`; this is the only place they are kept.

## Step 4. Standing permissions (asked once, written in `settings.md`)

These replace the per-video questions. Each has a recommended default; the owner may change any line later by saying so. The budget lines replace the older "no fixed per-video limit" rule. Anything not covered here is a hard stop (`SKILL.md`).

| Permission | Recommended default | What it allows without asking again |
|---|---|---|
| `ai_budget_per_video` | e.g. up to 1,000 Magnific credits for a Reel, 2,500 for a YouTube video or ad | the ceiling for the AI jobs listed in the finishing plan; they run only after "Approved: rough cut" |
| `ai_budget_per_month` | owner sets | the total across videos; A21 stops and asks when the next job would cross it |
| `apify` | inside the free monthly credit, spend cap set | trend scans and Craft Pulse runs |
| `music` | Epidemic tracks and SFX on the plan named | search, edit, download, licence row logged |
| `stock` | Magnific stock within the video budget | downloads with a licence row |
| `uploads` | footage may go to the named tools (Magnific, Epidemic edit, transcription only if local fails) | uploads for this business's videos, **never** footage with patients or children, never footage of a person without a consent line |
| `downloads` | AI generations and licensed assets for the video | downloads into the Studio |
| `versions` | one version only (Hemant's rule): Reel = master + cover; ad = the master in the ratios A18 asks for; YouTube = master (+ Shorts only if A10 planned them). Hook variants or cut-downs only if the owner turns them on here | made with every video, no question |
| `languages` | from the ICP (e.g. Hinglish captions in Roman, Hindi in Devanagari) | caption language and script |
| `review_rounds` | 2: the rough cut (with the finishing plan and suggestions) and the final | notes in one message per round |
| `inbox_sort` | checked copy from `02 Raw Footage/00 Inbox` into the shoot folder | sorting without asking; originals are never moved, changed or deleted |
| `batches` | overnight local renders with a progress file; `caffeinate` (Mac) keeps the computer awake | long local renders, no uploads or credits inside them beyond the budget |
| `cover` | A21 picks the cover | 2 alternatives shown at approval 2 for a swap |
| `ai_style_line` | derived from the brand kit at setup | used in every AI prompt (never on photos of real people) |
| `autopilot` | on | A21 cuts without a plan approval and decides every creative call; finishing waits for "Approved: rough cut"; "plan dikhao" turns plan mode on for one video |

## Step 5. Build the kit

1. **Studio folders** (`workflow-tools.md` 4.1) and `00 Common/` with `Reel Style Library/`, `Trend Watch/` and `Graphics Kit/`.
2. **Graphics Kit:** write `hf_kit.py` from `graphics-kit-source.md` 1, the business theme from the brand kit (`graphics-kit.md` 1, template in `graphics-kit-source.md` 2), then the smoke test (`graphics-kit-source.md` 3).
3. **Kit files** in `07 Projects/A21 Video kit/`: `settings.md` (all of the above; `setup: done` is added only after step 6), `glossary.md` and `spelling.md` seeded from the HQ (business, product, people and place names, customer words), `styles.ass` from the theme, `taste.md`, `lessons.md`, `music-library.md`, `music-licences.csv`, `results-log.md` (the full list and layout: `workflow-tools.md` 4).
4. **Taste and yardstick (the only creative input asked, once):**
   - the owner's 3 to 5 favourite reels (any creator), studied for method into `taste.md` and the reference notes;
   - the owner's last 3 to 5 reels, Stop / Stay / Act (`attention-emotion.md` 4);
   - the benchmark reel in `benchmark.md`;
   - one style frame and 3 motion previews in the theme; the owner's pick becomes the default look. From here A21 chooses styles per video by itself.
5. **Niche scan** for this business's niche (`platforms-now.md` 7), inside the Apify permission.
6. **Shoot card** for the owner's phone (`industry-playbooks.md` 3) and the industry rules line, checked live.
7. **Watchlist:** create `Trend Watch/agency-watchlist.md` from the seed in `style-library/craft-pulse.md` if missing, and add the owner's favourite creators.

## Step 6. Test video

Edit one real short clip on autopilot end to end. Its review is the setup's sign-off: the owner's notes go into `taste.md` and the Rules in `lessons.md`. Then `settings.md` gets `setup: done <date>`, and `00 Start Here/index.md` says: "Video editing: drop footage in `02 Raw Footage/00 Inbox` and say 'video edit karo'".

## Re-checks (no setup again)

- Each sitting: a quick version check (FFmpeg, Node, HyperFrames pin); an update needs a yes.
- Monthly: Model Pulse, Tool Pulse, Craft Pulse (already in the skill).
- A standing permission is changed only by the owner's words, dated in `settings.md`.
