# Judging: when is a creative good enough to spend money on

Before launch, "100 out of 100" means **every check below passes, with the visible element or the judge's words that prove it.** Nothing is averaged: one fail sends it back. After launch, the market decides (`testing-and-learning.md`).

"Blind panel" here means separate `ad-judge` calls that never see the writer's reasoning. They are the same AI model, not real people; tell the owner so, and recommend the real-customer check (part 5), which costs nothing.

## 1. The checklist (Hemant's order, agreed 2026-12-22)

### Inputs (checked by this agent, each with its source line)

**A. The customer's world, between the lines**
1. We can write what this customer says, thinks, sees and feels, the words they use for frustration and for dreams, and what they think late at night.
2. We know what they never say but live with: the hidden fear and the hidden desire.
3. These come from real sources (reviews, comments, chats, calls), not guesses (`customer-truth.md`).

**B. Emotion (the first decision)**
4. The main emotion and its family are named, with why it leads to the action wanted.
5. The emotion journey is clear: from the hook's emotion to belief or relief.

**D. The visual idea**
10. The way of showing the situation was chosen for this truth, not from a habit.

### On the creative (judges' words or the visible element required)

**B. Emotion**
6. The target-card judge names the planned emotion (or its family) as felt, clear or strong.

**C. Hook (1 to 2 seconds)**
7. It touches something already running in the customer's mind: a fear, a pain, a dream, a frustration, a real situation.
8. The thing that stops the scroll can be named (Role 1, question 1).
9. It works at thumbnail size (Role 2 on the thumbnail file).

**D. The visual idea**
11. A metaphor or analogy is understood without thinking (Role 2, question 3).
12. Not the same person or scene every time; the creatives in a set are truly different.
12a. **Video only**: worth watching even if it were not an ad; the target-card judge kept watching after second three, the turn landed, they would send it to someone, and they knew whose video it was by the end (`video-concepts.md`).

**E. Text overlay**
13. The amount of text is decided by the concept; zero is allowed.
14. A sub-headline, if any, makes them feel "this is about me" or "this can solve it".
15. The text adds to the image, does not repeat it, and is readable on a phone.

**F. Belief and urgency**
16. Something makes it believable, and it is true.
17. A real "why now" **if one exists** (a dated event, a festival or season cut-off, capacity the owner confirms for the whole run, the real cost of waiting). If none exists, "none for this room" with the reason passes, especially in a cold room. Never invented. Any date or capacity on the image has an end date in `test-plan.md`.

**G. Call to action**
18. No CTA on the image; the caption's first line, the headline and Meta's button point to the same next step.

**H. Clarity and difference**
19. Role 2's one line matches the intended message (decided by this agent: match or no match; no match fails).
20. Role 3 passed competitor swap, market sameness and past sameness.

**I. Rules and rights**
21. Meta policy met (Role 3, against the dated notes).
22. Rights and truth met: no film or celebrity material, no altered real product or person, no AI scene shown as real, no customer quote without permission.

**J. Finished creative**
23. Every on-image word exact (the owner reads them aloud from the final file and types "sahi hai"); crops right for each ratio; Meta's interface does not cover text or the focal point.
24. The final panel passed (part 4).

**Plus**: the room fits and the landing step keeps the image's promise; the language and script are the ICP's; a set uses at least two emotion families; the pre-mortem found no likely, fixable reason to fail.

## 2. Preparing the judges' inputs (blindness)

For each concept, this agent makes `runs/<…>/judge-inputs/<concept_id>/` and puts in it only what the role needs:
- **At screening (C2)**: `camera.md`, a description of only what a camera would record: objects, positions, colours, faces as visible features (eyes half closed, not "tired"), the setting as things (not "a trader's shop"), and the exact on-image words. No labels for people, no feelings, no time-of-day meaning, no audience words. Remove every adjective that names an emotion or an audience before sending.
- **At final judging (C4)**: the real files made with a shell command: `phone.png` (about 400 px wide) and `thumb.png` (about 150 px wide) for each ratio; carousel cards as `card1_phone.png` and so on; for video, frames at 0, 1, 2 and 3 seconds (`ffmpeg`, or a frame tool the owner has; say first if it costs credits). **No text description replaces a missing file**: no file, no C4.
- **For Role 1**: the customer card, the moment of scrolling, and five feed posts written fresh for this card from its "what they scroll past" and the accounts the ICP follows, one line each as content (never ads, never from the Ad Library notes), changed every run and saved in `ideas.md`. The brief says which card is the **target card** for this concept.
- **For Role 3**: the dated Ad Library notes, past concepts as `one_line_idea, format, status` only (no emotion, lens or truth card), the policy notes checked once per run by this agent (Meta's pages, with dates), and the proof lines allowed.
- Never: `creative.md`, reasoning, the planned emotion, other judges' answers.

## 3. Screening (C2, on written concepts)

Order, to save time:
1. **Role 2** on each concept's `camera.md`. Only those that pass go on.
2. **Role 1** for the target card (and the other cards for report only).
3. **Role 3**.
At most 6 concepts are screened per sitting; C2 may take two chats. A concept "survives screening"; it has not passed. The real pass is at C4 on the real file.

## 4. Final panel (C4, on the actual creative)

The same three roles on the real files. Then this agent fills the checklist one by one, quoting the judges and the visible element. Results in `final-check.md`:

```
<concept_id> · <format> · <ratio(s)> · <date>
Planned emotion: <x> → Felt (target card): <word, strength>
One-second line: "<judge's line>" → match: yes / no
Inputs 1–5, 10: <source lines>
On the creative 6–9, 11–23: PASS / FAIL with the element
Pre-mortem: <one line>
Verdict: READY FOR OWNER / BACK TO A12 (<reason>) / BACK TO C3 (<reason>)
Rework loop: <1 or 2>
```

At most **2 rework loops** per concept. After a second fail, drop it and take the next survivor from C2.

## 5. The real-customer check (recommended for every run)

The owner sends the image, without a caption, to 3 to 5 real customers or people like them and asks one question: "Isme aapko kya dikh raha hai?" The answers are pasted without names; if most do not match the intent, check 19 fails. Claude never sends these messages.
