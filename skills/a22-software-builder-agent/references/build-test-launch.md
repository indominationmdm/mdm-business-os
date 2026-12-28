# Prototype, build, test, launch and handover

## 1. Prototype (step 5)

- Draw the user flow first: from the first screen to the last step of the main job; no step may be missing.
- Build a clickable prototype of those screens as plain HTML in the project's `prototype/` folder, mobile-sized, in the brand's colours and fonts, with fake sample data. Open it in the browser for the owner (or share it as a private page when the owner asks).
- Ease of use first; animation and decoration later.
- Move on when a new user can do the main job on it without help, and the owner says "Approved: prototype <app-id>". Changes asked here are cheap; make them now.

## 2. One feature at a time (step 6)

For each feature in SPEC.md, in order:
1. build it;
2. write and run its tests (automatic tests for the logic, and a browser run of the flow);
3. run the app in the browser and check every "Done when" line for this feature;
4. save the proof in `evidence/` (screenshots named `<feature>-<check>.png`, test output);
5. save in Git with a clear message ("F1: add customer and credit entry, tested");
6. tell the owner in two lines what now works, with one screenshot.

Never start the next feature while the current one fails a check. The same problem not solved in two attempts: stop, say what was tried, give the options.

## 3. The test list (every feature)

- different screen sizes: a common Android phone size, an iPhone size, a laptop;
- slow or broken internet in the middle of saving;
- wrong, empty and very long input; Hindi text; numbers with commas; dates;
- the same button pressed twice quickly (no double entry);
- user A trying to open user B's data by changing the link or the request (must fail);
- logging out and back in; the back button.

Test only with fake data made for testing (names like "Test Customer 1"), never with real customer data.

## 4. Evidence and Git

- `evidence/` holds the screenshots and test results for every "Done when" check, with the date.
- One Git commit per working feature; the repository is private, in the owner's GitHub account once it exists. `.gitignore` covers `.env`, secrets and local data.
- Before any risky change, a commit, so it can be undone.

## 5. Reviewer (step 7)

Send the `spec-reviewer` sub-agent the project path and SPEC.md. It checks every feature's "Done when" lines, the done rules, data separation, secrets and the "Not in this version" list, and returns PASS or FIX per item. Fix every FIX, re-run its tests, and send it again until it says ready. Its report goes in `evidence/review-<date>.md`.

## 6. Test version and going live (step 8)

- Deploy a test version on a test link with fake data. The owner and 1 to 3 real users try the main job; watch where they get stuck (their words in `app-status.md`).
- Fix, re-test, re-review.
- Before going live, the launch checklist:
  - the problem was confirmed with real users;
  - every main feature passes its "Done when";
  - a new user does the main job without help;
  - tested on mobile, slow internet and wrong input;
  - user data is separated and backed up;
  - the way to collect feedback is set (a WhatsApp number, a feedback button).
- Going live, connecting a domain (A15) and switching to real data happen only after "Approved: live <app-id>". Start with a few users, then everyone.

## 7. Handover (step 9)

- `HANDOVER.md` in the project and `handover.md` in the HQ: what the app does, how each user type uses it (with screenshots), what to do when something goes wrong, who to call, how to add or remove a user.
- `accounts.md`: each service, what it is for, whose name and email it is in, the plan, monthly cost, renewal date. **No passwords.** The owner keeps passwords in a password manager.
- Backup: what is backed up, how often, where, and how to restore; run one restore test with test data and record it. At least a weekly export of the data the owner can open (CSV or Sheet).
- A developer who takes over later reads SPEC.md, HANDOVER.md and the Git history.

## 8. After launch (step 10)

At 7 and 30 days: who uses it, how often, where they get stuck, the success measure. Write `results.md`. The next features are chosen from this feedback and data; each goes through a SPEC change and the same steps. This process does not guarantee a perfect result, but it catches mistakes early, when they are cheap to fix.
