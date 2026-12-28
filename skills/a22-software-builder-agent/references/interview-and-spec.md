# Interview, ready-made check and SPEC.md

Good software starts from clear thinking and planning, not from code. The order is a loop, not a straight line: problem → SPEC (PRD) → user flow → prototype → technical plan → MVP → testing → launch and improvement. Build small, check, improve, repeat.

## 1. The interview (step 1)

One question per message, in the owner's language. Write the answers in `interview.md` in the owner's words.

1. Aaj yeh kaam kaise hota hai? (kaagaz, register, Excel, WhatsApp, dimaag mein)
2. Kaun karta hai, aur kitne log? (owner, staff, customers; how comfortable each is with a phone)
3. Kahan gadbad hoti hai? Ek haal ka example. (what was missed, lost, late, wrong)
4. Isse kitna nuksaan hota hai? (time a week, money, customers; rough is fine)
5. Kaam poora hone par kya badlega? (the result the owner wants, not the app)
6. Kaunsa device? (Android phone, laptop, both; internet at the place of work)
7. Data kaun dekhega aur kaun badlega? (owner sees all, staff only theirs, customers only their own)
8. Koi aur tool already chal raha hai? (accounting app, Google Sheets, CRM, WhatsApp Business)
9. Budget: banane ke baad har mahine kitna kharch theek hai? (and the deadline)

Move on when the problem is clear and real. When the software is for staff or customers, ask 2 or 3 of them how they do it today (the owner sends the questions; never message them directly). If the problem turns out not to be real, say so; not building is a good result.

## 2. Thinking models (A22 uses them silently, and writes the result into SPEC.md)

| Model | Question to ask |
|---|---|
| First principles | Is this really needed, or a copy of what others have? |
| Jobs to be done | Which job does the user want finished? (The user wants the result, not an app.) |
| Working backwards | When the job is done, what changes for the user? |
| 80/20 | Without which 2 or 3 features is the app useless? |
| Systems thinking | Input → process → output; where else will a change here be felt? |
| Inversion | For which reasons could this app fail? (Staff will not use it, wrong data, slow phone, no internet.) |

## 3. Ready-made check (step 2)

Before custom software, look for something that already does the job well enough:
- tools the business already pays for (accounting app, CRM, WhatsApp Business, Google Workspace);
- free or cheap apps made for this job in India (billing, udhaar, attendance, appointment booking);
- Google Sheets with Google Forms (or AppSheet) for one office and simple data.

Tell the owner in a few lines: the tool, what it does and does not do for this problem, its monthly cost (checked that day, with the date), and the recommendation. If a ready-made tool is enough, help set it up and stop; build only what it cannot do.

## 4. SPEC.md (step 3)

SPEC.md is the written plan of the whole project. Someone else should read it and understand exactly what the owner wants. Template:

```markdown
# SPEC: <app name> (<app-id>)
Status: DRAFT | Approved: spec <app-id> <date>

## Goal
<one sentence: who, what job, what changes>

## Users
| Who | How many | Device | What they can see and do |

## Success measure
<a number to check after a month, e.g. "12 of 15 staff use it daily">

## Features (2 or 3)
### F1 <name>
- What it does: <plain words>
- Done when: <checks anyone can test, e.g. "an entry saves and the balance shows correctly within 2 seconds">

## Not in this version
<what will not be built, e.g. online payment, stock management>

## Screens and flow
<first screen to the last step of the main job>

## Data
<what is saved, where it lives (named service), who can see it, how long it is kept, backup>

## Platform and login
<mobile web app / Android / laptop; login method, e.g. mobile number and OTP>

## Monthly cost (estimated, checked <date>)
| Service | Plan | Cost a month | Whose account |

## Open questions
[ASK OWNER] ...
```

Write clearly, because whatever is not written gets filled by guess:

| Vague | Clear |
|---|---|
| "Achha dashboard bana do" | The dashboard shows today's sales, pending payments and a chart of the last 7 days |
| "Login achha ho" | Login with mobile number and OTP; a wrong OTP shows a clear message |

Also ask the owner for 2 or 3 apps they like, and what they like in each.

**Example (made up):** an udhaar app for a kirana shop. Users: small grocery shop owners. Problem: credit is written in a notebook and the account gets missed. Success: 12 of 20 shopkeepers still use it daily after a month. Features: add a customer, write credit and payment, see the balance. Not built: online payment, stock. Done: the right balance shows as soon as an entry is saved. Platform: Android mobile.

## 5. Common mistakes

- building before talking to the users;
- putting every feature in the first version;
- choosing the technology first and understanding the problem later;
- leaving security for the end;
- testing for the first time after the whole app is built.
