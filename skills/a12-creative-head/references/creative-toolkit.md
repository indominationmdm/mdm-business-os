# Creative toolkit: the expert skills and tools the Creative Head can call

[added] Companion plugins and tools made by other people. They are not part of MDM Business OS; the Creative Head works without them, but the result is better with them (Hemant, 22 Dec 2026: "expert logon ki banayi skills use karne se zyada achha result aata hai"). All repositories below are MIT licensed and were checked on GitHub on 22 December 2026 (stars at that date in brackets). Install commands change: check the repository's README on the day before giving the steps.

## How to use them

1. **Check what is installed**: a tool is available when its skills appear in this session's skill list (names containing `taste`, `emil`, `interfaces`, `visual-critique`, `critique-`, `ui-design`, `design-research`, `frontend-design`, `unslop`, and so on). Do not run shell commands to look for them.
2. **Core set** (Hemant, 22 Dec 2026): install these once, at C0, on the owner's yes. **On demand**: offer the others only when a job needs them, with the reason in one line.
3. **Installing**: the owner types the commands in the Claude Code chat (Claude never runs install commands itself). If `/plugin` is not recognised in the VS Code chat, the owner opens a terminal, types `claude`, runs the commands there, then restarts VS Code. Batch all installs into one restart. Before asking for the restart, write `Stopped at: <sitting>, job <id>, installing <tools>; resume at <step>` in `creative-status.md`. The owner restarts Claude Code and says "creative continue karo". On an urgent job, offer installs after delivery, not before. Note in `creative-status.md` what is installed and on which date.
4. **Instruments, not the designer.** The creative system (`creative-system.md`), the ICP and the brief decide; a tool's own default theme, palette or style is never applied as it is. Give each tool the brief, the brand colours, fonts and logo, and the locked copy. **All copy is locked**: any wording a tool suggests goes back to the agent that owns the copy (or to the owner) as a new version for approval.
5. Never put an API key in chat or in any HQ file. A tool that needs a key or a paid plan is set up by the owner through that tool's own page, after its cost is said.
6. A tool that runs scripts on the computer (said in the table) is named as such before the owner installs it.

## Core set (install at C0)

Marketplace and plugin names were read from each repository's `.claude-plugin/marketplace.json` and `plugin.json` on 22 December 2026. Installed skills show in the skill list as `<plugin>:<skill>`, for example `taste-skill:taste-skill`, `taste-skill:taste-copywriting`, `emil:animate`, `emil:review-animations`, `emil:learn-taste`, `interfaces:better-ui`, `interfaces:better-colors`, `interfaces:better-typography`, `interfaces:interface-review`, `visual-critique:critique-visual-hierarchy`, `visual-critique:critique-composition`, `visual-critique:critique-brand-consistency`, `ui-design:color-system`, `ui-design:typography-scale`, `ui-design:visual-hierarchy`, `design-research:empathy-map`, `design-research:jobs-to-be-done`. Taste Skill's sub-skills (brand-mark, image-direction, photographic, illustrate, print and the rest) are reached through `taste-skill:taste-skill`.

| Plugin | What it adds | Use it for | Install (in the Claude Code chat) |
|---|---|---|---|
| **Taste Skill** (Leonxlnx/taste-skill, 132k) | Art direction for original work: sub-skills for brand mark, type, image direction, photographic, illustrate, character, mascot, objects, print, space, data pictures, signal, workspace; plus `taste-copywriting`. Its web checks open a local browser and run its own scripts | the look of the brand system (C0), concepts (C1), image direction for Magnific prompts, print pieces, web sections | `/plugin marketplace add Leonxlnx/taste-skill` then `/plugin install taste-skill@taste-skill` |
| **Emil Kowalski** (emilkowalski/skills, 67k) | Motion and interface craft: animate, choreograph, improve or review animations, animation performance, gestures, Apple-style design, learn-taste, ui-research | any animated element on the website or an HTML reel; reviewing motion | `/plugin marketplace add emilkowalski/skills` then `/plugin install emil@emilkowalski` |
| **Interfaces** (jakubkrehel/skills, 14k) | Better colours, typography, layout, accessibility, motion, writing, UI; interface review; viewport audit (runs its own scripts) | website elements, landing sections, forms, buttons, any screen; the polish pass | `/plugin marketplace add jakubkrehel/skills` then `/plugin install interfaces@interfaces` |
| **Designer skills: visual-critique** (Owl-Listener/designer-skills, 3.8k) | Critique of hierarchy, composition, colour, typography, information density, affordance, brand consistency; a prioritised fix list | C3, every design before the owner sees it | `/plugin marketplace add Owl-Listener/designer-skills` then `/plugin install visual-critique@designer-skills` |
| **Designer skills: ui-design** | Colour system, typography scale, spacing, layout grid, visual hierarchy, illustration style, Gestalt laws, Von Restorff (make one thing stand out), readable measure | the creative system (C0), layout of every piece | `/plugin install ui-design@designer-skills` (after the marketplace line above) |
| **Designer skills: design-research** | Persona, empathy map, jobs to be done, journey map | turning the HQ's ICP into visual triggers at C0 and C1 (never replacing Module 3's ICP) | `/plugin install design-research@designer-skills` |

