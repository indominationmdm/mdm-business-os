#!/usr/bin/env python3
"""Build a 16:9 PowerPoint deck and a matching HTML preview from slides.json.

Usage:
    python3 build_deck.py <slides.json> <output.pptx>

Writes <output.pptx> and <output>-preview.html (same layout, for a screenshot
check in a browser) and prints warnings: text too long for its box, too many
items, missing images, missing speaker notes. The PowerPoint needs python-pptx
(python3 -m pip install --user python-pptx); the preview alone is written even
without it. Part of the A7 100 Cr Pitch agent (Hemant Vyas / VBC MDM).

slides.json:
{
  "meta": {
    "colors": {"primary": "#1F3A5F", "accent": "#E8A33D", "dark": "#111111", "light": "#FFFFFF"},
    "fonts": {"heading": "Montserrat", "body": "Open Sans"},
    "logo": "path/logo.png"                                    (optional)
  },
  "slides": [
    {"layout": "title",       "title": "...", "subtitle": "...", "notes": "..."},
    {"layout": "section",     "title": "...", "subtitle": "...", "notes": "..."},
    {"layout": "statement",   "title": "...", "notes": "..."},
    {"layout": "bullets",     "title": "...", "bullets": ["..."], "notes": "..."},
    {"layout": "two_col",     "title": "...", "left_head": "...", "left": ["..."], "right_head": "...", "right": ["..."], "notes": "..."},
    {"layout": "image",       "title": "...", "image": "path.jpg", "caption": "...", "notes": "..."},
    {"layout": "quote",       "quote": "...", "by": "...", "image": "optional photo", "notes": "..."},
    {"layout": "stack",       "title": "...", "items": [["Item", "Rs 5,000"], ["Bonus with no price"]], "total": "Rs 20,000", "total_label": "Total value", "notes": "..."},
    {"layout": "price",       "title": "...", "mrp": "Rs 25,000", "mrp_label": "MRP", "price": "Rs 15,000", "note": "...", "notes": "..."},
    {"layout": "cta",         "title": "...", "link": "https://...", "deadline": "...", "qr_image": "optional", "notes": "..."},
    {"layout": "placeholder", "title": "...", "text": "[ADD: ...]", "notes": "..."}
  ]
}
A line break inside a text is written as \n. Labels ("MRP", "Total value")
can be changed per slide (mrp_label, total_label) to the deck's language; an
empty label shows the value alone. "[ADD" outside a placeholder slide is
warned, because every missing item must be a marked box.
Image paths are relative to the slides.json folder unless absolute. Every
number on a slide is copied from the approved pitch; this script checks layout,
not facts.
"""
import html
import json
import os
import sys

SW, SH = 13.333, 7.5          # slide size in inches (16:9)
PX = 96                       # preview pixels per inch
M = 0.8                       # side margin
warnings = []


def hexrgb(h, default="222222"):
    h = (h or default).lstrip("#")
    return h if len(h) == 6 else default


def is_dark(h):
    h = hexrgb(h)
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return 0.299 * r + 0.587 * g + 0.114 * b < 140


def lines_needed(text, size_pt, width_in):
    """Rough line count: average character width is about half the font size."""
    chars_per_line = max(1, int(width_in * 72 / (size_pt * 0.52)))
    total = 0
    for para in str(text or "").split("\n"):
        lines, cur = 1, 0
        for w in para.split():
            if cur and cur + 1 + len(w) > chars_per_line:
                lines, cur = lines + 1, len(w)
            else:
                cur += (1 if cur else 0) + len(w)
        total += lines
    return total


def fit(n, what, text, size, min_size, w, h, line_h=1.2):
    """Largest size from `size` down to `min_size` at which text fits the box; warn if none does."""
    s = size
    while s >= min_size:
        if lines_needed(text, s, w) * s * line_h / 72 <= h:
            return s
        s -= 2
    warnings.append(f"Slide {n}: {what} does not fit even at {min_size} pt. Shorten it.")
    return min_size


