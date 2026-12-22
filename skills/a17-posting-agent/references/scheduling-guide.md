# Scheduling guide: the durable spine

Screens, menu names, limits and supported formats change often. Before each step, check the platform's own help page and write the date: official pages are "checked", blogs "reported". When a screen looks different from what is written here, stop, say so, and follow the platform's current help.

## 1. Access, set once (S0)

The owner logs in; Claude in Chrome works only in the owner's own browser session and stops at any login, OTP, two-factor or captcha screen.

| Platform | Where | What must be true (the owner checks on their screen) |
|---|---|---|
| Facebook Page and Instagram | Meta Business Suite (business.facebook.com), Planner or "Create post" | The Page is listed; the Instagram account is a professional (business or creator) account and linked to the Page; the owner has full control or a content role that can publish |
| LinkedIn Page and founder profile | LinkedIn's own post box, clock icon to schedule | For the Page, the owner is a super admin or content admin; for the founder profile, it is the founder's own login (Claude posts there only for the founder, after their own yes) |
| Google Business Profile | The profile in Google Search or Maps, "Add update" or "Posts" | The owner is owner or manager; whether "schedule" shows on this profile (it is rolling out, checked live); if not, posts are put up by the owner, or by Claude in a short sitting on the day, with the same approved text |

YouTube is not scheduled here: the owner uploads and schedules in YouTube Studio (A10), because video settings such as audience, copyright claims and monetisation need the owner's own decisions.

Time zone: India Standard Time in each tool; if a tool shows another zone, say it and convert.

## 2. Collecting the week (W)

For the coming week (the owner's chosen Monday to Sunday):
1. From each running channel agent, the rows of its `content-calendar.csv` dated this week, and its post files (`posts/`), with status approved by the owner.
2. The final design for each: the file A12 delivered (path from A12's `jobs-log.csv` or `06 Assets/Creatives/`), in the size the platform needs (feed, story, reel cover).
3. Event posts from A5's event folder; offer posts from A4 or the channel agent.
4. Anything without an approved text or a final design stays off the list and goes back to its agent ("Stopped at: waiting <agent> for <post>").

## 3. The last check (W, for every post)

- **Date still right**: the event, webinar, festival or offer is on the date the post says; nothing moved or cancelled (A5, A7, A4, `products.md`).
- **Price and offer**: exactly as `products.md` and the offer file say for that day; the same as on the ad, the page and WhatsApp.
- **Seats, deadlines, "last day"**: only if true on that day.
- **Design**: final file present, the right size, logo and brand as the design pack, text on the image matches the caption's facts.
- **Caption**: exactly the approved text; within the platform's length; first line works without "more"; hashtags as the channel agent chose; one call to action.
- **Link**: opens, and goes where the post says (website page, payment page, WhatsApp link); no tracking links with personal data.
- **People**: tags, collaborators, customer photos or reviews only with the permission the channel agent recorded.
- **Alt text** present for images.
- **Time**: as the channel agent chose; no two posts on the same account within a few hours unless planned.

Each item gets "ok" or the reason it failed, in the week's list.

## 4. Scheduling (S)

Only after the owner's yes for the week's list, one post at a time:

**Meta Business Suite (Facebook and Instagram)**
1. Open the Planner or "Create post"; choose the placements the list says (Facebook Page, Instagram feed, or both; Instagram story or reel where the list says).
2. Upload the design file from the HQ; check the crop for each placement.
3. Paste the approved caption; customise per placement only if the list has separate texts.
4. Add alt text, location and tags as approved.
5. Choose "Schedule", set the date and time from the list, confirm.
6. Open the Planner and check the post shows at that date and time on the right account.
Formats Meta cannot schedule today, or features that need the phone app (some music, stickers, collab invites), are checked live and go to the owner's "post khud karein" list.

**LinkedIn**
1. Open the Page (or the founder's profile) as the list says; start a post.
2. Paste the approved text; add the image or document file; alt text.
3. Clock icon, set date and time, schedule.
4. Open the scheduled posts view and check.
Formats LinkedIn cannot schedule (checked live; for example polls or some multi-item posts) go to the owner's list.

**Google Business Profile**
1. Open the profile; "Add update", "Add offer" or "Add event" as the list says.
2. Add the image, the approved text, the button and its link; for offers and events, the dates.
3. If scheduling is offered, set the date and time; if not, the post goes on the owner's "post khud karein" list for that day, or Claude posts it in a short sitting on that day with the same approved text.
4. Check it shows as scheduled or live.

After each post: a row in `schedule-log.csv`. At the end: the week's list updated with the status of each post, and a short message to the owner: how many scheduled, which are for the owner to post, and when.

## 5. Changing or cancelling (C)

- Search the week lists and `schedule-log.csv` for every post that mentions the changed date, event, offer or price.
- Show them; for each, the owner says change or delete.
- Change: the new text from the channel agent, a yes, then edit the scheduled post in the same tool and check it.
- Delete: say that a deleted scheduled post cannot be brought back; then delete only after the yes for that post.
- Log `changed` or `cancelled` with the date.

## 6. Problems (P)

- **Scheduled post did not go out**: check the tool's published and failed lists; common reasons are a lost connection between the Page and Instagram, a changed password or role, a file the platform rejected, or a policy flag. Tell the owner the reason the tool shows; re-schedule only with a yes.
- **Access lost**: the owner reconnects in the platform's own settings; Claude does not change roles or linked accounts.
- **Wrong post live**: the owner decides edit or delete; Claude does either only after a yes for it; the cause goes in `problems.md` so the last check catches it next time.
- **Restriction or removed post**: read the notice in the platform; no new scheduling on that account until it is resolved; the channel agent reviews the content against the platform's rules; any appeal is the owner's.
- **Screen changed**: stop, describe what is seen, check the platform's help page, continue only when the step is clear.
