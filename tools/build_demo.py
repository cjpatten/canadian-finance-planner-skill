#!/usr/bin/env python3
"""Regenerate every file in demo-sample-plan/ from tools/demo_model.py.

Usage:  python3 tools/build_demo.py [--no-pdf]

Requires Python 3.9+ (standard library). PDF export needs LibreOffice (`soffice`) on PATH.
"""

from __future__ import annotations

import html
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import demo_model as m  # noqa: E402
import demo_text as t  # noqa: E402
import xlsx_lite as xl  # noqa: E402

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "demo-sample-plan")


# ---------------------------------------------------------------------------
# Small Markdown to HTML converter (headings, paragraphs, lists, tables, quotes)
# ---------------------------------------------------------------------------
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)\*(?!\w)", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', s)
    s = s.replace("[x]", "&#9745;").replace("[ ]", "&#9744;")
    return s


def md_to_html(md):
    out, lines, i = [], md.split("\n"), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            out.append(f"<h{level}>{inline(line[level:].strip())}</h{level}>")
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>")
            for r in rows[2:]:
                out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            out.append("</tbody></table>")
        elif line.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i].lstrip("> "))
                i += 1
            out.append(f"<blockquote>{inline(' '.join(buf))}</blockquote>")
        elif re.match(r"^(- |\d+\. )", line):
            tag = "ol" if re.match(r"^\d+\. ", line) else "ul"
            out.append(f"<{tag}>")
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]):
                out.append(f"<li>{inline(re.sub(r'^(- |\d+\. )', '', lines[i]))}</li>")
                i += 1
            out.append(f"</{tag}>")
        else:
            buf = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||> |- |\d+\. )", lines[i]):
                buf.append(lines[i].rstrip())
                i += 1
            out.append(f"<p>{inline(' '.join(b.rstrip() for b in buf))}</p>")
    return "\n".join(out)


PRINT_CSS = """
body { font-family: 'Liberation Sans', Arial, sans-serif; font-size: 10pt; color: #1f2933; margin: 0; }
h1, h2, h3, p, li, td, th { font-family: 'Liberation Sans', Arial, sans-serif; }
td p, th p { margin: 0; }
h1 { font-size: 18pt; color: #0b4f4a; margin: 0 0 6pt; }
h2 { font-size: 13pt; color: #0b4f4a; margin: 14pt 0 4pt; border-bottom: 1px solid #c9d6d4; }
h3 { font-size: 11pt; margin: 10pt 0 4pt; }
table { border-collapse: collapse; width: 100%; margin: 4pt 0 8pt; }
th, td { border: 1px solid #c9d6d4; padding: 3pt 5pt; text-align: left; vertical-align: top; }
th { background: #e8f0ef; }
blockquote { background: #fff7e0; border-left: 4px solid #d9a400; margin: 6pt 0; padding: 4pt 8pt; }
code { font-family: 'Liberation Mono', monospace; font-size: 9pt; }
"""


def html_doc(title, body, css=PRINT_CSS):
    return (f"<!DOCTYPE html><html lang='en-CA'><head><meta charset='utf-8'><title>{html.escape(title)}</title>"
            f"<style>{css}</style></head><body>{body}</body></html>")


# ---------------------------------------------------------------------------
# SVG charts (inline, no network)
# ---------------------------------------------------------------------------
PALETTE = ["#0b6e66", "#c2571a", "#3d5a99", "#8a6d00", "#7a3b69"]


