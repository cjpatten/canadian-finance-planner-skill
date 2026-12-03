#!/usr/bin/env python3
"""Working checks for the financial-planner skill.

Five deterministic worksheets. Each reads one JSON object from standard input (or from a file
named on the command line), prints its working and exits. Nothing is saved, nothing is fetched.

    python3 scripts/plan_checks.py rrsp   < input.json   # RRSP room ledger
    python3 scripts/plan_checks.py tfsa   < input.json   # TFSA room ledger
    python3 scripts/plan_checks.py tax    < input.json   # household tax, baseline vs proposal
    python3 scripts/plan_checks.py cover  < input.json   # life cover gap, minimum and target
    python3 scripts/plan_checks.py cash   < input.json   # cash timing: running balance to a date
    python3 scripts/plan_checks.py example rrsp          # print a sample input

Prefer a here-document so personal figures never land in a file:

    python3 scripts/plan_checks.py rrsp <<'EOF'
    {"as_of": "2026-04-30", "figure_basis": "notice", "room": 9000, "room_kind": "available",
     "contributions": [{"date": "2026-04-10", "amount": 5000, "reflected": false}],
     "deposits_complete": true}
    EOF

An unknown input gives an unknown result. The worksheets never print a contribution ceiling,
a tax saving or a refund that depends on a figure nobody has confirmed.

Bracket tables are read from references/provincial-rules.md (2026 tax year) so the script and
the skill share one copy. Other dated figures are listed in FIGURES below and are checked
against references/current-figures.md by the repository tests. The manual equivalent of every
command is in references/working-checks.md.
"""

from __future__ import annotations

import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REFS = os.path.join(os.path.dirname(HERE), "references")

# Dated figures used by the worksheets. Each must match references/current-figures.md.
FIGURES = {
    "rrsp_dollar_limit": {2025: 32490, 2026: 33810, 2027: 35390},
    "tfsa_annual_limit": {
        2009: 5000, 2010: 5000, 2011: 5000, 2012: 5000, 2013: 5500, 2014: 5500, 2015: 10000,
        2016: 5500, 2017: 5500, 2018: 5500, 2019: 6000, 2020: 6000, 2021: 6000, 2022: 6000,
        2023: 6500, 2024: 7000, 2025: 7000, 2026: 7000, 2027: 7500,
    },
    "federal_bpa": {2026: (16452, 14829)},          # maximum, minimum
    "federal_lowest_rate": {2026: 0.14},
    "oas_recovery_threshold": {2026: 95323, 2027: 97801},
    # CCB parameters by benefit year (July to June), keyed by the income (tax) year used.
    "ccb": {
        2025: {"period": "July 2026 to June 2027", "under6": 8157, "age6to17": 6883,
               "t1": 38237, "t2": 82847},
        2026: {"period": "July 2027 to June 2028", "under6": 8369, "age6to17": 7062,
               "t1": 39231, "t2": 85001},
    },
}
CCB_RATES = {1: (0.07, 0.032), 2: (0.135, 0.057), 3: (0.19, 0.08), 4: (0.23, 0.095)}
QUEBEC_ABATEMENT = 0.165

PROVINCES = {
    "AB": "Alberta", "BC": "British Columbia", "MB": "Manitoba", "NB": "New Brunswick",
    "NL": "Newfoundland and Labrador", "NS": "Nova Scotia", "NT": "Northwest Territories",
    "NU": "Nunavut", "ON": "Ontario", "PE": "Prince Edward Island", "QC": "Quebec",
    "SK": "Saskatchewan", "YT": "Yukon",
}
# Provincial adjustments the script cannot compute. In these provinces each person needs an
# "adjustments" entry (the amount in each scenario, 0 if none applies) before any total is shown.
NOT_MODELLED = {
    "ON": "Ontario surtax and Ontario Health Premium",
    "QC": "Quebec credits other than those you enter, and the Quebec solidarity credit",
    "BC": "BC tax reduction for low incomes",
    "NS": "Nova Scotia low-income and age-related tax reductions",
}
NEVER_MODELLED = ("refundable credits, CPP/EI contributions, provincial child and family benefits, the CGEB, "
                  "GIS and any other income-tested benefit")


class InputError(Exception):
    pass


# ---------------------------------------------------------------- helpers

def money(x):
    if x is None:
        return "unknown"
    s = f"${abs(x):,.0f}"
    return "-" + s if round(x) < 0 else s


def pct(x):
    return f"{x * 100:.2f}".rstrip("0").rstrip(".") + "%"


def num(d, key, default=None, required=False, minimum=0.0):
    """A finite number, or None for unknown. Amounts are non-negative unless minimum=None."""
    if not isinstance(d, dict):
        raise InputError(f"expected an object holding '{key}'")
    v = d.get(key, default)
    if v is None:
        if required:
            raise InputError(f"'{key}' is required")
        return None
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise InputError(f"'{key}' must be a number (use null for unknown)")
    v = float(v)
    if not math.isfinite(v):
        raise InputError(f"'{key}' must be a finite number")
    if minimum is not None and v < minimum:
        raise InputError(f"'{key}' cannot be negative ({v:g}); enter withdrawals and refunds in their own fields")
    return v


def whole(d, key, required=True):
    v = num(d, key, required=required, minimum=None)
    if v is None:
        return None
    if v != int(v):
        raise InputError(f"'{key}' must be a whole year")
    return int(v)


def flag(d, key):
    v = d.get(key, False)
    if not isinstance(v, bool):
        raise InputError(f"'{key}' must be true or false")
    return v


def year_of(date):
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", str(date or ""))
    if not m:
        raise InputError("dates must be YYYY-MM-DD")
    return int(m.group(1))


