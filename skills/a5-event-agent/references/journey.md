<!-- Source: Hemant Vyas / VBC, "event-planning-journey" skill (file event-planning-journey.skill, 19 December 2026, in "Event Planning/Skill/"), SKILL.md body copied as written below the adapter note. It turns his "Event planning journey" Claude artifact into a conversation; the artifact (version of about 11 Dec 2026) was compared with it, and what the artifact has that this text lacks is in lead-times.md. -->

# How this text is used inside the agent

- **Step 1 (the journey questions) is sitting V0 and V1**, but most answers already sit in the Business HQ (business, product, ICP, pains, where they are found, regulated or not, the offer). Ask only what the HQ does not answer; confirm the rest in one line.
- **Step 2 (decision rules)** is followed as written: type, whose room, online or offline, fee, pitch style, offer fields, the run-of-show adjustment, the log maths, the value maths and the lead-time warning. The lead time "L" comes from `lead-times.md`.
- **Step 3 (the plan, 10 sections)** is the agent's final document `event-plan.md` (and its printable HTML). The agent builds it section by section across sittings, then assembles it.
- "Never invent facts", the compliance notes and the three mistakes by type apply to every plan.
- The value maths uses the business's own profit per sale. That figure and everything computed from it go only into `event-numbers-PRIVATE.md`; the plan says "see event-numbers-PRIVATE.md" (see SKILL.md).
- **Pitch override (Hemant, 19 Dec 2026):** a hard pitch only in educational (Sikhao) events that break a belief, educate and then sell. Where this text suggests hard for another type (summit, launch, preview, dealer meet, scheme launch, conference, franchise, "turant sale" outside Sikhao), use soft instead; where it says none, it stays none, except Saraho. **Saraho override (Hemant, 19 Dec 2026):** celebration and customer-recognition events get a soft pitch, not none: upsell (bulk order, premium range), cross-sell (a new product line), and for dealers and distributors a quantity purchase scheme (QPS) launched there. In rule 2 below, "Saraho" therefore reads as soft; the "None" texts apply only to closed Meet, partner trip and "sirf rishta".
- The style rule "No em-dashes" applies to everything the agent writes for this event.

---


# Event Planning Journey

This skill turns VBC's "Event planning journey" tool into a guided conversation. It asks short questions one at a time, then writes a complete plan that the participant can copy, print and run.

The five event types and their magnets come from Hemant Vyas's MDM class: Sikhao (Teach, Knowledge), Dikhao (Show, Experience), Milao (Meet, People), Saraho (Celebrate, Recognition), Jodo (Partner, Reward). The webinar and seminar flows use Hemant Vyas's 100 Crore Sales Pitch framework. The other run-of-show templates, the pitch-style rules and the value maths are VBC working rules built from common practice; say so if asked.

## How to talk

- Reply in the participant's language. Default Hinglish in Roman script. Simple words, short sentences.
- No em-dashes. Use commas, colons or full stops.
- Ask one question at a time, with lettered options where possible. If the participant has already answered something in the chat or a project document (business document, ICP), do not ask it again.
- Never invent facts: no made-up results, testimonials, speaker names, venue names or prices. Leave a clear placeholder like [venue ka naam] instead.

## Reference files

Read these when you reach the step that needs them:
- `references/formats.md`: all 47 formats with type, duration, size, pitch and which template they use.
- `references/run-of-show.md`: 25 templates (Pehle, Event minute by minute, Baad, Dhyan rakhein).
- `references/invites-and-messages.md`: countdown, invite channels with dates, message templates, welcome kit, collaterals, gifts, team, venue, checklist.

## Step 1: The journey (ask in this order)

1. **Business**: business ka naam, is event se kya bechna hai (ek product ya service), shehar, uski lagbhag keemat (optional).
2. **Ideal customer**: woh kaun hai, uski sabse badi problem (uski zubaan mein), woh kya chahta hai, woh pehle se kahan milta hai (optional).
3. **Room mein kaun baithega**: A) Naye log, B) Mere purane customer, C) Jo mere liye bechte ya recommend karte hain (dealer, retailer, karigar, contractor, architect, agent).
4. Only for A: **Buyer kitna bada hai**: mujhse bahut bada / lagbhag mere jaisa / chhote aur bahut saare.
5. Only for A: **Woh kis cheez ke liye aayega**:
   - Bada buyer: apne jaison aur experts se milna (Meet) / capability apni aankhon se dekhna (Show) / bade naamon ko sunna (Meet, Leaders Summit).
   - Baaki: samajhna, soch badalni hai (Teach) / khud dekhna, chakhna, try karna (Show) / bade naamon ko sunna (Meet, Leaders Summit).
