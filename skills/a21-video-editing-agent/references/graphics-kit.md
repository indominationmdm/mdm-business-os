# The Graphics Kit and brand themes

Version 1.0, 2026-12-28.

**What it is.** One tested set of motion components, the same for every business, and one theme per business taken from its brand kit. Each video then starts from proven parts in the client's own colours and fonts, not from a blank page. Its aims:
- **quality:** every part already passed the HyperFrames check and a frame review;
- **personalisation:** the theme;
- **speed.**

**Where it lives.** This plugin is Markdown only, so the code sits on the owner's computer in the common library: `~/Movies/MDM Video Studio/00 Common/Graphics Kit/`.
- `hf_kit.py`: the components.
- `themes/<business>.json`: one theme per business.
- `README.md`: the kit's own change list.

If the folder is missing on a computer, the one-time setup writes it from `graphics-kit-source.md` (the code travels in the plugin as text) and runs its smoke test.

## 1. The theme: brand kit to tokens (one-time setup)

At the one-time setup (`one-time-setup.md` step 5.2), A21 reads `04 Brand Kit/design-system/design-system.md` (else `brand-kit.md`) and writes `themes/<business>.json`.

| Token | From the brand kit | Note |
|---|---|---|
| `accent` | the brand's accent or highlight colour | If the brand has none (for example black and white only), use the text colour and note it in the theme's `_source`. A style's accent is used only if that colour is in the brand kit; there is no owner-approval route for a colour outside the theme: a new colour needs an A12 brand-kit update first |
| `on_accent` | text colour that reads on the accent | Contrast 4.5:1 or more |
| `danger` | a red for "wrong", strike-throughs, stamps | Neutral red unless the brand defines one |
| `card_bg` | the brand's dark or light background, 85–90% opaque | Cards must read over any footage |
| `text` | main text colour | |
| `font_family`, `caption_font`, `fonts[]` | the brand's headline and body fonts, licensed and glyph-checked | A paid font without a confirmed licence is not used: the free stand-in is named and the gap logged in `00 Start Here/missing-info.md`. Devanagari needs its own checked font |
| `caption_highlight`, `caption_upper`, `caption_size` | the caption style picked at the one-time setup (taste step) | |
| `safe_top` | 170 px | Instagram's Reels header covers the top |

Show the owner one style frame made with the theme, once, at the setup's taste step (`one-time-setup.md` step 5.4). The owner's yes is recorded in the theme's `_source` line and in the kit's `settings.md`; after that every video uses the theme without asking.

**Never pick a brand's colour yourself.** In the author's test video (V02, 2026-12-26), A21 put a style accent on a black-and-white brand; the style frame was approved without anyone noticing that the brand guideline allows only black and white. So the theme comes only from the brand kit, and a colour outside it is never used, whoever approves a frame; a new colour needs an A12 brand-kit update.

## 2. The components

Times are relative to the graphic's start. "Job" is the One Job tag the graphic serves (`filmmaking-broll.md` 3).

| Component | What it shows | Motion | Job |
|---|---|---|---|
| Captions | 1–3 word groups, one highlight word in the accent; split screen at bottom 984 px, full face at 360 px | pop 0.12 s `back.out(2.2)`; hidden at the next group or after 2.2 s | stay-on-face |
| Tag | a top-left label with an optional small line ("tumhara BRAIN = ek CEO") | pop 0.3 s `expo.out`, small line 0.3–2.5 s later | proof or contrast |
| Card | a centred panel for a list, a comparison or a number | pop; rows pop on their words | proof |
| Stack | rows that build one by one, the last one struck in red ("SAME / SAME / WAHI / EXECUTION ✗") | pop per row on its word; the last row slams | contrast |
| Reveal | a question shown big, then made small while the answer slams | swap (never a font-size tween) and slam 0.16 s `power4.in` | feeling |
| Stamp | a rotated red stamp | 0.15 s from scale 1.7 and −16° | contrast |
| Strike | a word with a red line through it ("LAZY ✗") | appears with its row | contrast |
| Pulse ring | a glowing ring on the part of a picture that matters (the glowing part of the brain) | in 0.3 s, then 2 soft pulses | proof |
| Split bar | the accent line between the two halves of a split screen | static | cover |
| Wipe line | an accent line that sweeps across with an `xfade wiperight` | 0.53 s linear | cover |
| Loop card | the closing callback to the opening ("plan → scroll → regret ↻ KAL SE") | pop, last word slams | feeling |
| Heading | a big two-part title over a picture ("SUBCONSCIOUS" + "MIND") | each part slams on its spoken word | proof |

New components are built in one video first. After the HyperFrames check and the frame review they are added to `hf_kit.py` and the kit's change list.

## 3. Rules learned in real videos

1. **No layout tweens.** Never animate `fontSize`, `letterSpacing`, `width` or `height` of text: HyperFrames flags it as an error, and it stutters in frame capture. Swap two elements with `tl.set(..., {display})` instead.
2. **No empty card.** If the answer comes after the card appears, show the question big first, then swap. An empty box for over 0.5 s looks broken.
3. **Nothing above 170 px** on vertical video (Reels header). Right-side buttons cover the lower right from about 1150 px down. Keep cards inside 60–1020 px across.
4. **One message per moment.** When a heading or card already shows the spoken words, skip those captions.
5. **The graphic lands on its word,** taken from the word timings, never by eye.
6. **Leading spaces between inline spans collapse.** Use a margin between two words in separate spans.
7. **Check after every render:** a frame sheet at each graphic's start, middle and end, plus a zoomed frame of any small detail (rings, labels).

## 4. Formats

Components are placed for 1080×1920. For other ratios (`versions-and-formats.md`), the kit writes one HyperFrames project per ratio with positions recalculated, never a squeezed copy.

## 5. Tool rule

HyperFrames 0.10.6 (pinned, installed at setup with Node 22 and Python) with the kit is the core default for motion graphics. FFmpeg with ASS stays the default for plain captions when no graphics are needed. Remotion is not used. Render and check commands: `ffmpeg-cookbook.md`, "HyperFrames (graphics)".
