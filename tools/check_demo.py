#!/usr/bin/env python3
"""Independent checks on the published demo files.

This script reads the generated files (not the model) and re-derives totals, balances and
dates from what a reader sees. It exits non-zero on any failure.

Usage:  python3 tools/check_demo.py [--no-office]
  --no-office  skip the LibreOffice spreadsheet recalculation and PDF text checks
"""

from __future__ import annotations

import csv
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DEMO = os.path.join(ROOT, "demo-sample-plan")
FAIL = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        FAIL.append(msg)


def read(name):
    with open(os.path.join(DEMO, name), encoding="utf-8") as f:
        return f.read()


def money(s):
    s = s.replace("*", "").strip()
    mm = re.search(r"(-?)\$([\d,]+(?:\.\d+)?)", s)
    if not mm:
        return None
    v = float(mm.group(2).replace(",", ""))
    return -v if mm.group(1) else v


def tables(md):
    """Return list of tables, each a list of rows (list of cells), header first."""
    out, cur = [], []
    for line in md.split("\n"):
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r"-+", c) for c in cells):
                continue
            cur.append(cells)
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def find_table(md, first_header):
    for t in tables(md):
        if t[0][0] == first_header:
            yield t


# ---------------------------------------------------------------------------
def check_profile():
    md = read("1-my-profile.md")
    assets_tbl = next(find_table(md, "Asset"))
    assets = [money(r[1]) for r in assets_tbl[1:] if not r[0].startswith("**")]
    total_assets = money(assets_tbl[-1][1])
    check(abs(sum(assets) - total_assets) < 1, f"profile: asset rows sum to total assets ({sum(assets):,.0f})")
    debts_tbl = next(find_table(md, "Debt"))
    debts = [money(r[1]) for r in debts_tbl[1:] if not r[0].startswith("**")]
    total_debts = money(debts_tbl[-1][1])
    check(abs(sum(debts) - total_debts) < 1, f"profile: debt rows sum to total debts ({sum(debts):,.0f})")
    home = next(money(r[1]) for r in assets_tbl if r[0].startswith("Home"))
    mortgage = next(money(r[1]) for r in debts_tbl if r[0] == "Mortgage")
    nw_expected = total_assets - total_debts
    nw_tbl = next(find_table(md, "Line"))
    stated = {r[0].replace("*", ""): money(r[1]) for r in nw_tbl[1:]}
    check(abs(stated["Net worth"] - nw_expected) < 1, f"profile: net worth = assets - debts = {nw_expected:,.0f}")
    excl = (total_assets - home) - (total_debts - mortgage)
    check(abs(stated["Net worth excluding the home and the mortgage"] - excl) < 1,
          f"profile: net worth without home and mortgage = {excl:,.0f}")
    check(abs(stated["Home equity (value minus mortgage)"] - (home - mortgage)) < 1, "profile: home equity = value - mortgage")
    check(nw_expected == 177500 and excl == 54500, "profile: matches the independently worked $177,500 / $54,500")
    check("$1,040" not in md and "-$234,500" not in md, "profile: v3.0 child benefit and net worth errors absent")
    # Child benefit worksheet re-computed from the numbers printed in the profile.
    afni = money(re.search(r"2025 adjusted family net income \(from the CRA notice\): (\$[\d,]+)", md).group(1))
    ccb = 2 * 8157 - (6022 + 0.057 * (afni - 82847))
    stated_ccb = money(next(r[1] for r in next(find_table(md, "Source")) if r[0].startswith("Canada child benefit")))
    check(abs(ccb / 12 - stated_ccb) < 1, f"profile: CCB {stated_ccb:,.0f}/month matches CRA formula ({ccb / 12:,.2f})")
    return {"nw": nw_expected, "excl": excl, "assets": total_assets, "debts": total_debts}


