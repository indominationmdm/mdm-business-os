# The design system pack and Claude Design

Read at C0 step 6 and whenever the pack changes. The pack lives in the HQ at `04 Brand Kit/design-system/`; its sections are in business-setup's `templates.md` ("04 Brand Kit/design-system/design-system.md"). It is final before the first design, so that every tool (Claude Design, Canva, Magnific, the designer sub-agent) starts from the same values.

## 1. Finalise the pack (C0 step 6)

1. Open `design-system.md`. Fill every section that says "decided by the Creative Head at C0" from the approved `creative-system.md`: corner radius, shadows, spacing, buttons, cards, form fields, icon style, slide layouts, grid and motion, do and don't.
2. Exact values only: hex codes, font names with weights, sizes in px or pt, radius in px. Words like "soft" or "premium" go in `creative-system.md`, not here.
3. Check the hard parts:
   - Every text colour on its background passes WCAG AA contrast (4.5:1 for body text, 3:1 for large text). Say which pairs fail and fix them.
   - Each font has a licence for business use and, if the brand writes in Hindi or a regional script, a font that supports it (for example Noto Sans Devanagari, Mukta, Hind, Tiro Devanagari). A Google Fonts name is enough; a bought font's files go in `fonts/`, and the owner checks whether its licence allows uploading it to a tool.
   - Logo files in `logos/`: an SVG or a transparent PNG of at least 1000 px, with light and dark versions. If only a JPG or a photo of the signboard exists, say so: the pack can be final with "logo: provisional, clean files missing", and a `missing-info.md` row. Never redraw or "clean up" the owner's logo without their yes; that is a separate logo job.
4. The designer sub-agent makes `brand-sample.html` in the same folder: one page that shows every value (swatches with codes, the type scale in English and the brand's script, logo on light and dark, both buttons, a card, a form field, one sample post at 1080 × 1350, one sample 16:9 slide). Sample text is neutral (headings like "Sample heading"); no claims, prices or customer names. Open it in Chrome and screenshot it for the owner.
5. Show the owner the sample page and a 5-line summary in their language. On their clear yes, set `Status: FINAL V1, approved by owner on <date>`. Silence is not a yes.
6. After the yes, `brand-kit.md` keeps only the choices in words and points to the pack; codes and sizes are never copied into other files.

## 2. Claude Design (optional, the owner's own account)

Claude Design turns uploaded brand files into a design system that Claude then applies to every new design and deck. Check the current steps and plans in Claude's help pages before guiding the owner; this was true on 22 Dec 2026:
- Design systems are a beta feature on paid Claude plans (Pro, Max, Team, Enterprise). **The Free plan cannot create one.** On Free, say so in one line and carry on: the pack is still used by every agent in Claude Code. Upgrading is the owner's decision; never push it.
- The design system is created in claude.ai, in the owner's own browser. Claude in Chrome cannot open claude.ai Settings, so the owner does these clicks; Claude tells them what to do, one step at a time.

Steps for the owner (say them one or two at a time, in their language):
1. Open claude.ai and go to **Settings → Capabilities → Design systems** (the name may change; if it is not there, search the help pages for "design system").
2. Start a new design system and name it after the business ("<Business> brand").
3. Upload from `04 Brand Kit/design-system/`: `design-system.md`, `brand-sample.html` (or its PDF or screenshot if HTML is not accepted), the logo files from `logos/`, and font files from `fonts/` only if their licence allows it. Google Fonts need only their names, which are in `design-system.md`.
4. Paste the short instruction Claude writes for this business, in English, for example: "Build this brand's design system from these files. Use only these colours, fonts and logo files, the radius, spacing and button styles in design-system.md, and the slide layouts in section 6. Do not add colours or fonts of your own."
5. Read back what Claude Design captured (colours, fonts, components) against the pack. Fix any difference there.
6. Test it: ask Claude Design for one Instagram post and one 16:9 title slide with neutral text. Compare with `brand-sample.html`. If something is off, correct it in the design system, not in each design.
7. Record in `design-system.md`: "Claude Design: made on <date> as '<name>', tested". In `creative-status.md`: the same line.

When the pack changes (a new version after CM or a rebrand), update the design system in Claude Design the same day and write the new date. An old design system in Claude Design is a second source of truth; never leave it out of step.

## 3. Using the pack in every job

- Before C1, check the pack's status. FINAL: design. DRAFT or provisional (short C0): designs are marked "provisional" and the pack is finalised before the next job.
- Every brief to a tool (Magnific prompt, Canva, Claude Design, the designer) names the pack's values, not adjectives.
- If the owner designs in Claude Design themselves, they pick this brand's design system first; designs made without it are checked at C3 like any other.