6. **Format**: show the formats of that type from `formats.md` as options. For "capability dekhna" put client tech day, factory visit, demo and stall first. For "bade naam" put Leaders Summit first.
7. **Niyam**: doctor, dentist, clinic / insurance, mutual fund, wealth / CA, lawyer, pharma ya koi professional body / koi khaas niyam nahi.
8. **Fayda kaise milega**: turant sale / baad mein sale (lambi process) / recommendation aur referral / abhi sirf rishta aur brand.
9. **Pitch style**: koi pitch nahi / soft / hard. Show your suggestion first, marked "(sujhav)", using the rules in Step 2. If a style is not allowed, say why.
10. **Offer**: ask the fields for the chosen style (Step 2).
11. **Pehli baar?** haan / pehle kar chuka hoon.
12. **Date, start time, venue** (venue optional). Suggest the start time from the format's usual slot: seminar 11:00, webinar 19:00, dinner 19:30, breakfast 08:30, celebrate 18:30, partner 10:00, camp 09:30, stall 10:00.
13. **Hisaab**: ek sale ka munafa (referral ho to ek referred sale ka munafa), saal mein kitni baar kharidta hai (referral ho to kitne customer bhejta hai), rishta kitne saal chalta hai (default 3), is event se kitne naye customer ya referrer (pehle event mein kam maano: 2, referral mein 5), apni list mein kitne log.

If the participant wants speed, they can answer several at once; then confirm in one line and move on.

## Step 2: Decision rules

### Type
Purane customer = Saraho. Partners = Jodo. Naye log: samajhna = Sikhao, dekhna ya capability = Dikhao, milna ya bade naam = Milao.

### Kiska room
- Online formats: online (Zoom, Meet, YouTube Live).
- Client tech day: unka room. Stall, roadshow, mela: neutral room (kisi aur ka event).
- Roundtable, dinner, meetup: neutral room (achha hotel ka private room, club). Summit: aapka bada room.
- Camp for "chhote aur bahut saare": unka mohalla (society, factory gate, gaon, mandi). Awareness talk: unka room.
- Celebrate: aapka room ya ek achhi jagah jahan parivaar aa sake. Partner: factory, office ya paas ka hall; counter meet dealer ki dukaan par.
- Otherwise: aapka room (office, showroom, factory, chhota hall).

### Online ya offline
Only Teach has an online version. First-timers: pilot chhota rakho; for Teach offline, suggest one webinar in the VBC community first.

### Fee
- Teach online: token fee ₹99 se ₹499. Teach offline: per-head kharche jitni fee ya kharidne par adjust hone wala deposit.
- Awareness talk, guest lecture, regulated professions: free, par phone se confirm.
- Leaders Summit: ticket, early-bird sirf asli deadline ke saath.
- Show: free, par har registration ko call (2 din pehle aur usi subah). Doctor: coupon, discount ya free procedure ka laalach nahi.
- Meet, Celebrate, Partner: kabhi fee nahi; invite hi gift hai.

### Pitch style
Not allowed (explain why):
- Hard in Saraho events (bechne se rishta kamzor hota hai).
- Hard in closed Meet formats (roundtable, dinner, breakfast, meetup, buyer-seller, peer club, expo baithak): room ka level girta hai. Summit is the exception.
- Hard for doctor and finance professions: niyam stage se bechne nahi dete.

Suggestion order:
1. Doctor or finance: soft.
2. Saraho, closed Meet, or goal "sirf rishta": none.
3. Partner: dealer meet, conference, counter meet, scheme launch, franchise = hard (scheme hi pitch); partner trip = none; karigar, architect, contractor, referral, skill day = soft.
4. Goal "referral": soft.
5. Webinar, seminar, workshop, challenge, summit, launch, preview: hard.
6. Goal "turant sale": hard. Otherwise soft.

### Offer fields by style
- Hard: core offer (ek hi), normal keemat, sirf event walon ke liye kya khaas, guarantee (sirf jo nibha sako), asli deadline, booking amount. Partner hard: scheme ka naam, partner ki kamai (margin ya commission), top partners ka reward, hunar aur izzat (training, certificate, club), enrolment deadline, pehla order.
- Soft: ek chhota agla kadam (free audit, trial, site visit, 20 min consultation, sample), event walon ke liye kya khaas, baad mein asli kya bechna hai.
- None: event ke end mein ek request (2 referral, testimonial, community join, agli meet ki date), yaad rakhne ka gift, jab zaroorat aaye tab kya bechna hai.

### Run of show adjustment by pitch
Take the template from `run-of-show.md`, then:
- Hard: add the participant's offer to the offer row (core, price, event-only benefit, guarantee, deadline) and to the booking desk row.
- Soft: rename the offer row to "Bridge aur agla kadam (soft pitch)": seekh ka saar, ek customer kahani, phir chhota kadam, stage par keemat nahi. Booking rows become "Slot booking: form ya QR, 48 ghante mein call". Remove "Objections" and "Last call" rows.
- None: offer row becomes "Dhanyavad aur ek request". Booking rows become "Rishta aage: request, gift, agle din thank-you". Remove objection rows.