def check_budget():
    md = read("2-my-budget.md")
    inc = next(find_table(md, "Source"))
    inc_total = money(inc[-1][1])
    check(abs(sum(money(r[1]) for r in inc[1:-1]) - inc_total) < 1, "budget: income lines sum to total")
    fixed, var = [t for t in find_table(md, "Category")][:2]
    f_total, v_total = money(fixed[-1][1]), money(var[-1][1])
    check(abs(sum(money(r[1]) for r in fixed[1:-1]) - f_total) < 1, "budget: fixed lines sum to total")
    check(abs(sum(money(r[1]) for r in var[1:-1]) - v_total) < 1, "budget: variable lines sum to total")
    irr = next(find_table(md, "Item"))
    irr_m = money(irr[-1][2])
    check(abs(money(irr[-1][1]) / 12 - irr_m) < 1, "budget: irregular monthly = annual / 12")
    summ = next(t for t in tables(md) if t[0][0] == "" and t[0][1] == "Monthly")
    vals = {r[0].replace("*", ""): money(r[1]) for r in summ[1:]}
    spend = f_total + v_total + irr_m
    check(abs(vals["Total spending"] - spend) < 1, f"budget: total spending = fixed + variable + irregular ({spend:,.0f})")
    check(abs(vals["Monthly result"] - (inc_total - spend)) < 1, f"budget: result = income - spending ({inc_total - spend:,.0f})")
    cuts = next(find_table(md, "Change"))
    check(abs(sum(money(r[1]) for r in cuts[1:-1]) - money(cuts[-1][1])) < 1, "budget: agreed changes sum to total")
    return {"income": inc_total, "spending": spend, "result": inc_total - spend, "cuts": money(cuts[-1][1])}


def check_plan(b):
    md = read("3-my-plan.md")
    alloc = next(find_table(md, "Month"))
    hdr = alloc[0]
    check(hdr[:7] == ["Month", "Free cash", "One-time money", "To Visa", "To reserve", "Visa after", "Reserve after"],
          "plan: allocation table has expected columns")
    visa, reserve = 4200.0, 6800.0
    r = 0.2099 / 12
    paid_off = None
    for row in alloc[1:]:
        free, onetime = money(row[1]), row[2]
        lump = money(onetime) if "refund" in onetime else 0.0
        to_v, to_r = money(row[3]), money(row[4])
        check(abs((to_v + to_r) - (free + (lump or 0))) <= 1,
              f"plan: {row[0]} assigns each dollar once (Visa {to_v:,.0f} + reserve {to_r:,.0f} = free {free:,.0f} + one-time {lump or 0:,.0f})")
        visa = visa * (1 + r)
        visa -= min(visa, 126)
        visa -= to_v
        if "transfer" in onetime:
            reserve += 1400
        if "wills" in onetime:
            reserve += money(onetime)
        reserve += to_r
        check(abs(visa - money(row[5])) <= 2, f"plan: {row[0]} Visa balance re-derived ({visa:,.0f} vs {money(row[5]):,.0f})")
        check(abs(reserve - money(row[6])) <= 2, f"plan: {row[0]} reserve balance re-derived ({reserve:,.0f})")
        if paid_off is None and money(row[5]) == 0:
            paid_off = row[0]
    ms = next(find_table(md, "Milestone"))
    stated = {r[0]: r[1] for r in ms[1:]}
    check(stated["Visa paid off"] == paid_off, f"plan: Visa payoff milestone ({stated['Visa paid off']}) comes from the balance table")
    check(abs(money(re.search(r"spend \*\*(\$[\d,]+) a month more", md).group(1)) + b["result"]) < 1,
          "plan: summary shortfall matches budget")
    # Phase 3 split must sum to the stated totals.
    p3 = next(find_table(md, "Goal"))
    for col in (2, 3):
        parts = sum(money(r[col]) for r in p3[1:-1])
        check(abs(parts - money(p3[-1][col])) <= 1, f"plan: phase 3 column '{p3[0][col]}' sums to its total")
    # Reserve table must end at the target in the stated month.
    target = money(re.search(r"until it reaches (\$[\d,]+)\.", md).group(1))
    res_tbl = next(t for t in tables(md) if t[0][:2] == ["Month", "Free cash to reserve"])
    check(money(res_tbl[-1][2]) == target and res_tbl[-1][0] == stated["Reserve reaches target"],
          "plan: reserve milestone month is the month the balance reaches the target")
    # Debt payoff dates re-derived from balances and payments.
    import math
    def months_to_payoff(bal, rate, pay):
        if rate == 0:
            return math.ceil(bal / pay)
        i = rate / 12
        return math.ceil(-math.log(1 - bal * i / pay) / math.log(1 + i))
    names = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    def label(n):  # n = months after October 2026, 1 = November 2026
        idx = 2026 * 12 + 9 + n
        return f"{names[idx % 12]} {idx // 12}"
    check(stated["Car loan paid off"] == label(months_to_payoff(18400, 0.0649, 420)), "plan: car loan payoff month re-derived")
    check(stated["Student loan paid off"] == label(months_to_payoff(8900, 0.0, 180)), "plan: student loan payoff month re-derived")
    for stale in ["$1,040", "$10,551", "-$234,500", "May 27, 2025", "$751.97"]:
        check(stale not in md, f"plan: stale v3.0 value {stale} absent")
    check("October to December 2026" in md, "plan: OAS figure carries its benefit period")
    return stated


