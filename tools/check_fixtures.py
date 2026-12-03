#!/usr/bin/env python3
"""Regression check for the 12 test-scenario personas.

Each persona states section totals (for example "### Fixed ($6,779)") above itemized lines.
This script re-adds the line items and fails when a stated total does not match, so the
arithmetic errors found in the 3.1.0 advisory review cannot come back unnoticed. It also
checks the evaluator answer key (`test-scenarios/expected-results.md`) against the personas
and confirms that no persona file contains evaluator-only material.

Usage:  python3 tools/check_fixtures.py          (exit 1 on any failure)
        python3 tools/check_fixtures.py --show   (also print every parsed section)

Fixture conventions the parser relies on (documented in test-scenarios/README.md):
- A section header carries its total in brackets: "(US$1,500/month)", "($2,195)" or
  "(monthly average: $733)". Annual/Irregular sections list yearly amounts; the header gives
  the monthly average, rounded to the nearest dollar.
- Each item line is "- Label: $amount ..." or "- Label: US$amount ...". The first amount after
  the first colon is the item's monthly (or, in Annual sections, yearly) amount.
- A line containing "[not in total]" is context only and is skipped.
- A header may declare "x N months" to state a yearly total for seasonal costs.
"""

from __future__ import annotations

import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
PERSONAS = os.path.join(ROOT, "test-scenarios", "personas")
EXPECTED = os.path.join(ROOT, "test-scenarios", "expected-results.md")

MONEY = re.compile(r"(US)?\$\s?([0-9][0-9,]*(?:\.[0-9]+)?)")
FAIL: list[str] = []


def check(cond: bool, msg: str, show: bool = True) -> None:
    if show or not cond:
        print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        FAIL.append(msg)


def num(s: str) -> float:
    return float(s.replace(",", ""))


def parse_sections(text: str):
    """Yield (header, kind, currency, stated, items) for each ### section in Monthly Expenses."""
    m = re.search(r"^## Monthly Expenses\s*$(.*?)(?=^## )", text, re.M | re.S)
    if not m:
        return []
    body = m.group(1)
    out = []
    for block in re.split(r"(?m)^(?=### )", body):
        if not block.startswith("### "):
            continue
        lines = block.strip().splitlines()
        header = lines[0][4:].strip()
        kind = "annual" if header.lower().startswith("annual") else "monthly"
        bracket = re.search(r"\(([^()]*)\)\s*$", header)
        if not bracket:
            out.append((header, kind, None, None, []))
            continue
        hm = MONEY.search(bracket.group(1))
        currency = "USD" if hm and hm.group(1) else "CAD"
        stated = num(hm.group(2)) if hm else None
        items = []
        for ln in lines[1:]:
            if not ln.startswith("- ") or "[not in total]" in ln:
                continue
            label, _, rest = ln[2:].partition(":")
            am = MONEY.search(rest)
            if not am:
                items.append((label.strip(), None, None))
                continue
            items.append((label.strip(), "USD" if am.group(1) else "CAD", num(am.group(2))))
        out.append((header, kind, currency, stated, items))
    return out


def check_persona(path: str, show: bool) -> dict:
    name = os.path.basename(path)
    text = open(path, encoding="utf-8").read()
    totals = {}
    sections = parse_sections(text)
    check(bool(sections), f"{name}: has a Monthly Expenses section with ### subsections")
    for header, kind, currency, stated, items in sections:
        tag = f"{name} [{header.split('(')[0].strip()}]"
        check(stated is not None, f"{tag}: header states a total")
        missing = [lbl for lbl, cur, amt in items if amt is None]
        check(not missing, f"{tag}: every counted line has an amount or is marked [not in total] {missing or ''}")
        mixed = [lbl for lbl, cur, amt in items if cur and cur != currency]
        check(not mixed, f"{tag}: all counted lines use the header currency {currency} {mixed or ''}")
        s = sum(a for _, _, a in items if a is not None)
        if kind == "annual":
            avg = s / 12
            ok = stated is not None and abs(round(avg) - stated) <= 1
            check(ok, f"{tag}: yearly items {s:,.0f} / 12 = {avg:,.2f}; header says {stated}", show)
            totals[header] = (currency, round(avg), s)
        else:
            ok = stated is not None and abs(s - stated) < 0.5
            check(ok, f"{tag}: items add to {s:,.2f}; header says {stated}", show)
            months = re.search(r"x\s*(\d+)\s*months", header)
            yearly = s * int(months.group(1)) if months else s * 12
            totals[header] = (currency, s, yearly)
        if show:
            for lbl, cur, amt in items:
                print(f"      {lbl}: {cur} {amt}")
    # Debt table: every listed monthly payment should appear once in the expense lines.
    return totals


