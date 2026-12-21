"""Copperleaf's month-end receivables report.

Follows work/month-end/instructions.md exactly and writes
work/month-end/october-report.md. The report is a draft: this script sends
nothing and changes none of its inputs (policy 5.3; the instructions'
"never" list).

Usage:
    python build_report.py 2026-11-02
"""

import csv
import re
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent   # work/month-end/
REPO = HERE.parents[2]                   # repo root; the inputs live in copperleaf/


def read_rows(path: Path, key_col: str) -> list[dict]:
    # Filter blank lines so a stray empty row can never become a phantom
    # invoice or payment and skew a total.
    with path.open(encoding="utf-8-sig", newline="") as f:
        return [r for r in csv.DictReader(f) if r.get(key_col, "").strip()]


def money(d: Decimal) -> str:
    # Two places everywhere: the figures get checked to the cent, and a
    # rounding surprise is the last thing a checked total should produce.
    return f"{d:,.2f}"


# ---------------------------------------------------------------- inputs ----
INV = read_rows(REPO / "copperleaf" / "invoices.csv", "invoice_no")
PAY = read_rows(REPO / "copperleaf" / "payments-week-44.csv", "payment_id")
CUST = read_rows(REPO / "copperleaf" / "customers.csv", "customer_id")
CONF = read_rows(HERE / "corrections.csv", "payment_id")
POLICY_FILE = REPO / "copperleaf" / "policies" / "credit-and-collections-policy.md"

run_date = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date(2026, 11, 2)

# Read the policy version here, before the report is written, so the header
# names the version actually on disk, not one the script was written against.
_match = re.search(r"^\|\s*Version\s*\|\s*([0-9.]+)", POLICY_FILE.read_text(encoding="utf-8"), re.MULTILINE)
policy_version = _match.group(1) if _match else "unidentified — check the policy file"

cust = {r["customer_id"]: {"name": r["name"], "limit": Decimal(r["credit_limit"])}
        for r in CUST}
name_to_id = {v["name"]: k for k, v in cust.items()}

inv: dict[str, dict] = {}
for r in INV:
    inv[r["invoice_no"]] = {
        "no": r["invoice_no"],
        "cust": r["customer_id"],
        "due": date.fromisoformat(r["due_date"]),
        # Open position as the files stand; this run's applications come off it.
        "open": Decimal(r["amount"]) - Decimal(r["amount_paid"]),
        "disputed": r["status"] == "Disputed",
    }

corrections_by_payment: dict[str, list[dict]] = {}
for r in CONF:
    corrections_by_payment.setdefault(r["payment_id"], []).append(r)

# ------------------------------------------------- apply the week's money ----
# A payment applies only when a person vouched for it: either the files match
# it to one open invoice exactly, or corrections.csv confirms where it goes
# (policy 8.1). Anything else is held, because a wrong guess would silently
# corrupt next month's report.

# The open balance still includes a disputed invoice: it is owed, it is only kept
# out of the *age bands* (policy 6.2), not out of the total. So open before/now
# include it, and the disputed total is broken out on its own so the bands +
# disputed reconcile to open now.
open_before = sum(i["open"] for i in inv.values())

exact_applied = Decimal(0)
confirmed_applied = Decimal(0)
unallocated: list[tuple[dict, Decimal, str]] = []
conf_issues: list[str] = []

for p in sorted(PAY, key=lambda r: (r["date_received"], r["payment_id"])):
    # Date order: if two payments point at the same invoice, the earlier
    # one is the one that got there first, and the later one is held
    # instead of quietly overpaying the invoice.
    pid, amount, ref = p["payment_id"], Decimal(p["amount"]), p["reference"].strip()
    cid = name_to_id.get(p["payer_name"])
    target = inv.get(ref) if " " not in ref else None
    is_exact = (
        cid is not None
        and target is not None
        and target["cust"] == cid
        and not target["disputed"]
        and target["open"] > 0
        and amount == target["open"]
    )

    if is_exact:
        target["open"] -= amount
        exact_applied += amount
        continue

    applied_here = Decimal(0)
    # Corrections are a person's confirmation, so the script follows them
    # even where the files would not, but flags any row the data can't
    # support so a person sees it instead of a total quietly absorbing it.
    for c in corrections_by_payment.get(pid, []):
        t = inv.get(c["invoice_no"])
        c_amount = Decimal(c["amount"])
        if t is None or t["disputed"]:
            conf_issues.append(
                f"correction {pid}: {c['invoice_no']} is not an open invoice, "
                f"{money(c_amount)} not applied")
            continue
        usable = t["open"]
        if c_amount > usable:
            conf_issues.append(
                f"correction {pid}: {c['invoice_no']} is only open for "
                f"{money(usable)}, not {money(c_amount)}")
        applied_here += min(c_amount, usable)
        t["open"] -= min(c_amount, usable)
    confirmed_applied += applied_here

    kept = amount - applied_here
    if kept > 0:
        if cid is None:
            reason = "payer not in the customer list"
        elif applied_here > 0:
            # Checked before the invoice's open position: a confirmed partial
            # application leaves the invoice partly or fully paid by design,
            # which is not a duplicate, it is the remainder Rosa said to hold.
            reason = (f"part confirmed in corrections.csv ({money(applied_here)} applied); "
                      "remainder held (policy 8.1)")
        elif target is None or " " in ref:
            reason = "reference does not match an open invoice"
        elif target["disputed"]:
            reason = "points at a disputed invoice; not applied while disputed (policy 6.2)"
        elif target["open"] <= 0:
            reason = "invoice already paid — duplicate payment (policy 8.1)"
        else:
            reason = "not confirmed by a person; held as unallocated (policy 8.1)"
        unallocated.append((p, kept, reason))

