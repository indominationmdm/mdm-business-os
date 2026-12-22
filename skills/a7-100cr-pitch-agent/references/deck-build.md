# Building the pitch deck

How sitting S8 builds the deck from the approved slide plan. This replaces the earlier deck-builder file.

## What gets made

1. **`deck/<event> V<n>.html`**: one self-contained HTML file, one 16:9 slide per section (1280 × 720 px each, stacked, with a page break between slides for printing), written fresh for this business. Brand colours, fonts and logo from `brand-kit.md` (white and black as neutrals; with no brand kit, a clean neutral style, marked provisional). Images are copied into `deck/images/` from `06 Assets` and linked with relative paths. Speaker notes go in `deck/speaker-notes.md`, one section per slide number, with the script lines for that slide.
2. **`deck/<event> V<n>.pdf`**: printed from the HTML with Chrome (headless Chrome's print-to-PDF if available; otherwise the owner opens the HTML in Chrome, Print, Save as PDF, landscape, no margins, background graphics on).
3. **PowerPoint, only if asked**: if a PowerPoint (pptx) skill or tool is available in the owner's Claude, use it to build `deck/<event> V<n>.pptx` from the same slides and notes. Otherwise the owner imports the PDF into PowerPoint, Keynote, Google Slides or Canva (each can open or import a PDF), or presents from the PDF. Never install software for this without the owner's yes.

## Slide layouts

Use these layouts; each slide in `slide-plan.md` names one.

| Layout | Holds |
|---|---|
| title | title, subtitle |
| section | title, subtitle |
| statement | one big line |
| bullets | title, at most 6 bullets |
| two columns | title, a heading and items on each side (before / after, mistake / solution) |
| image | title, one image, caption |
| quote | the testimonial word for word, who said it, optional photo |
| stack | title, at most 6 items with their real prices (a bonus with no price shows no price), the total and its label |
| price | title, MRP with its label, the event price, one note |
| call to action | title, the exact link, the deadline (only if true), the marked QR box |
| placeholder | title and a marked box `[ADD: ...]` for a resource still missing |

Labels ("MRP", "Total value") are written in the deck's language.

## Checks before showing the owner

Open the HTML and take a screenshot of every slide (headless Chrome if available; otherwise ask the owner to open it and send screenshots). Fix every one of these:
- Text that does not fit its box at a readable size (headings 28 pt or more, body 18 pt or more on a 16:9 slide): shorten or split the slide.
- More than 6 bullets or 6 stack items on one slide: split it.
- A missing image: fix the path or use the placeholder layout.
- `[ADD` text on a slide that is not a placeholder: make it a placeholder slide (a marked box) or fill it.
- A slide with no speaker notes.
- Nothing cut off or overlapping; approved text unchanged; every price, term and the link exact (copied from the approved pitch, never retyped from memory).

Fonts: if the brand fonts are Google Fonts, the HTML loads them; otherwise name the fallback and tell the owner.