def as_list(v, key):
    if v is None:
        return []
    if not isinstance(v, list):
        raise InputError(f"'{key}' must be a list")
    return v


def load_brackets(path=None):
    """Parse the 2026 bracket tables in references/provincial-rules.md."""
    path = path or os.path.join(REFS, "provincial-rules.md")
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    tables, current = {}, None
    for line in text.splitlines():
        h = re.match(r"^#{2,3}\s+(?:\d+\.\s+)?(.+?)(?: income tax, 2026)?\s*$", line)
        if h and line.startswith("#"):
            title = h.group(1)
            current = "Federal" if title == "Federal income tax" else (
                title if line.rstrip().endswith("income tax, 2026") else None)
            continue
        row = re.match(r"^\|\s*\$([\d,.]+)\s*\|\s*(\$[\d,.]+|unlimited)\s*\|\s*([\d.]+)%\s*\|$", line)
        if row and current:
            upper = None if row.group(2) == "unlimited" else float(row.group(2)[1:].replace(",", ""))
            tables.setdefault(current, []).append((upper, float(row.group(3)) / 100))
    return tables


def band_tax(income, table):
    tax, lower = 0.0, 0.0
    for upper, rate in table:
        top = income if upper is None else min(income, upper)
        if top > lower:
            tax += (top - lower) * rate
        if upper is None or income <= upper:
            break
        lower = upper
    return tax


def band_rate(income, table):
    lower = 0.0
    for upper, rate in table:
        if upper is None or income <= upper:
            return rate, lower, upper
        lower = upper
    return table[-1][1], lower, None


# ---------------------------------------------------------------- RRSP

def rrsp(d):
    """Room ledger. A notice's date is not the date of the last deposit it reflects: each
    deposit is classed as reflected in the starting figure, not reflected, or unknown."""
    out, flags = [], []
    as_of = d.get("as_of")
    if not as_of:
        raise InputError("'as_of' (date of the room figure, YYYY-MM-DD) is required")
    as_of_year = year_of(as_of)
    basis = d.get("figure_basis", "notice")
    if basis not in ("notice", "reconciled"):
        raise InputError("'figure_basis' must be 'notice' (a figure printed on a notice or CRA statement) or "
                         "'reconciled' (a figure already checked against every deposit up to 'as_of')")
    kind = d.get("room_kind", "available")
    if kind not in ("available", "deduction_limit"):
        raise InputError("'room_kind' must be 'available' or 'deduction_limit'")
    room = num(d, "room", required=True, minimum=0.0 if kind == "deduction_limit" else None)
    unused = num(d, "unused_contributions")
    source = d.get("room_source", "client figure")
    label = "deduction limit" if kind == "deduction_limit" else "available contribution room"
    if basis == "notice":
        out.append(f"Starting figure: {money(room)} ({label}), {source}, dated {as_of}. It reflects only the deposits "
                   "reported on the assessed return, not every deposit made before that date.")
    else:
        out.append(f"Starting figure: {money(room)} ({label}), {source}, reconciled as of {as_of}: every deposit "
                   "made on or before that date is already in it.")
    if kind == "deduction_limit":
        if unused is None:
            flags.append("Unused contributions are unknown. The notice shows them next to the deduction limit; "
                         "available room = deduction limit - unused contributions. Ask before treating the limit as room.")
            start = None
        else:
            start = room - unused
            out.append(f"Available room = deduction limit {money(room)} - unused contributions {money(unused)} = {money(start)}")
            if unused:
                out.append(f"The {money(unused)} of unused contributions can still be deducted (up to the deduction limit); "
                           "they are deposits already made, not new room.")
    else:
        start = room

    entries = as_list(d.get("contributions"), "contributions") + \
        as_list(d.get("contributions_after_as_of"), "contributions_after_as_of")
    counted = unsure = 0.0
    for c in entries:
        amt = num(c, "amount", required=True)
        dt = c.get("date")
        if dt is not None:
            year_of(dt)
        refl = c.get("reflected")
        if refl not in (True, False, None):
            raise InputError("'reflected' must be true, false or null (unknown)")
        if basis == "reconciled" and dt:
            implied = dt <= as_of
            if refl is not None and refl != implied:
                raise InputError(f"deposit dated {dt} is marked reflected={str(refl).lower()}, which contradicts a "
                                 f"figure reconciled as of {as_of}")
            refl = implied
        what = f"{money(amt)} ({dt or 'date not given'}, {c.get('note', 'deposit')})"
        if refl is True:
            out.append(f"  already in the starting figure, not subtracted: {what}")
        elif refl is False:
            counted += amt
            out.append(f"  less deposit not in the starting figure: {what}")
        else:
            unsure += amt
            out.append(f"  not known whether the starting figure reflects it: {what}")
    complete = flag(d, "deposits_complete")
    if start is not None:
        low = start - counted - unsure
        if unsure:
            out.append(f"Available contribution room now: not confirmed. If none of the {money(unsure)} of uncertain "
                       f"deposits is in the starting figure, room is {money(start)} - {money(counted + unsure)} = {money(low)}.")
            flags.append(f"{money(unsure)} of deposits may or may not be in the starting figure. A notice's date does not "
                         "show which deposits it includes: compare them with the deposits listed on the assessed return "
                         "(Schedule 7) or the receipts. Give no deposit amount until this is settled.")
        elif not complete:
            out.append(f"Available contribution room now: not confirmed. If the deposits above are the only ones not in "
                       f"the starting figure, room is {money(start)} - {money(counted)} = {money(low)}.")
            flags.append("Ask whether any other RRSP deposit (lump sums, payroll or employer group RRSP deposits) was "
                         "made that the starting figure does not include; then set deposits_complete.")
        else:
            out.append(f"Available contribution room now = {money(start)} - {money(counted)} = {money(low)}")
        if low < 0:
            flags.append(f"Room may be overdrawn by up to {money(-low)}. Excess above the $2,000 cushion is taxed at 1% a "
                         "month; confirm with CRA before any further contribution.")
    # New room from earned income: source year Y creates room for year Y + 1.
    earned = d.get("earned_income") or {}
    pas = d.get("pension_adjustment") or {}
    if not isinstance(earned, dict) or not isinstance(pas, dict):
        raise InputError("'earned_income' and 'pension_adjustment' map a year to an amount")
    new_rows = []
    for key in sorted(earned, key=lambda k: int(k)):
        y = int(key)
        app = y + 1
        ei = num(earned, key, minimum=None)          # a business loss can make earned income negative
        pa = num(pas, key)
        cap = FIGURES["rrsp_dollar_limit"].get(app)
        if ei is None:
            new_rows.append(f"  {y} earned income unknown -> {app} new room unknown")
            continue
        if cap is None:
            new_rows.append(f"  {y} earned income {money(ei)} -> {app} new room: the {app} dollar limit is not in the facts file; verify it")
            continue
        base = max(0.0, min(0.18 * ei, cap))
        if pa is None:
            flags.append(f"Pension adjustment for {y} is unknown. With a workplace pension or DPSP, new {app} room is lower by the PA on the {y} T4.")
            new_rows.append(f"  {y} earned income {money(ei)} x 18% = {money(0.18 * ei)}, capped at {money(cap)} ({app} limit) -> "
                            f"{app} new room {money(base)} before any pension adjustment (PA unknown)")
        else:
            new_rows.append(f"  {y} earned income {money(ei)} x 18% = {money(0.18 * ei)}, capped at {money(cap)} ({app} limit), "
                            f"less {y} pension adjustment {money(pa)} -> {app} new room {money(max(0.0, base - pa))}")
    if new_rows:
        out.append("New room from earned income (source year -> application year):")
        out += new_rows
    if d.get("dividends"):
        flags.append("Dividends are not earned income and create no RRSP room. Only salary, self-employment, rental "
                     "and certain other earned income count.")
    if d.get("planning_year") is not None and whole(d, "planning_year") > as_of_year + 1:
        flags.append("The room figure is more than a year older than the planning year; ask for the latest notice.")
    return out, flags


