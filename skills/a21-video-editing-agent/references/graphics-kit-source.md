# Graphics Kit source (written to the computer at setup)

Version 1.0, 2026-12-28 (tested on the author's test video, V02).

This plugin ships Markdown only, so the Graphics Kit's code travels here, as text. At the one-time setup (`one-time-setup.md` step 5.2) A21 writes the block in section 1 to `~/Movies/MDM Video Studio/00 Common/Graphics Kit/hf_kit.py` (Windows `%USERPROFILE%\Videos\MDM Video Studio\00 Common\Graphics Kit\hf_kit.py`) exactly as it is, writes the theme from section 2, and runs the smoke test in section 3. If the computer already has a kit with a higher version in its first line, keep that one.

Rules for using the components are in `graphics-kit.md`. A component improved in a real video is copied back here in the next skill release, with a line in the Changes list of `SKILL.md`, so every participant gets it.

## 1. `hf_kit.py`

```python
"""MDM Graphics Kit for HyperFrames (HTML + GSAP), version 1.0 (2026-12-28).

Tested on the author's test video V02 (Style L). Every business looks different because the colours and fonts come from a
theme file (themes/<business>.json), built from that business's 04 Brand Kit/design-system. The components and
timings stay the same, so quality stays the same.

Use in a video's tools/build_hf.py:
    import sys; sys.path.insert(0, "<path to this folder>")
    from hf_kit import Kit
    k = Kit(theme_path, dur=82.93, split=[(0, 15.45)], full=[(15.45, 17.4)])
    k.caption(0.07, "Ab khoob *plan*")              # *word* = highlight colour
    k.add_tag("ceo", 26.55, 4.35, 'tumhara <span class="a">BRAIN</span>', "shuru mein sab khud", 1.7)
    ...
    k.write(hf_dir)                                 # writes compositions/*.html and index.html

Rules learned the hard way (see the skill's graphics-kit.md):
- Never tween fontSize, letterSpacing, width of text: swap two elements with tl.set display instead.
- A card never shows empty: if the answer comes later, show the question big first.
- Nothing above y=170 px (Instagram Reels header). Split-screen captions sit at bottom 984 px, full-face at 360 px.
- When a heading already shows the spoken words, skip those captions (caption(..., skip=True)).
"""
import json, html, os

class Kit:
    def __init__(self, theme_path, dur, split=None, full=None, width=1080, height=1920):
        t = json.load(open(theme_path))
        self.t, self.dur, self.W, self.H = t, dur, width, height
        self.split = split or []
        self.full = full or []
        self.caps, self.G = [], []

    # ---------- helpers ----------
    def in_split(self, s): return any(a <= s < b for a, b in self.split)
    @staticmethod
    def pop(sel, t, dy=24):
        return f'    tl.fromTo("{sel}", {{opacity: 0, y: {dy}, scale: 0.96, filter: "blur(6px)"}}, {{opacity: 1, y: 0, scale: 1, filter: "blur(0px)", duration: 0.3, ease: "expo.out"}}, {t:.2f});'
    @staticmethod
    def slam(sel, t):
        return f'    tl.fromTo("{sel}", {{opacity: 0, scale: 1.35}}, {{opacity: 1, scale: 1, duration: 0.16, ease: "power4.in"}}, {t:.2f});'
    @staticmethod
    def stamp(sel, t):
        return f'    tl.fromTo("{sel}", {{opacity: 0, scale: 1.7, rotation: -16}}, {{opacity: 1, scale: 1, rotation: -6, duration: 0.15, ease: "power4.in"}}, {t:.2f});'
    @staticmethod
    def swap(hide_sel, show_sel, t):
        return f'    tl.set("{hide_sel}", {{display: "none"}}, {t:.2f}); tl.set("{show_sel}", {{display: "block"}}, {t:.2f});'
    @staticmethod
    def pulse(sel, t, start_scale=0.6):
        return (f'    tl.fromTo("{sel}", {{opacity: 0, scale: {start_scale}}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "expo.out"}}, {t:.2f});\n'
                f'    tl.to("{sel}", {{scale: 1.12, opacity: 0.55, duration: 0.45, yoyo: true, repeat: 2, ease: "sine.inOut"}}, {t+0.34:.2f});')

    # ---------- theme ----------
    def fonts(self):
        out = []
        for f in self.t["fonts"]:
            out.append(f'    @font-face {{ font-family: "{f["family"]}"; font-weight: {f["weight"]}; src: url("assets/fonts/{f["file"]}"); }}')
        return "\n" + "\n".join(out) + "\n"

    def css(self):
        t = self.t; A, BAD, BG, TXT = t["accent"], t["danger"], t["card_bg"], t["text"]
        top = t.get("safe_top", 170)
        return f"""
    #root {{ position: absolute; inset: 0; background: transparent; font-family: "{t['font_family']}", sans-serif; color: {TXT}; }}
    #root .card {{ position: absolute; background: {BG}; border: 1.5px solid rgba(255,255,255,0.14); border-radius: {t.get('radius', 30)}px;
      box-shadow: 0 28px 70px rgba(0,0,0,0.5); padding: 18px 34px 22px; }}
    #root .tag {{ position: absolute; left: 60px; top: {top}px; background: {BG}; border: 1.5px solid rgba(255,255,255,0.14);
      border-radius: 22px; padding: 10px 26px 14px; font-weight: 800; font-size: 46px; line-height: 1.1; box-shadow: 0 18px 48px rgba(0,0,0,0.45); }}
    #root .tag .s {{ display: block; font-size: 32px; font-weight: 600; opacity: 0.85; margin-top: 2px; }}
    #root .a {{ color: {A}; }}
    #root .r {{ color: {BAD}; }}
    #root .pill {{ display: inline-block; background: {A}; color: {t.get('on_accent', '#0B1220')}; border-radius: 14px; padding: 2px 20px 8px; }}
    #root .lbl {{ font-size: 30px; font-weight: 700; letter-spacing: 3px; opacity: 0.6; }}
    #root .big {{ font-size: 70px; font-weight: 800; line-height: 1.08; }}
    #root .row {{ font-size: 50px; font-weight: 800; line-height: 1.2; display: flex; justify-content: space-between; gap: 30px; }}
    #root .cut {{ position: relative; display: inline-block; opacity: 0.75; }}
    #root .cut::after {{ content: ""; position: absolute; left: -6px; right: -6px; top: 54%; height: 9px; margin-top: -4px; background: {BAD}; border-radius: 5px; }}
    #root .stamp {{ display: inline-block; border: 6px solid {BAD}; color: {BAD}; background: rgba(255,255,255,0.88); border-radius: 12px; padding: 0 20px 6px;
      font-size: 54px; font-weight: 800; line-height: 1.2; text-transform: uppercase; transform: rotate(-6deg); opacity: 0; }}
    #root .bar {{ position: absolute; left: 0; right: 0; top: {self.H//2 - 6}px; height: 12px; background: {A}; box-shadow: 0 0 24px {A}; }}
    #root .wl {{ position: absolute; top: 0; height: {self.H//2}px; width: 12px; background: {A}; box-shadow: 0 0 30px {A}; }}
    #root .ring {{ position: absolute; border-radius: 50%; border: 4px solid {A}; box-shadow: 0 0 40px {A}; }}
"""

    # ---------- captions ----------
    def caption(self, start, text, skip=False):
        self.caps.append((start, text, skip))

    def _cap_text(self, t):
        out = []
        for i, p in enumerate(t.split("*")):
            if not p: continue
            p = html.escape(p)
            out.append(f'<span class="k">{p}</span>' if i % 2 == 1 else p)
        return "".join(out)

    def captions_html(self):
        t = self.t; groups, tl = [], []
        caps = sorted(self.caps)
        for i, (s, text, skip) in enumerate(caps):
            e = caps[i+1][0] if i+1 < len(caps) else self.dur - 0.03
            e = min(e, s + 2.2)
            if skip: continue
            cls = "cg split" if self.in_split(s + 0.05) else "cg full"
            groups.append(f'      <div id="cg-{i}" class="{cls}">{self._cap_text(text)}</div>')
            tl.append(f'    tl.set("#cg-{i}", {{visibility: "visible"}}, {s:.3f});')
            tl.append(f'    tl.fromTo("#cg-{i}", {{opacity: 0, y: 14, scale: 0.92}}, {{opacity: 1, y: 0, scale: 1, duration: 0.12, ease: "back.out(2.2)"}}, {s:.3f});')
            tl.append(f'    tl.set("#cg-{i}", {{opacity: 0, visibility: "hidden"}}, {e-0.01:.3f});')
        case = "uppercase" if t.get("caption_upper", True) else "none"
        return f"""<template>
  <style>{self.fonts()}
    #root {{ position: absolute; inset: 0; background: transparent; }}
    #root .cg {{ position: absolute; left: 110px; right: 110px; text-align: center; opacity: 0; visibility: hidden;
      font-family: "{t['caption_font']}", sans-serif; font-weight: 800; font-size: {t.get('caption_size', 66)}px; line-height: 1.05; color: {t['text']}; text-transform: {case};
      -webkit-text-stroke: 3px rgba(0,0,0,0.9); paint-order: stroke fill;
      text-shadow: 0 4px 0 rgba(0,0,0,0.6), 0 8px 24px rgba(0,0,0,0.65); }}
    #root .cg.split {{ bottom: {self.H//2 + 24}px; }}
    #root .cg.full {{ bottom: {t.get('caption_bottom_full', 360)}px; }}
    #root .k {{ color: {t['caption_highlight']}; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{self.W}" data-height="{self.H}">
    <div id="cap-clip" class="clip" data-start="0" data-duration="{self.dur}" data-track-index="0" data-layout-allow-overlap>
{chr(10).join(groups)}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{chr(10).join(tl)}
    window.__timelines["captions"] = tl;
  </script>
</template>
"""

    # ---------- graphics ----------
    def add(self, cid, start, dur, body, anims, fade=True):
        """Any graphic: body = HTML inside the clip, anims = GSAP lines (times relative to the graphic's start)."""
        self.G.append((cid, start, dur, body, anims, fade))

    def add_tag(self, cid, start, dur, main, small="", small_at=0.3):
        sm = f'<span id="{cid}-s" class="s">{small}</span>' if small else ""
        body = f'        <div id="{cid}-t" class="tag">{main}{sm}</div>'
        an = self.pop(f"#{cid}-t", 0.0, 16) + ("\n" + self.pop(f"#{cid}-s", small_at, 10) if small else "")
        self.add(cid, start, dur, body, an)

    def add_split_bars(self):
        for k, (a, b) in enumerate(self.split):
            self.add(f"bar{k}", a, b - a, '        <div class="bar"></div>', "", False)

    def add_wipe(self, cid, centre):
        self.add(cid, centre - 0.30, 0.62, f'        <div id="{cid}-l" class="wl"></div>',
                 f'    tl.fromTo("#{cid}-l", {{x: -20}}, {{x: {self.W + 10}, duration: 0.533, ease: "none"}}, 0.03);', False)

    def add_stack(self, cid, start, dur, rows, times, top=175, step=170, last_bad=False):
        """Rows that pop one by one (SAME / SAME / WAHI / EXECUTION x). rows = HTML strings."""
        body, an = [], []
        for i, (r, t) in enumerate(zip(rows, times)):
            bad = last_bad and i == len(rows) - 1
            border = f" border-color:{self.t['danger']};" if bad else ""
            body.append(f'        <div class="card" id="{cid}-{i}" style="left:120px; right:120px; top:{top + i*step}px; text-align:center;{border}"><span class="big" style="font-size:60px;">{r}</span></div>')
            an.append(self.slam(f"#{cid}-{i}", t) if bad else self.pop(f"#{cid}-{i}", t))
        self.add(cid, start, dur, "\n".join(body), "\n".join(an))

    def add_reveal(self, cid, start, dur, question, answer, answer_at, top=1130):
        """Question shown big first, then swapped small while the answer slams (never an empty card)."""
        body = f"""        <div id="{cid}-c" class="card" style="left:110px; right:110px; top:{top}px; text-align:center;">
          <div id="{cid}-q" class="lbl" style="font-size:62px; opacity:1; letter-spacing:1px;">{question}</div>
          <div id="{cid}-q2" class="lbl" style="font-size:34px; display:none;">{question}</div>
          <div id="{cid}-b" class="big a" style="font-size:84px; display:none;">{answer}</div>
        </div>"""
        an = "\n".join([self.pop(f"#{cid}-c", 0.0), self.swap(f"#{cid}-q", f"#{cid}-q2", answer_at),
                        f'    tl.set("#{cid}-b", {{display: "block"}}, {answer_at:.2f});', self.slam(f"#{cid}-b", answer_at)])
        self.add(cid, start, dur, body, an)

    # ---------- output ----------
    def _comp(self, cid, dur, body, anims, fade):
        tail = (f'    tl.to("#{cid}-in", {{opacity: 0, filter: "blur(8px)", duration: 0.22, ease: "power3.in"}}, {dur-0.24:.2f});\n'
                f'    tl.set("#{cid}-in", {{opacity: 0}}, {dur-0.02:.2f});') if fade else ""
        return f"""<template>
  <style>{self.fonts()}{self.css()}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{self.W}" data-height="{self.H}">
    <div id="{cid}-clip" class="clip" data-start="0" data-duration="{dur:.2f}" data-track-index="0">
      <div id="{cid}-in">
{body}
      </div>
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{anims}
{tail}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""

    def write(self, hf_dir, main_video="assets/main.mp4"):
        os.makedirs(f"{hf_dir}/compositions", exist_ok=True)
        for cid, st, du, body, an, fade in self.G:
            open(f"{hf_dir}/compositions/{cid}.html", "w").write(self._comp(cid, du, body, an, fade))
        open(f"{hf_dir}/compositions/captions.html", "w").write(self.captions_html())
        tracks = "\n".join(
            f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{st:.2f}" data-duration="{du:.2f}" data-track-index="{2 if cid.startswith(("bar", "wipe")) else 1}" data-track-kind="graphics" data-width="{self.W}" data-height="{self.H}"></div>'
            for cid, st, du, *_ in self.G)
        index = f"""<!doctype html>
<html lang="{self.t.get('lang', 'hi')}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={self.W}, height={self.H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {self.W}px; height: {self.H}px; overflow: hidden; background: #000; }}
      #main-video {{ position: absolute; left: 0; top: 0; width: {self.W}px; height: {self.H}px; object-fit: cover; z-index: 1; }}
      [data-track-kind="graphics"] {{ z-index: 10; }}
      #captions {{ z-index: 20; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{self.dur}" data-width="{self.W}" data-height="{self.H}">
      <video id="main-video" class="clip" src="{main_video}" data-start="0" data-duration="{self.dur}" data-track-index="0" playsinline muted data-has-audio="false"></video>
{tracks}
      <div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{self.dur}" data-track-index="3" data-track-kind="captions" data-width="{self.W}" data-height="{self.H}"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
        open(f"{hf_dir}/index.html", "w").write(index)
        return len(self.caps), len(self.G)
```

## 2. Theme template (`themes/<business>.json`)

Filled from the business's `04 Brand Kit/design-system/design-system.md` (else `brand-kit.md`) by `graphics-kit.md` 1. `_source` names the file and date; `_open` lists what is missing (a font licence, a Devanagari font). Never a colour that is not in the brand kit.

```json
{
  "_source": "<HQ path of the brand kit file>, read <YYYY-MM-DD>",
  "_open": "<what is missing, or none>",
  "accent": "<brand accent hex, or the text colour if the brand has none>",
  "on_accent": "<text colour readable on the accent, contrast 4.5:1 or more>",
  "danger": "#FF5A5F",
  "card_bg": "rgba(<brand dark background>,0.88)",
  "text": "<main text colour>",
  "font_family": "<brand headline font, licensed>",
  "caption_font": "<caption font with every glyph the captions need>",
  "caption_highlight": "<accent>",
  "caption_upper": true,
  "fonts": [{"family": "<font>", "weight": 800, "file": "<file in 07 Graphics & Assets/Fonts/>"}],
  "lang": "<hi | en | regional code>"
}
```

## 3. Smoke test (setup, and after any kit change)

1. In a scratch folder, make a 5 s 1080×1920 test clip with FFmpeg (`color=c=gray:s=1080x1920:d=5` plus a sine tone).
2. A small `build_test.py` imports the kit, loads the business theme, adds two captions (one with a `*highlight*`), one tag and one stack, and calls `write()`.
3. `npx --yes hyperframes@<pinned version> check`, then `render`. Pass = no errors, and a frame sheet at 1, 2.5 and 4 s shows the brand colours and fonts, nothing above 170 px.
4. Record the pass, the HyperFrames version and the date in the kit's `settings.md`. If it fails, captions fall back to FFmpeg + ASS and the gap is logged in `growth-log.md`.