The website pair recommended by the A1 Website agent, **frontend-design** (`/plugin install frontend-design@claude-plugins-official`) and **Unslop** (`/plugin marketplace add heydamir/unslop` then `/plugin install unslop@heydamir`), are used the same way when the job is a website element.

## On demand (offer only when the job needs it)

| Tool | What it adds | When | Install |
|---|---|---|---|
| **Garden skills** (ConardLi/garden-skills, 17k) | `web-design-engineer`, `motion-showreel` (code-rendered motion videos), `figure-studio` (diagrams), `beautiful-article`, `web-video-presentation`. Its image skill needs an OpenAI key: not used (Magnific is the image tool) | a motion video or explainer from code, a diagram, a designed article | `/plugin marketplace add ConardLi/garden-skills` then `/plugin install <web-design-skills or motion-showreel-skills or figure-studio-skills>@garden-skills` |
| **Tastemaker** (codeswithroh/tastemaker, 0.7k) | Builds a taste profile from reference images the owner likes; runs Python scripts | an owner with strong likes and dislikes, or a brand with no visual history | `/plugin marketplace add codeswithroh/tastemaker` then `/plugin install tastemaker@codeswithroh` |
| **Elaya Design** (elayadesign/ai-design-skills, 18k) | `landing-page-design` (structure, conversion copy, visual system), `figma-designer` | a landing page outside the A1 website, or an owner who works in Figma | needs Node.js; the owner runs `npx skills add elayadesign/ai-design-skills --skill landing-page-design` in their terminal |
| **MengTo skills** (MengTo/Skills, 13k; 300+ skills, mostly 3D and games) | Useful parts: 15 illustration styles (bold pop, flat, ink sketch, isometric, grainy gouache, vintage emblem and more), `no-ai-design-slop` and `audit-ai-design-slop`, `html-reel`, `url-to-motion-design`, web-design effects | a set illustration style; an audit for the AI-made look; an HTML reel | no plugin: the owner downloads only the named skill folders from the GitHub page into their Claude skills folder (steps from the README, checked on the day). Never the whole collection |
| **Hallmark**, **Hairline**, **21st** | As in the A1 Website agent's `design-tools.md` | website jobs only | as there |

## Image, video and layout tools

| Tool | Use | Notes for the owner |
|---|---|---|
| **Magnific** (preferred for AI images and video; Hemant, 22 Dec 2026) | images (generate, edit, upscale, expand, relight, remove background, restyle, product campaigns and catalogs, mockups, print-ready files), video (generate, upscale), brand kits, editable designs | The owner connects the Magnific connector in Claude (Settings → Connectors, or their claude.ai connectors page) and signs in to their own Magnific account. It is paid by credits; some uses are free. Before each job: check the balance and the cost (Magnific's own start and cost tools), say it in rupees or credits, and get a yes. Its built-in guides ("shoot a product campaign", "make a collection catalog", "prepare for print", "brand kit", "designs") are read before such jobs |
| **Canva** (connector) | editable designs the owner's team can change later, brand templates, resizing to many sizes, exports | for pieces the team will edit every week; the owner's own Canva account |
| **HTML + Chrome** (built in, through the `designer` sub-agent) | exact layouts with the brand's fonts and real text, exported to PNG or PDF | free; best for text-heavy statics, carousels, thumbnails, print layouts |
| **Higgsfield**, **HeyGen** | other image and video tools | only if the owner already pays for them and asks |

## Which skill at which step (the plan C1 writes)

| Job | Plan | Make | Check |
|---|---|---|---|
| Brand creative system (C0) | design-research (persona, empathy map) on the HQ's ICP; taste-skill (art direction, type, image direction, brand mark if the logo is weak); ui-design (colour system, type scale, spacing) | `creative-system.md`; the final pack `design-system.md` and `brand-sample.html` by the designer (`claude-design-system.md`) | visual-critique (brand consistency) |
| Static ad, social post, story, WhatsApp creative | taste-skill image direction; ui-design visual hierarchy, Von Restorff | Magnific image or real photo, layout in HTML (designer) or Canva | visual-critique (hierarchy, composition, density), the 3-second test, the platform's policy |
| Carousel | taste-skill; ui-design layout grid, readable measure | HTML slides (designer) or Canva | visual-critique, slide-1 test |
| Thumbnail (YouTube) | taste-skill image direction | Magnific or real frame + HTML | visual-critique at phone size |
| Product photos, catalog, lifestyle scenes | taste-skill photographic, objects | Magnific product campaign or collection catalog from the owner's real product photo | product matches the real one |
| Illustration, icon set, mascot | taste-skill illustrate, character, mascot; ui-design illustration style; MengTo style skill on demand | Magnific or SVG by the designer | consistency across the set |
| Print (brochure, flyer, standee, visiting card, banner) | taste-skill print | HTML or Canva layout; Magnific prepare-for-print for large formats | bleed, safe area, resolution, colours |
| Website element (hero, section, icon, animation) | with the A1 Website agent's vibe brief: taste-skill, interfaces, frontend-design | designer or the A1 build | interfaces review, emil review-animations, Unslop |
| Motion graphic, animated post, short promo | emil animate or choreograph; garden motion-showreel or MengTo html-reel on demand | HTML animation recorded, or Magnific video | review-animations; the first 2 seconds |
| Deck or one-pager | A7's `deck-build.md` for pitch decks; taste-skill type | designer | visual-critique |
