# Judging: when is a creative good enough to spend money on

Before launch, "100 out of 100" means **every check below passes, judged by people who did not write it, with the visible element that proves each pass.** Nothing is averaged: one fail sends it back. After launch, the market decides (`testing-and-learning.md`).

## 1. The checklist (Hemant's order, agreed 2026-12-22)

**A. The customer's world, between the lines**
1. We can write what this customer says, thinks, sees and feels, the words they use for frustration and for dreams, and what they think at 1 or 2 at night.
2. We know what they never say but live with: the hidden fear and the hidden desire.
3. These come from real sources (reviews, comments, chats, calls), not guesses (`customer-truth.md`).

**B. Emotion (the first decision)**
4. The main emotion and its family are named, with why it leads to the action wanted.
5. The emotion journey is clear: from the hook's emotion to belief or relief.
6. Seeing the image, the emotion is actually felt (the customer judge names it, clear or strong), not just written.

**C. Hook (1 to 2 seconds)**
7. It touches something already running in the customer's mind: a fear, a pain, a dream, a frustration, a real situation.
8. The thing that stops the scroll can be named.
9. It works even at small thumbnail size.

**D. The visual idea**
10. The way of showing the situation was chosen for this truth (real moment, analogy, metaphor, one-frame story, example, contrast, dual coding, pop-culture analogy and so on).
11. A metaphor or analogy is understood without thinking.
12. Not the same person or scene every time; the creatives in a set are truly different.

**E. Text overlay**
13. The amount of text is decided by the concept; zero is allowed.
14. A sub-headline, if any, makes them feel "this is about me" or "this can solve it".
15. The text adds to the image, does not repeat it, and is readable on a phone.

**F. Belief and urgency**
16. Something makes it believable, and it is true.
17. There is a real "why now" (a real date, or the cost of waiting); no fake urgency.

**G. Call to action**
18. No CTA on the image; the caption's first line, the headline and Meta's button point to the same next step.

**H. Clarity and difference**
19. A fresh viewer, from the image alone, in 1 to 2 seconds, can say who it is for and what it is about.
20. It fails the competitor-swap test, differs from the category in the Meta Ad Library (dated), and from this business's past creatives.

**I. Rules and rights**
21. Meta policy is met (personal attributes, before-and-after, health, money and job claims, disturbing images, fake buttons), checked live.
22. No film or celebrity stills, faces, look-alikes, names or dialogues; the real product and person are not altered; AI scenes are not shown as real results.

**J. On the finished creative**
23. Spelling exact; crops right for each placement; Meta's interface does not cover the text.
24. The blind panel passed it (part 3).

**Plus**: the room fits (cold, warm or hot) and the landing step keeps the image's promise; the language and script are the ICP's; a set uses at least two emotion families; the pre-mortem found no likely, fixable reason to fail.

## 2. The concept panel (C2, on written concepts)

For each surviving idea, describe in plain words what the image would show (no rationale, no emotion label), and call the `ad-judge` sub-agent three times, separately:
- **Role 1, customer**, once per customer card (`customer-cards.md`), with a short description of the moment of scrolling and five neutral feed posts around it.
- **Role 2, one second**, on the plain description.
- **Role 3, media buyer**, with the dated Ad Library notes and the concept log rows.
A concept passes when every call returns PASS. Record each verdict and the reason in `ideas.md`.

## 3. The final panel (C4, on the actual creative)

The same three roles, now on the **rendered image file**, every carousel card file, or the video's first frame and first 3 seconds (a still or a short description from the shot footage). The judges never see `creative.md`'s reasoning, the emotion planned, or other judges' answers. Then this agent checks the 24 points one by one, quoting the judges' words and the visible element for each. Results in `final-check.md`:

```
<concept_id> · <format> · <date>
Planned emotion: <x> → Felt (customer judges): <words, strength>
One-second line: "<judge's line>" → matches intent: yes / no
Checks 1–24: PASS / FAIL with the element
Pre-mortem: <one line>
Verdict: READY FOR TEST / BACK TO A12 (<reason>) / BACK TO C3 (<reason>)
```

## 4. A real-customer check (optional, for bigger budgets)

The owner sends the image, without a caption, to 3 to 5 real customers or people like them and asks one question: "Isme aapko kya dikh raha hai?" Their answers are pasted without names; if they do not match the intent, it fails check 19. Claude never sends these messages.