def check_checkin():
    md = read("check-ins/2026-11.md")
    t = next(t for t in tables(md) if t[0] == ["", "Planned", "Actual"])
    vals = {r[0].replace("*", ""): (money(r[1]), money(r[2])) for r in t[1:]}
    diff = next(find_table(md, "Category"))
    delta = sum(money(r[3]) for r in diff[1:])
    check(abs((vals["Spending"][1] - vals["Spending"][0]) - delta) < 1, "check-in: spending variance equals category differences")
    check(abs(vals["Free cash"][1] - (vals["Income"][1] - vals["Spending"][1])) < 1, "check-in: free cash = income - spending")
    bal = next(find_table(md, "Account"))
    visa = {r[0]: r for r in bal[1:]}["Visa"]
    expected = 4200 * (1 + 0.2099 / 12) - 126 - vals["Free cash"][1]
    check(abs(expected - money(visa[3])) <= 2, f"check-in: actual Visa balance re-derived ({expected:,.0f})")


def check_dashboard(p, b, plan):
    h = read("4-my-dashboard.html")
    check(not re.search(r"<script[^>]+src=|<link[^>]+href=\"http|<img[^>]+src=\"http", h, re.I),
          "dashboard: no external scripts, styles or images (works offline)")
    check(h.count("<svg") >= 5 and h.count("<details>") >= 4, "dashboard: charts are inline SVG with data tables")
    for v in [f"${p['nw']:,.0f}", f"${p['excl']:,.0f}", f"-${-b['result']:,.0f}/mo", plan["Visa paid off"], plan["Reserve reaches target"]]:
        check(v in h, f"dashboard: shows {v}")
    check("-$234,500" not in h and "cdn." not in h, "dashboard: v3.0 net worth and CDN absent")


# ---------------------------------------------------------------------------
def soffice():
    return shutil.which("soffice") or shutil.which("libreoffice")


def xlsx_values(path, tmp):
    """Recalculate with LibreOffice and return {sheet: rows} from CSV export of every sheet."""
    out = os.path.join(tmp, "csv")
    os.makedirs(out, exist_ok=True)
    prof = tempfile.mkdtemp()
    subprocess.run([soffice(), f"-env:UserInstallation=file://{prof}", "--headless", "--convert-to",
                    'csv:Text - txt - csv (StarCalc):44,34,76,1,,0,false,true,false,false,false,-1',
                    "--outdir", out, path], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=180)
    shutil.rmtree(prof, ignore_errors=True)
    res = {}
    base = os.path.splitext(os.path.basename(path))[0]
    for f in glob.glob(os.path.join(out, base + "-*.csv")):
        sheet = os.path.splitext(os.path.basename(f))[0][len(base) + 1:]
        with open(f, encoding="utf-8") as fh:
            res[sheet] = list(csv.reader(fh))
    return res


def num(s):
    s = s.replace("$", "").replace(",", "").strip()
    if s.endswith("%"):
        return float(s[:-1]) / 100
    return float(s)