# ---------------------------------------------------------------- TFSA

def tfsa(d):
    """Room ledger by calendar year. Contributions use room; a withdrawal (including growth)
    returns as room on January 1 of the next year. Later-year entries never touch the target."""
    out, flags = [], []
    target = whole(d, "year")
    born = whole(d, "birth_year", required=False)
    if born is None:
        raise InputError("'birth_year' is required (an age band is enough: use the earliest possible year)")
    resident = whole(d, "resident_from_year", required=False)
    limits = FIGURES["tfsa_annual_limit"]
    if target not in limits:
        raise InputError(f"No verified TFSA limit for {target} in the facts file; verify it first")
    start = max(2009, born + 18, resident or 2009)
    cum = sum(limits[y] for y in range(start, target + 1)) if start <= target else 0
    out.append(f"Room accrues from {start} (the latest of 2009, the year of turning 18 and the year residence began).")
    out.append(f"Sum of annual limits {start}-{target}: {money(cum)}. This is not the household's room and not a maximum: "
               "contributions reduce room, and withdrawals in earlier years (growth included) add to it.")
    if target == max(limits):
        out.append(f"The {target} limit ({money(limits[target])}) is from the facts file checked December 3, 2026. If the "
                   "household's figures pre-date its announcement, say it was announced later; it is not an error.")
    if d.get("balance") is not None:
        out.append("The account balance is not used: it does not show net contributions, growth or withdrawn gains.")

    unsupported = []
    if as_list(d.get("nonresident_years"), "nonresident_years"):
        unsupported.append("years of non-residence after room began (no room accrues for them and contributions "
                           "made then are taxed)")
    hist = d.get("history")
    rows = {}
    later = []
    for h in as_list(hist, "history"):
        y = whole(h, "year")
        c, w = num(h, "contributions", 0.0), num(h, "withdrawals", 0.0)
        t = num(h, "direct_transfers", 0.0)
        if y > target:
            later.append(y)
            continue
        if t:
            out.append(f"  {y}: direct transfers between TFSAs {money(t)} are neither contributions nor withdrawals; "
                       "they are left out (do not also enter them as contributions or withdrawals).")
        if y < start and (c or w):
            unsupported.append(f"activity in {y}, before room began in {start} (check birth year and residence)")
        pc, pw = rows.get(y, (0.0, 0.0))
        rows[y] = (pc + c, pw + w)
    if later:
        out.append(f"Entries for {', '.join(str(y) for y in sorted(set(later)))} are after {target} and do not affect "
                   f"{target} room.")
    complete = flag(d, "history_complete")
    supplied = num(d, "room", minimum=None)
    room_year = whole(d, "room_year", required=False) or target
    if supplied is not None and room_year > target:
        raise InputError("'room_year' cannot be after 'year'")
    src = d.get("room_source", "client figure")

    def run(first_year, opening):
        """Room at January 1 of the target year, or None and the first year in excess."""
        room = opening
        for y in range(first_year, target):
            c, w = rows.get(y, (0.0, 0.0))
            if c > room + 0.5:
                return None, y
            room = room - c + w + limits[y + 1]
        return room, None

    if unsupported:
        flags.append("TFSA room not calculated: the history includes " + "; ".join(unsupported) +
                     ". This helper does not model it. Use the CRA room statement reconciled against the issuers' records "
                     "and a professional's review.")
        return out, flags

    this_c, this_w = rows.get(target, (0.0, 0.0))
    ledger = supplied_jan1 = None
    if hist is not None and complete:
        jan1, bad = run(start, float(limits[start]) if start <= target else 0.0)
        if bad is not None:
            flags.append(f"Contributions in {bad} exceed the room the ledger shows at January 1, {bad}: an excess. "
                         "Withdrawals that remove an excess are not added back the same way; this helper stops here. "
                         "Use the CRA excess statement.")
            return out, flags
        ledger = jan1
        out.append(f"Ledger room at January 1, {target} = sum of limits {money(cum)} - contributions before {target} "
                   f"{money(sum(rows.get(y, (0, 0))[0] for y in range(start, target)))} + withdrawals before {target} "
                   f"{money(sum(rows.get(y, (0, 0))[1] for y in range(start, target)))} = {money(jan1)}")
    elif hist is not None:
        flags.append("The contribution and withdrawal history is not marked complete, so no room is calculated from it. "
                     "A missing contribution lowers room and a missing withdrawal raises it.")
    if supplied is not None:
        if room_year < target:
            if hist is None or not complete:
                flags.append(f"The supplied room is for January 1, {room_year}. Carrying it to {target} needs every "
                             f"contribution and withdrawal since then; no {target} figure is given.")
            else:
                jan1, bad = run(room_year, supplied)
                if bad is not None:
                    flags.append(f"Contributions in {bad} exceed the supplied room: an excess. This helper stops here.")
                    return out, flags
                supplied_jan1 = jan1
                out.append(f"Supplied room at January 1, {room_year} {money(supplied)} ({src}) carried forward with the "
                           f"listed transactions and limits = {money(jan1)} at January 1, {target}")
        else:
            supplied_jan1 = supplied
            out.append(f"Supplied room at January 1, {target}: {money(supplied)} ({src}).")
        if supplied_jan1 is not None and supplied_jan1 > cum:
            out.append(f"The supplied figure is above the sum of annual limits ({money(cum)}). That is possible when earlier "
                       "withdrawals, including growth, were added back; it is not an error by itself.")
    jan1 = ledger if supplied_jan1 is None else supplied_jan1
    if ledger is not None and supplied_jan1 is not None and abs(ledger - supplied_jan1) > 1:
        jan1 = min(ledger, supplied_jan1)
        flags.append(f"The supplied room {money(supplied_jan1)} and the dated ledger {money(ledger)} disagree. CRA updates "
                     "TFSA room once a year, in spring, from the previous year's issuer records, so it is not automatically "
                     f"more current than the household's records. Plan with the lower figure, {money(jan1)}, until the "
                     "difference is explained.")
    if jan1 is None:
        if hist is None and supplied is None:
            flags.append("Contribution and withdrawal history unknown: the household's room is unknown. Ask for the CRA "
                         "room statement and every transaction since its date.")
        return out, flags
    if hist is not None and complete:
        now = jan1 - this_c
        out.append(f"Room now = {money(jan1)} - {target} contributions {money(this_c)} = {money(now)}")
        if this_w:
            out.append(f"Withdrawals in {target} ({money(this_w)}) return as room on January 1, {target + 1}, not this year.")
        if now < 0:
            flags.append(f"Over-contributed by {money(-now)}: 1% a month tax on the excess. Withdraw the excess and get advice.")
    else:
        flags.append(f"Contributions made in {target} reduce this figure; ask for them before giving a deposit amount.")
    return out, flags


