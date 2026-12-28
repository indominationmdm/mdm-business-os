# Technical choices

State as of 2026-12-28. Prices, free limits and plan names change: check the official page on the day, write the date in SPEC.md, and never present a remembered price as checked.

A22 makes these decisions itself and tells the owner the effect in one line. The owner decides only what costs money, where the data lives if it matters to them, and business rules.

## 1. Pick the route (smallest that does the job)

| Situation | Route | Effect for the owner |
|---|---|---|
| A ready-made tool covers it | Set up that tool (`interview-and-spec.md` 3) | Fastest, no upkeep |
| One office, a few people, simple rows of data, no customer access | Google Sheets + Google Forms (or AppSheet), in the owner's Google account | Free or nearly free; data stays in the owner's Drive |
| Several users with their own data, a login, customers or staff on phones | Web app that works on phones (installable as an app, PWA) with a hosted database and login | One link works on Android, iPhone and laptop; no app store |
| Needs the phone's hardware deeply, works offline for long, or must be in the Play Store | Mobile app (React Native with Expo, or Flutter) | Costs more time and a Play Store account; only when the web app cannot do it |

## 2. Default stack for a web app (A22's choice unless a reason says otherwise)

| Part | Default | Why |
|---|---|---|
| Screens (frontend) | Next.js (React) with Tailwind, built mobile-first | Widely known, so any developer can take over later |
| Logic (backend) | Next.js server routes | One project, one deploy |
| Database and login | Supabase (PostgreSQL, built-in login, row level security) | Row level security makes "one user cannot see another's data" a database rule, not only a screen rule |
| Hosting | Vercel, or the owner's Hostinger plan if it runs Node.js apps (ask A15) | Test links for every change; free start |
| Code storage | A private GitHub repository in the owner's account | History, backup, handover |

Each of these needs an account in the owner's name, created by the owner (A22 guides; it never creates accounts, types passwords or solves CAPTCHAs). Free tiers usually cover a first version; the paid plan and its monthly cost go in SPEC.md before approval.

## 3. Data, login and privacy

- Write in SPEC.md what data is saved, where (named service and region), who can see it, how long it is kept, and how it is backed up.
- Login: mobile number with OTP for staff and customers when the business already uses phones, or Google login for an office team. SMS OTP costs money per message (a money decision for the owner); email or Google login is free.
- Every table that holds a user's data has row level security, tested with two test users.
- Collect the least personal data the job needs. India's Digital Personal Data Protection Act applies to customer data: say why data is collected, keep it safe, delete it on request. Health, money and children's data need extra care; check the current rules live and ask the owner.
- Secrets (API keys, database keys) live only in the host's secret settings, entered by the owner, or in a local `.env` file listed in `.gitignore`. Never in code, Git or chat.

## 4. Monthly cost

Estimate in SPEC.md from the official pricing pages, with the date: hosting, database, domain (A15), SMS or WhatsApp messages, email, any paid API. Show the cost at today's size and at the size the owner expects in a year. Prefer services where the owner can export their data.

## 5. Tools on the owner's computer (installed once, after a yes naming each)

Git, Node.js LTS, the GitHub CLI, and the services' command-line tools when needed (Vercel, Supabase). Claude asks before installing, says what each is for, and the owner answers any password or admin prompt.

## 6. Hand-offs

- Domain, DNS, business email, Hostinger: A15.
- Payment links, gateways, invoices: A16 (the app links to them; A22 never handles card or bank details).
- Leads and follow-ups: A13. WhatsApp messages and templates: A14.
- Screens in the brand's colours and fonts: the design system from A12.