applied = exact_applied + confirmed_applied
open_now = open_before - applied
unallocated_total = sum(kept for _, kept, _ in unallocated)

# ------------------------------------------------- age the open invoices ----
# Disputed invoices stay out of the bands: they are still owed, but they are
# out of the chase while disputed (policy 6.2), so they carry their own total
# instead of dressing up an age band.

bands = {"not yet due": Decimal(0), "1-30": Decimal(0), "31-60": Decimal(0),
         "61-90": Decimal(0), "over 90": Decimal(0)}
disputed_total = Decimal(0)
final_notice: list[dict] = []   # 45 days, the stage just before a hold
oldest_days: dict[str, tuple[int, str]] = {}
for i in inv.values():
    if i["disputed"]:
        disputed_total += i["open"]
        continue
    days = (run_date - i["due"]).days
    key = ("not yet due" if days < 1 else "1-30" if days <= 30 else
           "31-60" if days <= 60 else "61-90" if days <= 90 else "over 90")
    bands[key] += i["open"]
    if i["open"] <= 0:
        continue
    cid = i["cust"]
    if days > oldest_days.get(cid, (0, ""))[0]:
        oldest_days[cid] = (days, i["no"])
    # 45 days and over is already a hold (60) or past one, so the final
    # notice list stops at 59: those invoices belong to the hold section.
    if 45 <= days < 60:
        final_notice.append(i)

# ------------------------------------------------- balances and holds --------
# A balance counts everything owed, due or not (policy 3.1 and the policy's
# own words), and a disputed debt is still owed while it is being settled.
bal: dict[str, Decimal] = {cid: Decimal(0) for cid in cust}
for i in inv.values():
    bal[i["cust"]] += i["open"]

shares = {cid: (bal[cid] / cust[cid]["limit"]).quantize(Decimal("0.001"))
          for cid in cust}

top5 = sorted((cid for cid in bal if bal[cid] > 0),
              key=lambda c: bal[c], reverse=True)[:5]

# Hold is a rule, not a judgement (policy 4.1): the report names the exact
# figure that crossed each line, so the approver can see why it is on hold.
holds: list[tuple[str, str]] = []
for cid, (days, no) in oldest_days.items():
    if days > 60:
        holds.append((cid, f"line 1: oldest open invoice {no} is {days} days overdue (more than 60)"))
over_limit = {cid for cid in cust if bal[cid] > cust[cid]["limit"] * Decimal("1.10")}
for cid in sorted(over_limit):
    holds.append((cid, f"line 2: balance {money(bal[cid])} is more than 110 percent of the "
                       f"limit {money(cust[cid]['limit'])}"))
holds.sort(key=lambda h: cust[h[0]]["name"])

# The two "closest but not there" figures: they show how much runway each
# trigger has left, which is what a morning check actually watches.
# Measured over every open invoice, not per customer: a customer already on
# hold for one old invoice can still have another that is the closest runner-up.
near_days = max(
    (((run_date - i["due"]).days, i["no"], i["cust"])
     for i in inv.values()
     if not i["disputed"] and i["open"] > 0 and (run_date - i["due"]).days <= 60),
    default=None, key=lambda t: t[0])
near_share = max((cid for cid in cust if cid not in over_limit and bal[cid] > 0),
                 default=None, key=lambda c: shares[c])

# ------------------------------------------------- write the draft report ----
m = []
m.append("# Copperleaf Supply — month-end receivables report (October)")
m.append("")
m.append(f"**Run date:** {run_date:%A} {run_date.day} {run_date:%B} {run_date.year}  ")
m.append("**Inputs:** `copperleaf/invoices.csv`, `copperleaf/payments-week-44.csv`, "
         f"`copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` "
         f"(version {policy_version}), `work/month-end/corrections.csv` (every row a person confirmed)  ")
m.append("**Made by:** `work/month-end/build_report.py`")
m.append("")
m.append("## Control totals")
m.append("")
m.append("| | Amount |")
m.append("| :--- | ---: |")
m.append(f"| Open before payments | {money(open_before)} |")
m.append(f"| Applied this run (exact matches {money(exact_applied)} + confirmed corrections "
         f"{money(confirmed_applied)}) | {money(applied)} |")
m.append(f"| Open now | {money(open_now)} |")
m.append(f"| Unallocated | {money(unallocated_total)} |")
m.append("")
m.append("## Totals by band (disputed kept out)")
m.append("")
m.append("| Band | Total |")
m.append("| :--- | ---: |")
for name in ("not yet due", "1-30", "31-60", "61-90", "over 90"):
    m.append(f"| {name} | {money(bands[name])} |")