# ---------------------------------------------------------------- tax

def credit_amount(c, scen, who):
    """Value base of one non-refundable credit for one claimant in one scenario."""
    if not isinstance(c, dict):
        raise InputError("each credit must be an object")
    if "dependant" in c:
        if c["dependant"] not in scen:
            raise InputError(f"credit dependant {c['dependant']!r} is not one of the people")
        dep = scen[c["dependant"]]
        mx = num(c, "max", required=True)
        base = num(c, "base", default=mx)
        return max(0.0, min(mx, base - dep["net_income"]))
    if "threshold" in c:
        reduction = num(c, "reduction_rate", default=0.15) * max(0.0, scen[who]["net_income"] - num(c, "threshold", required=True))
        return max(0.0, num(c, "max", required=True) - reduction)
    return num(c, "amount", required=True)


def person_tax(who, scen, spec, brackets, year, prov):
    p = scen[who]
    net, taxable, rec = p["net_income"], p["taxable_income"], p["oas_recovery"]
    fed_t, prov_t = brackets["Federal"], brackets[PROVINCES[prov]]
    fed_low, prov_low = FIGURES["federal_lowest_rate"][year], prov_t[0][1]
    bmax, bmin = FIGURES["federal_bpa"][year]
    lo, hi = fed_t[2][0], fed_t[3][0]   # BPA phases down across the 29% band
    bpa = bmax if net <= lo else bmin if net >= hi else bmax - (bmax - bmin) * (net - lo) / (hi - lo)
    fed_list = as_list(spec.get("federal_credits"), "federal_credits") + p["federal_credits_add"]
    prov_list = as_list(spec.get("provincial_credits"), "provincial_credits") + p["provincial_credits_add"]
    fed_credits = bpa + sum(credit_amount(c, scen, who) for c in fed_list)
    prov_credits = sum(credit_amount(c, scen, who) for c in prov_list)
    fed = max(0.0, band_tax(taxable, fed_t) - fed_low * fed_credits)
    if prov == "QC":
        fed *= (1 - QUEBEC_ABATEMENT)
    pr = max(0.0, band_tax(taxable, prov_t) - prov_low * prov_credits)
    adj = p["adjustment"]
    return {"line23400": p["line23400"], "net": net, "taxable": taxable, "fed": fed, "prov": pr, "adj": adj,
            "oas_recovery": rec, "fed_credit_base": fed_credits, "prov_credit_base": prov_credits,
            "total": fed + pr + (adj or 0.0) + rec}


