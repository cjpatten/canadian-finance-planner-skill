"""Markdown renderers for the Chen demo. All values come from demo_model."""

from __future__ import annotations

import demo_model as m

FICTION = ("> **Fictional example.** The Chen family, their employers and every balance are made up. "
           "Dates in this example are scenario dates. Government figures are shown with the benefit "
           "period or tax year they apply to; do not reuse them for a real plan without checking "
           "`references/current-figures.md` and the official source.")


def d(x, cents=False):
    """Format dollars. Negative values use a leading minus sign."""
    if cents:
        s = f"${abs(x):,.2f}"
    else:
        s = f"${abs(round(x)):,}"
    return ("-" + s) if round(x, 2) < 0 else s


def pct(x, digits=1):
    return f"{x * 100:.{digits}f}%"


def ml(ym):
    return m.month_label(ym)


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


GROSS = {"marcus": 92000, "sarah": 65000}
GROSS_MONTHLY = round(sum(GROSS.values()) / 12)
HOUSING = m.expense("mortgage") + m.expense("property_tax") + m.expense("utilities")
GDS = HOUSING / GROSS_MONTHLY
TDS = (HOUSING + m.expense("car_loan") + m.expense("visa_min") + m.expense("student_loan")) / GROSS_MONTHLY
RESERVE_NOW = m.CASH[1][2] + m.CASH[2][2]
CCB_ANNUAL = m.ccb_annual(m.AFNI_2025, [4, 1])


def ccb_worksheet():
    p = m.CCB_PARAMS
    maximum = 2 * p["max_under6"]
    over = m.AFNI_2025 - p["t2"]
    red = p["base_phaseout_two_children"] + p["rate2_two_children"] * over
    return [
        f"Maximum for two children under 6: 2 x ${p['max_under6']:,} = ${maximum:,}",
        f"2025 adjusted family net income (from the CRA notice): ${m.AFNI_2025:,}",
        f"Reduction: ${p['base_phaseout_two_children']:,} + 5.7% x (${m.AFNI_2025:,} - ${p['t2']:,}) = {d(red, True)}",
        f"Annual benefit: ${maximum:,} - {d(red, True)} = {d(CCB_ANNUAL, True)} (about ${m.CCB_NOW:,}/month)",
    ]


