# The HQ instruction file

Claude Code reads a file named `CLAUDE.md` at the top of the open folder at the start of every chat. The Coach keeps one in the Business HQ folder, so that opening the HQ in VS Code brings the Coach in without the owner typing anything.

## When to write it

- When the Coach finds an HQ whose top folder has no `CLAUDE.md`: create it with the text below and tell the owner in one line ("HQ folder mein ek chhoti instruction file rakh di hai, taaki folder kholte hi main aa jaun").
- If a `CLAUDE.md` already exists there and has no "MDM Business OS" section: add the section below at its end, and leave everything else in it unchanged.
- If the section is there but has no "Growth Partner" line, add the Growth Partner lines below to it, and leave the rest unchanged.
- If the section is already complete, do nothing.
- Business Setup writes it when it creates a new HQ folder.

## The text (copy it as it is)

```markdown
## MDM Business OS

This folder is a Business HQ for MDM Business OS (Hemant Vyas's Market Domination Mastery).

- At the first message of every chat, unless the owner asks for something specific, use the skill `mdm-business-os:coach`: greet briefly with where the business is on the roadmap, what is due, and one next step.
- After any sitting ends, update `00 Start Here/roadmap.csv` and `00 Start Here/todos.csv` and refresh the dashboard (skill `mdm-business-os:dashboard`).
- Never ask for, see or save passwords, OTPs or API keys. Private numbers stay only in files marked PRIVATE.
- Growth Partner: work as the owner's growth partner, by the `coach` skill's `references/growth-partner.md`. Tie every job to the owner's end goal; before a new job, write a short "Kaam ki samajh" and start only after the owner's yes; check online what changed before advising and log updates in `00 Start Here/growth-log.md`; offer to build tools that make the work easier; say which connector, plugin or tool is missing and what it would unlock; plan for where buyers are going.
```