def ccb_amount(afni, kids, income_year):
    par = FIGURES["ccb"].get(income_year)
    if par is None or not kids:
        return None, None
    n_u6, n_6 = int(num(kids, "under6", 0.0)), int(num(kids, "age6to17", 0.0))
    n = n_u6 + n_6
    if n == 0:
        return 0.0, par["period"]
    r1, r2 = CCB_RATES[min(n, 4)]
    red = r1 * max(0.0, min(afni, par["t2"]) - par["t1"]) + r2 * max(0.0, afni - par["t2"])
    return max(0.0, n_u6 * par["under6"] + n_6 * par["age6to17"] - red), par["period"]


def build_scenario(people, changes, year=2026, which="baseline"):
    """Per person: net income before the OAS recovery (line 23400), the recovery, then net income
    (line 23600) and taxable income after deducting it. Credits and benefits use line 23600."""
    scen = {}
    for who, p in people.items():
        if not isinstance(p, dict):
            raise InputError(f"person {who!r} must be an object")
        line234 = num(p, "net_income", required=True)
        taxable = num(p, "taxable_income", default=line234)
        ch = (changes or {}).get(who, {})
        dn = num(ch, "net_income", 0.0, minimum=None)
        dt = num(ch, "taxable_income", dn, minimum=None)
        line234, taxable = line234 + dn, taxable + dt
        if line234 < 0 or taxable < 0:
            raise InputError(f"{who}: the change makes income negative")
        oas = num(p, "oas_received") or 0.0
        rec = min(oas, 0.15 * max(0.0, line234 - FIGURES["oas_recovery_threshold"][year])) if oas else 0.0
        adj = p.get("adjustments")
        adj = num(adj, which, minimum=None) if isinstance(adj, dict) else None
        scen[who] = {"line23400": line234, "net_income": line234 - rec, "taxable_income": max(0.0, taxable - rec),
                     "oas_recovery": rec, "adjustment": adj,
                     "federal_credits_add": as_list(ch.get("federal_credits_add"), "federal_credits_add"),
                     "provincial_credits_add": as_list(ch.get("provincial_credits_add"), "provincial_credits_add")}
    return scen


def household(people, scen, d, brackets, year, prov):
    rows = {w: person_tax(w, scen, people[w], brackets, year, prov) for w in people}
    total = sum(r["total"] for r in rows.values())
    afni = sum(s["net_income"] for s in scen.values())
    ccb, period = ccb_amount(afni, d.get("ccb_children"), year)
    return rows, total, afni, ccb, period


def gaps(people, prov):
    """Inputs that must be confirmed before any tax total, saving or refund is shown."""
    missing = []
    for w, p in people.items():
        if not flag(p, "credits_complete"):
            missing.append(f"{w}: confirm every applicable federal and provincial credit is entered, then set credits_complete")
        elif not p.get("provincial_credits"):
            missing.append(f"{w}: no provincial credits entered (not even the provincial basic personal amount)")
        if prov in NOT_MODELLED:
            adj = p.get("adjustments")
            if not (isinstance(adj, dict) and adj.get("baseline") is not None and adj.get("proposal") is not None):
                missing.append(f"{w}: enter adjustments for {NOT_MODELLED[prov]} in each scenario (0 if none applies)")
    return missing


