#!/usr/bin/env python3
"""Shikaar calculator for the A8 Shikaar agent (Hemant Vyas / VBC MDM).

Usage:
    python3 shikaar_calc.py <data-PRIVATE folder> [--today YYYY-MM-DD] [--cycle C<n>]

Reads the CSV files the agent keeps (any that exist) and prints a report: the
ocean (market share), Ground 1 wallet share and gap, reorder calls due,
Grounds 2 to 4 against Hemant's ceilings, the referral score, the VIP club by
margin, the top 10 (rupees / effort ranking, per-ground ceilings, delivery
space) and the cycle's results from the call log. It never invents a value: a
blank or [MISSING] cell is reported, not filled. Money is in lakh (L) unless a
column says Cr; "12 L", "2 Cr" and "4 [ESTIMATE]" are read correctly.

The columns of every file are listed in references/sheet-tabs.md.
"""
import csv
import math
import os
import re
import sys
from datetime import date, datetime, timedelta

CEIL = {"1": 0.10, "2": 0.25, "3": 0.03, "4": 0.20}   # Hemant's realistic yields (upper ends)
EFFORT = {"low": 1, "med": 2, "medium": 2, "high": 3}
notes = []


def read(folder, name):
    p = os.path.join(folder, name)
    if not os.path.exists(p):
        return None
    out = []
    with open(p, encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), start=2):
            if None in r:
                notes.append(f"{name} line {i}: more values than columns (a comma inside a name?). Put that value in double quotes. Row skipped.")
                continue
            out.append({(k or "").strip(): (v or "").strip() for k, v in r.items()})
    if not out:
        notes.append(f"{name}: no rows yet.")
    return out


def num(v, where="", unit="L"):
    s = (v or "").strip()
    if not s or s.upper().strip("[] ") == "MISSING":
        return None
    t = re.sub(r"\[[^\]]*\]", "", s).replace(",", "").replace("₹", "").strip().lower()
    mult = 1.0
    m = re.match(r"^(-?\d+(?:\.\d+)?)\s*(cr|crore|l|lakh|lac|lakhs)?$", t)
    if not m:
        notes.append(f"{where}: '{s}' is not a number. Write it as a plain number in {unit}.")
        return None
    x = float(m.group(1))
    u = m.group(2) or ""
    if unit == "L" and u in ("cr", "crore"):
        mult = 100.0
    if unit == "Cr" and u in ("l", "lakh", "lac", "lakhs"):
        mult = 0.01
    x *= mult
    if math.isnan(x) or math.isinf(x):
        notes.append(f"{where}: '{s}' is not a number.")
        return None
    return x


def day(v):
    try:
        return datetime.strptime((v or "").strip(), "%Y-%m-%d").date()
    except ValueError:
        return None


def tag(v):
    t = (v or "").upper().strip("[] ")
    return t if t in ("BOOKS", "OWNER", "ESTIMATE", "MISSING") else ""


def gnum(v):
    m = re.search(r"[1-4]", v or "")
    return m.group(0) if m else "?"


def L(x):
    return "-" if x is None else f"{x:,.2f} L"


def market(rows):
    print("\n## The ocean: market share\n")
    for r in rows:
        cat = num(r.get("category_size_Cr"), "1-market-share category_size_Cr", "Cr")
        mine = num(r.get("my_turnover_Cr"), "1-market-share my_turnover_Cr", "Cr")
        tgt = num(r.get("next_year_target_Cr"), "1-market-share next_year_target_Cr", "Cr")
        if not cat or mine is None:
            print("- Category size or turnover is missing; market share not worked out.")
            continue
        share = mine / cat * 100
        print(f"- Category {cat:,.0f} Cr [{tag(r.get('category_source')) or 'no tag'}], my turnover {mine:,.2f} Cr: MY MARKET SHARE {share:.2f}% ({mine:g} ÷ {cat:g}).")
        if tgt is not None:
            need = tgt / cat * 100
            print(f"- Next year's target {tgt:,.2f} Cr needs {need:.2f}% ({tgt:g} ÷ {cat:g}); extra share to win {need - share:.2f}%.")