def svg_lines(series, labels, title, width=720, height=260, money=True):
    """series: list of (name, values). labels: x labels (same length)."""
    pad_l, pad_r, pad_t, pad_b = 70, 20, 30, 40
    allv = [v for _, vals in series for v in vals]
    vmin, vmax = min(0, min(allv)), max(allv)
    if vmax == vmin:
        vmax = vmin + 1
    n = len(labels)
    def x(i):
        return pad_l + (width - pad_l - pad_r) * i / max(1, n - 1)
    def y(v):
        return pad_t + (height - pad_t - pad_b) * (1 - (v - vmin) / (vmax - vmin))
    parts = [f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title)}" class="chart">']
    for k in range(5):
        v = vmin + (vmax - vmin) * k / 4
        parts.append(f'<line x1="{pad_l}" x2="{width - pad_r}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#e3e8e8"/>')
        lab = t.d(v) if money else f"{v:,.0f}"
        parts.append(f'<text x="{pad_l - 6}" y="{y(v) + 4:.1f}" text-anchor="end" font-size="11">{lab}</text>')
    step = max(1, n // 8)
    for i in range(0, n, step):
        parts.append(f'<text x="{x(i):.1f}" y="{height - 14}" text-anchor="middle" font-size="11">{html.escape(labels[i])}</text>')
    for si, (name, vals) in enumerate(series):
        pts = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate(vals))
        parts.append(f'<polyline fill="none" stroke="{PALETTE[si]}" stroke-width="2.5" points="{pts}"/>')
        parts.append(f'<rect x="{pad_l + 150 * si}" y="6" width="12" height="12" fill="{PALETTE[si]}"/>'
                     f'<text x="{pad_l + 150 * si + 16}" y="16" font-size="12">{html.escape(name)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def svg_bars(items, title, width=720, bar_h=22):
    """Horizontal bars. items: list of (label, value)."""
    pad_l, pad_r = 230, 80
    height = bar_h * len(items) + 20
    vmax = max(v for _, v in items) or 1
    parts = [f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(title)}" class="chart">']
    for i, (lab, v) in enumerate(items):
        y = 10 + i * bar_h
        w = (width - pad_l - pad_r) * v / vmax
        parts.append(f'<text x="{pad_l - 8}" y="{y + 15}" text-anchor="end" font-size="12">{html.escape(lab)}</text>')
        parts.append(f'<rect x="{pad_l}" y="{y + 3}" width="{w:.1f}" height="{bar_h - 8}" fill="{PALETTE[0]}"/>')
        parts.append(f'<text x="{pad_l + w + 6:.1f}" y="{y + 15}" font-size="12">{t.d(v)}</text>')
    parts.append("</svg>")
    return "".join(parts)


def html_table(headers, rows):
    h = "".join(f"<th>{html.escape(str(c))}</th>" for c in headers)
    b = "".join("<tr>" + "".join(f"<td>{html.escape(str(c))}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>"


def details(summary, inner):
    return f"<details><summary>{html.escape(summary)}</summary>{inner}</details>"


DASH_CSS = PRINT_CSS + """
body { margin: 24px auto; max-width: 980px; padding: 0 16px; font-size: 15px; }
.kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px; margin: 16px 0; }
.kpi { border: 1px solid #c9d6d4; border-radius: 8px; padding: 12px; }
.kpi .v { font-size: 22px; font-weight: bold; color: #0b4f4a; }
.kpi .l { font-size: 13px; color: #52606d; }
.neg { color: #b42318 !important; }
.chart { width: 100%; height: auto; margin: 8px 0; }
section { margin: 28px 0; }
nav a { margin-right: 14px; }
details { margin: 6px 0 12px; } summary { cursor: pointer; color: #0b4f4a; }
.note { font-size: 13px; color: #52606d; }
@media print { details { display: block; } summary { display: none; } }
"""


def dashboard_html():
    rows = m.ROWS
    first30 = rows[:30]
    labels30 = [m.month_label(r.ym, True) for r in first30]
    year_rows = t.year_end_rows()
    nw_labels = ["Oct 2026"] + [str(r.ym[0]) for r in year_rows]
    nw_vals = [m.NET_WORTH] + [round(m.net_worth_from(r.balances)) for r in year_rows]
    debt_rows = [r for r in rows if r.ym[1] in (6, 12)]
    debt_labels = ["Oct 2026"] + [m.month_label(r.ym, True) for r in debt_rows]
    car = [m.DEBTS["car"]["balance"]] + [r.balances["car"] for r in debt_rows]
    student = [m.DEBTS["student"]["balance"]] + [r.balances["student"] for r in debt_rows]
    visa = [m.DEBTS["visa"]["balance"]] + [r.balances["visa"] for r in debt_rows]
    exp_groups = [
        ("Housing (mortgage, tax, insurance)", m.expense("mortgage") + m.expense("property_tax") + m.expense("home_insurance")),
        ("Child care", m.expense("care_lily") + m.expense("care_owen")),
        ("Transportation (loan, insurance, gas)", m.expense("car_loan") + m.expense("auto_insurance") + m.expense("gas")),
        ("Food (groceries, dining, coffee)", m.expense("groceries") + m.expense("dining") + m.expense("coffee")),
        ("Irregular costs (monthly average)", m.IRREGULAR_MONTHLY),
        ("Utilities and phones", m.expense("utilities") + m.expense("phone") + m.expense("internet") + m.expense("streaming")),
        ("Debt payments (Visa, student loan)", m.expense("visa_min") + m.expense("student_loan")),
        ("RESP contributions", m.expense("resp_lily") + m.expense("resp_owen")),
        ("Everything else", 0),
    ]
    other = m.EXPENSES_TOTAL - sum(v for _, v in exp_groups)
    exp_groups[-1] = ("Everything else", other)
    exp_groups.sort(key=lambda x: -x[1])
    visa_done = m.MILESTONES["Visa paid off"]
    reserve_done = m.MILESTONES["Reserve reached its target"]
    p3_first = t.phase3_amount(t.PHASE3_FULL)
    p3_later = t.phase3_amount(t.AFTER_DEBTS)
    grow_vals = []
    for name, rate in (("Savings account (example 2.5%)", 0.025), ("GIC ladder (example 3.5%)", 0.035), ("Balanced ETF (example 6%)", 0.06)):
        r = rate / 12
        fv = 100 * ((1 + r) ** 240 - 1) / r
        grow_vals.append((name, round(fv)))

    kpi = lambda v, l, neg=False: f'<div class="kpi"><div class="v{" neg" if neg else ""}">{v}</div><div class="l">{html.escape(l)}</div></div>'
    body = [
        "<h1>Marcus and Sarah Chen: financial dashboard</h1>",
        "<blockquote><strong>Fictional example.</strong> Balances as of "
        f"{m.AS_OF}; prepared {m.PREPARED}. Government figures carry the period they apply to. "
        "This file works offline: charts are drawn in the page and every chart has a data table.</blockquote>",
        '<nav><a href="1-my-profile.md">Profile</a><a href="2-my-budget.md">Budget</a>'
        '<a href="3-my-plan.md">Plan</a><a href="check-ins/2026-11.md">November check-in</a></nav>',
        '<div class="kpis">',
        kpi(t.d(m.NET_WORTH), "Net worth (home at market value, all debts subtracted once)"),
        kpi(t.d(m.NET_WORTH_EXCL_HOME), "Net worth without home and mortgage"),
        kpi(t.d(m.BASELINE_SURPLUS) + "/mo", "Monthly result before the plan", m.BASELINE_SURPLUS < 0),
        kpi(t.d(m.BASELINE_SURPLUS + m.CUTS_TOTAL) + "/mo", "Monthly result after agreed changes"),
        kpi(m.month_label(visa_done), "Visa paid off (projected)"),
        kpi(m.month_label(reserve_done), f"Reserve reaches its {t.d(m.RESERVE_TARGET)} starter floor (projected)"),
        "</div>",

        "<section><h2>Where the money goes</h2>",
        svg_bars(exp_groups, "Monthly spending by category"),
        f'<p class="note">Total spending {t.d(m.EXPENSES_TOTAL)} against income {t.d(m.INCOME_TOTAL)} '
        f'(take-home pay plus a {t.d(m.CCB_NOW)} child benefit based on 2025 family net income).</p>',
        details("Data table", html_table(["Category", "Monthly"], [[a, t.d(b)] for a, b in exp_groups])),
        "</section>",

        "<section><h2>Visa and reserve, first 30 months</h2>",
        svg_lines([("Visa balance", [r.balances["visa"] for r in first30]),
                   ("Reserve balance", [r.balances["reserve"] for r in first30])], labels30, "Visa and reserve balances"),
        '<p class="note">Each month\'s free cash goes to one place: the Visa until it is paid, then the reserve. '
        "The reserve drop in January 2027 is the wills payment; the May 2027 jump is the tax refund.</p>",
        details("Data table", html_table(["Month", "Free cash", "To Visa", "To reserve", "Visa", "Reserve"],
                [[m.month_label(r.ym), t.d(r.surplus), t.d(r.allocations.get("visa_extra", 0)),
                  t.d(r.allocations.get("reserve", 0)), t.d(r.balances["visa"]), t.d(r.balances["reserve"])] for r in first30])),
        "</section>",

        "<section><h2>Debt balances</h2>",
        svg_lines([("Car loan", car), ("Student loan", student), ("Visa", visa)], debt_labels, "Debt balances"),
        details("Data table", html_table(["Date", "Car loan", "Student loan", "Visa"],
                [[debt_labels[i], t.d(car[i]), t.d(student[i]), t.d(visa[i])] for i in range(len(debt_labels))])),
        "</section>",

        "<section><h2>Net worth projection (year-end)</h2>",
        svg_lines([("Net worth", nw_vals)], nw_labels, "Net worth projection"),
        '<p class="note">Home held at $535,000; vehicles lose about 15% a year; invested balances grow at an '
        "illustrative 5%. Not a forecast.</p>",
        details("Data table", html_table(["Date", "Net worth"], [[a, t.d(b)] for a, b in zip(nw_labels, nw_vals)])),
        "</section>",

        "<section><h2>Monthly allocation by phase</h2>",
        html_table(["Phase", "Period", "Free cash goes to"], [
            ["1. Stabilize", f"{m.month_label(m.START)} to {m.month_label(visa_done)}", "Visa (after wills, insurance and Owen's RESP increase)"],
            ["2. Build", f"{m.month_label(m.add_months(visa_done, 1))} to {m.month_label(reserve_done)}", f"Reserve to the {t.d(m.RESERVE_TARGET)} starter floor ({m.RESERVE_FULL_MONTHS}-month goal: {t.d(m.RESERVE_FULL)})"],
            ["3. Grow", f"From {m.month_label(t.PHASE3_FULL)}",
             f"{t.d(p3_first)}/month, rising to {t.d(p3_later)} from {m.month_label(t.AFTER_DEBTS)}: "
             + ", ".join(f"{int(s * 100)}% {lbl}" for _, lbl, s in m.PHASE3_SPLIT)],
        ]),
        "</section>",

        "<section><h2>Benefits check</h2>",
        html_table(["Benefit", "Amount", "Basis"], [
            ["Canada child benefit", f"{t.d(m.CCB_NOW)}/month", "July 2026 to June 2027, from 2025 adjusted family net income"],
            ["Canada Groceries and Essentials Benefit", "$0", "Fully phased out at this income"],
            ["Canada Education Savings Grant", "$500/yr Lily; $250/yr Owen, rising to $500 from 2027", "20% of RESP contributions"],
            ["Ontario $22/day child care", "Not yet used", "Owen's daycare is not enrolled; upside not counted"],
        ]),
        "</section>",

        "<section><h2>Protection gaps</h2>",
        html_table(["", "Marcus", "Sarah"], [
            ["Life insurance to buy (DIME, rounded)", t.d(m.DIME["marcus"]["gap"]), t.d(m.DIME["sarah"]["gap"])],
            ["Disability coverage", "Group: 100% for 15 weeks, then 66%", "None: individual policy recommended"],
            ["Will and powers of attorney", "None", "None"],
        ]),
        "</section>",

        "<section><h2>CPP timing (statement estimates, today's dollars)</h2>",
        html_table(["Start age", "Marcus", "Sarah"], [
            ["60", t.d(m.cpp_at(60, 950)), t.d(m.cpp_at(60, 600))],
            ["65", "$950", "$600"],
            ["70", t.d(m.cpp_at(70, 950)), t.d(m.cpp_at(70, 600))],
        ]),
        f'<p class="note">Break-even versus 65: about age {m.breakeven(950, 60):.0f} for starting at 60, about '
        f'{m.breakeven(950, 70):.0f} for starting at 70.</p>',
        "</section>",

        "<section><h2>How $100 a month could grow over 20 years</h2>",
        svg_bars(grow_vals, "Growth of $100 a month for 20 years"),
        '<p class="note">Example rates only, not current quotes or forecasts. Check current savings, GIC and fund '
        "rates before choosing. Contributions total $24,000.</p>",
        "</section>",

        "<section><h2>Key dates</h2>",
        html_table(["Date", "What"], [
            ["November 2026", "Agreed changes start; Sarah submits Form T1213"],
            ["January 2027", "Wills signed; Owen's RESP rises to $208/month; 2027 TFSA limit adds $7,500 each"],
            ["March 1, 2027", "RRSP deadline for 2026"],
            ["April 30, 2027", "2026 tax returns due"],
            ["June 2027", "Mortgage term ends"],
            ["July 2027", "Child benefit recalculated from 2026 income"],
        ]),
        "</section>",

        "<section><h2>Sources</h2><ul>",
        "".join(f'<li><a href="{u}">{html.escape(ti)}</a></li>' for ti, u in t.SOURCES),
        "</ul><p class=\"note\">Education and planning support only; not licensed financial, tax, legal or insurance advice.</p></section>",
    ]
    return html_doc("Chen family dashboard (fictional example)", "\n".join(body), DASH_CSS)


# ---------------------------------------------------------------------------
# Spreadsheet
# ---------------------------------------------------------------------------
def build_xlsx(path, include_cached=True, expense_override=None):
    inc = xl.Sheet("Income")
    inc.widths = {1: 34, 2: 14, 3: 14}
    inc.set("A1", "Source", xl.STYLE_BOLD); inc.set("B1", "Monthly", xl.STYLE_BOLD); inc.set("C1", "Annual", xl.STYLE_BOLD)
    items = [(lbl, a) for _, lbl, a, _ in m.INCOME] + [("Canada child benefit", m.CCB_NOW)]
    for i, (lbl, a) in enumerate(items, 2):
        inc.set(f"A{i}", lbl); inc.set(f"B{i}", a, xl.STYLE_MONEY); inc.set(f"C{i}", f"=B{i}*12", xl.STYLE_MONEY, a * 12)
    last = len(items) + 1
    tot = last + 1
    inc.set(f"A{tot}", "Total income", xl.STYLE_BOLD)
    inc.set(f"B{tot}", f"=SUM(B2:B{last})", xl.STYLE_MONEY_BOLD, m.INCOME_TOTAL)
    inc.set(f"C{tot}", f"=B{tot}*12", xl.STYLE_MONEY_BOLD, m.INCOME_TOTAL * 12)
    inc_total_ref = f"Income!B{tot}"

    ex = xl.Sheet("Expenses")
    ex.widths = {1: 40, 2: 12, 3: 14}
    ex.set("A1", "Category", xl.STYLE_BOLD); ex.set("B1", "Group", xl.STYLE_BOLD); ex.set("C1", "Monthly", xl.STYLE_BOLD)
    lines = [(l.label, l.group, l.amount) for l in m.EXPENSES] + [("Irregular costs (monthly average)", "irregular", m.IRREGULAR_MONTHLY)]
    expense_override = expense_override or {}
    for i, (lbl, g, a) in enumerate(lines, 2):
        ex.set(f"A{i}", lbl); ex.set(f"B{i}", g); ex.set(f"C{i}", expense_override.get(lbl, a), xl.STYLE_MONEY)
    last_e = len(lines) + 1
    tot_e = last_e + 1
    exp_total = sum(expense_override.get(lbl, a) for lbl, _, a in lines)
    ex.set(f"A{tot_e}", "Total spending", xl.STYLE_BOLD)
    ex.set(f"C{tot_e}", f"=SUM(C2:C{last_e})", xl.STYLE_MONEY_BOLD, exp_total)
    ex_total_ref = f"Expenses!C{tot_e}"

    db = xl.Sheet("Debts")
    db.widths = {1: 22, 2: 14, 3: 10, 4: 14, 5: 20}
    for c, h in zip("ABCDE", ["Debt", "Balance", "Rate", "Payment", "Projected payoff"]):
        db.set(f"{c}1", h, xl.STYLE_BOLD)
    payoff = {"visa": m.MILESTONES["Visa paid off"], "car": m.MILESTONES["Car loan paid off"],
              "student": m.MILESTONES["Student loan paid off"]}
    for i, k in enumerate(["mortgage", "car", "visa", "student"], 2):
        dd = m.DEBTS[k]
        db.set(f"A{i}", dd["label"]); db.set(f"B{i}", dd["balance"], xl.STYLE_MONEY)
        db.set(f"C{i}", dd["rate"], xl.STYLE_PCT); db.set(f"D{i}", dd["payment"], xl.STYLE_MONEY)
        db.set(f"E{i}", m.month_label(payoff[k]) if k in payoff else "Term ends June 2027")
    db.set("A6", "Total debts", xl.STYLE_BOLD)
    db.set("B6", "=SUM(B2:B5)", xl.STYLE_MONEY_BOLD, m.LIABILITIES_TOTAL)

    nw = xl.Sheet("NetWorth")
    nw.widths = {1: 44, 2: 14}
    nw.set("A1", "Asset", xl.STYLE_BOLD); nw.set("B1", "Value", xl.STYLE_BOLD)
    assets = ([(lbl, v) for _, lbl, v, _ in m.CASH] + [(lbl, v) for _, lbl, v, _ in m.REGISTERED]
              + [(lbl, v) for _, lbl, v in m.VEHICLES] + [("Home (market value)", m.HOME_VALUE)])
    for i, (lbl, v) in enumerate(assets, 2):
        nw.set(f"A{i}", lbl); nw.set(f"B{i}", v, xl.STYLE_MONEY)
    la = len(assets) + 1
    r_ta, r_td, r_nw, r_home, r_mort, r_ex = la + 1, la + 2, la + 3, la + 4, la + 5, la + 6
    home_row = la
    nw.set(f"A{r_ta}", "Total assets", xl.STYLE_BOLD); nw.set(f"B{r_ta}", f"=SUM(B2:B{la})", xl.STYLE_MONEY_BOLD, m.ASSETS_TOTAL)
    nw.set(f"A{r_td}", "Total debts", xl.STYLE_BOLD); nw.set(f"B{r_td}", "=Debts!B6", xl.STYLE_MONEY_BOLD, m.LIABILITIES_TOTAL)
    nw.set(f"A{r_nw}", "Net worth", xl.STYLE_BOLD); nw.set(f"B{r_nw}", f"=B{r_ta}-B{r_td}", xl.STYLE_MONEY_BOLD, m.NET_WORTH)
    nw.set(f"A{r_home}", "Home equity (home value minus mortgage)"); nw.set(f"B{r_home}", f"=B{home_row}-Debts!B2", xl.STYLE_MONEY, m.HOME_EQUITY)
    nw.set(f"A{r_mort}", "Check: net worth without home + home equity"); nw.set(f"B{r_mort}", f"=B{r_ex}+B{r_home}", xl.STYLE_MONEY, m.NET_WORTH)
    nw.set(f"A{r_ex}", "Net worth without home and mortgage"); nw.set(f"B{r_ex}", f"=(B{r_ta}-B{home_row})-(B{r_td}-Debts!B2)", xl.STYLE_MONEY, m.NET_WORTH_EXCL_HOME)

    su = xl.Sheet("Summary")
    su.widths = {1: 44, 2: 14}
    su.set("A1", "Chen family budget summary (fictional example)", xl.STYLE_BOLD)
    su.set("A2", f"Balances as of {m.AS_OF}. Change any amount on Income or Expenses; these totals update.")
    surplus = m.INCOME_TOTAL - exp_total
    rows = [
        ("Monthly income", f"={inc_total_ref}", m.INCOME_TOTAL, xl.STYLE_MONEY),
        ("Monthly spending", f"={ex_total_ref}", exp_total, xl.STYLE_MONEY),
        ("Monthly result (income minus spending)", "=B4-B5", surplus, xl.STYLE_MONEY_BOLD),
        ("Annual result", "=B6*12", surplus * 12, xl.STYLE_MONEY),
        ("Result as % of income", "=B6/B4", round(surplus / m.INCOME_TOTAL, 6), xl.STYLE_PCT),
        ("Net worth", f"=NetWorth!B{r_nw}", m.NET_WORTH, xl.STYLE_MONEY_BOLD),
        ("Net worth without home and mortgage", f"=NetWorth!B{r_ex}", m.NET_WORTH_EXCL_HOME, xl.STYLE_MONEY),
    ]
    su.set("A3", "Measure", xl.STYLE_BOLD); su.set("B3", "Value", xl.STYLE_BOLD)
    for i, (lbl, f, cached, style) in enumerate(rows, 4):
        su.set(f"A{i}", lbl); su.set(f"B{i}", f, style, cached)
    xl.write(path, [su, inc, ex, db, nw], include_cached=include_cached)
    return {"income": m.INCOME_TOTAL, "spending": exp_total, "surplus": surplus,
            "net_worth": m.NET_WORTH, "nw_excl_home": m.NET_WORTH_EXCL_HOME}


# ---------------------------------------------------------------------------
def soffice_pdf(html_files, outdir):
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if not exe:
        raise SystemExit("LibreOffice (soffice) not found; rerun with --no-pdf")
    with tempfile.TemporaryDirectory() as prof:
        cmd = [exe, f"-env:UserInstallation=file://{prof}", "--headless", "--convert-to",
               "pdf:writer_pdf_Export", "--infilter=HTML (StarWriter)", "--outdir", outdir] + html_files
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    no_pdf = "--no-pdf" in sys.argv
    docs = {
        "1-my-profile.md": t.profile_md(),
        "2-my-budget.md": t.budget_md(),
        "3-my-plan.md": t.plan_md(),
    }
    for name, text in docs.items():
        write(os.path.join(OUT, name), text)
    old_checkin = os.path.join(OUT, "check-ins", "2026-04.md")
    if os.path.exists(old_checkin):
        os.remove(old_checkin)
    write(os.path.join(OUT, "check-ins", "2026-11.md"), t.checkin_md())
    write(os.path.join(OUT, "README.txt"), t.readme_txt())
    write(os.path.join(OUT, "4-my-dashboard.html"), dashboard_html())
    share = os.path.join(OUT, "shareable")
    os.makedirs(share, exist_ok=True)
    build_xlsx(os.path.join(share, "My-Budget.xlsx"))
    if not no_pdf:
        with tempfile.TemporaryDirectory() as tmp:
            names = {"1-my-profile.md": "My-Financial-Profile", "2-my-budget.md": "My-Budget", "3-my-plan.md": "My-Plan"}
            files = []
            for src, dst in names.items():
                p = os.path.join(tmp, dst + ".html")
                write(p, html_doc(dst, md_to_html(docs[src])))
                files.append(p)
            soffice_pdf(files, tmp)
            for dst in names.values():
                shutil.copyfile(os.path.join(tmp, dst + ".pdf"), os.path.join(share, dst + ".pdf"))
    print("Demo regenerated in", OUT)


if __name__ == "__main__":
    main()