# ---------------------------------------------------------------------------
def profile_md():
    nw = m.NET_WORTH
    lines = [
        "# Marcus and Sarah Chen: financial profile",
        "",
        FICTION,
        "",
        f"**Balances as of:** {m.AS_OF}  ",
        f"**Prepared:** {m.PREPARED}  ",
        "**Province:** Ontario  ",
        "**Status:** Interview complete",
        "",
        "## Who we are",
        "",
        "- **Marcus Chen**, 33, IT systems analyst at a hospital (permanent, unionized, HOOPP defined benefit pension)",
        "- **Sarah Chen**, 31, office manager at a dental clinic (permanent, no workplace pension)",
        "- Married since 2020. Two children: Lily (born February 2022, age 4) and Owen (born March 2025, age 1)",
        "- Townhouse in Barrie, Ontario, bought in 2021",
        "- No health conditions that affect the plan; no dependent parents",
        "",
        "## Income",
        "",
        table(["Source", "Monthly", "Basis"], [
            [lbl, d(amt), note] for _, lbl, amt, note in m.INCOME
        ] + [
            ["Canada child benefit (CCB)", d(m.CCB_NOW), f"CRA notice for {m.CCB_PARAMS['period']}, based on 2025 income"],
            ["**Total monthly income**", f"**{d(m.INCOME_TOTAL)}**", ""],
        ]),
        "",
        f"Gross salaries: Marcus ${GROSS['marcus']:,}, Sarah ${GROSS['sarah']:,} (total ${sum(GROSS.values()):,}).",
        "",
        "### How the child benefit was checked",
        "",
        "The CCB uses the **previous year's adjusted family net income** (line 23600 for both spouses), "
        "not this year's gross salaries. The family's July 2026 notice shows the amount; the worksheet "
        "below confirms it with CRA's published formula for the July 2026 to June 2027 period.",
        "",
    ] + [f"- {x}" for x in ccb_worksheet()] + [
        "",
        f"**Canada Groceries and Essentials Benefit (formerly the GST/HST credit):** $0. At "
        f"${m.AFNI_2025:,} of family net income the {d(m.CGEB_FAMILY_MAX)} family maximum is fully phased out "
        f"(phase-out starts at ${m.CGEB_PHASEOUT_START:,}).",
        "**Ontario Trillium Benefit and Ontario Child Benefit:** none expected at this income; CRA calculates "
        "both automatically when the family files.",
        "",
        "Sarah's 2025 notice of assessment shows a **$3,600 refund**, mostly from the child care expense "
        "deduction she claims as the lower-income spouse. It arrives once a year, so the budget does not "
        "count it as monthly income.",
        "",
        "## What we owe",
        "",
        table(["Debt", "Balance", "Rate", "Payment", "Notes"], [
            ["Mortgage", d(m.DEBTS["mortgage"]["balance"]), "4.89% fixed", d(m.DEBTS["mortgage"]["payment"]) + "/month",
             f"Refinanced June 2022, 30-year amortization; term ends June 2027; about "
             f"{m.remaining_amortization_months(412000, m.DEBTS['mortgage']) // 12} years left"],
            ["Car loan (2023 CR-V)", d(m.DEBTS["car"]["balance"]), "6.49%", "$420/month", "Marcus"],
            ["Visa", d(m.DEBTS["visa"]["balance"]), "20.99%", "$126/month minimum", "Sarah; recent shortfalls landed here"],
            ["Student loan (federal)", d(m.DEBTS["student"]["balance"]), "0%", "$180/month", "Sarah"],
            ["**Total**", f"**{d(m.LIABILITIES_TOTAL)}**", "", "", ""],
        ]),
        "",
        "No payday loans, buy-now-pay-later balances, tax debt or collections.",
        "",
        "## What we own",
        "",
        table(["Asset", "Value", "Notes"],
              [[lbl, d(v), note] for _, lbl, v, note in m.CASH]
              + [[lbl, d(v), note] for _, lbl, v, note in m.REGISTERED]
              + [["Home (estimated market value)", d(m.HOME_VALUE), "Recorded at market value; the mortgage is listed under debts"]]
              + [[lbl, d(v), "Estimated"] for _, lbl, v in m.VEHICLES]
              + [["**Total assets**", f"**{d(m.ASSETS_TOTAL)}**", ""]]),
        "",
        "## Net worth",
        "",
        "Assets are recorded at full market value and each loan is subtracted once.",
        "",
        table(["Line", "Amount"], [
            ["Cash and savings", d(m.CASH_TOTAL)],
            ["Registered accounts (RRSP, TFSA, RESP)", d(m.REGISTERED_TOTAL)],
            ["Vehicles", d(m.VEHICLE_TOTAL)],
            ["Home (market value)", d(m.HOME_VALUE)],
            ["**Total assets**", f"**{d(m.ASSETS_TOTAL)}**"],
            ["Total debts (mortgage, car, Visa, student loan)", d(-m.LIABILITIES_TOTAL)],
            ["**Net worth**", f"**{d(nw)}**"],
            ["Net worth excluding the home and the mortgage", d(m.NET_WORTH_EXCL_HOME)],
            ["Home equity (value minus mortgage)", d(m.HOME_EQUITY)],
        ]),
        "",
        f"Check: {d(m.NET_WORTH_EXCL_HOME)} + {d(m.HOME_EQUITY)} home equity = {d(nw)}.",
        "",
        "## Insurance and estate documents",
        "",
        "- **Marcus (employer):** family health and dental; life insurance 2x salary ($184,000); short-term "
        "disability at 100% for 15 weeks; long-term disability at 66% after 15 weeks; $500 health spending "
        "account that resets April 1.",
        "- **Sarah (employer):** individual health and dental; life insurance 1x salary ($65,000); no disability coverage.",
        "- **Personal policies:** none.",
        "- **Wills and powers of attorney:** none. No guardian named for the children.",
        "",
        "## Registered account room (CRA account, viewed October 2026; not yet reconciled)",
        "",
        table(["Item", "Marcus", "Sarah"], [
            ["RRSP deduction limit (2025 notice of assessment)", "$22,400", "$38,600"],
            ["Unused RRSP contributions on that notice", "to confirm", "to confirm"],
            ["TFSA room at January 1, 2026 (CRA account)", "$48,500", "$53,800"],
            ["Home Buyers' Plan balance", "$0", "$0"],
        ]),
        "",
        "These are CRA figures, not confirmed room. Before any deposit, confirm the unused contributions on "
        "each notice, any RRSP or TFSA deposit made in 2026 (CRA's TFSA figure is updated once a year, in "
        "spring) and any 2026 TFSA withdrawal. The 2027 TFSA limit published by CRA is $7,500 each.",
        "",
        "## Goals",
        "",
        "1. Stop using the Visa to cover monthly shortfalls and pay it off.",
        "2. Protect the children: wills, guardianship, life and disability insurance.",
        "3. Build an emergency reserve.",
        "4. Get the full education grant for both children.",
        "5. Later: kitchen renovation (about $25,000), retirement savings, possibly a larger home.",
        "",
        "Risk tolerance: moderate. Budget style: flexible. Debt stress: 7 out of 10.",
        "",
        "## Privacy note",
        "",
        "This profile stores no social insurance numbers, account numbers, card numbers or street address. "
        "Statement figures were typed in as totals.",
        "",
    ]
    return "\n".join(lines)


