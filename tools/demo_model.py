"""Single source of truth for the fictional Chen household demo.

Every number shown in demo-sample-plan/ (Markdown, dashboard, check-in, PDFs and the
spreadsheet) is computed here. Renderers in build_demo.py only format these values.

Standard library only. Run `python3 tools/build_demo.py` to regenerate the demo and
`python3 tools/check_demo.py` to verify it.

Conventions
- Money in whole dollars for budget lines; balances are simulated in cents and rounded
  for display.
- Months are (year, month) tuples. The projection starts in November 2026 using
  balances as of October 31, 2026.
- Nothing in this file is a current figure for real users. Benefit parameters are copied
  from references/current-figures.md for the stated benefit period only.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

# ---------------------------------------------------------------------------
# Dates
# ---------------------------------------------------------------------------
AS_OF = "October 31, 2026"          # balances and pay stubs
PREPARED = "November 2, 2026"       # plan prepared (fictional)
CHECKIN_DATE = "November 30, 2026"  # first monthly check-in (fictional)
START = (2026, 11)                  # first projected month
HORIZON_MONTHS = 12 * 8             # projection length

MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July",
               "August", "September", "October", "November", "December"]


def add_months(ym, n):
    y, m = ym
    idx = y * 12 + (m - 1) + n
    return (idx // 12, idx % 12 + 1)


def month_label(ym, short=False):
    name = MONTH_NAMES[ym[1] - 1]
    return f"{name[:3] if short else name} {ym[0]}"


def ge(a, b):
    return (a[0], a[1]) >= (b[0], b[1])


# ---------------------------------------------------------------------------
# Household facts (fictional inputs, as of October 31, 2026)
# ---------------------------------------------------------------------------
PEOPLE = {
    "marcus": {"name": "Marcus", "age": 33, "born": "1993"},
    "sarah": {"name": "Sarah", "age": 31, "born": "1995"},
}
CHILDREN = [
    {"name": "Lily", "birth": (2022, 2), "age": 4},
    {"name": "Owen", "birth": (2025, 3), "age": 1},
]

# Monthly take-home pay from September and October 2026 pay stubs (inputs, not estimates).
INCOME = [
    ("marcus_pay", "Marcus take-home pay",
     5333, "After tax, CPP, EI, HOOPP pension contributions and union dues (pay stubs)"),
    ("sarah_pay", "Sarah take-home pay",
     4175, "After tax, CPP, EI and her group benefit premiums (pay stubs)"),
]

# Canada child benefit, July 2026 to June 2027 benefit period.
# Source: CRA indexation table (2026 column) and CRA CCB calculation page.
CCB_PARAMS = {
    "period": "July 2026 to June 2027",
    "income_year": 2025,
    "max_under6": 8157,
    "max_6to17": 6883,
    "t1": 38237,
    "t2": 82847,
    "rate1_two_children": 0.135,
    "base_phaseout_two_children": 6022,
    "rate2_two_children": 0.057,
}
# Adjusted family net income for 2025 (line 23600 for both spouses), as shown on the
# family's July 2026 CCB notice. Fictional input.
AFNI_2025 = 133600


def ccb_annual(afni, ages):
    """Annual CCB for two children using the July 2026 to June 2027 parameters."""
    p = CCB_PARAMS
    assert len(ages) == 2, "demo formula covers exactly two children"
    maximum = sum(p["max_under6"] if a < 6 else p["max_6to17"] for a in ages)
    if afni <= p["t1"]:
        reduction = 0.0
    elif afni <= p["t2"]:
        reduction = p["rate1_two_children"] * (afni - p["t1"])
    else:
        reduction = p["base_phaseout_two_children"] + p["rate2_two_children"] * (afni - p["t2"])
    return max(0.0, maximum - reduction)


def child_age(child, ym):
    years = ym[0] - child["birth"][0]
    if ym[1] < child["birth"][1]:
        years -= 1
    return years


def ccb_monthly(ym):
    # CCB moves to the 6-17 rate the month after a child turns 6.
    ages = []
    for c in CHILDREN:
        prev = add_months(ym, -1)
        ages.append(child_age(c, prev))
    return round(ccb_annual(AFNI_2025, ages) / 12)


CCB_NOW = ccb_monthly(START)

# CGEB (formerly GST/HST credit), July 2026 to June 2027: family maximum and phase-out.
CGEB_FAMILY_MAX = 890 + 2 * 234
CGEB_PHASEOUT_START = 46432
CGEB_PHASEOUT_RATE = 0.05
CGEB_ANNUAL = max(0, CGEB_FAMILY_MAX - CGEB_PHASEOUT_RATE * max(0, AFNI_2025 - CGEB_PHASEOUT_START))

# ---------------------------------------------------------------------------
# Budget lines (monthly dollars, October 2026 baseline)
# group: fixed / variable / irregular ; kind used for ratios
# ---------------------------------------------------------------------------
@dataclass
class Line:
    key: str
    label: str
    group: str
    amount: int
    note: str = ""
    essential: bool = False


EXPENSES = [
    Line("mortgage", "Mortgage payment", "fixed", 2340, "4.89% fixed, term ends June 2027", True),
    Line("property_tax", "Property tax", "fixed", 375, "$4,500/year", True),
    Line("home_insurance", "Home insurance", "fixed", 142, "$1,700/year", True),
    Line("car_loan", "Car loan (2023 CR-V)", "fixed", 420, "6.49%", True),
    Line("auto_insurance", "Auto insurance (2 vehicles)", "fixed", 385, "", True),
    Line("gas", "Gas", "fixed", 340, "Two cars; Marcus commutes", True),
    Line("visa_min", "Visa minimum payment", "fixed", 126, "20.99%", True),
    Line("student_loan", "Student loan (Sarah, federal)", "fixed", 180, "0% interest (federal portion)", True),
    Line("care_lily", "Child care, Lily (before/after school)", "fixed", 680, "$34/day x 20 days", True),
    Line("care_owen", "Child care, Owen (private home daycare)", "fixed", 1100, "Not enrolled in the $22/day program", True),
    Line("phone", "Phones (2 lines)", "fixed", 145, "", True),
    Line("internet", "Internet", "fixed", 85, "", True),
    Line("streaming", "Streaming services", "fixed", 62, "Four services"),
    Line("resp_lily", "RESP contribution, Lily", "fixed", 208, "$2,496/year earns about $499 CESG (the full grant needs $2,500)"),
    Line("resp_owen", "RESP contribution, Owen", "fixed", 104, "$1,248/year earns about $250 CESG"),
    Line("groceries", "Groceries", "variable", 950, "Family of 4", True),
    Line("dining", "Dining out and takeout", "variable", 380, "Includes Friday pizza night (about $180)"),
    Line("coffee", "Coffee (Marcus)", "variable", 110, "About $5 per workday"),
    Line("utilities", "Utilities (hydro, gas, water)", "variable", 285, "Seasonal average", True),
    Line("clothing", "Clothing and personal care", "variable", 180, ""),
    Line("kids", "Kids' activities", "variable", 120, "Swimming $80, other $40"),
    Line("household", "Household supplies", "variable", 95, "", True),
    Line("health", "Health costs (out of pocket)", "variable", 160, "Sarah's massage therapy, not yet claimed", True),
    Line("gifts", "Gifts and donations", "variable", 75, ""),
    Line("entertainment", "Entertainment and hobbies", "variable", 90, ""),
    Line("personal", "Personal spending money", "variable", 200, "$100 each"),
    Line("alcohol", "Alcohol", "variable", 60, ""),
    Line("online", "Online shopping", "variable", 120, "Mostly impulse purchases"),
]

IRREGULAR = [
    # key, label, annual dollars
    ("car_maint", "Vehicle maintenance and tires", 1800),
    ("holidays", "Holiday spending", 1500),
    ("birthdays", "Birthday gifts", 600),
    ("school", "Back-to-school (Lily)", 300),
    ("camp", "Summer camp (Lily)", 1200),
    ("home_maint", "Home maintenance", 1200),
    ("vacation", "Family camping trip", 2000),
    ("tax_prep", "Tax software", 50),
]
IRREGULAR_ANNUAL = sum(a for _, _, a in IRREGULAR)
IRREGULAR_MONTHLY = round(IRREGULAR_ANNUAL / 12)

# Spending changes the family agreed to in the interview (effective November 2026).
CUTS = [
    ("coffee", 90, "Coffee at home most days ($110 to $20)"),
    ("streaming", 33, "Keep two streaming services ($62 to $29)"),
    ("online", 72, "48-hour rule for online purchases ($120 to $48)"),
    ("dining", 80, "Fewer takeout nights; Friday pizza stays ($380 to $300)"),
    ("groceries", 50, "Weekly meal plan ($950 to $900)"),
    ("phone", 50, "Move both lines to lower-cost plans ($145 to $95)"),
]
CUTS_TOTAL = sum(c for _, c, _ in CUTS)

# Dated plan events. Each changes monthly cash flow from the stated month onward.
T1213_MONTHLY = 300      # Sarah's child care deduction paid through payroll (if CRA approves)
T1213_START = (2027, 1)
OWEN_RESP_EXTRA = 104    # raise Owen's RESP to $208/month
OWEN_RESP_START = (2027, 1)
LIFE_PREMIUM = 110       # midpoint of $95-$125 estimate, both term policies
LIFE_START = (2027, 2)
DI_PREMIUM = 100         # midpoint of $80-$120 estimate, Sarah's disability policy
DI_START = (2027, 3)
WILLS_COST = 1200        # one-time, paid from the reserve
WILLS_MONTH = (2027, 1)
REFUND_2026 = 3600       # Sarah's 2026 refund, assumed equal to her 2025 refund
REFUND_MONTH = (2027, 5)

# ---------------------------------------------------------------------------
# Balance sheet, October 31, 2026
# ---------------------------------------------------------------------------
CASH = [
    ("chequing", "Joint chequing", 3200, "Operating account; stays at about this level"),
    ("reserve", "EQ Bank savings (reserve)", 6800, "Becomes the emergency reserve"),
    ("sarah_savings", "Sarah's savings", 1400, "Moved into the reserve in November"),
]
REGISTERED = [
    ("rrsp_sarah", "RRSP, Sarah", 14200, "Balanced mutual fund, 2.31% MER"),
    ("rrsp_marcus", "RRSP, Marcus", 0, "Contributes to HOOPP instead"),
    ("tfsa_marcus", "TFSA, Marcus", 8500, "GIC maturing December 2026"),
    ("tfsa_sarah", "TFSA, Sarah", 3200, "Cash earning 0.05%"),
    ("resp_lily", "RESP, Lily", 7500, "Family plan"),
    ("resp_owen", "RESP, Owen", 1200, "Family plan"),
]
HOME_VALUE = 535000
VEHICLES = [("crv", "2023 Honda CR-V", 28000), ("corolla", "2019 Toyota Corolla", 12000)]

DEBTS = {
    "mortgage": {"label": "Mortgage", "balance": 412000.0, "rate": 0.0489, "payment": 2340,
                 "compounding": "semi-annual"},
    "car": {"label": "Car loan", "balance": 18400.0, "rate": 0.0649, "payment": 420},
    "visa": {"label": "Visa", "balance": 4200.0, "rate": 0.2099, "payment": 126},
    "student": {"label": "Student loan", "balance": 8900.0, "rate": 0.0, "payment": 180},
}


def total(items, idx=2):
    return sum(x[idx] for x in items)


CASH_TOTAL = total(CASH)
REGISTERED_TOTAL = total(REGISTERED)
VEHICLE_TOTAL = total(VEHICLES)
ASSETS_TOTAL = CASH_TOTAL + REGISTERED_TOTAL + VEHICLE_TOTAL + HOME_VALUE
LIABILITIES_TOTAL = int(sum(d["balance"] for d in DEBTS.values()))
NET_WORTH = ASSETS_TOTAL - LIABILITIES_TOTAL
HOME_EQUITY = HOME_VALUE - int(DEBTS["mortgage"]["balance"])
NET_WORTH_EXCL_HOME = (ASSETS_TOTAL - HOME_VALUE) - (LIABILITIES_TOTAL - int(DEBTS["mortgage"]["balance"]))


def monthly_rate(debt):
    if debt.get("compounding") == "semi-annual":
        return (1 + debt["rate"] / 2) ** (1 / 6) - 1
    return debt["rate"] / 12


def mortgage_payment(principal, annual_rate, months):
    r = (1 + annual_rate / 2) ** (1 / 6) - 1
    return principal * r / (1 - (1 + r) ** -months)


def remaining_amortization_months(balance, debt):
    r = monthly_rate(debt)
    p = debt["payment"]
    if r == 0:
        return math.ceil(balance / p)
    return math.ceil(-math.log(1 - balance * r / p) / math.log(1 + r))


# ---------------------------------------------------------------------------
# Budget totals
# ---------------------------------------------------------------------------
def expense(key):
    for line in EXPENSES:
        if line.key == key:
            return line.amount
    raise KeyError(key)


FIXED_TOTAL = sum(l.amount for l in EXPENSES if l.group == "fixed")
VARIABLE_TOTAL = sum(l.amount for l in EXPENSES if l.group == "variable")
EXPENSES_TOTAL = FIXED_TOTAL + VARIABLE_TOTAL + IRREGULAR_MONTHLY
PAY_TOTAL = sum(a for _, _, a, _ in INCOME)
INCOME_TOTAL = PAY_TOTAL + CCB_NOW
BASELINE_SURPLUS = INCOME_TOTAL - EXPENSES_TOTAL

# Core monthly spending for the reserve target, after the agreed cuts and with the new
# insurance premiums (what the family must keep paying if one income stops).
_cut_map = {k: c for k, c, _ in CUTS}
ESSENTIAL_MONTHLY = (sum(l.amount - _cut_map.get(l.key, 0) for l in EXPENSES if l.essential)
                     + LIFE_PREMIUM + DI_PREMIUM)
# The plan's reserve target is a starter floor of 2 months; the family's own goal and the
# skill's general guide are 3 months, reached after the loans are repaid.
RESERVE_TARGET_MONTHS = 2
RESERVE_TARGET = int(math.ceil(ESSENTIAL_MONTHLY * RESERVE_TARGET_MONTHS / 500.0) * 500)
RESERVE_FULL_MONTHS = 3
RESERVE_FULL = int(math.ceil(ESSENTIAL_MONTHLY * RESERVE_FULL_MONTHS / 500.0) * 500)

# Phase 3 split of monthly free cash flow once the reserve is full (shares sum to 1).
# Sarah's TFSA, not her RRSP: after her child care deduction her 2026 taxable income sits in
# the lowest federal and Ontario brackets (about 19% combined), well below Marcus's (about
# 29.65%), so an RRSP deduction for her now is worth little. See demo_text.py, Phase 3.
PHASE3_SPLIT = [
    ("tfsa_sarah", "Sarah's TFSA", 0.40),
    ("tfsa_marcus", "Marcus's TFSA", 0.30),
    ("kitchen", "Kitchen renovation fund", 0.30),
]

GROWTH = 0.05  # illustrative nominal return for invested balances; not a forecast
VEHICLE_DEPRECIATION = 0.15  # per year, illustrative


# ---------------------------------------------------------------------------
# Month-by-month simulation
# ---------------------------------------------------------------------------
@dataclass
class Month:
    ym: tuple
    income: int
    spending: int
    surplus: int
    ccb: int
    allocations: dict = field(default_factory=dict)
    balances: dict = field(default_factory=dict)
    events: list = field(default_factory=list)


def scheduled_cash_flow(ym, debts_open):
    """Return (income, spending, events) for a month, before extra allocations."""
    ccb = ccb_monthly(ym)
    income = PAY_TOTAL + ccb
    events = []
    if ge(ym, T1213_START):
        income += T1213_MONTHLY
    spending = EXPENSES_TOTAL - CUTS_TOTAL
    # Debt payments end when each debt is repaid.
    for key, line in (("car", "car_loan"), ("visa", "visa_min"), ("student", "student_loan")):
        if not debts_open[key]:
            spending -= expense(line)
    if ge(ym, OWEN_RESP_START):
        spending += OWEN_RESP_EXTRA
    if ge(ym, LIFE_START):
        spending += LIFE_PREMIUM
    if ge(ym, DI_START):
        spending += DI_PREMIUM
    return income, spending, ccb, events


def simulate(months=HORIZON_MONTHS, overrides=None):
    """Simulate the plan. `overrides` maps ym -> dict of actual adjustments used by the
    check-in (for example {'spending_delta': 61})."""
    overrides = overrides or {}
    bal = {k: d["balance"] for k, d in DEBTS.items()}
    reserve = float(CASH[1][2])
    invest = {k: float(v) for k, _, v, _ in REGISTERED}
    invest["kitchen"] = 0.0
    vehicles = float(VEHICLE_TOTAL)
    rows = []
    phase3_started = None
    for i in range(months):
        ym = add_months(START, i)
        open_ = {k: bal[k] > 0.005 for k in bal}
        income, spending, ccb, events = scheduled_cash_flow(ym, open_)
        ov = overrides.get(ym, {})
        spending += ov.get("spending_delta", 0)
        income += ov.get("income_delta", 0)
        surplus = income - spending
        alloc = {}

        # Lump sums and one-time transfers.
        if i == 0:
            reserve += CASH[2][2]
            alloc["reserve_transfer"] = CASH[2][2]
            events.append("Sarah's $1,400 savings moved into the reserve")
        lump = 0.0
        if ym == WILLS_MONTH:
            reserve -= WILLS_COST
            events.append(f"Wills and powers of attorney paid from reserve (${WILLS_COST:,})")
        if ym == REFUND_MONTH:
            lump = float(REFUND_2026)
            events.append(f"Sarah's 2026 tax refund (${REFUND_2026:,}, assumed)")

        # Interest and scheduled payments.
        interest = {}
        for k in bal:
            if bal[k] <= 0.005:
                continue
            r = monthly_rate(DEBTS[k])
            interest[k] = bal[k] * r
            bal[k] += interest[k]
            pay = min(bal[k], DEBTS[k]["payment"])
            bal[k] -= pay
            # A final partial payment frees the rest of that month's budgeted amount.
            if bal[k] <= 0.005 and pay < DEBTS[k]["payment"] and k != "mortgage":
                surplus += DEBTS[k]["payment"] - pay
                bal[k] = 0.0
                events.append(f"{DEBTS[k]['label']} paid off")

        # Free cash this month = surplus + lump sum. Assign each dollar once.
        free = surplus + lump
        if free < 0:
            # A shortfall is carried on the Visa (as it was before the plan).
            bal["visa"] += -free
            alloc["visa_shortfall"] = -free
            free = 0.0
        if bal["visa"] > 0.005 and free > 0:
            pay = min(free, bal["visa"])
            bal["visa"] -= pay
            free -= pay
            alloc["visa_extra"] = pay
            if bal["visa"] <= 0.005:
                bal["visa"] = 0.0
                events.append("Visa paid off")
        if free > 0 and reserve < RESERVE_TARGET:
            put = min(free, RESERVE_TARGET - reserve)
            reserve += put
            free -= put
            alloc["reserve"] = put
            if reserve >= RESERVE_TARGET - 0.005:
                events.append("Reserve reached its target")
        if free > 0:
            if phase3_started is None:
                phase3_started = ym
            for key, _, share in PHASE3_SPLIT:
                invest[key] += free * share
                alloc[key] = alloc.get(key, 0) + free * share
            free = 0.0

        # Contributions inside the budget: RESPs plus CESG (20%, $500/yr cap per child).
        owen = expense("resp_owen") + (OWEN_RESP_EXTRA if ge(ym, OWEN_RESP_START) else 0)
        lily = expense("resp_lily")
        invest["resp_lily"] += lily * 1.2
        invest["resp_owen"] += owen * 1.2
        # Illustrative growth on invested balances.
        for k in invest:
            invest[k] *= (1 + GROWTH) ** (1 / 12)
        vehicles *= (1 - VEHICLE_DEPRECIATION) ** (1 / 12)

        balances = {k: round(v, 2) for k, v in bal.items()}
        balances["reserve"] = round(reserve, 2)
        balances.update({k: round(v, 2) for k, v in invest.items()})
        balances["vehicles"] = round(vehicles, 2)
        balances["chequing"] = CASH[0][2]
        rows.append(Month(ym, income, spending, round(surplus), ccb, alloc, balances, events))
    return rows


def net_worth_from(b):
    assets = (b["chequing"] + b["reserve"] + b["rrsp_sarah"] + b["rrsp_marcus"] + b["tfsa_marcus"]
              + b["tfsa_sarah"] + b["resp_lily"] + b["resp_owen"] + b["kitchen"] + b["vehicles"]
              + HOME_VALUE)
    debts = b["mortgage"] + b["car"] + b["visa"] + b["student"]
    return assets - debts


def milestones(rows):
    found = {}
    for r in rows:
        for e in r.events:
            if e.endswith("paid off") or e.startswith("Reserve reached"):
                found.setdefault(e, r.ym)
        if r.balances["visa"] == 0 and "visa_zero" not in found:
            found["visa_zero"] = r.ym
    # First month any money goes to Phase 3 goals.
    for r in rows:
        if any(k in r.allocations for k, _, _ in PHASE3_SPLIT):
            found["phase3"] = r.ym
            found["phase3_amount"] = round(sum(r.allocations.get(k, 0) for k, _, _ in PHASE3_SPLIT))
            break
    return found


ROWS = simulate()
MILESTONES = milestones(ROWS)


def row_for(ym):
    for r in ROWS:
        if r.ym == ym:
            return r
    raise KeyError(ym)


# ---------------------------------------------------------------------------
# Insurance needs (DIME), rounded to the nearest $1,000
# ---------------------------------------------------------------------------
def r1000(x):
    return int(round(x / 1000.0) * 1000)


CPP_SURVIVOR_EST = 500  # rough monthly estimate for a survivor under 65; confirm with Service Canada
EDUCATION_PER_CHILD = 100000
FINAL_EXPENSES = 12000
RESP_NOW = REGISTERED[4][2] + REGISTERED[5][2]
CONSUMER_DEBT = int(DEBTS["car"]["balance"] + DEBTS["visa"]["balance"] + DEBTS["student"]["balance"])


def dime(person):
    pay = INCOME[0][2] if person == "marcus" else INCOME[1][2]
    income_replacement = r1000((0.8 * pay - CPP_SURVIVOR_EST) * 12 * 15)
    mortgage = int(DEBTS["mortgage"]["balance"])
    education = EDUCATION_PER_CHILD * 2 - RESP_NOW
    child_care = 0 if person == "marcus" else 1500 * 12 * 10
    total_need = CONSUMER_DEBT + income_replacement + mortgage + education + child_care + FINAL_EXPENSES
    existing = 184000 if person == "marcus" else 65000
    return {
        "debt": CONSUMER_DEBT,
        "income": income_replacement,
        "mortgage": mortgage,
        "education": education,
        "child_care": child_care,
        "final": FINAL_EXPENSES,
        "total": total_need,
        "existing": existing,
        "gap": r1000(total_need - existing),
    }


DIME = {"marcus": dime("marcus"), "sarah": dime("sarah")}

# ---------------------------------------------------------------------------
# CPP timing (statement estimates, today's dollars)
# ---------------------------------------------------------------------------
CPP_AT_65 = {"marcus": 950, "sarah": 600}  # from My Service Canada Account (fictional)


def cpp_at(age, base):
    if age < 65:
        return round(base * (1 - 0.006 * (65 - age) * 12))
    return round(base * (1 + 0.007 * (age - 65) * 12))


def breakeven(base, start_age):
    a = cpp_at(start_age, base)
    # cumulative equality: a*(x-start) = base*(x-65)
    return (a * start_age - base * 65) / (a - base)


OAS_Q4_2026 = 762.50  # monthly maximum, ages 65-74, October to December 2026


# ---------------------------------------------------------------------------
# Check-in (November 2026): actual spending differences from the plan
# ---------------------------------------------------------------------------
CHECKIN_MONTH = (2026, 11)
CHECKIN_ACTUALS = {
    # category key: (planned, actual, note)
    "coffee": (20, 46, "Coffee at home 3 days a week so far"),
    "online": (48, 75, "One birthday order"),
    "groceries": (900, 915, ""),
    "dining": (300, 290, ""),
    "phone": (95, 145, "New plans start with the December bill"),
}
# Irregular costs: the monthly average moves to a sinking-fund sub-account whether or not a
# bill arrives, so a quiet month is not surplus. Only the categories above differ.
CHECKIN_SPENDING_DELTA = sum(a - p for p, a, _ in CHECKIN_ACTUALS.values())
CHECKIN_ROWS = simulate(months=1, overrides={CHECKIN_MONTH: {"spending_delta": CHECKIN_SPENDING_DELTA}})


if __name__ == "__main__":
    print("Income", INCOME_TOTAL, "Expenses", EXPENSES_TOTAL, "Surplus", BASELINE_SURPLUS)
    print("CCB now", CCB_NOW, "CGEB", CGEB_ANNUAL)
    print("Assets", ASSETS_TOTAL, "Liabilities", LIABILITIES_TOTAL, "NW", NET_WORTH, "NW excl home", NET_WORTH_EXCL_HOME)
    print("Essential", ESSENTIAL_MONTHLY, "Reserve target", RESERVE_TARGET)
    for r in ROWS[:24]:
        print(month_label(r.ym, True), r.income, r.spending, r.surplus, {k: round(v) for k, v in r.allocations.items()},
              round(r.balances["visa"]), round(r.balances["reserve"]), r.events)
    print(MILESTONES)
    c = CHECKIN_ROWS[0]
    print("Check-in", CHECKIN_SPENDING_DELTA, c.surplus, c.allocations, round(c.balances["visa"]))
