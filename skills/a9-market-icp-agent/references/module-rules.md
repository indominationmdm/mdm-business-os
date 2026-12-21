# The Module 2 and Module 3 working rules

These are the tested working rules of the MDM Module 2 skill (`02-profit-market-discovery`, v1.2) and Module 3 skill (`03-ideal-customer-profiling`, v1.1), copied as written. A9 reads this file before J1, J2, J3 and J5, so the same guardrails apply whether or not those skills are installed.

**How A9 reads them:**
- "The working file" means the A9 job's `profit-market-discovery.md`, and "the draft" its `icp-<segment>.md`.
- "Profit market discovery continue karo" and "ICP continue karo" are the modules' own phrases. In A9 the phrase is "A9 continue karo".
- "Module 3 ... when they have it" means A9's J1 or J5.
- Where these rules and A9's SKILL.md differ, SKILL.md leads.

-----

## From Module 2 (Profit Market Discovery)

## What counts as one question

The 3-question limit protects the owner's patience; these count as one question each:
- one client's story prompt, or the missing fields of one client;
- one gate asked for all segments at once ("Dard kitni baar hota hai? 1: roz, 2: hafte mein, 3: mahine mein, 4: kabhi kabhi, 5: koi pressure nahi. Har group ke aage number likhiye: A _, B _, C _");
- one numbered list of drafts with "haan", "na" or a change against each item (at most 7 items; split a longer list across messages).

But inside such a list, every item where the owner must pick from a scale, or answer an open "?", counts as its own question. A list may carry many yes-or-no items, and at most 3 items that need a real answer.

## How to get the answers without tiring the owner

**Step 1, Structure.** Draft the business / vertical / line rows from `business.md` and `products.md`, show them as a short numbered list, and ask for a yes or a change. One question, not ten.

If the same buyers buy several lines (a wholesaler who takes both bedsheets and dohars), keep the lines separate as the method says, but score that buyer group once: ask the owner only where its answers differ between lines.

**Step 2, Clients.** This is the longest part. Offer the owner the easiest way that works for them:

1. **A file:** a client list from Tally, Busy, Excel or their CRM, dropped into `08 Inbox`. Read it, fill what it answers, and ask only for the rest.
2. **Client by client, as a story:** "Apne sabse acche client ke baare mein bataiye, jaisa yaad ho: woh kya karte hain, kitne bade hain, kahan hain, kisne decide kiya, jab aaye tab unke yahan kya chal raha tha, aap tak kaise pahunche, aur kaam kaisa raha." That is one story per message. Fill the 7 answers from it yourself, and read them back as one line for a yes ("Toh: manufacturer, 5 to 20 Cr, Jaipur, owner ne decide kiya, naya plant lag raha tha, referral se aaye, kaam great raha. Sahi?"). Ask again only for what the story did not say.

Adapt the Q1 to Q6 menus to this business first (for example, size in tonnes per month for a packaging buyer, or metres per month for fabric). Write them in the working file and say them in chat in one or two lines for a yes, not as a long list. Q7 stays Great / Fine / Painful.

Aim for the number in `method.md`. For a small business, say what a useful minimum is (at least 8 to 10 clients, including 2 or 3 bad ones), and continue with what they have. For B2C, take customer types, not people.

**Step 3, Segments.** Propose the groups yourself from the client list: 5 to 10 segments, each with its clients named under it, and the six short answers drafted from what the clients and the HQ already say. Mark every drafted answer that has no source as your reading. Run the "can you name 10 of them today?" test with the owner. A segment that fails it is too broad or too thin: narrow it, merge it, or keep it marked "thin evidence" so its result is treated as a test, not a decision. The owner corrects, merges or splits. Then write the PMF sentence for each.

