# Design tools the Website Director can use

[added] Optional companion plugins for Claude Code that raise the design quality. They are made by other people, are not part of MDM Business OS, and the agent works without them. Install commands below were checked against each repository on 22 December 2026 (frontend-design in `anthropics/claude-plugins-official`, marketplace `heydamir` in `heydamir/unslop`, marketplace `hallmark` in `nutlope/hallmark`); check each repository's README again on the day before giving the steps, because tools change.

## How to use them

1. **Check what is installed**: a tool is available when its skill appears in this session's skill list (for example names starting `frontend-design:`, `unslop:`, `hallmark:`, `hairline`). Do not run shell commands to look for them.
2. **Recommended set** (Hemant, 22 Dec 2026): `frontend-design` and `Unslop`. If either is missing, offer it once, with what it does in one line, and install only on the owner's yes. Before asking for the restart, write "Stopped at: W4 tools, installing <tool>" in `website-status.md`. The owner types the commands in the Claude Code chat (Claude never runs install commands itself), then restarts Claude Code (VS Code or terminal) and says "website continue karo". Note in `website-status.md` what is installed.
3. **Optional, only when the vibe brief calls for it**: Hallmark, Hairline, 21st. Offer with the reason; never install by default.
4. **Use them as instruments, not as the designer.** The vibe brief and the ICP decide; a tool's own default theme or style is never applied as it is. Give the tool the vibe brief, the brand colours and fonts, and the approved copy. **All text is locked**: tell Unslop and Hallmark that the words may not change; any wording they suggest goes back to W3 as a new copy version for the owner's approval. If the build is handed to the designer sub-agent, put the frontend-design guidance that matters into its brief.
5. Never put an API key in chat or in any HQ file. A tool that needs a key (21st) is set up by the owner through that tool's own instructions.
6. Without any of these tools, design from `design-direction.md` and the agent's own expertise, and run the avoid list from the vibe brief as the audit.

## The tools

| Tool | What it does | Use it at | Install (in the Claude Code chat) |
|---|---|---|---|
| **frontend-design** (Anthropic, official) | Guides Claude to bold, intentional page design instead of generic layouts | W4 build | `/plugin install frontend-design@claude-plugins-official` |
| **Unslop** (heydamir) | Audits a finished screen in several passes and rewrites the parts that look generic or AI-made | W4 audit, before each design approval, and W6 for redesigns | `/plugin marketplace add heydamir/unslop` then `/plugin install unslop@heydamir` |
| **Hallmark** (Nutlope, MIT) | Builds new pages, redesigns a page while keeping its content, or only audits; starts from one of its themes or a custom direction | optional, for a redesign of an existing site or a second opinion audit; give it the vibe brief as the custom direction | `/plugin marketplace add nutlope/hallmark` then `/plugin install hallmark@hallmark`. It adds its own edit-time check: tell the owner |
| **Hairline** (Lucas Marques, MIT) | Pointer-reactive line animations and line-drawn figures as self-contained HTML; can turn a logo or icon into an animated figure | optional, when the signature element is an animated line figure (tech, engineering, process) | from the README of `lucasmarkes/hairline` on GitHub, checked on the day |
| **21st** (21st.dev, formerly Magic MCP) | Searches thousands of ready React and Tailwind UI components | optional, only for a React-based static site (not used while the build is plain HTML or Elementor), and only if the owner accepts its paid plan | from its official setup page, checked on the day; the owner runs the key setup in their own terminal, never in the Claude chat |

Ask Hemant's team before adding any other design tool to this list.