class Slide:
    def __init__(self):
        self.items = []

    def rect(self, x, y, w, h, fill, line=None):
        self.items.append(("rect", x, y, w, h, fill, line))

    def text(self, x, y, w, h, t, size, color, font, bold=False, align="l", anchor="t"):
        self.items.append(("text", x, y, w, h, t, size, color, font, bold, align, anchor))

    def bullets(self, x, y, w, h, lines, size, color, font, mark):
        self.items.append(("bullets", x, y, w, h, lines, size, color, font, mark))

    def pic(self, x, y, w, h, path):
        self.items.append(("pic", x, y, w, h, path))


def layout(spec, base):
    meta = spec.get("meta", {})
    c = meta.get("colors", {})
    P, A = hexrgb(c.get("primary"), "1F3A5F"), hexrgb(c.get("accent"), "E8A33D")
    D, L = hexrgb(c.get("dark"), "111111"), hexrgb(c.get("light"), "FFFFFF")
    f = meta.get("fonts", {})
    HF, BF = f.get("heading", "Arial"), f.get("body", "Arial")
    onP = L if is_dark(P) else D

    def img(path):
        if not path:
            return None
        p = path if os.path.isabs(path) else os.path.join(base, path)
        if not os.path.exists(p):
            warnings.append(f"Image not found: {path}")
            return None
        return p

    logo = img(meta.get("logo"))
    slides = []
    for n, s in enumerate(spec.get("slides", []), start=1):
        lay = s.get("layout", "bullets")
        if lay != "placeholder" and "[ADD" in json.dumps({k: v for k, v in s.items() if k != "notes"}, ensure_ascii=False):
            warnings.append(f"Slide {n}: has [ADD ...] text but is not a placeholder slide; make it a placeholder slide (a marked box) or fill it.")
        sl = Slide()
        darkbg = lay in ("title", "section", "statement", "cta")
        sl.rect(0, 0, SW, SH, P if darkbg else L)
        fg = onP if darkbg else D
        t = s.get("title", "")
        if lay in ("title", "section"):
            sl.rect(M, 4.05, 1.6, 0.12, A)
            size = fit(n, "title", t, 60 if lay == "title" else 54, 36, SW - 2 * M, 2.4)
            sl.text(M, 1.5, SW - 2 * M, 2.4, t, size, fg, HF, True, anchor="b")
            sub = s.get("subtitle", "")
            sl.text(M, 4.4, SW - 2 * M, 2.0, sub, fit(n, "subtitle", sub, 30, 22, SW - 2 * M, 2.0), fg, BF)
        elif lay == "statement":
            sl.text(M, 1.0, SW - 2 * M, 5.5, t, fit(n, "statement", t, 60, 36, SW - 2 * M, 5.5), fg, HF, True, "c", "m")
        elif lay == "cta":
            sl.text(M, 0.5, SW - 2 * M, 1.4, t, fit(n, "title", t, 48, 32, SW - 2 * M, 1.4), fg, HF, True, "c", "m")
            q = 3.3
            qx = (SW - q) / 2
            sl.rect(qx, 2.05, q, q, L)
            p = img(s.get("qr_image"))
            if p:
                sl.pic(qx + 0.15, 2.2, q - 0.3, q - 0.3, p)
            else:
                sl.text(qx, 2.05, q, q, "QR yahan lagega", 24, D, BF, True, "c", "m")
            sl.text(M, 5.55, SW - 2 * M, 0.7, s.get("link", ""), fit(n, "link", s.get("link", ""), 26, 16, SW - 2 * M, 0.7), fg, BF, True, "c")
            dl = s.get("deadline", "")
            sl.text(M, 6.3, SW - 2 * M, 0.8, dl, fit(n, "deadline", dl, 24, 16, SW - 2 * M, 0.8), fg, BF, False, "c")
        else:
            sl.rect(0, 0, 0.25, SH, A)
            tw = SW - 2 * M - (1.6 if logo else 0)
            if t:
                sl.text(M, 0.45, tw, 1.3, t, fit(n, "title", t, 40, 28, tw, 1.3), P, HF, True, anchor="m")
            top, bw, bh = 2.0, SW - 2 * M, 5.0
            if lay == "bullets":
                items = s.get("bullets", [])
                if len(items) > 6:
                    warnings.append(f"Slide {n}: {len(items)} bullets; split into two slides (6 at most).")
                size = 32
                while size > 20 and sum(lines_needed(b, size, bw - 0.6) for b in items) * size * 1.2 / 72 + len(items) * 0.2 > bh:
                    size -= 2
                if sum(lines_needed(b, size, bw - 0.6) for b in items) * size * 1.2 / 72 + len(items) * 0.2 > bh:
                    warnings.append(f"Slide {n}: bullets do not fit; shorten or split.")
                sl.bullets(M, top, bw, bh, items, size, D, BF, A)
            elif lay == "placeholder":
                sl.rect(M, top, bw, 4.6, L, A)
                sl.text(M + 0.3, top + 0.3, bw - 0.6, 4.0, s.get("text", ""), fit(n, "placeholder", s.get("text", ""), 32, 20, bw - 0.6, 4.0), D, BF, True, "c", "m")
            elif lay == "two_col":
                cw = (bw - 0.5) / 2
                for i, side in enumerate(("left", "right")):
                    x = M + i * (cw + 0.5)
                    head = s.get(side + "_head", "")
                    sl.rect(x, top, cw, 0.9, P if i else D)
                    sl.text(x, top, cw, 0.9, head, fit(n, side + " heading", head, 28, 18, cw, 0.9), L, HF, True, "c", "m")
                    items = s.get(side, [])
                    size = 26
                    while size > 18 and sum(lines_needed(b, size, cw - 0.6) for b in items) * size * 1.2 / 72 + len(items) * 0.2 > 3.9:
                        size -= 2
                    if sum(lines_needed(b, size, cw - 0.6) for b in items) * size * 1.2 / 72 + len(items) * 0.2 > 3.9:
                        warnings.append(f"Slide {n}: {side} column does not fit; shorten.")
                    sl.bullets(x, top + 1.1, cw, 3.9, items, size, D, BF, A)
            elif lay == "image":
                p = img(s.get("image"))
                if p:
                    sl.pic(M, top, bw, 4.3, p)
                else:
                    sl.rect(M, top, bw, 4.3, P)
                    sl.text(M, top, bw, 4.3, "Photo yahan lagegi: " + (s.get("image") or ""), 24, onP, BF, False, "c", "m")
                cap = s.get("caption", "")
                sl.text(M, 6.45, bw, 0.8, cap, fit(n, "caption", cap, 22, 16, bw, 0.8), D, BF, False, "c")
            elif lay == "quote":
                q = "“" + s.get("quote", "") + "”"
                p = img(s.get("image"))
                x = M
                if p:
                    sl.pic(M, 1.9, 3.6, 4.4, p)
                    x = M + 4.0
                w = SW - x - M
                sl.text(x, 1.9, w, 3.6, q, fit(n, "quote", q, 34, 20, w, 3.6, 1.3), D, BF, False, anchor="m")
                by = s.get("by", "")
                sl.text(x, 5.7, w, 0.9, by, fit(n, "quote by", by, 22, 14, w, 0.9), P, HF, True)
            elif lay == "stack":
                items = s.get("items", [])
                if len(items) > 6:
                    warnings.append(f"Slide {n}: {len(items)} stack items; 6 at most per slide.")
                rowh = min(0.8, 3.9 / max(1, len(items)))
                y = top
                for item in items:
                    item = ([item] if isinstance(item, str) else list(item)) + ["", ""]
                    name, val = str(item[0]), str(item[1])
                    sl.rect(M, y, bw, rowh - 0.08, "F2F2F2")
                    sl.text(M + 0.2, y, bw - 3.4, rowh - 0.08, name, fit(n, "stack item", name, 24, 16, bw - 3.4, rowh - 0.08), D, BF, anchor="m")
                    if val:
                        sl.text(SW - M - 3.0, y, 2.8, rowh - 0.08, val, fit(n, "stack value", val, 24, 14, 2.8, rowh - 0.08), P, HF, True, "r", "m")
                    y += rowh
                if s.get("total"):
                    lab = s.get("total_label", "Total value")
                    tt = (lab + ": " if lab else "") + s["total"]
                    sl.rect(M, y + 0.15, bw, 0.85, A)
                    sl.text(M + 0.2, y + 0.15, bw - 0.4, 0.85, tt, fit(n, "stack total", tt, 28, 18, bw - 0.4, 0.85), D, HF, True, "r", "m")
            elif lay == "price":
                if s.get("mrp"):
                    lab = s.get("mrp_label", "MRP")
                    mt = (lab + " " if lab else "") + s["mrp"]
                    sl.text(M, top, bw, 0.9, mt, fit(n, "MRP line", mt, 32, 20, bw, 0.9), "888888", BF, False, "c", "m")
                pr = s.get("price", "")
                sl.text(M, top + 1.0, bw, 2.0, pr, fit(n, "price", pr, 80, 40, bw, 2.0, 1.15), P, HF, True, "c", "m")
                sl.text(M, top + 3.2, bw, 1.3, s.get("note", ""), fit(n, "price note", s.get("note", ""), 26, 18, bw, 1.3), D, BF, False, "c")
            if logo:
                sl.pic(SW - M - 1.4, 0.4, 1.4, 0.9, logo)
        if not s.get("notes"):
            warnings.append(f"Slide {n}: no speaker notes.")
        slides.append((sl, s.get("notes", ""), lay))
    return slides