def debt_rows(text: str):
    rows = []
    m = re.search(r"^## Debts\s*$(.*?)(?=^## )", text, re.M | re.S)
    if not m:
        return rows
    for ln in m.group(1).splitlines():
        if ln.startswith("|") and not ln.startswith("|--") and "Balance" not in ln:
            cells = [c.strip() for c in ln.strip("|").split("|")]
            rows.append(cells)
    return rows


def main(argv: list[str]) -> int:
    show = "--show" in argv
    files = sorted(f for f in os.listdir(PERSONAS) if f.endswith(".md"))
    check(len(files) == 12, f"12 persona files present (found {len(files)})")
    banned = ["expected-results", "Expected result", "answer key", "Evaluator note"]
    for f in files:
        path = os.path.join(PERSONAS, f)
        text = open(path, encoding="utf-8").read()
        check_persona(path, show)
        hits = [b for b in banned if b.lower() in text.lower()]
        check(not hits, f"{f}: contains no evaluator-only material {hits or ''}")
        # Debt table "Total" row must equal the sum of balances.
        rows = debt_rows(text)
        total_rows = [r for r in rows if r and "total" in r[0].lower()]
        if total_rows:
            bal = [MONEY.search(r[1]) for r in rows if r not in total_rows]
            s = sum(num(b.group(2)) for b in bal if b)
            t = num(MONEY.search(total_rows[0][1]).group(2))
            check(abs(s - t) < 0.5, f"{f}: debt table balances add to {s:,.0f}; Total row says {t:,.0f}")

    # Expected-results file: exists, covers 12 cases, and its subtotals match the personas.
    check(os.path.exists(EXPECTED), "test-scenarios/expected-results.md exists")
    if os.path.exists(EXPECTED):
        exp = open(EXPECTED, encoding="utf-8").read()
        cases = re.findall(r"^## Case (\d+)", exp, re.M)
        check(cases == [f"{i:02d}" for i in range(1, 13)], f"expected-results.md has cases 01-12 in order (found {cases})")
        for f in files:
            n = f[:2]
            sec = re.search(rf"^## Case {n}\b(.*?)(?=^## Case |\Z)", exp, re.M | re.S)
            if not sec:
                continue
            body = sec.group(1)
            totals = {}
            for header, kind, currency, stated, items in parse_sections(open(os.path.join(PERSONAS, f), encoding="utf-8").read()):
                s = sum(a for _, _, a in items if a is not None)
                totals[header.split("(")[0].strip()] = round(s / 12) if kind == "annual" else s
            # Each subtotal line in the key is "| <section name> | <amount> |".
            for row in re.findall(r"^\| (Fixed[^|]*|Variable[^|]*|Annual[^|]*|Florida[^|]*|Paid by[^|]*) \| (US)?\$([0-9,.]+)", body, re.M):
                label, _, amt = row
                label = label.strip()
                match = [v for k, v in totals.items() if k == label]
                check(bool(match) and abs(match[0] - num(amt)) < 0.5,
                      f"expected-results Case {n}: '{label}' {amt} matches the persona ({match[0] if match else 'section not found'})")
    print()
    print(f"{len(FAIL)} failure(s)")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