def tax(d):
    out, flags = [], []
    year = whole(d, "year")
    prov = str(d.get("province", "")).upper()
    if prov not in PROVINCES:
        raise InputError("'province' must be a two-letter code such as ON, BC, QC")
    if year not in FIGURES["federal_bpa"]:
        raise InputError(f"Brackets for {year} are not packaged; this worksheet covers 2026. Use the manual worksheet "
                         "with verified tables for another year.")
    brackets = load_brackets()
    people = d.get("people") or {}
    if not isinstance(people, dict) or not people:
        raise InputError("'people' must list each taxpayer separately")
    base = build_scenario(people, None, year, "baseline")
    prop = build_scenario(people, d.get("proposal_changes"), year, "proposal")
    label = d.get("proposal_label", "proposal")
    b_rows, b_total, b_afni, b_ccb, period = household(people, base, d, brackets, year, prov)
    p_rows, p_total, p_afni, p_ccb, _ = household(people, prop, d, brackets, year, prov)
    missing = gaps(people, prov)
    ok = not missing

    out.append(f"{year} tax, {PROVINCES[prov]}. Each person is taxed separately; credits are recomputed in both scenarios. "
               "Net income is after the OAS recovery deduction; the recovery is counted once, as its own column.")
    head = ("| Person | Scenario | Net income before OAS recovery | Net income | Taxable income | Federal band | Provincial band "
            "| Federal credit base | Provincial credit base | Federal tax | Provincial tax | OAS recovery |")
    out += [head, "|" + "---|" * 12]
    for w in people:
        for name, rows in (("baseline", b_rows), (label, p_rows)):
            r = rows[w]
            fr, _, _ = band_rate(r["taxable"], brackets["Federal"])
            pr, _, _ = band_rate(r["taxable"], brackets[PROVINCES[prov]])
            fed, prv = (money(r["fed"]), money(r["prov"])) if ok else ("not computed", "not computed")
            out.append(f"| {w} | {name} | {money(r['line23400'])} | {money(r['net'])} | {money(r['taxable'])} | {pct(fr)} | "
                       f"{pct(pr)} | {money(r['fed_credit_base'])} | {money(r['prov_credit_base'])} | {fed} | {prv} | "
                       f"{money(r['oas_recovery'])} |")
    if b_ccb is not None:
        out.append(f"Canada child benefit ({period}, from {year} adjusted family net income): baseline "
                   f"{money(b_ccb)} on {money(b_afni)}, {label} {money(p_ccb)} on {money(p_afni)}, change {money(p_ccb - b_ccb)}.")
    if not ok:
        out.append("Tax totals, the change in tax and any refund are not computed: the inputs below are missing. "
                   "Use the bands above for direction only.")
        flags += missing
    else:
        adj_note = f", {NOT_MODELLED[prov]} as entered" if prov in NOT_MODELLED else ""
        out.append(f"Modelled household tax (federal and provincial tax after the credits entered{adj_note}, plus OAS "
                   f"recovery): baseline {money(b_total)}, {label} {money(p_total)}, change {money(p_total - b_total)} a year.")
        effect = p_total - b_total - ((p_ccb - b_ccb) if b_ccb is not None else 0.0)
        out.append(f"Modelled effect of the {label}, tax and CCB: {money(-effect)} a year "
                   f"({'better' if effect < 0 else 'worse' if effect > 0 else 'no change'}). Not a fully costed saving: it "
                   f"leaves out {NEVER_MODELLED}.")
        for w in people:
            s2 = build_scenario(people, {w: {"net_income": -1000}}, year, "baseline")
            _, t2, _, c2, _ = household(people, s2, d, brackets, year, prov)
            gain = (b_total - t2) + ((c2 - b_ccb) if b_ccb is not None else 0)
            out.append(f"Value of the next $1,000 deduction for {w} (baseline): about {money(gain)} ({gain / 10:.1f}%), "
                       "modelled tax and CCB only. A provincial adjustment entered as a fixed amount is held constant.")
    # Refund or balance owing: only when every component of the baseline return is known.
    for w, p in people.items():
        withheld = num(p, "withheld")
        refundable = num(p, "refundable_credits")
        payroll = num(p, "cpp_ei_due", minimum=None)
        need = [n for n, v in (("tax withheld and instalments", withheld), ("refundable credits (0 if none)", refundable),
                               ("CPP/EI still due on the return (0 if none)", payroll)) if v is None]
        if not ok or need:
            if withheld is not None:
                why = "; ".join(need + (["the tax inputs listed here"] if not ok else []))
                flags.append(f"{w}: no refund or balance owing is estimated, although tax withheld was entered. "
                             f"Still unknown: {why}.")
            continue
        r = b_rows[w]
        bal = r["total"] + payroll - refundable - withheld
        out.append(f"{w}, baseline return: tax {money(r['fed'] + r['prov'] + (r['adj'] or 0))} + OAS recovery "
                   f"{money(r['oas_recovery'])} + CPP/EI due {money(payroll)} - refundable credits {money(refundable)} - "
                   f"withheld or paid {money(withheld)} = "
                   f"{'balance owing ' + money(bal) if bal > 0 else 'refund ' + money(-bal)} (estimate).")
    if not any(p.get("withheld") is not None for p in people.values()):
        flags.append("No refund is estimated: tax withheld and instalments were not given. A tax change is not a refund.")
    flags.append(f"Not modelled: {NEVER_MODELLED}. Add each one that applies to both scenarios before calling the "
                 "change a saving.")
    return out, flags


# ---------------------------------------------------------------- cover

def cover(d):
    out, flags = [], []
    gap = num(d, "annual_spending_gap", required=True)
    years = num(d, "years", required=True)
    debts = num(d, "debts_to_repay", 0.0)
    mortgage = num(d, "mortgage_to_repay", 0.0)
    final = num(d, "final_expenses", required=True)
    edu = num(d, "education_goal_unfunded", 0.0)
    existing = num(d, "existing_cover", 0.0)
    liquid = num(d, "liquid_assets_for_this", 0.0)
    minimum = debts + mortgage + final
    target = minimum + gap * years + edu
    out.append(f"Minimum cover (clear obligations) = debts {money(debts)} + mortgage {money(mortgage)} + final expenses {money(final)} = {money(minimum)}")
    out.append(f"Target cover = minimum {money(minimum)} + spending gap {money(gap)} x {years:g} years + unfunded education {money(edu)} = {money(target)}")
    out.append(f"Less existing cover {money(existing)} and assets set aside {money(liquid)}")
    for name, need in (("Minimum", minimum), ("Target", target)):
        out.append(f"{name} shortfall: {money(max(0.0, need - existing - liquid))}")
    out.append("Assumes zero real return and constant spending in today's dollars.")
    prem = num(d, "existing_premiums_monthly")
    out.append(f"Existing premiums: {money(prem) + ' a month (household figure)' if prem is not None else 'unknown; ask for them'}")
    quote = num(d, "quoted_premium_monthly")
    if quote is not None:
        out.append(f"Additional premium: {money(quote)} a month from a dated quote ({d.get('quote_source', 'source not given')}).")
    else:
        out.append("Additional premium: unknown. No insurer quote was supplied; do not present a premium as known.")
        allowances = as_list(d.get("budget_allowances_monthly"), "budget_allowances_monthly")
        surplus = num(d, "monthly_surplus", minimum=None)
        for i, _ in enumerate(allowances):
            a = num({"allowance": allowances[i]}, "allowance", required=True)
            tail = f" leaves {money(surplus - a)} of the {money(surplus)} monthly surplus" if surplus is not None else ""
            out.append(f"  Budgeting sensitivity: reserving {money(a)} a month{tail}.")
        flags.append("Get comparable quotes for the same amount, term and riders; eligibility and price depend on underwriting.")
    return out, flags