def pic_size(path):
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size
    except Exception:
        return None


def fit_box(path, x, y, w, h):
    sz = pic_size(path)
    if not sz:
        return x, y, w, h
    iw, ih = sz
    k = min(w / iw, h / ih)
    pw, ph = iw * k, ih * k
    return x + (w - pw) / 2, y + (h - ph) / 2, pw, ph


def to_pptx(slides, out):
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
    from pptx.enum.shapes import MSO_SHAPE
    AL = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}
    AN = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}
    col = lambda h: RGBColor.from_string(h)
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(SW), Inches(SH)
    for sl, notes, _ in slides:
        s = prs.slides.add_slide(prs.slide_layouts[6])
        for it in sl.items:
            k = it[0]
            if k == "rect":
                _, x, y, w, h, fill, line = it
                r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
                r.fill.solid()
                r.fill.fore_color.rgb = col(fill)
                if line:
                    r.line.color.rgb = col(line)
                    r.line.width = Pt(3)
                else:
                    r.line.fill.background()
            elif k == "text":
                _, x, y, w, h, t, size, color, font, bold, al, an = it
                tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
                tf = tb.text_frame
                tf.word_wrap = True
                tf.vertical_anchor = AN[an]
                for i, para in enumerate(str(t or "").split("\n")):
                    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                    p.alignment = AL[al]
                    r = p.add_run()
                    r.text = para
                    r.font.size, r.font.bold, r.font.name = Pt(size), bold, font
                    r.font.color.rgb = col(color)
            elif k == "bullets":
                _, x, y, w, h, lines, size, color, font, mark = it
                tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
                tf = tb.text_frame
                tf.word_wrap = True
                for i, line in enumerate(lines):
                    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                    p.space_after = Pt(12)
                    r0 = p.add_run()
                    r0.text = "■  "
                    r0.font.size = Pt(int(size * 0.55))
                    r0.font.color.rgb = col(mark)
                    r = p.add_run()
                    r.text = str(line).replace("\n", " ")
                    r.font.size, r.font.name = Pt(size), font
                    r.font.color.rgb = col(color)
            elif k == "pic":
                _, x, y, w, h, path = it
                x, y, w, h = fit_box(path, x, y, w, h)
                s.shapes.add_picture(path, Inches(x), Inches(y), Inches(w), Inches(h))
        s.notes_slide.notes_text_frame.text = notes
    prs.save(out)