def check_xlsx(p, b):
    import zipfile
    path = os.path.join(DEMO, "shareable", "My-Budget.xlsx")
    with zipfile.ZipFile(path) as z:
        xml = "".join(z.read(n).decode() for n in z.namelist() if n.startswith("xl/worksheets/"))
    formulas = re.findall(r"<f>([^<]*)</f>", xml)
    check(bool(formulas) and not any(re.search(r"\b[A-Za-z]+\.[A-Z]+\d+\b", f) for f in formulas),
          f"xlsx: {len(formulas)} formulas, none use the non-standard Sheet.A1 form")
    if not soffice():
        check(False, "xlsx: LibreOffice not available for recalculation test")
        return
    sys.path.insert(0, HERE)
    import build_demo
    with tempfile.TemporaryDirectory() as tmp:
        # 1. Published file, recalculated.
        vals = xlsx_values(path, tmp)
        s = {r[0]: r[1] for r in vals["Summary"] if len(r) > 1}
        check(not any("#" in v for row in vals["Summary"] for v in row), "xlsx: no error values on Summary after recalculation")
        check(abs(num(s["Monthly income"]) - b["income"]) < 1 and abs(num(s["Monthly spending"]) - b["spending"]) < 1,
              "xlsx: income and spending match the budget")
        check(abs(num(s["Monthly result (income minus spending)"]) - b["result"]) < 1, "xlsx: monthly result matches the budget")
        check(abs(num(s["Net worth"]) - p["nw"]) < 1 and abs(num(s["Net worth without home and mortgage"]) - p["excl"]) < 1,
              "xlsx: net worth figures match the profile")
        # 2. No cached values: LibreOffice must calculate every formula itself.
        nocache = os.path.join(tmp, "nocache.xlsx")
        build_demo.build_xlsx(nocache, include_cached=False)
        s2 = {r[0]: r[1] for r in xlsx_values(nocache, os.path.join(tmp, "a"))["Summary"] if len(r) > 1}
        check(abs(num(s2["Monthly result (income minus spending)"]) - b["result"]) < 1 and abs(num(s2["Net worth"]) - p["nw"]) < 1,
              "xlsx: formulas calculate from scratch (no cached values) to the same totals")
        # 3. Edited expense: groceries +$100 must lower the result by $100.
        edited = os.path.join(tmp, "edited.xlsx")
        build_demo.build_xlsx(edited, include_cached=False, expense_override={"Groceries": 1050})
        s3 = {r[0]: r[1] for r in xlsx_values(edited, os.path.join(tmp, "b"))["Summary"] if len(r) > 1}
        check(abs(num(s3["Monthly spending"]) - (b["spending"] + 100)) < 1
              and abs(num(s3["Monthly result (income minus spending)"]) - (b["result"] - 100)) < 1,
              "xlsx: editing one expense updates spending and the result")


def check_pdfs(p, b, plan):
    if not shutil.which("pdftotext"):
        check(False, "pdf: pdftotext not available")
        return
    def text(name):
        return subprocess.run(["pdftotext", "-layout", os.path.join(DEMO, "shareable", name), "-"],
                              capture_output=True, text=True, check=True).stdout
    prof, bud, pl = text("My-Financial-Profile.pdf"), text("My-Budget.pdf"), text("My-Plan.pdf")
    check(f"${p['nw']:,.0f}" in prof and f"${p['excl']:,.0f}" in prof, "pdf: profile shows both net worth figures")
    check(f"-${-b['result']:,.0f}" in bud and f"${b['income']:,.0f}" in bud, "pdf: budget shows the same income and result")
    check(plan["Visa paid off"] in pl and plan["Reserve reaches target"] in pl, "pdf: plan shows the same milestone dates")
    check("-$234,500" not in prof + pl, "pdf: v3.0 net worth error absent")


def main():
    p = check_profile()
    b = check_budget()
    plan = check_plan(b)
    check_checkin()
    check_dashboard(p, b, plan)
    readme = read("README.txt")
    check("2026-11.md" in readme and "FICTIONAL" in readme, "README.txt: lists the check-in and labels the example")
    check(not os.path.exists(os.path.join(DEMO, "check-ins", "2026-04.md")), "check-ins: stale April 2026 check-in removed")
    # Advisory review 3.1.0 findings 3-5: tax rationale, reserve label, health-claim order.
    every = "".join(read(n) for n in ("2-my-budget.md", "3-my-plan.md", "4-my-dashboard.html")) + read(os.path.join("check-ins", "2026-11.md"))
    check("Sarah's RRSP comes first" not in every and "Sarah&#x27;s RRSP," not in every and "% Sarah's RRSP" not in every,
          "advisory #3: no RRSP-first rationale for Sarah in any output")
    check("Sarah's TFSA" in read("3-my-plan.md") and "29.65%" in read("3-my-plan.md"), "advisory #3: plan explains TFSA choice with both marginal rates")
    check("starter floor" in read("2-my-budget.md").lower() and "starter floor" in read("3-my-plan.md") and "starter floor" in read("4-my-dashboard.html"),
          "advisory #5: 2-month reserve labelled a starter floor in budget, plan and dashboard")
    check("to his plan first" not in every and "her own plan first" in every, "advisory #4: Sarah's own plan pays first for her claims")
    if "--no-office" not in sys.argv:
        check_xlsx(p, b)
        check_pdfs(p, b, plan)
    print(f"\n{len(FAIL)} failure(s)")
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