# ---------------------------------------------------------------------------
def budget_md():
    cut = {k: c for k, c, _ in m.CUTS}
    fixed = [l for l in m.EXPENSES if l.group == "fixed"]
    var = [l for l in m.EXPENSES if l.group == "variable"]
    plan_total = m.EXPENSES_TOTAL - m.CUTS_TOTAL
    lines = [
        "# Marcus and Sarah Chen: monthly budget",
        "",
        FICTION,
        "",
        f"**Based on:** pay stubs and three months of statements to {m.AS_OF}  ",
        f"**Prepared:** {m.PREPARED}",
        "",
        "## Monthly income",
        "",
        table(["Source", "Amount"], [[lbl, d(a)] for _, lbl, a, _ in m.INCOME]
              + [["Canada child benefit", d(m.CCB_NOW)], ["**Total**", f"**{d(m.INCOME_TOTAL)}**"]]),
        "",
        f"The child benefit is the July 2026 to June 2027 amount, calculated from 2025 adjusted family "
        f"net income of ${m.AFNI_2025:,} (see the profile). Earlier drafts used gross salaries, which "
        "overstated it.",
        "",
        "## Spending today",
        "",
        "### Fixed",
        "",
        table(["Category", "Amount", "Notes"], [[l.label, d(l.amount), l.note] for l in fixed]
              + [["**Total fixed**", f"**{d(m.FIXED_TOTAL)}**", ""]]),
        "",
        "### Variable",
        "",
        table(["Category", "Amount", "Notes"], [[l.label, d(l.amount), l.note] for l in var]
              + [["**Total variable**", f"**{d(m.VARIABLE_TOTAL)}**", ""]]),
        "",
        "### Irregular costs (set aside monthly)",
        "",
        table(["Item", "Per year", "Per month"], [[lbl, d(a), d(a / 12)] for _, lbl, a in m.IRREGULAR]
              + [["**Total**", f"**{d(m.IRREGULAR_ANNUAL)}**", f"**{d(m.IRREGULAR_MONTHLY)}**"]]),
        "",
        "The monthly amount moves to a sinking-fund sub-account each payday, so a month without an "
        "irregular bill is not extra money.",
        "",
        "## Summary",
        "",
        table(["", "Monthly", "Annual"], [
            ["Income", d(m.INCOME_TOTAL), d(m.INCOME_TOTAL * 12)],
            ["Fixed", d(m.FIXED_TOTAL), d(m.FIXED_TOTAL * 12)],
            ["Variable", d(m.VARIABLE_TOTAL), d(m.VARIABLE_TOTAL * 12)],
            ["Irregular (average)", d(m.IRREGULAR_MONTHLY), d(m.IRREGULAR_MONTHLY * 12)],
            ["**Total spending**", f"**{d(m.EXPENSES_TOTAL)}**", f"**{d(m.EXPENSES_TOTAL * 12)}**"],
            ["**Monthly result**", f"**{d(m.BASELINE_SURPLUS)}**", f"**{d(m.BASELINE_SURPLUS * 12)}**"],
        ]),
        "",
        f"**The household spends {d(-m.BASELINE_SURPLUS)} a month more than it brings in.** The gap has "
        "been going on the Visa, which is why that balance does not come down.",
        "",
        "## Key ratios",
        "",
        table(["Measure", "Value", "Guide"], [
            ["Housing costs / gross income (mortgage, property tax, utilities)", pct(GDS), "Under 32% is comfortable"],
            ["All debt payments / gross income", pct(TDS), "Under 40% is comfortable"],
            ["Emergency reserve", f"{RESERVE_NOW / m.ESSENTIAL_MONTHLY:.1f} months of core spending",
             f"Starter floor {m.RESERVE_TARGET_MONTHS} months ({d(m.RESERVE_TARGET)}); goal {m.RESERVE_FULL_MONTHS} months ({d(m.RESERVE_FULL)})"],
            ["Saving rate (RESP only)", pct((m.expense('resp_lily') + m.expense('resp_owen')) / m.INCOME_TOTAL), "10% or more over time"],
        ]),
        "",
        "## Changes the family agreed to (from November 2026)",
        "",
        table(["Change", "Monthly saving"], [[note, d(c)] for _, c, note in m.CUTS]
              + [["**Total**", f"**{d(m.CUTS_TOTAL)}**"]]),
        "",
        "Protected on purpose: Friday pizza night, Lily's swimming, the camping trip and $100 each of personal money.",
        "",
        "## Plan budget by month",
        "",
        "Each row is one month of the projection. The free cash in the last column is assigned once, "
        "in the order shown in the plan.",
        "",
        table(["Month", "Income", "Spending", "Free cash", "What changed"],
              [[ml(r.ym), d(r.income), d(r.spending), d(r.surplus), "; ".join(_change_notes(r.ym)) or ""]
               for r in m.ROWS[:7]]),
        "",
        "## Money left on the table",
        "",
        "- **Massage therapy:** Sarah has her own employer plan, which normally pays first for her own claims. "
        "Submit her receipts there first, then send the unpaid balance to Marcus's family plan as the second "
        "payer (80% of paramedical costs, up to $500 a year per practitioner). Together the plans should return "
        "at least the roughly $400 a year Marcus's plan pays on its own; the exact amount depends on Sarah's "
        "plan, so the projection counts none of it. Reimbursements go to the reserve.",
        "- **Health spending account:** Marcus's $500 resets April 1, 2027. Use it on eligible receipts before then.",
        f"- **Owen's education grant:** $104 a month ($1,248 a year) earns about $250 of the $500 yearly "
        "Canada Education Savings Grant. $208 a month ($2,496 a year) earns about $499; a $4 top-up "
        "per child in December would reach the full $500.",
        "- **Ontario's reduced child care fees:** licensed providers enrolled in the Canada-wide program "
        "cannot charge more than $22 a day for eligible children under 6. Owen's private home daycare "
        "is not enrolled. If an enrolled space opens, the saving could be more than $500 a month; "
        "the plan does not count on it.",
        "- **Investment fees:** Sarah's RRSP fund charges 2.31% a year (about $328 on $14,200). A "
        "low-cost balanced ETF costs about 0.2% (about $28). Confirm the fund's current MER before switching.",
        "",
    ]
    return "\n".join(lines)