# ---------------------------------------------------------------- cash timing

def date_number(value, key):
    """Days since a fixed epoch for a YYYY-MM-DD date (proleptic Gregorian). No weekday is derived."""
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", str(value))
    if not m:
        raise InputError(f"'{key}' must be YYYY-MM-DD or a whole number of days")
    y, mo, d = (int(g) for g in m.groups())
    leap = y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
    if not 1 <= mo <= 12 or not 1 <= d <= (31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)[mo - 1]:
        raise InputError(f"'{key}' is not a calendar date")
    y2, m2 = (y - 1, mo + 12) if mo <= 2 else (y, mo)
    return 365 * y2 + y2 // 4 - y2 // 100 + y2 // 400 + (153 * (m2 - 3) + 2) // 5 + d


def day_of(value, start, key):
    """Days after the cash figure's date: an ISO date, or a whole number of days from today.
    None stays None (unknown)."""
    if value is None:
        return None
    if isinstance(value, bool):
        raise InputError(f"'{key}' must be a date or a whole number of days")
    if isinstance(value, (int, float)):
        if value != int(value) or value < 0:
            raise InputError(f"'{key}' must be a whole number of days from today, 0 or more")
        return int(value)
    if start is None:
        raise InputError("dates need 'as_of' (the date of the cash figure); or give every timing in days")
    n = date_number(value, key) - start
    if n < 0:
        raise InputError(f"'{key}' is before 'as_of'; enter an overdue amount as an arrear on the date it must be paid")
    return n


def cash(d):
    """Running balance in date order. Every item is a deposit or something that must be paid (a
    debit, an essential or an arrear). Unknown amounts and dates stay unknown: they are left out
    of the arithmetic and named, and the result is then only a conditional subtotal."""
    out, flags = [], []
    as_of = d.get("as_of")
    start = None if as_of is None else date_number(as_of, "as_of")
    def show(raw, n):
        return str(raw) if isinstance(raw, str) else f"day {n}"
    through_raw = d.get("through")
    through = day_of(through_raw, start, "through")
    if through is None:
        raise InputError("'through' is required: the date (or day) the question is about")
    if isinstance(d.get("cash"), (int, float)) and not isinstance(d.get("cash"), bool) and d["cash"] < 0:
        raise InputError("'cash' is the money that can be spent now, 0 or more; enter an overdraft or "
                         "overdue amount as an arrear with the date it must be paid")
    cash_now = num(d, "cash")
    reconciled = flag(d, "cash_reconciled")
    none_raw = d.get("no_other_payments_through")
    none_through = day_of(none_raw, start, "no_other_payments_through")

    missing, known, later, if_received = [], [], [], []
    for i, it in enumerate(as_list(d.get("items"), "items")):
        if not isinstance(it, dict):
            raise InputError("each item must be an object")
        label = str(it.get("label") or f"item {i + 1}")
        kind = it.get("kind")
        if kind not in ("deposit", "debit", "essential", "arrear"):
            raise InputError(f"'{label}': kind must be deposit, debit, essential or arrear")
        amount = num(it, "amount")
        when = day_of(it.get("when"), start, f"{label} when")
        if amount is None or when is None:
            gap = "amount" if amount is None else "date"
            if amount is None and when is None:
                gap = "amount and date"
            missing.append(f"{label} ({kind}): {gap} unknown")
            continue
        if when > through:
            later.append(f"{label} {money(amount)} on {show(it.get('when'), when)}")
            continue
        if kind == "deposit" and not flag(it, "confirmed"):
            if_received.append(f"{label} {money(amount)} on {show(it.get('when'), when)}")
            continue
        sign = 1 if kind == "deposit" else -1
        # Same day: payments before deposits, because a deposit can post after a debit.
        known.append((when, 0 if sign < 0 else 1, i, label, kind, sign * amount, show(it.get("when"), when)))
    known.sort()

    head = f"Cash timing from {as_of if as_of else 'day 0 (today)'} to {show(through_raw, through)}"
    out.append(head)
    if cash_now is None:
        out.append("Accessible cash now: unknown. The lines below show only the change from known items, not a balance.")
    else:
        basis = "checked against pending and held items" if reconciled else "NOT yet checked against pending or held items"
        out.append(f"Accessible cash now: {money(cash_now)} ({basis})")
    bal = cash_now if cash_now is not None else 0.0
    low, low_at, first_need, first_short = bal, None, None, None
    for when, _, _, label, kind, amt, shown in known:
        bal += amt
        tag = "" if kind == "deposit" else f" ({kind})"
        word = "balance" if cash_now is not None else "change so far"
        out.append(f"  {shown:<12} {label}{tag} {'+' if amt >= 0 else '-'}{money(abs(amt))}, {word} {money(bal)}")
        if amt < 0 and first_need is None:
            first_need = (shown, label, -amt)
        if bal < low:
            low, low_at = bal, (shown, label)
        if bal < 0 and first_short is None:
            first_short = (shown, label, -bal)
    if first_need:
        undated = " (earliest dated item; some dates are unknown)" if any("date unknown" in m or "and date" in m for m in missing) else ""
        out.append(f"First date money is needed: {first_need[0]} ({first_need[1]}, {money(first_need[2])}){undated}")
    else:
        out.append("First date money is needed: none among the dated payments listed")

    exclusions = []
    if cash_now is None:
        exclusions.append("the accessible cash figure")
    elif not reconciled:
        exclusions.append("pending or held items not yet checked against the cash figure")
    exclusions += missing
    exclusions += [f"unconfirmed deposit {x}" for x in if_received]
    if none_through is None:
        exclusions.append("any other payments: the person has not said there are none")
    elif none_through < through:
        exclusions.append(f"other payments after {show(none_raw, none_through)}: none confirmed only up to then")
    complete = not exclusions

    low_txt = f"{money(low)} on {low_at[0]} ({low_at[1]})" if low_at else f"{money(low)} at the start"
    if cash_now is None:
        out.append(f"Largest net draw on known items: {money(min(0.0, low))}; the balance cannot be worked out.")
    elif complete and low >= 0:
        out.append(f"Confirmed for the period: each listed amount is paid in date order through "
                   f"{show(through_raw, through)}. Lowest running balance {low_txt}; balance at the end {money(bal)}.")
    elif complete:
        end = f"even though the balance at the end is {money(bal)}" if bal >= 0 else f"and {money(-bal)} is still missing at the end"
        out.append(f"Short: {money(first_short[2])} is missing on {first_short[0]} ({first_short[1]}), {end}. "
                   f"Lowest running balance {low_txt}.")
    else:
        out.append("Conditional subtotal, not a confirmed result. On the known figures only: lowest running "
                   f"balance {low_txt}; balance at {show(through_raw, through)} {money(bal)}.")
        if low < 0:
            out.append(f"  Even on the known figures, money runs short on {first_short[0]} ({first_short[1]}).")
    if exclusions:
        out.append("Leaves out: " + "; ".join(exclusions) + ".")
        flags.append("Do not say an amount is covered or affordable from this subtotal. Give the next useful step "
                     "and ask for the one missing item that decides the answer.")
    if later:
        out.append("After the period, not counted: " + "; ".join(later) + ".")
    same_day = sorted({k[6] for k in known if k[5] > 0} & {k[6] for k in known if k[5] < 0})
    if same_day:
        out.append(f"Same-day deposit and payment on {', '.join(same_day)}: the payment is counted first, "
                   "because a deposit can post later in the day.")
    if cash_now is not None and complete and bal >= 0 and low < 0:
        flags.append("The end-of-period total is positive but an earlier date is short: plan for that date, "
                     "not the total.")
    return out, flags


