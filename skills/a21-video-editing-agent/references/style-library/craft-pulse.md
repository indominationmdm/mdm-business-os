# Craft Pulse: learning every month from the best agencies and creators

Hemant's idea: the best agencies and creators research and edit with great care, so A21 learns from them every month (history in `../changelog.md`).

**What it is.** A monthly study of a fixed watchlist: this owner's favourite creators first, then top agencies and the creators they build. It finds what their best recent videos do differently and feeds it into the style library. So A21's craft keeps pace with the best editors, not with what it learned once.

**How it differs from the other two pulses:**
- the **Trend Pulse** (`platforms-now.md` 7) reads what works now in one business's niche, for one series;
- the **Trend Watch niche scan** (`decision-process.md` step 2) searches a niche by keyword;
- the **Craft Pulse** follows named benchmark accounts across niches, every month, for **craft**: hooks, structure, pace, cuts, captions, graphics, sound, and how a personal brand grows over months.

## 1. The watchlist

It lives in the common library: `~/Movies/MDM Video Studio/00 Common/Trend Watch/agency-watchlist.md`, with `owner-favourite-creators.md` beside it.

- **Agencies:** the agency, its founders, what it does, and its public client list and work, with the page and date it came from.
- **Accounts to study:** each account with why it is on the list (whose client, which result was claimed), platform, handle, and status.
- **Handles are confirmed** before the first scrape: by the owner, or from the account's own linked profile on the agency's page. A guessed handle is never scraped.
- **Agency sources:** the agency's own website (home, work, clients and case-study pages), its press, and its own podcasts or YouTube. Case-study decks on Google Drive or other links are read in place when possible. A download (for example a large image PDF) goes ahead within the settings.md downloads permission, with the file name, source and size in the pulse note; beyond it, a hard stop.
- **New names** come from the owner, or from the quarterly agency check (section 4).

**Hemant's seed (the plugin author's picks)** (dated 2026-12-28, claims are the agencies' own). At the one-time setup A21 shows it to the owner as optional: the owner's own favourite creators go in first, and the seed is added only if the owner wants it:
- Agencies: Binge Labs (bingelabs.in; Aryan Anurag, Divye Agarwal), OWLED Media (owledmedia.com; Ayush Wadhwa).
- Accounts with handles seen on the agency's own case-study slides: @abvaidya (Arjun Vaidya), @itsprashantdesai (Prashant Desai), @wowxmanish (Manish Chowdhary).
- Hemant's picks (handles found online, confirm before the first scrape): @ayushwadhwa, @thevarunmayya; Ansh Mehra on YouTube @cuttingedgeschool.
- Method lessons from the Binge Labs deck: find the person's real angle by conversation before shooting; test with repurposed clips, then shoot what the data says; plant packaging questions in podcasts and interviews; the cover is part of the edit; one long video feeds many Shorts.

## 2. The monthly run (first week of each month, or when the owner adds a name)

1. **Scan.** For every confirmed account, pull the last 30 days of reels or Shorts with views, likes, comments, duration, caption and date (`apify/instagram-reel-scraper`, YouTube actors in `platforms-now.md` 7). The run stays inside the owner's free monthly Apify credit with a spend cap and goes ahead unasked, with the cost reported. A run beyond the free credit needs a yes on the estimate.
2. **Outliers.** Per account, take the median views of its recent posts. An outlier has views of 3 times that median or more, with likes ÷ views and comments ÷ views checked to drop empty views. Keep the top 3 to 5 per account, at most 20 in all.
3. **Study each outlier** in three layers, the same way as Hemant's 2026-12-26 study (`owner-styles.md`):
   - **Measure** with FFmpeg: length, cuts (scene detection), first cut, average shot, caption reading speed, loudness.
   - **See:** frame sheets at the hook, each section turn and the end; the transcript and its structure.
   - **AI viewer:** Magnific `video_analyze` on the top 2 of the month only, about 40 credits each (cost checked first), within the settings.md monthly AI budget; beyond it, a hard stop. The month's total goes in the pulse note.

   Video files are fetched only for this analysis. They are kept in `Trend Watch/pulse/<YYYY-MM>/` for the study, never used in any edit, and moved to the Bin as one listed batch after the note is written (frame sheets and notes are kept).
4. **Write** `Trend Watch/pulse/<YYYY-MM> craft pulse.md`:
   - per account: what its outliers share;
   - the **new techniques seen**, each with the reel, the timecode and why it works;
   - what got weaker (a format that stopped getting outliers).
5. **File:**
   - strong outliers get reel notes in the right family folder of the Reel Style Library (`reel-note-template.md`);
   - short-lived formats go to `trend-log.md`;
   - the agency's podcast or YouTube lessons go to the knowledge base as dated method notes, in our own words.
6. **Propose, then update.** A technique seen in **two or more** watchlist accounts in the same month, or in one account for two months running, becomes a **proposed change**: to a family card, to `owner-styles.md`, to `craft-principles.md`, or to the Graphics Kit. The proposals go to the owner in one short message with examples. On a participant's computer the lessons go to the kit's `lessons.md` and `taste.md` (after the owner's yes) and to the common library notes (at once); a change to the plugin's own files is a proposal to the author (Hemant), made in a plugin release, never edited locally.

## 3. Rules

- **Method only.** We learn how they edit. We never copy their scripts, ideas, looks, music, footage, covers or brand marks, and never show their clients, celebrities or creators in our videos (SKILL.md "Originality").
- **No competitor of a client** is studied for that client's video without the owner's yes; the watchlist is for craft across niches.
- **Claims are theirs.** Results an agency claims ("3k to 70k in 4 months") are written as "claimed by <agency>, <source, date>", never as facts.
- **Public data only,** through the owner's own Apify account and public pages. Nothing behind a login, no personal data beyond public profile numbers.
- **Few tokens.** The scan and the measuring run as one batch, and reading many reels goes to a sub-agent that returns the note. Only the pulse note comes back to the main chat.

## 4. Every three months: the agency check

Re-read each agency's website and press for new clients and new work. Add accounts with their source and date, mark accounts that left (no longer named), and refresh the watchlist's agency table. Then ask the owner whether to add any new agency or creator.

## 5. When the owner sees it

One short Hinglish message per month:
- the 3 most useful techniques, with a frame each;
- the cost (Apify dollars, Magnific credits);
- the proposed changes waiting for a yes.

If nothing new was found, say so in one line. The monthly run is listed in `00 Start Here/roadmap.csv` of the business the owner uses most, as "A21: Craft Pulse <YYYY-MM>", with `next_review` the first week of the next month.
