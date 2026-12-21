#!/usr/bin/env python3
"""Profit Market Discovery calculator for the A9 Market and ICP agent (Hemant Vyas / VBC MDM).

Usage:
    python3 pmd_calc.py <segments.csv>               scores, decisions, Focus Map
    python3 pmd_calc.py <segments.csv> --size <size.csv>   the size check only (PRIVATE)

segments.csv columns (header row required):
    business, vertical, line, segment, pain, money, expertise, profit, repeat, reach, readiness, growth, gap
Every answer is the OPTION NUMBER (1 to 5) from Hemant's fixed scales in
references/pmd-method.md, exactly as the owner picked it. Blank = not answered.

The script applies his rules exactly: gates (Pain 4-5, Money 3-5, Expertise 4-5
are OUT), points (option 1 = 5 points ... option 5 = 1 point), the weights
25/20/15/15/10/15, ranks inside each line, LOCK / TEST (rank 2 at 90% or more
of the top score) / NOT FOR US / OUT, a gate with no answer = PENDING, and the
Focus Map line ranks and decisions inside each vertical.

size.csv (the size check, private numbers; its output goes only into a PRIVATE file):
    segment, customers_in_area, share_pct, per_customer_year_L, extra_needed_L
"""
import csv
import os
import sys

W = {"profit": 0.25, "repeat": 0.20, "reach": 0.15, "readiness": 0.15, "growth": 0.10, "gap": 0.15}
GATE_OUT = {"pain": ({4, 5}, "no pain"), "money": ({3, 4, 5}, "no money"), "expertise": ({4, 5}, "no expertise")}
notes = []


def opt(v, where):
    v = (v or "").strip()
    if not v:
        return None
    if v.endswith(".0"):
        v = v[:-2]
    if v not in {"1", "2", "3", "4", "5"}:
        notes.append(f"{where}: '{v}' is not an option number 1 to 5.")
        return None
    return int(v)


REQ = ["business", "vertical", "line", "segment", "pain", "money", "expertise", "profit", "repeat", "reach", "readiness", "growth", "gap"]