**Steps 4 and 5, the gates and the scores.**
- **The 3 gates are the owner's own answers.** Ask them; do not draft them. They decide what is OUT, and an owner often knows that a group "always asks for a discount" when nothing on file says so.
- Ask Pain for all segments first, then Money only for those that passed, then Expertise only for those still in. A segment out on Pain needs no more questions.
- **A gate with no answer** ("pata nahi"): still ask its remaining gates (a later gate may put it OUT anyway). If it is not OUT, it is PENDING: not scored, rated "PENDING" in `segments.md`, and any LOCK in its line is provisional until it is answered.
- If an answer falls between two options on a scale (readiness "2 to 3 weeks"), take the slower or weaker option and note why.
- **The 6 questions:** where the client list or the HQ gives evidence (Q7 results, repeat orders, margins, how they found the business), propose the answer with the evidence in a few words, and get a yes or a change. Where there is no evidence, ask. Show the proposals per segment as a numbered list, one line each, so the owner can say "3 galat hai, woh mahine mein decide karte hain".
- If an answer the owner gives contradicts the files (they say "best margin" and `margins-PRIVATE.md` says thin), show both once and let them decide. Note it.

**Step 6 and 7.** Calculate the scores, the ranks, the decisions and the Focus Map yourself, exactly as `method.md` says. Show the arithmetic in the file. Then do the read-back (below).