def _change_notes(ym):
    notes = []
    if ym == m.START:
        notes.append(f"Agreed cuts ({d(m.CUTS_TOTAL)})")
    if ym == m.T1213_START:
        notes.append(f"Payroll tax relief +{d(m.T1213_MONTHLY)}; Owen RESP +{d(m.OWEN_RESP_EXTRA)}")
    if ym == m.LIFE_START:
        notes.append(f"Life insurance +{d(m.LIFE_PREMIUM)}")
    if ym == m.DI_START:
        notes.append(f"Sarah's disability insurance +{d(m.DI_PREMIUM)}")
    if ym == m.REFUND_MONTH:
        notes.append(f"Tax refund {d(m.REFUND_2026)} (one time)")
    return notes


# ---------------------------------------------------------------------------
# Derived plan values
# ---------------------------------------------------------------------------
def year_end_rows():
    out = []
    for r in m.ROWS:
        if r.ym[1] == 12:
            out.append(r)
    return out


def resp_projection(start_balance, monthly_now, monthly_later, change_ym, birth, grant_so_far):
    """Project an RESP to the month the child turns 18 (illustrative 5% growth).
    Grant is 20% of contributions, capped at $500/year and $7,200 lifetime."""
    bal = float(start_balance)
    grant_total = float(grant_so_far)
    ym = m.START
    end = (birth[0] + 18, birth[1])
    year_grant = 0.0
    while not m.ge(ym, end):
        if ym[1] == 1:
            year_grant = 0.0
        c = monthly_later if m.ge(ym, change_ym) else monthly_now
        g = min(0.2 * c, 500 - year_grant, 7200 - grant_total)
        g = max(0.0, g)
        year_grant += g
        grant_total += g
        bal = (bal + c + g) * (1 + m.GROWTH) ** (1 / 12)
        ym = m.add_months(ym, 1)
    return round(bal, -2), round(grant_total)


RESP_LILY = resp_projection(7500, 208, 208, m.OWEN_RESP_START, m.CHILDREN[0]["birth"], 2000)
RESP_OWEN = resp_projection(1200, 104, 208, m.OWEN_RESP_START, m.CHILDREN[1]["birth"], 250)

JUNE_2027 = m.row_for((2027, 5)).balances["mortgage"]  # balance just before renewal
REMAINING_AT_RENEWAL = m.remaining_amortization_months(JUNE_2027, m.DEBTS["mortgage"])
RENEWAL_RATES = [0.0399, 0.0449, 0.0499]


def renewal_rows():
    rows = []
    for rate in RENEWAL_RATES:
        pay = m.mortgage_payment(JUNE_2027, rate, REMAINING_AT_RENEWAL)
        rows.append([f"{rate * 100:.2f}% (example rate)", d(pay), d(pay - m.DEBTS["mortgage"]["payment"])])
    return rows


def phase3_amount(ym):
    r = m.row_for(ym)
    return round(sum(r.allocations.get(k, 0) for k, _, _ in m.PHASE3_SPLIT))


PHASE3_START = m.MILESTONES["phase3"]          # month the reserve fills (partial amount)
PHASE3_FULL = m.add_months(PHASE3_START, 1)     # first full month of growth goals
AFTER_DEBTS = m.add_months(max(m.MILESTONES["Car loan paid off"], m.MILESTONES["Student loan paid off"]), 1)

SOURCES = [
    ("Canada child benefit amounts and thresholds, July 2026 to June 2027",
     "https://www.canada.ca/en/revenue-agency/services/tax/individuals/frequently-asked-questions-individuals/adjustment-personal-income-tax-benefit-amounts.html"),
    ("How CRA calculates the CCB (reduction rates)",
     "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/canada-child-benefit-overview/canada-child-benefit-we-calculate-your-ccb.html"),
    ("Canada Groceries and Essentials Benefit amounts, July 2026 to June 2027",
     "https://www.canada.ca/en/revenue-agency/services/child-family-benefits/canada-groceries-essentials-benefit/how-much.html"),
    ("Old Age Security amounts, October to December 2026",
     "https://www.canada.ca/en/services/benefits/publicpensions/old-age-security/payments.html"),
    ("CPP amounts (2026 maximums)",
     "https://www.canada.ca/en/services/benefits/publicpensions/cpp/payment-amounts.html"),
    ("RRSP and TFSA limits",
     "https://www.canada.ca/en/revenue-agency/services/tax/registered-plans-administrators/pspa/mp-rrsp-dpsp-tfsa-limits-ympe.html"),
    ("Ontario child care fee cap ($22/day, enrolled providers)",
     "https://www.canada.ca/en/employment-social-development/news/2026/09/canada-and-ontario-agree-to-four-year-extension-of-canadaontario-canada-wide-early-learning-and-child-care-agreement.html"),
    ("Form T1213, request to reduce tax deductions at source",
     "https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t1213.html"),
    ("Canada Education Savings Grant",
     "https://www.canada.ca/en/services/benefits/education/education-savings/savings-grant.html"),
]


