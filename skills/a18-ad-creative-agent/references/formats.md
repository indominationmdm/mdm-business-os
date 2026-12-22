# Formats: image, carousel, video script

Sizes, safe zones, text limits and what Meta shows over a creative change. Check Meta's own pages live for each placement and write the date.

## 1. What every creative carries

- **The image** (or first frame, or first card): the stop, the emotion, the message.
- **On-image text (text overlay)**: decided by the concept, not by a word count (part 2).
- **Outside the image**: the primary text (caption), the headline under the image and Meta's button. These are written last and carry the details: the offer, the proof line, the next step in words. The caption's first line agrees with the image; the headline and button agree with the destination.
- **No CTA on the image.** Meta's button ("Learn more", "Send WhatsApp message", "Sign up") does that. The button's language follows the viewer's Meta settings, so it may differ from the creative's language; that is expected.
- **Language and script**: the ICP's real reading language (Hindi in Devanagari, Hinglish in Roman, English, or a regional language), from the truth cards, the same across the image, caption and landing page. **Indian-script words are typeset by A12 with the pack's script font**, never drawn by an image model, and checked letter by letter.
- **Ratios**: name the primary ratio (usually 4:5 for feed) and how the scene recomposes for 9:16 (Stories and Reels): where the focal point and the words move so they stay clear of the top and bottom interface (roughly the bottom third and a band at the top; current safe zones checked live).

## 2. Deciding the on-image text

Ask in order:
1. Does the image alone, at phone size, say what it is about and who it is for? Then **no text** may be best.
2. If not, what is the fewest words that close the gap? A hook line that names the moment or the thought in the customer's words (rewritten as their thought, never shown as a real quote).
3. Is there a **belief gap** ("can this really help me?")? Then a sub-headline that makes them feel understood or shows why this can work.
4. Is there a **real reason to act now** (a real date, seats the owner confirms for the whole run, a season, or the cost of waiting)? It may sit on the image only if it is true and short, with its end date in `test-plan.md`.
Every word must add to the image, not repeat it. If the words needed do not fit readably, simplify the idea or make it a carousel; never shrink text.

## 3. Image ads

Write in `creative.md`:
- the one-line idea, the emotion journey and the target customer card;
- the scene: subject, action, setting, time of day, objects, expression, camera distance and angle, light, the one focal point, what the eye sees first and second;
- the on-image text, word for word, with where it sits and why it is needed (or "no text" and why);
- the ratios, and the 9:16 recomposition;
- real photo, owner shoot or generated scene (A12 decides how to make it; real product and owner's face always real);
- the caption (first line first), headline, button;
- the draft ad name `<room>_<angle>_<format>_draft`;
- the room, and what the landing step must say to keep the promise.

## 4. Carousels

- **Card 1 works alone** as an image ad: it is all most people see.
- Each next card earns the swipe: a story told in steps, reasons revealed one by one, a list of mistakes, a myth broken, a process shown. Choose the flow from the idea, not a pattern. A before-and-after path is never used for body, health, weight, skin or money results (Meta policy and the honesty rules).
- One idea per card; the last card ties back to card 1 and points to the button's action in words, not as a drawn button.
- Write every card: visual, on-card text, the card's headline (shown under it in the feed), and the job of the card.

## 5. Video ad scripts

- **The first frame is the first real frame** of the video, not a separate cover: it must stop the scroll before any motion (Role 2 judges it).
- **The first 3 seconds, sound off**: what happens on screen and the on-screen text; the emotion must land here. No logo intro, no greeting.
- Then the beats, each with: what is seen, on-screen text, the spoken line in the customer's language, the shot (close, wide, hands, face), and seconds. Spoken Hindi or Hinglish runs at about 2 to 2.5 words a second, so count the words against the seconds. Usually 15 to 45 seconds; length follows the idea.
- **A shy owner**: the owner's voice-over on cutaways (hands, product, place, customers who consented) instead of speaking to camera.
- The turn (relief or belief) and the proof as shown, not claimed.
- The end: the action in words, matching Meta's button.
- **Music**: only from Meta's Sound Collection or a licence the owner holds; no film songs.
- The **shoot plan**: who, where, props, phone settings (vertical 9:16, light from a window, clean sound), or the brief for a generated clip (A12 decides the tool). The owner's face and voice follow the faces-and-voices rule in the skill.
- Captions for every spoken line (most watch muted).
- **Editing**: A12 cuts the owner's footage (`piece: edit (owner footage)`), burns in the captions, exports each ratio and saves frames at 0, 1, 2 and 3 seconds for judging; or names a free phone editor and writes the cut list.

## 6. The A12 brief

**One brief for the whole test set**: `07 Projects/A12 Creative/briefs/<YYYY-MM-DD>_A18_<run-slug>.md`, with A12's fields: `from: A18` and the run folder; numbered pieces (`piece 1 … piece n`), each with its `concept_id`, draft ad name, format, ratios and placements checked live; `stage, segment, job of each piece`; `copy:` the locked on-image text with its approval line (or "no text"); `CTA: none on image; Meta button = <button>`; the scene, focal point and reading order from `creative.md`; `proof allowed`; `rules` (policy points, rights, real product and face untouched, Indian scripts typeset); `variants: at most 2 executions per piece`; and the lines: **"The concept and words are locked: plan execution only, add no words. Deliver candidates; A18 judges the actual files blind before the owner approves."** Set `Stopped at: waiting A12 job <id>`.

## 7. Hand-off to A2: Meta's automatic changes

Meta can change a creative after upload (creative enhancements such as added text, music, brightness or expanded images; automatic card order in carousels). These would change what the judges passed. In the hand-off note to A2, list the enhancements and carousel auto-order to switch off, with the names checked live on Meta's pages and the date. With Advantage+ placements, every ratio that may be shown is judged, not only the primary one.