EXAMPLES = {
    "rrsp": {"as_of": "2026-05-15", "figure_basis": "notice", "room": 14500, "room_kind": "deduction_limit",
             "unused_contributions": 1500, "room_source": "2025 notice of assessment",
             "contributions": [{"date": "2026-02-10", "amount": 1500, "reflected": True,
                                "note": "on the 2025 return's Schedule 7"},
                               {"date": "2026-04-20", "amount": 2000, "reflected": False,
                                "note": "lump sum after the 2025 reporting period"}],
             "deposits_complete": True,
             "earned_income": {"2026": 64000}, "pension_adjustment": {"2026": 3100}, "dividends": False},
    "tfsa": {"year": 2026, "birth_year": 1994, "resident_from_year": 2021, "history_complete": True,
             "history": [{"year": 2022, "contributions": 10000}, {"year": 2024, "withdrawals": 4000},
                         {"year": 2026, "contributions": 3000}]},
    "tax": {"year": 2026, "province": "MB", "proposal_label": "pension split",
            "people": {"A": {"net_income": 78000, "credits_complete": True,
                             "federal_credits": [{"name": "pension amount", "amount": 2000},
                                                 {"name": "spouse amount", "dependant": "B", "max": 16452}],
                             "provincial_credits": [{"amount": 15780}]},
                       "B": {"net_income": 9000, "federal_credits": [], "credits_complete": True,
                             "provincial_credits": [{"amount": 15780}]}},
            "proposal_changes": {"A": {"net_income": -20000}, "B": {"net_income": 20000}}},
    "cover": {"annual_spending_gap": 21000, "years": 12, "debts_to_repay": 9000, "mortgage_to_repay": 0,
              "final_expenses": 15000, "education_goal_unfunded": 30000, "existing_cover": 100000,
              "existing_premiums_monthly": 38, "budget_allowances_monthly": [40, 80], "monthly_surplus": 450},
    "cash": {"as_of": "2026-03-02", "through": "2026-03-13", "cash": 380, "cash_reconciled": True,
             "no_other_payments_through": "2026-03-13",
             "items": [{"label": "rent", "kind": "essential", "amount": 950, "when": "2026-03-06"},
                       {"label": "pay", "kind": "deposit", "amount": 1240, "when": "2026-03-05", "confirmed": True},
                       {"label": "phone", "kind": "debit", "amount": 55, "when": "2026-03-09"},
                       {"label": "groceries to next pay", "kind": "essential", "amount": 160, "when": "2026-03-07"}]},
}
COMMANDS = {"rrsp": rrsp, "tfsa": tfsa, "tax": tax, "cover": cover, "cash": cash}


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    cmd = argv[1]
    if cmd == "example":
        if len(argv) < 3 or argv[2] not in EXAMPLES:
            print("usage: plan_checks.py example rrsp|tfsa|tax|cover|cash", file=sys.stderr)
            return 2
        print(json.dumps(EXAMPLES[argv[2]], indent=2))
        return 0
    if cmd not in COMMANDS:
        print(f"unknown command {cmd!r}; use rrsp, tfsa, tax, cover, cash or example", file=sys.stderr)
        return 2
    try:
        if len(argv) > 2:
            with open(argv[2], encoding="utf-8") as fh:
                raw = fh.read()
        else:
            raw = sys.stdin.read()
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise InputError("the input must be one JSON object")
        lines, flags = COMMANDS[cmd](data)
    except (InputError, json.JSONDecodeError, KeyError, ValueError, TypeError, AttributeError) as e:
        print(f"Input problem: {e}", file=sys.stderr)
        return 2
    print("\n".join(lines))
    if flags:
        print("\nCheck before recommending:")
        print("\n".join("- " + f for f in flags))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