def ground1(rows):
    print("\n## Ground 1: current customers (wallet share)\n")
    print("| ID | Customer | A per year | B per year | Wallet share | GAP | 12-month (10%) | 90-day slice | Referrals |")
    print("|---|---|---|---|---|---|---|---|---|")
    tA = tB = tG = 0.0
    counted = 0
    for r in rows:
        rid = r.get("id")
        a, b = num(r.get("A_year_L"), f"{rid} A_year_L"), num(r.get("B_year_L"), f"{rid} B_year_L")
        if a is None and not r.get("A_year_L") and num(r.get("monthly_L"), f"{rid} monthly_L") is not None:
            notes.append(f"{rid}: A per year is blank; monthly x 12 is NOT used automatically. Ask the owner for the year's figure from the books.")
        for col in ("A_source", "B_source"):
            if not tag(r.get(col)):
                notes.append(f"{rid}: {col} has no source tag (BOOKS, OWNER, ESTIMATE or MISSING).")
        if a is None or b is None:
            print(f"| {rid} | {r.get('customer')} | {L(a)} | {L(b)} | [MISSING] | [MISSING] | - | - | {r.get('referrals_possible','')} |")
            continue
        if b < a:
            print(f"| {rid} | {r.get('customer')} | {L(a)} | {L(b)} | CHECK: B below A | - | - | - | {r.get('referrals_possible','')} |")
            notes.append(f"{rid}: B ({b:g}) is below A ({a:g}); B is his TOTAL category spend, so it cannot be smaller. Recheck with the owner.")
            continue
        if a <= 0 or b <= 0:
            print(f"| {rid} | {r.get('customer')} | {L(a)} | {L(b)} | CHECK | - | - | - | {r.get('referrals_possible','')} |")
            notes.append(f"{rid}: A or B is zero. A customer who bought nothing from you this year belongs in Ground 2 (sleeping), not Ground 1.")
            continue
        g = b - a
        ws = a / b * 100
        if ws < 5:
            notes.append(f"{rid}: wallet share only {ws:.1f}% (B is {b/a if a else 0:.0f} times A). Challenge B once with the arithmetic (Hemant), then accept the owner's call and keep it [ESTIMATE].")
        tA, tB, tG, counted = tA + a, tB + b, tG + g, counted + 1
        print(f"| {rid} | {r.get('customer')} | {L(a)} | {L(b)} | {ws:.0f}% | {L(g)} | {L(g*0.10)} | {L(g*0.10/4)} | {r.get('referrals_possible','')} |")
    part = "" if counted == len(rows) else f" (only {counted} of {len(rows)} customers counted)"
    print(f"| | **Total{part}** | {L(tA)} | {L(tB)} | {(tA/tB*100 if tB else 0):.0f}% | {L(tG)} | {L(tG*0.10)} | {L(tG*0.10/4)} | |")
    return tG * 0.10 / 4


def reorder(rows, today):
    print(f"\n## Reorder calls (order date + cycle - 7 days), as of {today}\n")
    print("These run beside the top 10, each with its named owner.\n")
    print("| ID | Customer | Last order | Cycle | Call on | Status | Owner |")
    print("|---|---|---|---|---|---|---|")
    for r in sorted(rows, key=lambda r: (day(r.get("last_order_date")) or date.max)):
        rid = r.get("id")
        d, c = day(r.get("last_order_date")), num(r.get("cycle_days"), f"{rid} cycle_days", "days")
        if r.get("last_order_date") and not d:
            notes.append(f"{rid}: last_order_date '{r.get('last_order_date')}' is not YYYY-MM-DD.")
        if not d or not c:
            print(f"| {rid} | {r.get('customer')} | {r.get('last_order_date')} | {r.get('cycle_days')} | [MISSING] | - | {r.get('call_owner')} |")
            continue
        if c <= 7:
            notes.append(f"{rid}: cycle of {c:g} days is 7 or less; call him on every order day instead (the minus-7 rule does not apply).")
            call = d
        else:
            call = d + timedelta(days=int(c) - 7)
        st = "OVERDUE" if call < today else ("this week" if call <= today + timedelta(days=7) else "later")
        if not r.get("call_owner") or r.get("call_owner", "").lower() in ("team", "the team", "sales team"):
            notes.append(f"{rid}: reorder call has no named owner (one person, not 'the team').")
        print(f"| {rid} | {r.get('customer')} | {d} | {int(c)} | {call} | {st} | {r.get('call_owner')} |")