def plan_md():
    p1_rows = [r for r in m.ROWS if not m.ge(r.ym, (2027, 6))]
    visa_done = m.MILESTONES["Visa paid off"]
    reserve_done = m.MILESTONES["Reserve reached its target"]
    car_done = m.MILESTONES["Car loan paid off"]
    student_done = m.MILESTONES["Student loan paid off"]
    p3_first = phase3_amount(PHASE3_FULL)
    p3_later = phase3_amount(AFTER_DEBTS)
    lines = [
        "# Marcus and Sarah Chen: financial plan",
        "",
        FICTION,
        "",
        f"**Prepared:** {m.PREPARED} (balances as of {m.AS_OF})  ",
        "**Next full review:** May 2027, before the mortgage renewal",
        "",
        "## Summary",
        "",
        f"The Chens have a positive net worth of **{d(m.NET_WORTH)}** ({d(m.NET_WORTH_EXCL_HOME)} without the "
        f"home and mortgage), steady jobs and a strong pension for Marcus. The problem is monthly cash flow: "
        f"at the correct child benefit they spend **{d(-m.BASELINE_SURPLUS)} a month more than they earn**, "
        "and the difference goes on a 20.99% Visa. They also have no wills, no named guardian and no "
        "disability coverage for Sarah.",
        "",
        "The plan fixes the cash flow first, protects the children, then builds savings. Each dollar of "
        "free cash is assigned to one goal at a time, in this order:",
        "",
        "1. Visa balance (until paid)",
        f"2. Emergency reserve (until it reaches the {d(m.RESERVE_TARGET)} starter floor)",
        "3. Growth goals: Sarah's TFSA, Marcus's TFSA and the kitchen fund",
        "",
        table(["Milestone", "Projected month", "How it is reached"], [
            ["Monthly shortfall closed", ml(m.START), f"Agreed spending changes ({d(m.CUTS_TOTAL)}/month)"],
            ["Visa paid off", ml(visa_done), "Free cash each month plus Sarah's 2026 tax refund"],
            ["Reserve reaches target", ml(reserve_done), f"All free cash after the Visa; {d(m.RESERVE_TARGET)} = {m.RESERVE_TARGET_MONTHS}-month starter floor"],
            ["Growth goals start", ml(PHASE3_START), f"Leftover that month, then {d(p3_first)}/month from {ml(PHASE3_FULL)}"],
            ["Student loan paid off", ml(student_done), "Scheduled $180 payments"],
            ["Car loan paid off", ml(car_done), "Scheduled $420 payments"],
            ["Growth goals rise", ml(AFTER_DEBTS), f"{d(p3_later)}/month once both loans are gone"],
        ]),
        "",
        "Dates come from a month-by-month projection of the balances, not from estimates. They move if "
        "income or spending changes; the monthly check-in updates them.",
        "",
        "## Phase 1: stabilize (November 2026 to May 2027)",
        "",
        "### Do this month",
        "",
        "1. **Make the agreed spending changes** (listed in the budget). They turn the monthly result from "
        f"{d(m.BASELINE_SURPLUS)} to {d(m.BASELINE_SURPLUS + m.CUTS_TOTAL)}.",
        "2. **Move Sarah's $1,400 savings into the EQ Bank account** and treat that account as the emergency "
        "reserve. Do not spend it on the Visa; it is the only cushion.",
        "3. **Sarah files Form T1213** to have her child care expense deduction reflected in payroll "
        f"withholding for 2027. If CRA approves, her pay rises by about {d(m.T1213_MONTHLY)} a month from "
        "January. This is the same tax relief as her spring refund, received monthly instead: her 2026 "
        "refund (spring 2027) is unaffected, and later refunds shrink by about the same amount. If CRA "
        "does not approve it, every date in this plan moves later.",
        "4. **Book a lawyer for wills, guardianship and powers of attorney** (estimate $800 to $1,500; "
        f"the plan uses {d(m.WILLS_COST)} paid from the reserve in January 2027).",
        "5. **Get term life and disability quotes** through an independent broker. Budget figures are "
        f"estimates until quotes arrive: life insurance for both about {d(m.LIFE_PREMIUM)}/month from "
        f"February, Sarah's disability policy about {d(m.DI_PREMIUM)}/month from March.",
        "",
        "### Do by March 31, 2027",
        "",
        f"6. **Raise Owen's RESP contribution to $208/month** from January to earn about $499 of the $500 yearly grant "
        f"(+{d(m.OWEN_RESP_EXTRA)}/month, already in the projection).",
        "7. **Use Marcus's $500 health spending account** before it resets April 1. Submit Sarah's "
        "massage receipts to her own plan first, then the unpaid balance to Marcus's plan.",
        "8. **Ask about Ontario's $22-a-day child care** for Owen (and whether Lily's program is enrolled). "
        "Not counted in the plan.",
        "",
        "### Where each month's free cash goes",
        "",
        table(["Month", "Free cash", "One-time money", "To Visa", "To reserve", "Visa after", "Reserve after"],
              [[ml(r.ym), d(r.surplus),
                (d(m.REFUND_2026) + " refund" if r.ym == m.REFUND_MONTH else
                 (d(-m.WILLS_COST) + " wills" if r.ym == m.WILLS_MONTH else
                  ("$1,400 transfer" if r.ym == m.START else ""))),
                d(r.allocations.get("visa_extra", 0)), d(r.allocations.get("reserve", 0)),
                d(r.balances["visa"]), d(r.balances["reserve"])] for r in p1_rows]),
        "",
        "The Visa column is in addition to the $126 minimum already in the budget. The reserve "
        "includes the $1,400 transfer and is reduced by the wills payment.",
        "",
        "## Phase 2: build the reserve (June 2027 to " + ml(reserve_done) + ")",
        "",
        f"After the Visa is gone, its $126 minimum and the free cash go to the reserve until it reaches "
        f"{d(m.RESERVE_TARGET)}. This is a starter floor of {m.RESERVE_TARGET_MONTHS} months of core spending "
        f"({d(m.ESSENTIAL_MONTHLY)}/month: housing, utilities, transport, loan payments, child care, groceries, "
        "phones and insurance), not the full goal. The family's goal, and the usual minimum, is "
        f"{m.RESERVE_FULL_MONTHS} months ({d(m.RESERVE_FULL)} at today's core spending). The plan stops at the floor first "
        "because both jobs are permanent, Marcus has 15 weeks of full-pay sick leave, and the growth goals "
        "would otherwise wait years. Once the car loan and student loan are gone, raise the reserve to "
        f"{d(m.RESERVE_FULL)}. The projection does not model that step, so its growth amounts after that "
        "point are an upper bound.",
        "",
        table(["Month", "Free cash to reserve", "Reserve balance"],
              [[ml(r.ym), d(r.allocations.get("reserve", 0)), d(r.balances["reserve"])]
               for r in m.ROWS if r.ym in [(2027, 6), (2027, 12), (2028, 2), (2028, 3), (2028, 12), reserve_done]]),
        "",
        "Free cash drops by about $106 from March 2028 because Lily turns 6 in February 2028 and her "
        "child benefit moves to the lower 6-to-17 rate. The projection keeps the July 2026 to June 2027 "
        "benefit amounts for later years; CRA recalculates each July from the prior year's income.",
        "",
        "## Phase 3: grow (from " + ml(PHASE3_START) + ")",
        "",
        table(["Goal", "Share", f"From {ml(PHASE3_FULL)}", f"From {ml(AFTER_DEBTS)}"],
              [[lbl, f"{int(share * 100)}%", d(p3_first * share), d(p3_later * share)] for _, lbl, share in m.PHASE3_SPLIT]
              + [["**Total**", "100%", f"**{d(p3_first)}**", f"**{d(p3_later)}**"]]),
        "",
        "The amounts in each column add up to the free cash for that month and nothing else is assigned "
        "to it. The long-term share goes to Sarah's TFSA, not her RRSP. After her $16,000 child care "
        "deduction, Sarah's 2026 taxable income is about $49,000, in the lowest federal (14%) and Ontario "
        "(5.05%) brackets, so an RRSP deduction for her is worth about 19% plus the child benefit increase "
        "(5.7% of the lower family net income with two children). Marcus's taxable income is in the 20.5% "
        "federal and 9.15% Ontario brackets (29.65% combined). If the family wants a deduction now, a "
        "spousal RRSP funded by Marcus is deducted at his rate and builds savings in Sarah's name. His notice "
        "shows a $22,400 deduction limit; confirm his unused contributions and any 2026 deposits before "
        "choosing an amount; compare it with the TFSA at tax time. Sarah's RRSP room carries forward for years "
        "when her income is higher. Tax rates are 2026 rates; confirm them before contributing.",
        "",
        "## Debts",
        "",
        table(["Debt", "Balance now", "Rate", "Payment", "Projected payoff"], [
            ["Visa", d(4200), "20.99%", "$126 + free cash", ml(visa_done)],
            ["Student loan", d(8900), "0%", "$180", ml(student_done)],
            ["Car loan", d(18400), "6.49%", "$420", ml(car_done)],
        ]),
        "",
        "The Visa is the only expensive debt and gets every extra dollar. The student loan carries no "
        "interest, so paying it early would not save money.",
        "",
        "## Mortgage renewal (June 2027)",
        "",
        f"Projected balance at renewal: **{d(JUNE_2027)}**, with about {REMAINING_AT_RENEWAL // 12} years "
        f"of amortization left ({REMAINING_AT_RENEWAL} payments). Payment over the same remaining amortization:",
        "",
        table(["Rate", "Monthly payment", "Change from $2,340"], renewal_rows()),
        "",
        "The rates are examples, not quotes. Start comparing offers in March 2027: the current lender's "
        "renewal offer, a mortgage broker and a credit union. Switching lenders at maturity has no "
        "prepayment penalty. The projection assumes the payment stays at $2,340; if the new payment is "
        "lower, keep paying $2,340 or move the difference to the reserve.",
        "",
        "## Investments",
        "",
        "- **Sarah's RRSP ($14,200):** move from a 2.31% MER fund to a low-cost balanced ETF in a "
        "self-directed or managed account (fee saving about $300 a year at today's balance).",
        "- **Sarah's TFSA ($3,200 in cash at 0.05%):** keep as cash until the reserve target is met, then invest for the long term.",
        "- **Marcus's TFSA ($8,500 GIC maturing December 2026):** reinvest; his HOOPP pension already "
        "gives him a large fixed-income base.",
        "- Check current fund MERs, GIC rates and savings rates before acting; this plan does not quote them.",
        "",
        "## Education savings",
        "",
        table(["Child", "Balance now", "Monthly contribution", "Projected at 18*", "Grants received by 18"], [
            ["Lily", d(7500), "$208", d(RESP_LILY[0]), d(RESP_LILY[1])],
            ["Owen", d(1200), "$104, then $208 from January 2027", d(RESP_OWEN[0]), d(RESP_OWEN[1])],
        ]),
        "",
        "*Illustrative 5% annual growth, not a forecast. Grants follow the 20% match on the first $2,500 "
        "a year per child, with a $7,200 lifetime limit. Owen's unused 2025 and 2026 grant room can be "
        "caught up later at up to $1,000 of grant a year.",
        "",
        "## Protection",
        "",
        "Insurance needs use the DIME method (debt, income, mortgage, education), rounded to $1,000.",
        "",
        table(["Need", "Marcus", "Sarah"], [
            ["Consumer debts", d(m.DIME["marcus"]["debt"]), d(m.DIME["sarah"]["debt"])],
            ["Income replacement (80% of take-home, 15 years, less an estimated $500/month survivor pension)",
             d(m.DIME["marcus"]["income"]), d(m.DIME["sarah"]["income"])],
            ["Mortgage", d(m.DIME["marcus"]["mortgage"]), d(m.DIME["sarah"]["mortgage"])],
            ["Education ($100,000 per child less RESP savings)", d(m.DIME["marcus"]["education"]), d(m.DIME["sarah"]["education"])],
            ["Child care if Sarah dies ($1,500/month for 10 years)", d(m.DIME["marcus"]["child_care"]), d(m.DIME["sarah"]["child_care"])],
            ["Final expenses", d(m.DIME["marcus"]["final"]), d(m.DIME["sarah"]["final"])],
            ["**Total need**", f"**{d(m.DIME['marcus']['total'])}**", f"**{d(m.DIME['sarah']['total'])}**"],
            ["Existing group coverage", d(-m.DIME["marcus"]["existing"]), d(-m.DIME["sarah"]["existing"])],
            ["**Coverage to buy (rounded)**", f"**{d(m.DIME['marcus']['gap'])}**", f"**{d(m.DIME['sarah']['gap'])}**"],
        ]),
        "",
        "- Twenty-year level term, convertible. Premium estimates are placeholders until a broker quotes.",
        "- Sarah's disability policy: own occupation, to age 65, 90-day waiting period. If she pays the "
        "premiums herself, benefits are generally not taxable.",
        "- Group coverage ends with the job; individual policies do not.",
        "",
        "## Retirement outlook",
        "",
        "Marcus hopes to retire at 60 and Sarah at 58. That is 27 years away, and this plan does not "
        "project it in detail yet. The next review needs Marcus's HOOPP annual statement and both "
        "Service Canada CPP statements.",
        "",
        "CPP timing with the statement estimates (today's dollars):",
        "",
        table(["Start age", "Marcus", "Sarah", "Break-even age vs 65"], [
            ["60 (36% less)", d(m.cpp_at(60, 950)), d(m.cpp_at(60, 600)), f"about {m.breakeven(950, 60):.0f}"],
            ["65", "$950", "$600", "-"],
            ["70 (42% more)", d(m.cpp_at(70, 950)), d(m.cpp_at(70, 600)), f"about {m.breakeven(950, 70):.0f}"],
        ]),
        "",
        f"Old Age Security is up to ${m.OAS_Q4_2026:,.2f} a month at 65 to 74 for October to December "
        "2026, adjusted every quarter. Both will qualify for the full amount only with 40 years of "
        "Canadian residence after 18.",
        "",
        "## Key dates",
        "",
        table(["Date", "What", "Action"], [
            ["November 2026", "Agreed changes start; Form T1213", "Sarah submits T1213 with child care receipts"],
            ["December 2026", "Marcus's TFSA GIC matures", "Reinvest inside the TFSA"],
            ["January 1, 2027", "2027 TFSA limit adds $7,500 each", "No contribution until the reserve is full"],
            ["March 1, 2027", "RRSP deadline for the 2026 tax year", "None planned this year"],
            ["March 31, 2027", "Health spending account deadline", "Submit receipts"],
            ["March 2027", "Start mortgage renewal shopping", "Three quotes"],
            ["April 30, 2027", "2026 tax returns due", "File on time to keep benefits flowing"],
            ["June 2027", "Mortgage term ends", "Renew or switch"],
            ["July 2027", "CCB recalculated from 2026 income", "Update the budget"],
            ["February 2028", "Lily turns 6", "Child benefit drops from March"],
        ]),
        "",
        "## Figures used, with the period they apply to",
        "",
        table(["Figure", "Value", "Applies to"], [
            ["CCB maximum, child under 6", "$8,157/year", "July 2026 to June 2027"],
            ["CCB phase-out thresholds", "$38,237 and $82,847", "July 2026 to June 2027 (2025 income)"],
            ["CGEB family maximum (couple, two children)", d(m.CGEB_FAMILY_MAX), "July 2026 to June 2027"],
            ["CGEB phase-out starts", "$46,432", "July 2026 to June 2027"],
            ["TFSA annual limit", "$7,000 / $7,500", "2026 / 2027"],
            ["Canada Education Savings Grant", "20% of the first $2,500 a year, $7,200 lifetime", "Ongoing"],
            ["OAS maximum, ages 65 to 74", "$762.50/month", "October to December 2026"],
            ["Ontario child care fee cap (enrolled providers)", "$22/day", "In force since January 1, 2025"],
        ]),
        "",
        "Sources (checked December 3, 2026):",
        "",
    ] + [f"- [{t}]({u})" for t, u in SOURCES] + [
        "",
        "## Assumptions",
        "",
        "- The projection is in today's dollars (constant rates). Pay and spending stay at today's levels "
        "except for the dated changes above; nothing is indexed for inflation.",
        "- The child benefit uses the July 2026 to June 2027 rates and the 2025 family income for every "
        "year. It changes only when a child moves to an older age band. Real payments are recalculated "
        "each July from the previous year's income and indexed rates.",
        "- The agreed spending changes are counted once, as lower spending. They are separate from the "
        "starting monthly shortfall they close.",
        "- Sarah's 2026 refund equals her 2025 refund ($3,600) and arrives in May 2027. From 2027 the "
        "Form T1213 payroll change pays the same tax relief monthly, so the plan assumes no refund "
        "after May 2027.",
        "- No interest is counted on the reserve. Invested balances grow at an illustrative 5% a year.",
        "- The home is held at $535,000 with no price change. Vehicles lose about 15% of value a year.",
        "- Insurance premiums and legal fees are estimates until quoted.",
        "",
        "## Limits of this plan",
        "",
        "This is education and planning support, not licensed financial, tax, legal or insurance advice. "
        "Review insurance with a licensed advisor, wills with a lawyer, and tax questions with a tax "
        "professional before acting.",
        "",
    ]
    return "\n".join(lines)