def fnum(v):
    v = (v or "").replace(",", "").replace("%", "").replace("₹", "").strip()
    try:
        x = float(v)
    except ValueError:
        return None
    return x if x >= 0 else None


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("--"):
        sys.exit(__doc__)
    if not os.path.exists(a[0]):
        sys.exit(f"File not found: {a[0]}")
    with open(a[0], encoding="utf-8-sig", newline="") as f:
        rd = csv.DictReader(f)
        heads = [(h or "").strip().lower() for h in (rd.fieldnames or [])]
        miss = [h for h in REQ if h not in heads]
        if miss:
            sys.exit("segments.csv is missing column(s): " + ", ".join(miss) + ". Needed: " + ", ".join(REQ))
        rows = []
        for r in rd:
            r = {(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k is not None}
            if not r.get("segment") and not r.get("line"):
                continue
            rows.append(r)
    if "--size" in a:
        i = a.index("--size")
        if i + 1 >= len(a) or not os.path.exists(a[i + 1]):
            sys.exit("--size needs the size.csv file after it")
        size_check(a[i + 1], rows)
        return
    segs = []
    for r in rows:
        name = f"{r.get('line')} / {r.get('segment')}"
        s = dict(r)
        out, pending = None, []
        for g, (bad, why) in GATE_OUT.items():
            o = opt(r.get(g), f"{name} {g}")
            if o is None:
                pending.append(g)
            elif o in bad and not out:
                out = why
        s["status"] = f"OUT ({out})" if out else ("PENDING (" + ", ".join(pending) + ")" if pending else "scored")
        if s["status"] == "scored":
            pts, miss = {}, []
            for q in W:
                o = opt(r.get(q), f"{name} {q}")
                if o is None:
                    miss.append(q)
                else:
                    pts[q] = 6 - o
            if miss:
                s["status"] = "NOT SCORED (missing " + ", ".join(miss) + ")"
            else:
                s["points"] = pts
                s["score"] = round(sum(pts[q] * W[q] for q in W), 2)
                s["working"] = " + ".join(f"{pts[q]}×{W[q]:.2f}" for q in W) + f" = {s['score']:.2f}"
        segs.append(s)

    print("# Profit Market Discovery: scores and decisions\n")
    lines = {}
    for s in segs:
        lines.setdefault((s.get("business"), s.get("vertical"), s.get("line")), []).append(s)
    for key, group in lines.items():
        scored = sorted([s for s in group if "score" in s], key=lambda s: -s["score"])
        top = scored[0]["score"] if scored else None
        for s in scored:
            s["rank"] = 1 + sum(1 for t in scored if t["score"] > s["score"])
            if s["rank"] == 1:
                s["decision"] = "LOCK"
            elif s["rank"] == 2 and s["score"] >= 0.9 * top:
                s["decision"] = "TEST 30 days"
            else:
                s["decision"] = "NOT FOR US (12 months)"
        if sum(1 for s in scored if s["rank"] == 1) > 1:
            notes.append(f"{key[2]}: two or more segments tie at rank 1; both show as LOCK. The client calls (or, with no clients yet, the 30-day test) decide which leads (Hemant). The next segment is then rank 3 and NOT FOR US even if close; the method does not cover this, so tell the owner.")
        if any(s["status"].startswith("PENDING") for s in group) and scored:
            notes.append(f"{key[2]}: a segment is PENDING on a gate; any LOCK in this line is provisional until it is answered.")
        print(f"## {key[0]} · {key[1]} · {key[2]}\n")
        print("| Segment | Gates | Working (points × weight) | Score | Rank | Decision |")
        print("|---|---|---|---|---|---|")
        for s in scored + [s for s in group if "score" not in s]:
            print(f"| {s.get('segment')} | {s['status'] if 'score' not in s else 'passed'} | {s.get('working', '-')} | {s.get('score', '-')} | {s.get('rank', '-')} | {s.get('decision', s['status'])} |")
        print()

    print("## Focus Map: line ranks inside each vertical\n")
    print("| Business | Vertical | Line | Best segment score | Line rank | Line decision | LOCK | TEST | Not for us | OUT |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    verts = {}
    for key, group in lines.items():
        best = max((s["score"] for s in group if "score" in s), default=None)
        verts.setdefault((key[0], key[1]), []).append((key[2], best, group))
    for (b, v), ls in verts.items():
        ranked = [x for x in ls if x[1] is not None]
        for line, best, group in ls:
            if best is None:
                pend = any(s["status"].startswith(("PENDING", "NOT SCORED")) for s in group)
                rank, dec = "-", ("Not decided yet: gates or answers pending" if pend else "No segment passed the gates yet")
            else:
                rank = 1 + sum(1 for x in ranked if x[1] > best)
                dec = f"FOCUS LINE of {v}" if rank == 1 else ("2nd line: also build it" if rank == 2 and best >= 3 else "Parked (no outbound)")
            if rank == 1 and sum(1 for x in ranked if x[1] == best) > 1:
                notes.append(f"{v}: lines tie for rank 1; the method does not break the tie. The owner chooses the focus line.")
            pick = lambda d: ", ".join(s.get("segment") for s in group if s.get("decision", "").startswith(d)) or "None"
            outs = ", ".join(f"{s.get('segment')} ({s['status'][5:-1]})" for s in group if s["status"].startswith("OUT")) or "None"
            print(f"| {b} | {v} | {line} | {best if best is not None else '-'} | {rank} | {dec} | {pick('LOCK')} | {pick('TEST')} | {pick('NOT FOR US')} | {outs} |")

    print("\n## Checks\n")
    for n in dict.fromkeys(notes) or ["No problems found."]:
        print("- " + n)



def size_check(p, rows):
    with open(p, encoding="utf-8-sig", newline="") as f:
        sz = [{(k or "").strip().lower(): (v or "").strip() for k, v in r.items() if k is not None} for r in csv.DictReader(f)]
    print("# Size check (PRIVATE: paste only into goals-PRIVATE.md)\n")
    known = {r.get("segment") for r in rows}
    for r in sz:
        seg = r.get("segment")
        n, sh, per = fnum(r.get("customers_in_area")), fnum(r.get("share_pct")), fnum(r.get("per_customer_year_l"))
        if seg not in known:
            notes.append(f"Size check: '{seg}' is not a segment in segments.csv.")
        if None in (n, sh, per):
            notes.append(f"Size check {seg}: customers_in_area, share_pct and per_customer_year_L must be plain numbers of 0 or more.")
            continue
        rev = n * sh / 100 * per
        line = f"- {seg}: {n:g} customers × {sh:g}% × {per:g} L = {rev:,.2f} L a year"
        ex = r.get("extra_needed_l", "")
        if ex:
            exv = fnum(ex)
            if exv is None:
                notes.append(f"Size check {seg}: extra_needed_L '{ex}' is not a number.")
            else:
                line += f"; extra needed {exv:,.2f} L" + (" (this segment alone cannot carry the target)" if rev < exv else "")
        print(line)
        if sh > 20:
            notes.append(f"Size check {seg}: share {sh:g}% is above Hemant's range (1 to 5% for a new entrant, 10 to 20% established).")
    print("\nOnly for LOCK and TEST segments (Hemant). Check the decision table before using a row.")
    print("\n## Checks\n")
    for x in dict.fromkeys(notes) or ["No problems found."]:
        print("- " + x)


if __name__ == "__main__":
    main()