How to read the result to the owner:
- **A LOCK in a Parked line** means "if this line is ever pushed, push it to this group". It gets no outbound or ad money now, because the line is parked. Say so; do not present it as a focus.
- **Lines tied for rank 1 in a vertical:** the method does not break the tie. Show both, and let the owner choose the focus line. Record the choice in the decisions log.
- **A LOCK from thin evidence** (one or two clients, a failed name-10 test, a provisional gate) is called a test in the read-back, not an answer. If the focus line was chosen only because of such a LOCK, say that plainly, name the line that would lead otherwise, and let the owner decide which line to push.
- **A TEST segment** (Hemant's sheet says "TEST 30 days, then lock" and does not spell out the test, so say it this way and mark it as your reading in the file): for 30 days, give this group a small share of the outreach alongside the LOCK group, with the end date written down. At the end, compare the same 3 numbers as the 90-day review (leads, win rate, profit per deal). If the test group does clearly better, the owner may lock it instead; otherwise it becomes NOT FOR US.

## The read-back and the hand-over

The owner will not read the English working file, so say the result in chat, in their language:

1. For each service line: the ideal customer (LOCK) in one line, the test group if any, and who is now "not for us", each as a numbered item with "haan", "na" or a change against it. For the focus line, also show the PMF sentence in the owner's language, and name the parts of it that are your reading, not the owner's or clients' words ("'chhoti quantity' maine andaza lagaya hai, sahi hai?"). A "theek hai" to the whole sentence does not confirm those parts. One list per message, at most 7 items. A general "haan theek hai" approves only what was shown; an item left unanswered is asked once more, then stays unconfirmed.
2. The "not for us" rule, said plainly: no outbound, no ads, no custom work for 12 months; inbound still welcome at full price.
3. **The 5 client calls before locking.** The calls are needed for the focus line's LOCK. Calls for other lines' LOCKs are optional; offer them, do not require them. Give the 4 questions from `method.md` in the language the owner speaks with clients, ready to ask on a call or send on WhatsApp, and ask them to drop the answers or notes in `08 Inbox`. Until then the result is "LOCK, pending 5 calls".
   - Fewer than 5 clients in the segment: call all of them, plus up to 2 businesses that look just like them. A lookalike is not a client, so ask it only questions 1 and 3.
   - When the notes arrive (next sitting, or "inbox check karo"): add them to section 8 of the working file, without phone numbers or money figures. Move each original note to `07 Projects/02 Profit Market Discovery <YYYY-MM>/calls/` only after removing those; if a note cannot be cleaned (an image, a voice note), leave it in the Inbox and tell the owner.
   - A note from someone who turns out to belong to another segment does not count for this LOCK.
   - If the calls contradict a gate or a score (the clients' main objection is the minimum order you scored as no issue), re-ask that answer with the owner and re-score before closing.
   - Close the LOCK only when all the agreed calls are in. Then rewrite the PMF sentence in the clients' words and show it to the owner for a yes.
4. The 90-day review date, and the 3 numbers to watch. If the business does not record enquiries today, say so, and suggest the simplest way to start (a notebook or a sheet: date, who, from where, became a customer or not).
5. What comes next: Module 3, the ideal customer profile for the locked segment. Do not start it.


-----

## From Module 3 (Ideal Customer Profiling)

**What counts as one question** (at most 3 per message):
- one open question;
- one numbered list of drafts with "haan", "na" or a change against each item (at most 7 items). Inside it, every item that needs a real answer rather than a yes or no counts as its own question.

**A tired owner** ("tum dekh lo", "jo theek lage", "sab sahi hai" to a long list without reading): those answers confirm nothing. Stop the sitting kindly and continue next time.

**His counts are targets, not quotas.** In Part B, fill toward 10 lines with what has a source, and with readings marked "My guess". Never write a quote nobody said. If only six real lines exist, write six real lines and the rest as marked guesses; the guess check will say the section is not ready, which is the truth. In Part C, write a pointer only if it has a source; put the rest, as questions, under "Open questions for the interviews" at the end of that stage. A writer must be able to find the real lines without digging through guesses.

**Doing the guess check honestly.**
- Count line by line and write the count in the status table (lines, guesses, Missing). Do not estimate.
- Count `[Missing]` lines with the guesses: a section with its key lines missing is not ready.
- Check B4 per quadrant (Seeing, Saying, Hearing, Thinking, Feeling) and B6 per letter (Need, Desire, Pain, Fear, Frustration, Objection, Secret desire) as well as the whole section. A section can be ready while its secret-desire block is not; say so.
- A line "in our words" (the business's own side, such as B9) takes its source from where the fact came from: the owner, the company's records, or `proof.md`.

## How to fill it without tiring the owner

**Draft first, then ask.** For each section, first write what the HQ, the Module 2 file and the online mining already give, each line with its source. Then ask the owner only for what is missing or doubtful. Show drafts as short numbered lists for "haan", "na" or a change.

**Online mining (sitting 1, before the first question).** If web search is available, follow "Online mining" in `method.md`: up to 30 real sentences from the places this segment talks (reviews of the business and its competitors, YouTube comments, groups, forums, marketplace reviews), each with its link, stage and emotion tag. Keep them in the draft, in a section "Mined sentences"; they go into `customer-words.md` only at the write-backs, after the read-back. If no web tools are available, or nothing real is found, say so in one line; do not fill the gap with made-up sentences.

**Part A.** Most of the 8 funnel questions can be answered from the HQ (price, deciders, dealers, repeat). Draft them, confirm in one list, and work out the funnel with the rule in `method.md`. Confirm the dominant awareness stage here, once; do not ask it again in Part C. If an answer a rule needs is unknown ("pata nahi"), that rule cannot fire: write both possible funnels, say which answer decides between them, and keep Part A NOT READY until it is known (the interviews ask it). Tell the owner the result in one line ("Aapke customer ke liye RELATIONSHIP wala funnel banta hai, kyunki ..."); Module 6 builds it.

**B1 and B1b.** Draft from the clients in the Module 2 file. Ask the owner only for the minimums (the smallest client worth taking), the fields where clients differ, and what fills the customer's day.

**B4 to B6, the deep part.** This is where the profile earns its value.
- Ask about real moments: "Jab yeh client pehli baar aaya, usne kya bola tha?" "Aapke best client ko raat ko kya chinta hoti hogi, kabhi bola unhone?"
- On the 3 strongest pains, the 3 strongest desires and the secret desire, ask "par kyun?" up to three times, gently, as curiosity. The third answer is usually the real one.
- When the owner does not know, offer your reading as a numbered list for "haan" or "na" ("Mujhe lagta hai unka asli darr yeh hai ki ... Sahi?"). One they reject is removed. A bare "haan" to a line you drafted does **not** make it the owner's: it becomes "My guess (owner agreed)" and still counts as a guess. It becomes "Owner (my own experience)" only when the owner adds something of their own: an example, a client, a scene ("haan, Sharma ji ne bilkul yahi bola tha"). Ask once for that example on the lines that matter most. Otherwise the guess check only measures how agreeable the owner is.
- When the owner repeats what a client said ("ek client bola tha ki..."), the source is "Owner's retelling of a customer's words", kept apart from the client's own verbatim words.
- Write each line the way this customer would say it, at their vocabulary level, in their language. No marketing words, no therapy words.

**B7 to B10.** Mostly drafted from `sales-process.md`, `competitors.md`, `brand-building.md`, `proof.md` and `products.md`. In B9, do not copy prices: write "see products.md". Breaker stories come only from real cases in `proof.md` or the owner; a missing breaker is written "[Missing: a client who ...]" for the owner to find.

**Part C, the five stages.** Draft the pointers that B1 to B10 and the mining already support, quoting real sentences where they exist; the rest go under each stage's "Open questions for the interviews". Follow Hemant's stage logic: if the segment has no pain, leave C1 empty and say why. Ask the owner only to confirm the top objections; the dominant stage was confirmed in Part A.

**Part D, the snapshot.** Write it in Hemant's style, a character's introduction in a novel, but build every detail from lines already in the file. Do not add a detail that is nowhere in the file to make it vivid (the desk, what the spouse said) unless a line above says it. If most of the lines it draws on are guesses, label the snapshot "draft from guesses". Read it to the owner line by line.

## Respect

The deep layers are private things about real people. Treat each as a careful reading, never as a weakness to press. For every hidden fear and secret desire, note where it may be used:
- **In ads and pages:** business problems and the results they openly want.
- **In stories, webinars and follow-up messages:** personal costs (family time, health, stress), told with respect.
- **Only in one-to-one conversation, never in marketing:** what they would not say aloud.

Never write a line whose only job is to make the customer feel small or afraid.

**Private numbers.** Describing the customer is not private: their typical size band (turnover, team, ticket size of what they sell) stays in the profile. What is private: the business's own revenue, margins and budgets; the minimum budget a customer must have to be taken (a filter, never quoted to them); and any one named client's figures. When the owner gives such a figure, save it **at once**, the same step, in `01 Business/goals-PRIVATE.md` under "Ideal customer minimums" (create the heading if missing), and write "see goals-PRIVATE.md" in the profile. Money figures from interview notes go there too. Client phone numbers and addresses are never copied anywhere.

## The read-back and the hand-over

The owner will not read the English file, so say the important parts in chat, in their language, as numbered lists for "haan", "na" or a change (at most 7 items a message):

1. Who this customer is (3 lines from B1 and B1b) and the funnel.
2. The top 3 pains, top 3 desires, the secret desire and the top 3 objections.
3. The snapshot, line by line.
4. The guess check: which sections are ready and which are not, in one plain line each ("Customer ke dar wala hissa abhi zyada-tar andaza hai").

A general "haan theek hai" approves only what was shown. Correct the draft from the answers, then do the write-backs.

Then hand over:
5. **The client interviews.** Save `references/interview-kit.md`, with this business's words in place of the example's (Hinglish column for speaking), as `interview-kit.md` in the project folder. Put first the questions that would answer this profile's open questions and NOT READY sections. Tell the owner: pick 5 good clients of this segment, 15 minutes each, over chai or a call; the starred questions first, the rest if time allows; note their exact words, or record the call with permission; put the notes in `08 Inbox` and say "interview notes daal diye". The skill does not contact anyone.
6. What comes next: Module 4, Pricing and Offer. Do not start it.

**When interview notes arrive** (version 1.1, 1.2 ... for each batch; 2.0 when all 5 are in): read each note fully. Check every "My guess" line against what the clients said. Show the owner in chat, as a numbered list, what would change: new real sentences, guesses the clients confirmed, guesses they proved wrong. After the owner's yes, write the changes into the draft and the profile, add the sentences to `customer-words.md` and B3, move answered open questions into their pointers, and rerun the guess check. Money figures from the notes go to `goals-PRIVATE.md` (see "Private numbers"). Then move each note, without phone numbers or money figures, to `07 Projects/03 Ideal Customer Profiling <YYYY-MM>/interviews/`; a note that cannot be cleaned (an image, a voice note) stays in the Inbox, and the owner is told.