m.append("")
m.append("## Disputed (kept out of the bands, policy 6.2)")
m.append("")
m.append("| Invoice | Customer | Amount |")
m.append("| :--- | :--- | ---: |")
for i in sorted((i for i in inv.values() if i["disputed"]), key=lambda i: i["no"]):
    m.append(f"| {i['no']} | {cust[i['cust']]['name']} | {money(i['open'])} |")
m.append(f"| **Total disputed** | | **{money(disputed_total)}** |")
m.append("")
m.append("## Unallocated payments (policy 8.1 — never applied by guesswork)")
m.append("")
m.append("| Payment | Payer | Amount held | Reference | Why |")
m.append("| :--- | :--- | ---: | :--- | :--- |")
for p, kept, reason in unallocated:
    m.append(f"| {p['payment_id']} | {p['payer_name']} | {money(kept)} | "
             f"{p['reference']} | {reason} |")
m.append(f"| **Total** | | **{money(unallocated_total)}** | | |")
m.append("")
m.append("A person contacts these customers within 5 working days (policy 8.2).")
m.append("")
m.append("## Five largest balances against credit limits")
m.append("")
m.append("| Customer | Balance | Credit limit | Balance as share of limit |")
m.append("| :--- | ---: | ---: | ---: |")
for cid in top5:
    m.append(f"| {cust[cid]['name']} | {money(bal[cid])} | {money(cust[cid]['limit'])} | "
             f"{shares[cid] * 100:.1f}% |")
m.append("")
m.append("## Accounts meeting the hold rule (policy 4.1)")
m.append("")
if holds:
    m.append("| Customer | The 4.1 line it meets | The figure that triggers it |")
    m.append("| :--- | :--- | :--- |")
    for cid, line in holds:
        if "line 1" in line:
            fig = f"{oldest_days[cid][0]} days overdue"
        else:
            fig = f"balance {money(bal[cid])} against a limit of {money(cust[cid]['limit'])} " \
                  f"({shares[cid] * 100:.1f}%)"
        m.append(f"| {cust[cid]['name']} | {line} | {fig} |")
else:
    m.append("None. No account meets either 4.1 line this run.")
m.append("")
m.append("Closest to each trigger without meeting it:")
m.append("")
if near_days and near_days[0] >= 1:
    m.append(f"- Oldest open invoice under 60 days: {near_days[1]} "
             f"({cust[near_days[2]]['name']}), {near_days[0]} days overdue — "
             f"{60 - near_days[0]} days of runway before the account goes on hold.")
elif near_days:
    m.append("- Oldest open invoice under 60 days: no open invoice is past due yet; "
             "the closest is due today or is still not due.")
else:
    m.append("- Oldest open invoice under 60 days: none.")
if near_share:
    m.append(f"- Highest balance as a share of its limit: {cust[near_share]['name']} at "
             f"{shares[near_share] * 100:.1f}% — the limit allows up to 110 percent before "
             f"the account goes on hold.")
else:
    m.append("- Highest balance as a share of its limit: none.")
m.append("")
m.append("## Invoices at the 45-day final-notice stage (policy 5.1)")
m.append("")
if final_notice:
    m.append("| Invoice | Customer | Days overdue | Amount |")
    m.append("| :--- | :--- | ---: | ---: |")
    for i in sorted(final_notice, key=lambda i: i["no"]):
        m.append(f"| {i['no']} | {cust[i['cust']]['name']} | "
                 f"{(run_date - i['due']).days} | {money(i['open'])} |")
    m.append("")
    m.append("Invoices over 60 days are not here: they are already past this stage, on the "
             "hold list above.")
else:
    m.append("None this run.")
m.append("")
m.append("## Needs a person")
m.append("")
if unallocated:
    m.append(f"- The {len(unallocated)} unallocated payments above: the Credit Controller "
             "contacts each customer within 5 working days (policy 8.2).")
if holds:
    names = ", ".join(cust[c]["name"] for c, _ in holds)
    verb = "meets" if len(holds) == 1 else "meet"
    m.append(f"- {names} {verb} policy 4.1: the Credit Controller proposes the hold, the "
             "Finance Manager approves it (policy 4.3); an account over 10,000 limit "
             "means the Owner is told the same day.")
if final_notice:
    m.append("- Each invoice on the 45-day list gets a final notice the Finance Manager "
             "signs (policy 5.1, 11).")
for issue in conf_issues:
    m.append(f"- {issue}")
if not (unallocated or holds or final_notice or conf_issues):
    m.append("- Nothing beyond the sections above.")
m.append("")
m.append("*Draft, not sent: a person reads and signs every customer message (policy 5.3).*")
m.append("")

out = HERE / "october-report.md"
out.write_text("\n".join(m), encoding="utf-8")
print(f"wrote {out}")
print(f"open before {money(open_before)} | applied {money(applied)} | "
      f"open now {money(open_now)} | unallocated {money(unallocated_total)}")