def to_html(slides, out, spec):
    e = html.escape
    f = spec.get("meta", {}).get("fonts", {})
    parts = []
    for n, (sl, notes, lay) in enumerate(slides, start=1):
        els = []
        for it in sl.items:
            k = it[0]
            if k == "rect":
                _, x, y, w, h, fill, line = it
                b = f"border:4px solid #{line};box-sizing:border-box;" if line else ""
                els.append(f"<div style='left:{x*PX}px;top:{y*PX}px;width:{w*PX}px;height:{h*PX}px;background:#{fill};{b}'></div>")
            elif k == "text":
                _, x, y, w, h, t, size, color, font, bold, al, an = it
                jc = {"t": "flex-start", "m": "center", "b": "flex-end"}[an]
                ta = {"l": "left", "c": "center", "r": "right"}[al]
                els.append(f"<div style='left:{x*PX}px;top:{y*PX}px;width:{w*PX}px;height:{h*PX}px;display:flex;flex-direction:column;"
                           f"justify-content:{jc};text-align:{ta};font:{'700' if bold else '400'} {size*PX/72:.1f}px/1.2 \"{font}\",Arial;color:#{color}'>"
                           f"<span style='white-space:pre-line'>{e(str(t or ''))}</span></div>")
            elif k == "bullets":
                _, x, y, w, h, lines, size, color, font, mark = it
                lis = "".join(f"<li style='margin-bottom:{12*PX/72:.0f}px'><span style='color:#{mark};font-size:{size*0.55*PX/72:.0f}px'>■&nbsp;&nbsp;</span>{e(l)}</li>" for l in lines)
                els.append(f"<ul style='left:{x*PX}px;top:{y*PX}px;width:{w*PX}px;height:{h*PX}px;list-style:none;margin:0;padding:0;"
                           f"font:400 {size*PX/72:.1f}px/1.2 \"{font}\",Arial;color:#{color}'>{lis}</ul>")
            elif k == "pic":
                _, x, y, w, h, path = it
                x, y, w, h = fit_box(path, x, y, w, h)
                els.append(f"<img src='file://{e(os.path.abspath(path))}' style='left:{x*PX}px;top:{y*PX}px;width:{w*PX}px;height:{h*PX}px'>")
        parts.append(f"<section>{''.join(els)}<b class=n>{n} · {e(lay)}</b></section><pre class=notes>{n}. {e(notes)}</pre>")
    css = (f"body{{margin:0;background:#ccc}}section{{position:relative;width:{SW*PX:.0f}px;height:{SH*PX:.0f}px;margin:16px auto 4px;overflow:hidden}}"
           f"section>*{{position:absolute}}.n{{right:8px;bottom:4px;font:12px Arial;color:#999;position:absolute}}"
           f".notes{{width:{SW*PX:.0f}px;margin:0 auto 16px;white-space:pre-wrap;font:13px Arial;color:#333}}")
    open(out, "w", encoding="utf-8").write(f"<!DOCTYPE html><html><head><meta charset='utf-8'><title>Deck preview</title><style>{css}</style></head><body>{''.join(parts)}</body></html>")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    spec_path, out = sys.argv[1], sys.argv[2]
    spec = json.load(open(spec_path, encoding="utf-8"))
    slides = layout(spec, os.path.dirname(os.path.abspath(spec_path)))
    preview = os.path.splitext(out)[0] + "-preview.html"
    to_html(slides, preview, spec)
    print("Preview:", preview)
    try:
        to_pptx(slides, out)
        print("PowerPoint:", out)
    except ImportError:
        print("PowerPoint NOT built: python-pptx is not installed. With the owner's yes run: python3 -m pip install --user python-pptx")
    for w in warnings:
        print("WARNING:", w)
    print("No warnings." if not warnings else f"{len(warnings)} warning(s).")