def checkin_md():
    r = m.CHECKIN_ROWS[0]
    planned = m.ROWS[0]
    lines = [
        "# Marcus and Sarah Chen: monthly check-in, November 2026",
        "",
        FICTION,
        "",
        f"**Date:** {m.CHECKIN_DATE}  ",
        "**Months on plan:** 1",
        "",
        "## Plan versus actual",
        "",
        table(["Category", "Planned", "Actual", "Difference", "Note"],
              [[next(l.label for l in m.EXPENSES if l.key == k), d(p), d(a), d(a - p), note]
               for k, (p, a, note) in m.CHECKIN_ACTUALS.items()]),
        "",
        "All other categories matched the plan. Income matched the plan. The irregular-cost amount "
        f"({d(m.IRREGULAR_MONTHLY)}) went to the sinking fund as planned.",
        "",
        table(["", "Planned", "Actual"], [
            ["Income", d(planned.income), d(r.income)],
            ["Spending", d(planned.spending), d(r.spending)],
            ["**Free cash**", f"**{d(planned.surplus)}**", f"**{d(r.surplus)}**"],
        ]),
        "",
        "## Balances",
        "",
        table(["Account", "Start of month", "Plan", "Actual"], [
            ["Visa", d(4200), d(planned.balances["visa"]), d(r.balances["visa"])],
            ["Car loan", d(18400), d(planned.balances["car"]), d(r.balances["car"])],
            ["Student loan", d(8900), d(planned.balances["student"]), d(r.balances["student"])],
            ["Reserve (EQ Bank)", d(6800), d(planned.balances["reserve"]), d(r.balances["reserve"])],
        ]),
        "",
        f"All {d(r.surplus)} of free cash went to the Visa. The Visa is {d(r.balances['visa'] - planned.balances['visa'])} "
        "behind plan. One month of small overruns does not move the projected payoff month by itself; "
        "the December check-in will show whether the new phone plans and coffee habit hold.",
        "",
        "## Actions",
        "",
        "- [x] Spending changes started (phones switch with the December bill)",
        "- [x] Sarah's $1,400 moved into the reserve",
        "- [x] Form T1213 submitted November 12; waiting for CRA's letter",
        "- [x] Lawyer appointment booked for January 14",
        "- [ ] Insurance quotes: broker meeting December 9",
        "- [ ] Owen's RESP increase: set up to start January 1",
        "- [ ] Sarah's massage receipts: first claim submitted to her own plan; the unpaid balance goes to Marcus's plan next",
        "",
        "## Focus for December",
        "",
        "1. Confirm the phone plans changed and the first bill is $95 or less.",
        "2. Keep holiday spending inside the $1,500 sinking fund.",
        "3. Bring the broker's quotes to the next check-in so the insurance estimates can be replaced with real premiums.",
        "",
    ]
    return "\n".join(lines)


def readme_txt():
    return f"""Marcus and Sarah Chen: financial plan files (FICTIONAL EXAMPLE)
================================================================
Prepared: {m.PREPARED}   Balances as of: {m.AS_OF}

This is a made-up household used to show what the planner produces.
Government figures in these files are labelled with the period they
apply to. Do not copy them into a real plan without checking them.

What is in this folder

  1-my-profile.md       Income, debts, assets, insurance and goals
  2-my-budget.md        Monthly budget and agreed changes
  3-my-plan.md          Phased plan with projected dates
  4-my-dashboard.html   Charts and tables; opens in any browser, works offline

  shareable/            Copies to share with a partner, accountant or advisor
    My-Financial-Profile.pdf
    My-Budget.pdf
    My-Plan.pdf
    My-Budget.xlsx      Editable spreadsheet; totals recalculate when you
                        change a number

  check-ins/
    2026-11.md          First monthly check-in

The .md files are the working files Claude reads to pick up where you
left off. Every file in this folder is generated from the same numbers,
so the totals match across formats.

The files hold no SIN, account numbers or street address. Keep them in
a private folder all the same.
"""