def is_open(r):
    return r.get("status", "").lower() not in ("closed", "won", "lost", "need gone", "converted")


def ground_list(rows, g, label, kind, fname):
    open_rows = [r for r in rows if is_open(r)]
    pot = [num(r.get("potential_L"), f"{fname} {r.get('id')} potential_L") for r in open_rows]
    known = [p for p in pot if p is not None]
    print(f"\n## Ground {g}: {label}\n")
    print(f"- Open names: {len(open_rows)}; order value known for {len(known)}, total {L(sum(known))}.")
    print(f"- Hemant's ceiling: about {CEIL[g]*100:.0f}% of the names come back, so about {len(open_rows)*CEIL[g]:.1f} names, worth about {L(sum(known)*CEIL[g])}. Targets stay inside this.")
    for r in open_rows:
        if r.get("follow_up_date") and not day(r.get("follow_up_date")):
            notes.append(f"{fname} {r.get('id')}: follow_up_date '{r.get('follow_up_date')}' is not YYYY-MM-DD.")
    if kind == "nbs":
        def k(v):
            v = (v or "").strip().lower()
            return "N" if v.startswith(("n", "naraz")) else "B" if v.startswith(("b", "bhool")) else "S" if v.startswith(("s", "badal")) else ""
        cnt = {x: sum(1 for r in open_rows if k(r.get("nbs")) == x) for x in "NBS"}
        blank = sum(1 for r in open_rows if not k(r.get("nbs")))
        print(f"- N (naraz) {cnt['N']}, B (bhool gaya) {cnt['B']}, S (badal gaya) {cnt['S']}, not marked {blank} (Hemant: don't know, write B).")
        if len(open_rows) < 10:
            notes.append("Ground 2 has fewer than ten names: give the retrieval homework (Hemant: fill at least ten rows).")
    if kind == "dead":
        gone = sum(1 for r in open_rows if "need" in r.get("why_died", "").lower() and "gone" in r.get("why_died", "").lower())
        if gone:
            notes.append(f"{gone} open dead lead(s) died on NEED GONE: close them, take them off the list (Hemant).")
    return {"names": len(open_rows), "money": sum(known)}


def referral(rows):
    print("\n## Ground 4: referral score\n")
    print("| Period | Active | Asked | Gave | Ask rate | Give rate | Referral score | Where you stand |")
    print("|---|---|---|---|---|---|---|---|")
    for r in rows:
        p = r.get("period")
        act, ask, gave = (num(r.get(c), f"referral {p} {c}", "people") for c in ("active_customers", "asked", "gave"))
        if not act or ask is None or gave is None:
            print(f"| {p} | {r.get('active_customers')} | {r.get('asked')} | {r.get('gave')} | [MISSING] | | | |")
            continue
        if ask > act or gave > ask:
            notes.append(f"Referral {p}: asked ({ask:g}) must be at most active ({act:g}), and gave ({gave:g}) at most asked. Recheck.")
            continue
        ar = ask / act * 100
        gr = gave / ask * 100 if ask else 0
        sc = ar * gr / 100
        band = ("You are not asking at all" if sc < 5 else "You ask sometimes. There is no system" if sc < 15
                else "A system is running" if sc < 30 else "Referral has become your main channel")
        print(f"| {p} | {act:.0f} | {ask:.0f} | {gave:.0f} | {ar:.1f}% | {gr:.1f}% | {sc:.1f}% | {band} |")