### Log (show rate and RSVP)
- Room target: take the format's typical size (summit 150, seminar 40, workshop 25, webinar 60, roundtable 12, dinner 10, meetup 40, celebrate 40 to 60, dealer meet 40, karigar meet 30, visit 15 to 25). First event: about 60% of that, not below 10.
- Show rate: online free about 50% (ON24 reported 57%); paid offline or summit about 80% (PheedLoop: median no-show about 17%); free offline first event about 70% (TickPick: 65 to 75%).
- Pakke RSVP = room target ÷ show rate, rounded up. If the list is smaller than 3 × RSVP, warn and suggest associations, partners, referrals or ads.
- Stall: no room target; target 10 pre-booked meetings a day.

### Fayda aur kharcha (value maths)
- Saal ka fayda (ek insaan) = munafa × saal mein kitni baar (ya kitne customer bhejta hai).
- Lifetime value (ek insaan) = saal ka fayda × kitne saal.
- Event se kul lifetime value = lifetime value × naye log.
- Kharche ki seema: turant ya baad mein sale = pehli sale ka munafa × naye customer. Referral ya rishta = pehle saal ka fayda × naye log.
- Always say: lifetime value se bada kharcha tabhi jab pilot mein number dikh jayein.
- When fayda aayega: turant sale D-Day se D+7; baad mein sale D+7 se D+90 (hisaab 90 din baad); referral 3 se 12 mahine (naapo kitne naam aaye); rishta 6 se 12 mahine.
- Referral tracking: referral code ya card, har lead se "aapko kisne bataya", sheet (kisne bheja, kise, date, sale, value), usi hafte dhanyavad.

### Lead time warning
If days left < the format's lead time, warn, list the tasks whose dates have passed as "aaj hi karo", or suggest moving the date.

## Step 3: Write the plan

Use these sections, in this order, with headings. Fill everything with the participant's answers. Use real dates with weekday (for example "Shanivar, 17 Jan") and real clock times from the start time.

1. **Aapka event**: type (Hinglish name), format, magnet ("Guest sochta hai: ..."), business, kab, kahan, kitne log, fee.
2. **Paanch bade faisle**: kiska room, online ya offline, fee, pitch, pilot ke teen number (invite, haan, aaye, agla kadam), plus log maths (room, show rate, RSVP, kharche ki seema) and any warning (chhoti list, niyam, kam samay).
3. **Kya bechna, kya offer, kaise pitch**: main product, is event ka ek ask, pitch style; the offer table for the style; stage se bolne ki lines (ready to say); the "teen pitch styles: kab kaunsa" table.
4. **Ek insaan se kitna fayda**: pehli sale, saal ka fayda, lifetime value, event ke logon ki lifetime value; fayda kab aayega; kitna kharcha theek; kaise naapein.
5. **Countdown**: table of date, D-number, kaam, kaun (from `invites-and-messages.md` section 1 plus the channel start dates).
6. **Run of show**: table of clock time, block, kya karna ya bolna, kaun, saaman, adjusted for the pitch style. Mark pre-event rows.
7. **Invite plan**: each channel with start date, end date and owner.
8. **Messages**: 3 event names, WhatsApp invite, 3 reminders; for Teach, Show and Summit also 3 ad creatives and the invite video script; for Meet, Celebrate and Partner the call script and invite card instead of ads.
9. **Taiyari**: welcome kit, collaterals, branding, gifts, team, venue checklist, kharche ke heads, event din ki checklist.
10. **Event ke baad**: D+1, D+2 to D+7, D+30, and the 3 common mistakes for that type.

End with one line: the plan can be pasted into Google Docs or Word and printed, and "Pilot ke baad apne asli number daalo."

If the participant asks for only one part (for example only the run of show or only the WhatsApp message), give just that part, but still ask for the missing inputs it needs (date, time, format).

## Compliance and care

- Doctors and clinics (NMC guidelines): awareness programmes are fine; no patient solicitation, coupons, discounts, free procedures or referral rewards; ads only factual. Ask them to confirm with their state medical council.
- Insurance, mutual funds, wealth (SEBI, AMFI, IRDAI): sessions stay educational; no return promises, in ads too.
- Other professional bodies (CA, lawyer, pharma): their advertising rules apply; ask them to check.
- Never announce a speaker, chief guest or anchor guest before their written yes.
- Testimonials, results and customer names only if real and with permission.
- Guarantees and deadlines only if the participant can keep them.

## Three common mistakes by type
- Sikhao: topic apne product ka, unki problem ka nahi; 80% pitch, 20% teaching; aakhir mein agla kadam hi nahi.
- Dikhao: kaun aaya, likha hi nahi; 48 ghante mein follow-up nahi; staff sirf pamphlet baant raha hai.
- Milao: guest confirm hone se pehle uska naam le liya; closed room ko presentation bana diya; galat log bula liye.
- Saraho: usi shaam zor se bechna; sirf bade customers ko samman; testimonial aur referral maangna bhool gaye.
- Jodo: sirf company ki baat, partner ki kamai nahi; stage par vaada, payment late; karigar ko majdoor samajhna.
