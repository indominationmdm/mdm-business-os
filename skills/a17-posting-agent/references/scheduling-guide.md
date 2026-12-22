# Scheduling guide: the durable spine

Screens, menu names, limits and supported formats change often. Before each step, check the platform's own help page and write the value and date in "to verify": official pages are "checked", blogs "reported". When a screen looks different from what is written here, stop, say so, and follow the platform's current help.

## 1. Access, set once (S0)

The person whose login is recorded signs in; Claude in Chrome works only in that browser session and stops at any login, OTP, two-factor, "confirm it's you", "was this you", device-check or captcha screen, and when a session expires. Chrome holds one login per platform at a time: Claude never switches people; a profile that is not signed in goes to that person's posting sheet.

| Platform | Where | What must be true (checked on their own screen) |
|---|---|---|
| Facebook Page and Instagram | Meta Business Suite (business.facebook.com), Planner or "Create post" | The Page is listed; the Instagram account is professional (business or creator) and linked to the Page; the login has a role that can publish. A personal Instagram account: the owner switches it in the app (A3's set-up); until then, the owner's sheet |
| LinkedIn Page and founder profile | LinkedIn's post box, clock icon to schedule | For the Page, the login is a super admin or content admin; the founder profile only in the founder's own login, after the founder's own yes |
| Google Business Profile | The profile in Google Search or Maps, "Add update" or "Posts" | The login is owner or manager; whether "schedule" shows on this profile (checked live); if not, G on the day or the owner's sheet |

YouTube is not scheduled here: the owner uploads and schedules in YouTube Studio (A10).

**Time zone**: the schedulers use the computer's clock and time zone. Check the computer is set to India Standard Time and that the scheduler shows IST times; write every time as "HH:MM IST".

## 2. Collecting the week (W)

For the coming Monday to Sunday:
1. Posts only from A3, A6 and A11 `posts/` with an approved text: use the text under the latest "Approved: copy V<n>" line. A newer version without approval means the post is not ready.
2. The design only from the post file's "Design:" line (A12 writes it), with "Approved: design <id> V<n>"; the highest approved version. Never pick a file from a folder by name.
3. Reels: the final video in the post's folder or `06 Assets/Videos/<post_id>/final.mp4`, copied there by the owner or A12. Stories: one approved file per frame; stories with stickers (poll, question, countdown) go to the owner's sheet.
4. A5, A4, A7 and Module 7 are read for facts only; Module 7 rows marked `moved to …` are ignored.
5. Anything not ready stays off the list and goes back to its agent ("Stopped at: waiting <agent> for <post_id>").

## 3. The last check (W, for every post)

- **Date still right**: the event, webinar, festival or offer is on the date the post says; nothing moved or cancelled (A5, A7, A4, `products.md`).
- **Price and offer**: exactly as `products.md` and the offer file say for that day.
- **Seats, deadlines, "last day"**: only if true on that day.
- **Design**: the approved file present, the right size for each placement, on-image facts match the caption.
- **Caption**: exactly the approved text; within the platform's length; hashtags as the channel agent chose.
- **Link**: opens and goes where the post says; no tracking links with personal data.
- **People and rules**: the `checker` sub-agent (claims, proof and permission, regulated professions, private data) for every post approved more than 7 days ago or edited since; any person or client named, tagged, shown or quoted needs permission in `proof.md`.
- **Alt text** where the platform has the field (Google posts have none).
- **Time**: as the channel agent chose, in IST; not already past by the scheduling day; no two posts on the same account within a few hours unless planned.

Each item gets "ok" or the reason it failed, in the week's list.

## 4. Scheduling (S)

Only after the yes for the week's list, one post at a time, with "Stopped at: S, next post <post_id>" written first. On a resume, open each tool's scheduled list and match it with the list before anything else.

**Meta Business Suite (Facebook and Instagram)**
1. Open the Planner or "Create post"; choose exactly the placements the list says. Switch off every other placement or sharing switch (for example sharing a reel to Facebook, a Facebook story, WhatsApp status or other linked apps) unless it is on the list.
2. Upload the file from the HQ; check the crop for each placement.
3. Paste the approved caption; customise per placement only if the list has separate texts.
4. Add alt text, location and tags as approved.
5. Choose "Schedule", set the date and time from the list (IST), confirm. If the time is past or inside the tool's minimum lead time, stop and ask for a new yes.
6. Open the scheduled post's preview: account, placements, date, time, caption letter by letter (Hindi text, emoji, line breaks, hashtags), image, alt text, link. Any mismatch: fix or delete it at once and tell the owner.

**LinkedIn**
1. Open the Page (or the founder's profile, only in the founder's login) as the list says; start a post.
2. Paste the approved text; add the image or document file; alt text.
3. Clock icon, set date and time (IST), schedule.
4. Open the scheduled posts view and compare as in Meta step 6.
Formats LinkedIn cannot schedule (checked live) go to the owner's sheet.

**Google Business Profile**
1. Open the profile; "Add update", "Add offer" or "Add event" as the list says.
2. Add the image, the approved text, the button and its link; for offers and events, the dates.
3. If scheduling is offered, set the date and time; if not, G on the day (with the last check again) or the owner's sheet.
4. Check it shows as scheduled or live, and compare the text.

After each post: a row in `schedule-log.csv`. At the end: the week's list updated with each status, and a short message: how many scheduled, which are on the owner's sheet, and when.

## 5. The owner's posting sheet (no Chrome, or items Claude cannot schedule)

`weeks/<Monday's date>-owner-sheet.md`: per post, the day and time (IST), the platform and account, the file path, the caption ready to copy, alt text, tags and link, and simple steps for the Meta Business Suite phone app (or LinkedIn, Google) checked live. A row in `todos.csv` for each date. At R, the owner's "ho gaya" marks `owner posted`.

## 6. Changing or cancelling (C)

- Open the tool's scheduled and published lists first; then search the week lists and `schedule-log.csv` for every post that mentions the changed date, event, offer or price.
- Show them; for each, the owner says change or delete.
- Change: the new text from the channel agent, a yes, then edit the scheduled post in the same tool and compare it again.
- Delete a scheduled post: say it cannot be brought back; delete only after the yes for that post.
- Already live: deleting it also removes its likes and comments; a separate yes after that warning.
- Log `changed` or `cancelled`; the channel agent's row becomes `dropped` or the new version, with the date.

## 7. Problems (P)

- **Scheduled post did not go out**: check the tool's published and failed lists; common reasons are a lost link between the Page and Instagram, a changed password or role, a rejected file, or a policy flag. Tell the owner the reason the tool shows; re-schedule only with a yes.
- **Access lost**: the owner reconnects in the platform's own settings; Claude does not change roles or linked accounts.
- **Wrong post live**: the owner decides edit or delete; Claude does either only after a yes for it; the cause goes in `problems.md` so the last check catches it next time.
- **Restriction or removed post**: read the notice in the platform; no new scheduling on that account until it is resolved; the channel agent reviews the content; any appeal is the owner's.
- **Screen changed**: stop, describe what is seen, check the platform's help page, continue only when the step is clear.