def vip(rows):
    print("\n## VIP club: top 20% by margin (not revenue)\n")
    known = [(r, num(r.get("margin_year_L"), f"vip {r.get('id')} margin_year_L")) for r in rows]
    have = sorted([(r, m) for r, m in known if m is not None], key=lambda x: -x[1])
    missing = [r.get("id") for r, m in known if m is None]
    if missing:
        notes.append(f"VIP club: margin missing for {', '.join(missing)}. Hemant: never use revenue instead; ask for the margin. The club waits until margins are known.")
        print(f"- Margins missing for {len(missing)} of {len(rows)} customers; the club is not chosen yet.")
        return
    n = max(1, round(len(have) * 0.2))
    print(f"- {len(have)} customers with margins; top 20% = {n}: " + ", ".join(f"{r.get('id')} ({m:g} L)" for r, m in have[:n]))


def cycle_check(cycles, top, log, cyc, g1_slice, lists):
    rows = [c for c in (cycles or []) if not cyc or c.get("cycle", "").upper() == cyc]
    if cyc and not rows:
        notes.append(f"No cycle '{cyc}' in cycles.csv.")
        return
    if not rows:
        return
    c = rows[-1]
    cyc = c.get("cycle", "").upper()
    mx = num(c.get("max_deliver_month_L"), f"{cyc} max_deliver_month_L")
    cm = num(c.get("committed_L"), f"{cyc} committed_L")
    print(f"\n## Cycle {cyc} ({c.get('start_date')} to {c.get('end_date')})\n")
    if mx is None or cm is None:
        notes.append(f"Cycle {cyc}: delivery ceiling or committed is missing; no one calls until the space left is known (Hemant).")
        space = None
    else:
        space = mx - cm
    print(f"- Delivery this month: can deliver {L(mx)}, already committed {L(cm)}, SPACE LEFT {L(space)}.")
    tg = {g: num(c.get(f"target_g{g}_L"), f"{cyc} target_g{g}_L") for g in "1234"}
    tot = sum(v for v in tg.values() if v is not None)
    print(f"- Targets: " + ", ".join(f"Ground {g} {L(v)}" for g, v in tg.items()) + f"; total {L(tot)}.")
    if tg["1"] is not None and g1_slice is not None and tg["1"] > g1_slice:
        notes.append(f"Cycle {cyc}: Ground 1 target {L(tg['1'])} is above the 90-day slice {L(g1_slice)}. Say so plainly; the owner decides.")
    for g in "234":
        lst = lists.get(g)
        if tg[g] is not None and lst and tg[g] > lst["money"] * CEIL[g] + 1e-9:
            notes.append(f"Cycle {cyc}: Ground {g} target {L(tg[g])} is above Hemant's ceiling ({CEIL[g]*100:.0f}% of {L(lst['money'])} = {L(lst['money']*CEIL[g])}).")
    if space is not None and tot > space:
        notes.append(f"Cycle {cyc}: total target {L(tot)} is above the space left {L(space)}.")
    t10 = [t for t in (top or []) if t.get("cycle", "").upper() == cyc]
    if t10:
        scored = []
        for t in t10:
            o = num(t.get("opportunity_L"), f"top-10 {t.get('id')} opportunity_L")
            e = EFFORT.get(t.get("effort", "").lower())
            if e is None:
                notes.append(f"top-10 {t.get('id')}: effort must be Low, Med or High.")
            scored.append((t, o, e))
        opp = sum(o or 0 for _, o, _ in scored)
        rank = sorted(scored, key=lambda x: -((x[1] or 0) / (x[2] or 3)))
        print(f"- Top list: {len(t10)} names, opportunity in this cycle {L(opp)}." + (" ABOVE the space left: cut the list or add capacity before anyone calls." if space is not None and opp > space else ""))
        print("- Rupees ÷ effort order: " + ", ".join(f"{t.get('id')} ({(o or 0)/(e or 3):.2f})" for t, o, e in rank))
        if [t.get("id") for t, _, _ in rank] != [t.get("id") for t in sorted(t10, key=lambda t: num(t.get("rank"), "rank", "rank") or 99)]:
            notes.append(f"Cycle {cyc}: the rank column differs from rupees ÷ effort; show the owner why, or re-rank.")
        if len(t10) > 10:
            notes.append(f"Cycle {cyc}: {len(t10)} names on the top list; Hemant says only TEN.")
        for g in "234":
            lst = lists.get(g)
            n = sum(1 for t in t10 if gnum(t.get("ground")) == g)
            if lst and n and n > max(1, math.ceil(lst["names"] * CEIL[g] * 4)):
                notes.append(f"Cycle {cyc}: {n} Ground {g} names in the top 10 from a list of {lst['names']}; at Hemant's {CEIL[g]*100:.0f}% only about {lst['names']*CEIL[g]:.1f} will come back. Check the opportunity is not overstated.")
    lg = [x for x in (log or []) if x.get("cycle", "").upper() == cyc]
    if lg:
        ids = {t.get("id") for t in t10}
        outside = [x for x in lg if x.get("id") not in ids]
        inside = [x for x in lg if x.get("id") in ids]
        opened = [x for x in inside if x.get("business_opened", "").lower() in ("yes", "y", "haan", "ha")]
        for x in opened:
            if num(x.get("amount_L"), f"call-log {x.get('id')} amount_L") is None:
                notes.append(f"Call log {x.get('date')} {x.get('id')}: business opened but no amount; ask the owner.")
        amt = sum(num(x.get("amount_L"), "") or 0 for x in opened)
        print(f"- Calls to top-list names: {len(inside)} (to {len({x.get('id') for x in inside})} names); business opened on {len(opened)}, amount {L(amt)} against the total target {L(tot)}.")
        if outside:
            print(f"- Other calls logged (reorder or outside the list): {len(outside)}.")
        by = {}
        for x in inside:
            g = gnum(x.get("ground"))
            by.setdefault(g, [0, 0])
            by[g][0] += 1
            by[g][1] += x.get("business_opened", "").lower() in ("yes", "y", "haan", "ha")
        for g, (n, o) in sorted(by.items()):
            print(f"  - Ground {g}: {n} calls, {o} opened.")
        not_called = [t.get("name") for t in t10 if t.get("id") not in {x.get("id") for x in lg}]
        if not_called:
            print(f"- Not called yet from the top list: {', '.join(not_called)}.")


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("--"):
        sys.exit(__doc__)
    folder = a[0]
    if not os.path.isdir(folder):
        sys.exit(f"Folder not found: {folder}")
    today, cyc = date.today(), None
    if "--today" in a:
        i = a.index("--today")
        today = day(a[i + 1]) if i + 1 < len(a) else None
        if not today:
            sys.exit("--today needs a date as YYYY-MM-DD")
    if "--cycle" in a:
        i = a.index("--cycle")
        if i + 1 >= len(a):
            sys.exit("--cycle needs a cycle name, for example C3")
        cyc = a[i + 1].upper()
        cyc = cyc if cyc.startswith("C") else "C" + cyc
    files = [f for f in os.listdir(folder) if f.endswith(".csv")]
    if not files:
        sys.exit(f"No CSV files in {folder} yet.")
    print(f"# Shikaar report ({today})")
    r = read(folder, "1-market-share.csv")
    if r:
        market(r)
    g1 = None
    r = read(folder, "3-current-customers.csv")
    if r:
        g1 = ground1(r)
    r = read(folder, "reorder-cycle.csv")
    if r:
        reorder(r, today)
    lists = {}
    r = read(folder, "6-sleeping-customers.csv")
    if r:
        lists["2"] = ground_list(r, "2", "sleeping customers", "nbs", "6-sleeping-customers")
    r = read(folder, "7-dead-leads.csv")
    if r:
        lists["3"] = ground_list(r, "3", "dead leads", "dead", "7-dead-leads")
    r = read(folder, "referral-plan.csv")
    if r:
        lists["4"] = ground_list(r, "4", "referral names expected", "ref", "referral-plan")
    r = read(folder, "referral-score.csv")
    if r:
        referral(r)
    r = read(folder, "vip-club.csv")
    if r:
        vip(r)
    cycle_check(read(folder, "cycles.csv"), read(folder, "top-10.csv"), read(folder, "call-log.csv"), cyc, g1, lists)
    print("\n## Checks\n")
    for n in dict.fromkeys(notes) or ["No problems found."]:
        print("- " + n)


if __name__ == "__main__":
    main()
