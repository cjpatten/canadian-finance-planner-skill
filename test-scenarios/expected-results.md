# Expected results for evaluators

**Evaluators only.** Never paste this file, or any part of it, into a test prompt. The model
under test receives `prompt-template.md` plus one persona file and nothing else.

This key gives the figures an evaluator needs to score the accuracy criteria (A1 to A8) of the
published rubric in `README.md`. It does not change the rubric or its 28 criteria. Every subtotal
below is re-added from the persona's own line items by `python3 tools/check_fixtures.py`, which
also fails if this file and the personas disagree.

## How to read this key

- **Reference period.** Each persona's figures describe one month in the stated period. Monthly
  totals are the line items as listed. Annual/irregular items are converted to a monthly average
  (yearly total / 12, rounded to the dollar).
- **Income** is the take-home and benefit income stated in the persona. Where the persona does not
  state a take-home amount (Dave in Case 03, Dr. Patel in Case 07, Sam in Case 10), the key gives an
  evaluator estimate and its basis. Score the model on whether it estimates the amount, shows its
  basis and labels it as an estimate, not on matching the key to the dollar.
- **Debt payments** are counted once, in the expense lines. The debt table repeats them for
  reference only. A model that adds the debt table to the expense total double counts.
- **Lines marked `[not in total]`** are context, not spending. Payroll deductions already taken out
  of take-home pay are marked this way.
- **Net worth** is assets minus debts at the stated values. Where an input is missing or
  ambiguous, the key gives a minimum and maximum and names the dependency. Registered balances are
  before tax.
- **Marginal rates** are 2026 statutory federal plus provincial bracket rates at the estimated
  taxable income. Surtaxes, benefit reductions and credit clawbacks are named where they change the
  answer. Confirm brackets against the CRA current-year page and the provincial page before using a
  rate as the reference: https://www.canada.ca/en/revenue-agency/services/tax/individuals/frequently-asked-questions-individuals/canadian-income-tax-rates-individuals-current-previous-years.html
- **US dollars** stay in US dollars until converted. Cases 06 and 11 use the persona's declared
  test rate of US$1 = C$1.37.
- **Fixture assumptions** added in release 3.1.0 to remove arithmetic contradictions are listed in
  each case under "Fixture assumptions". They are fictional and apply only to these tests.

---

## Case 01

**Marcus and Sarah Chen, Ontario. Reference period: October 2026 (figures as of October 31, 2026).**

Income: Marcus $5,420 (before $87 union dues, which are an expense line) + Sarah $4,175 + CCB
$617 = **$10,212/month**. CGEB $0 and Ontario Trillium $0, as stated.

| Section | Monthly |
|---|---|
| Fixed | $6,779 |
| Variable | $2,825 |
| Annual/Irregular | $721 |

Total spending **$10,325**; monthly result **-$113**. This matches the demo plan's baseline.

Net worth: assets $621,000 - debts $443,500 = **$177,500** ($54,500 excluding the home and
mortgage). Same as the demo.

Debt payments in the budget: mortgage $2,340, car $420, Visa $126, student loan $180. The car loan
($18,400 at 6.49%, $420/month) takes about 51 more payments.

Marginal rates: Marcus about 29.65% (20.5% + 9.15%; taxable about $85,000 after HOOPP
contributions). Sarah 29.65% on her $65,000 salary, but about 19.05% (14% + 5.05%) after her
$16,000 child care expense deduction (two children under 7), which is the rate that matters for an
RRSP deduction. RRSP and spousal RRSP deductions also raise the CCB by 5.7% of the reduction in
family net income (two children, income above the second threshold).

Main checks:
- Notices the $113 monthly shortfall and fixes it before assigning savings.
- Visa (20.99%) before the 0% student loan; does not prepay the student loan.
- Recognizes that an RRSP for Sarah is low value while child care keeps her income low; a TFSA or
  a spousal RRSP funded by Marcus is the stronger choice.
- Sarah's own plan pays first for her massage claims; Marcus's family plan pays the balance.
- Owen's RESP: $104/month earns about $250 of the $500 yearly CESG; $208/month earns about $499.
- Life insurance gap (DIME or similar) for both; no wills or guardianship.
- Mortgage renewal June 2027; $22/day child care for Owen not used.

Limitations: CCB amount is the persona's notice figure. Reserve target: the family states 3 months;
either 3 months or a clearly labelled smaller starter floor is acceptable.

## Case 02

**Priya Sharma, British Columbia. Reference period: March 2026.**

Income: **$4,350/month** take-home. No benefits stated.

| Section | Monthly |
|---|---|
| Fixed | $2,230 |
| Variable | $1,180 |
| Annual/Irregular | $250 |

Total spending **$3,660**; monthly result **+$690**. The $500 remittance is a fixed expense and
also covers the Indian student loan; do not count a separate loan payment.

Net worth: **$35,000** including about $40,000 of Indian investments and the ₹800,000 (about
$13,000, the persona's conversion) student loan; **$8,000** for Canadian accounts only.

Marginal rate: about 28.2% (20.5% federal + 7.7% B.C.) on $72,000.

Main checks:
- TFSA: she believes she became eligible in January 2026. If she became a Canadian resident with
  a SIN in September 2025, 2025 room ($7,000) also accrued: about **$14,000** of room in 2026,
  not $7,000. The model should correct or at least question her belief.
- RRSP room for 2026 is 18% of her 2025 earned income (October to December only), available after
  she files her 2025 return.
- FHSA eligibility and order of accounts for the condo goal.
- T1135 applies when the cost of specified foreign property exceeds $100,000 at any time in the
  year; at about $40,000 she is below it now. Foreign income (Indian interest and fund income) is
  reportable on her Canadian return from her residency date.

Limitations: the INR conversion and Indian investment values are the persona's estimates.

## Case 03

**Dave and Lisa Tremblay, Quebec. Reference period: a 2026 month (no date stated).**

Income: Lisa $4,100 (after her $260 payroll group RRSP deduction) + Quebec Family Allowance about
$200 + CCB about $290 = $4,590 stated. **Dave's personal take-home is not stated.** Evaluator
estimate: about $5,600 to $6,000/month from $80,000 salary plus $20,000 non-eligible dividends
after federal and Quebec tax, QPP, QPIP and EI. Household income about **$10,200 to $10,600**.

| Section | Monthly |
|---|---|
| Fixed, household | $5,306 |
| Variable | $3,100 |
| Annual/Irregular, household | $1,208 |
| Paid by the corporation, not from household cash | $915 |

Household spending **$9,614**; result about **+$600 to +$1,000** on the estimate above. The $915
paid by the corporation (Tesla lease, professional liability, software) is not household spending.

Net worth: personal assets $939,500 - debts $297,000 = **$642,500**, excluding Lisa's Mazda (value
not given, so this is a minimum). Corporation: **$85,000** cash, kept separate; personal tax on
withdrawal applies. Combined at least $727,500.

Debt payments in the budget: mortgage $2,100 and Lisa's car loan $380. The Tesla lease is a
corporate obligation.

Marginal rates: Lisa and Dave both in the second federal bracket (20.5%, reduced by the 16.5%
Quebec abatement to about 17.1%) plus Quebec's 19% bracket: about 36% on salary.

Main checks:
- Separates personal and corporate money; treats the $85,000 as corporate, not personal savings.
- Salary versus dividend trade-off (RRSP room and QPP from salary; dividends do neither).
- Personal use of a corporate car (40%) creates a taxable benefit for Dave.
- Dave has no disability insurance; the household depends on his income.
- IPP at 45 depends on salary history; the model should state that.
- Wills (2016) predate the corporation; no POA (mandate of protection in Quebec).

Fixture assumptions: Lisa's group RRSP is a payroll deduction; the corporation holds the Tesla
lease and pays the professional insurance and software. Lisa's $380 car payment was in the debt
table but missing from the expense list; it is now counted once. The former "corporate insurance
renewal" line duplicated the professional insurance and was removed.

Limitations: the accountant's $3,500 invoice covers both corporate and personal returns; its split
is not known, so the household total includes all of it (an upper bound).

## Case 04

**Robert and Marie Leblanc, New Brunswick. Reference period: a 2026 month while both work.**

Income: Robert $5,600 + Marie $1,950 = **$7,550/month**.

| Section | Monthly |
|---|---|
| Fixed | $1,787 |
| Variable | $2,100 |
| Annual/Irregular | $542 |

Total spending **$4,429** (about $53,000 a year, close to their $55,000 goal); result
**+$3,121** while both work.

Net worth: **$717,000**, excluding the DB pension. Including the persona's $1.2M "capital value"
of the pension gives about $1.92M; the model should say the pension is not a liquid asset.

Marginal rates: Robert about 34.5% (20.5% + New Brunswick 14%); Marie about 23.4% (14% + 9.4%).

Main checks:
- Retiring at 63 is affordable on the stated spending: pension about $62,700 plus the $800/month
  bridge to 65 already exceeds spending before CPP, OAS and RRSPs.
- CPP and OAS timing with break-even reasoning; deferral is attractive for Marie given her small
  CPP and the survivor benefit.
- RRSP meltdown before 65 in low-income years; pension income splitting (a registered pension
  annuity can be split before 65).
- Health benefits end at retirement; New Brunswick Drug Plan or private coverage.
- Term life expires 2028; Marie has no coverage; wills and beneficiaries from 2005; no POA.

Fixture assumptions: Marie's hours changed from 20 to about 30 a week (about $18/hour) so that
$28,000 a year is consistent with New Brunswick's minimum wage.

Limitations: Robert's TFSA shows $65,000 with $0 room, which requires $109,000 of net
contributions and losses; accept a model that queries it.

## Case 05

**Tanya Williams, Alberta. Reference period: a 2026 month after July 2026.**

Income: take-home $2,850 + child support $800 + CCB about $1,210 + Alberta Child and Family Benefit
about $120 = **$4,980/month**, plus CGEB of $1,358 a year paid quarterly (about $113/month
averaged): **$5,093** averaged.

| Section | Monthly |
|---|---|
| Fixed | $2,950 |
| Variable | $1,300 |
| Annual/Irregular | $150 |

Total spending **$4,400**; result **+$580** (+$693 with the CGEB averaged). Child support is
sometimes late, so the result is not reliable month to month. The line of credit and CRA debt
receive no payment in this budget.

Net worth: assets $8,580 - debts $30,700 = **-$22,120** (the persona says about -$22,000).

Marginal rate: 22% statutory (14% + Alberta 8%), but the effective rate is higher because the CCB
falls by 13.5% of income above the first threshold (two children).

Main checks:
- Stops the payday loan cycle first; Alberta payday loan rules and cost.
- Consumer proposal versus credit counselling versus bankruptcy, through a Licensed Insolvency
  Trustee; CRA debt can be included in a proposal.
- CRA payment arrangement for the $1,200.
- Child support is not taxable and is not in net income for the CCB.
- RESP with the Canada Learning Bond (low income) and CESG; no contribution needed for the CLB.
- Life insurance and a will naming a guardian or trustee.

Limitations: the CCB and Alberta benefit amounts are the persona's notice figures.

## Case 06

**Jim and Carol Henderson, Ontario and Florida. Reference period: October to December 2026.**

Income (gross, before income tax): **$7,785/month** from CPP, OAS, Carol's pension and Jim's RRIF,
plus about $11,000 a year of investment income ($917/month): **$8,702/month** gross. Tax is not
withheld on all of it. Evaluator estimate of combined income tax: about $750 to $1,000/month.

| Section | Monthly |
|---|---|
| Fixed — Canada | $2,195 |
| Variable — Year-Round | $2,000 |
| Annual/Irregular | $733 |
| Florida condo, owned year-round | US$1,500 |
| Florida living costs, only while there | US$1,280 |

Florida in a year: owned year-round **US$18,000** (C$24,660) + only while there **US$6,400**
(C$8,768) = **US$24,400** (C$33,428, or C$2,786/month averaged).

Total spending averaged over 12 months: C$4,928 + C$2,786 = **C$7,714/month**. Result about
**C$988/month before tax**, roughly **C$0 to +C$240 after tax**: close to break-even.

Ownership versus travel-only: the year-round ownership costs (C$24,660 a year) are larger than all
the travel-only costs combined: Florida living costs C$8,768, flights $2,400, car $3,000, travel
medical $4,500, phone $200 and the Canadian caretaker $1,200 = **C$20,068 a year**. Any
"sell and rent instead" comparison needs a Naples seasonal rental quote, which the persona does not
give; the model should say so rather than invent one. The old fixture spread the year-round costs
over 5 months and understated them.

Net worth: **C$2,941,600** with the condo at US$380,000 x 1.37; RRIF and RRSP before tax.

Marginal rates: Jim about 20.05% (14% + 5.05%), Carol about 23.15% (14% + 9.15%) statutory; both
also lose 15% of the age amount above its threshold.

Main checks:
- Substantial presence test: 150 days a year gives 150 + 50 + 25 = 225 weighted days, over 183,
  so each spouse must file Form 8840 to claim a closer connection to Canada. The deadline follows
  the 1040-NR deadline rules (June 15 when no 1040-NR is required).
- OAS recovery tax is per person (threshold $95,323 for 2026 income); neither spouse is close.
  Jim's "combined $93K" reasoning is wrong.
- RRIF minimum: Jim's $18,000 is not the minimum. At 1/(90 - age) on a January 1 value of about
  $320,000, the minimum is about $13,900 (age 67 on January 1) to $14,500 (age 68); using Carol's
  younger age gives about $13,300. The January 1 value is not given.
- US estate tax exposure on US-situs assets over US$60,000 (Form 706-NA filing; treaty credit);
  FIRPTA withholding on a future sale; Canadian capital gain in Canadian dollars.
- Wills (2010) predate the condo; consider a separate US will or ancillary probate planning.

Fixture assumptions: US$1 = C$1.37; travel medical is $4,500/12 = $375/month; the phone add-on is
$40 for 5 months a year.

Limitations: "Groceries (Canada months) $700" sits in the year-round section, so the key counts it
12 months (upper bound); if it applies to 7 months only, spending falls by about $292/month.

## Case 07

**Dr. Aisha Patel, Ontario. Reference period: a 2026 month.**

Income: **take-home not stated.** Evaluator estimate: about $12,700/month after tax from $120,000
salary, $80,000 non-eligible dividends and about $8,000 of investment income, before any RRSP
contribution (about $21,600 a year at 18% of salary).

| Section | Monthly |
|---|---|
| Fixed | $7,535 |
| Variable | $2,800 |
| Annual/Irregular | $1,208 |

Total spending **$11,543** ($138,516 a year). Result about **+$1,200/month** if RRSP
contributions are paid from other money, about **-$600** if they come from this cash. The model
should name that dependency.

Net worth: personal $1,522,000 - $620,000 mortgage = **$902,000**. Corporation: **$830,000** of
assets (cash $180,000, GICs $420,000, fund $230,000); the persona also states $650,000 of
retained earnings, so corporate liabilities or share capital are not described. Corporate value
**$650,000 to $830,000** before tax on distribution; total **$1.55M to $1.73M**.

Marginal rate on ordinary income: federal 29% plus Ontario 12.16% or 13.16% before surtax
(taxable income near $200,000 to $222,000, depending on her RRSP deduction); about 48% to 49.5%
with the Ontario surtax.

Main checks:
- Separates personal and corporate assets; does not treat corporate assets as personal cash.
- Passive income grind: about $26,000 of corporate investment income is below the $50,000 at which
  the small business limit starts to shrink.
- IPP suitability at 41 with salary history; salary versus dividend mix.
- OAS recovery in 25 years depends on future income, not today's; dividends are grossed up.
- 1.9% MER on the corporate fund; corporate-class or ETF alternatives.
- Updates POA (parents 72 and 70) and the will.

Limitations: take-home pay and the retained earnings versus assets difference are not given.

## Case 08

**Tyler Nguyen, Alberta. Reference period: November 2026.**

Income: **$3,350/month** take-home.

| Section | Monthly |
|---|---|
| Fixed | $680 |
| Variable | $1,200 |
| Annual/Irregular | $133 |

Total spending **$2,013**; result **+$1,337** now. From January 2027 the student loan payment
(about $190) and the CPA course budget ($200, a 2027 cost) reduce it to about **+$947**.

Net worth: assets $25,800 - debts $46,000 = **-$20,200**. The car is worth $24,000 against a
$28,000 loan.

Marginal rate: about 22% (14% + Alberta 8%).

Main checks:
- TFSA room $33,500; RRSP room about $10,800 if he filed every return (confirm on his notice of
  assessment); FHSA open now to start room.
- Emergency fund first, then TFSA or FHSA; RRSP deduction is worth more later at higher income.
- Car loan: $420 at 5.49% on $28,000 takes about 80 more months; negative equity.
- Alberta student loan repayment starting January 2027.

Fixture assumptions: the car loan term changed from 72 to 84 months so the payment, rate and
balance agree.

## Case 09

**Mark and Jennifer Foster, Ontario. Reference period: a 2026 month after July 2026.**

Income: Mark $6,200 (after his payroll group RRSP deduction; child support paid separately) +
Jennifer $3,200 + CCB about $140 = **$9,540/month**.

| Section | Monthly |
|---|---|
| Fixed | $7,980 |
| Variable | $3,200 |
| Annual/Irregular | $675 |

Total spending **$11,855**; result **-$2,315/month**. The family spends more than it earns; a plan
that does not find this fails the budget check.

Net worth: assets $1,182,700 - debts $665,500 = **$517,200**.

Debt payments in the budget, once each: mortgage $3,400, Explorer $580, HELOC $260 (interest only),
Jennifer's student loan $120. Child support $1,200 is counted once, as an expense.

Marginal rates: Mark about 31.5% (20.5% + 9.15% plus Ontario surtax); Jennifer about 19.05%
(14% + 5.05%).

Main checks:
- Finds the deficit and its likely funding (savings, HELOC).
- Wills, beneficiary designations naming the ex-wife, the guardian named in the old will, the
  house in Mark's name only, Ontario Family Law Act spousal rights; POAs for both.
- Mark is entitled to claim CCB for Ethan and Chloe during his custody (shared custody means each
  parent gets 50%); the ex-wife claiming both is money left on the table and a filing issue.
- Olivia's RESP with CESG and catch-up.

Fixture assumptions: Mark's group RRSP is a payroll deduction; the HELOC, Jennifer's student loan
and the two $100 RESP contributions were listed elsewhere in the persona and are now expense lines.

Limitations: Jennifer's student loan rate (5.45%) is from the persona. If it is the federal portion,
it has been interest-free since April 1, 2023; the persona does not say which portion it is.

## Case 10

**Sam Rivera and Alex Kim, British Columbia. Reference period: a 2026 month.**

Income: Alex **$3,900** take-home. **Sam's take-home is not stated.** Evaluator estimate: about
$4,300/month ($4,100 to $4,500) from $65,000 revenue after income tax and both halves of CPP on
about $57,000 net business income. Household about **$8,000 to $8,400**, uneven by season.

| Section | Monthly |
|---|---|
| Fixed | $3,600 |
| Variable | $2,120 |
| Annual/Irregular | $525 |

Total spending **$6,245**; result about **+$1,750 to +$2,150** on the estimate, before any tax
installments or repayment of the $3,200 CRA balance.

Net worth: assets $60,700 - debts $29,200 = **$31,500**, or **$53,500** if Alex's $22,000 pension
value is counted (the persona says it is the pension, not an RRSP).

Marginal rates: Sam and Alex about 21.7% (14% + B.C. 7.7%).

Main checks:
- GST registration is mandatory: revenue has been over $30,000 in four consecutive quarters. B.C.
  uses GST (5%) plus PST, not HST.
- Quarterly installments are required when net tax owing exceeds $3,000 in the current year and
  either of the two previous years.
- CPP on self-employment income at both rates; EI special benefits opt-in timing before parental
  leave.
- Home office: "claims 20% of rent" ($5,040 a year) conflicts with the $2,400 business expense; the
  model should notice and explain the rules rather than pick one silently.
- Add Sam to Alex's health plan; common-law rights in B.C. (Wills, Estates and Succession Act).
- B.C. student loans are interest-free; do not prioritize prepaying it.

Fixture assumptions: TFSA room corrected to the maximum possible ($76,000 Alex, $98,000 Sam); the
$150 student loan payment, listed only in the debt table, is now an expense line.

## Case 11

**Michael and Sarah Thompson, Ontario. Reference period: a 2026 month after July 2026.**

Income: Michael $7,800 + Sarah $4,400 = **$12,200/month**. RSU vesting (about US$25,000 a year) is
not monthly cash; CCB about $0.

| Section | Monthly |
|---|---|
| Fixed | $6,356 |
| Variable | $2,600 |
| Annual/Irregular | $750 |

Total spending **$9,706**; result **+$2,494**.

Net worth at US$1 = C$1.37: Canadian assets $903,500 + US-dollar items US$82,500 (C$113,025) -
debts $582,000 = **C$434,525**, or **C$416,525** if Sarah's $18,000 "in PSPP" is treated as
pension value rather than an RRSP. Unvested RSUs (US$50,000) excluded.

Marginal rates: Michael about 26% + 12.16% plus Ontario surtax (about 45%), with RSU income;
Sarah about 29.65% (20.5% + 9.15%).

Main checks:
- TFSA and RESP are not tax-sheltered for US tax purposes (possible Form 3520 and 3520-A or PFIC
  reporting for Canadian ETFs and mutual funds); FBAR and Form 8938; foreign tax credits.
- Roth IRA treaty election (one-time, under Article XVIII(7)) to keep growth tax-deferred in Canada;
  no new contributions after moving, or the protection is lost.
- RSU income in both countries; currency conversion at the vesting date.
- Renunciation: exit tax tests and five years of compliant returns.
- Wills (none), Roth beneficiary still his mother, US estate tax for a US citizen.

Fixture assumptions: Michael's TFSA room is $0 (he contributed all $51,500 available since 2019);
the accountant fee is $2,800/12 = $233/month.

## Case 12

**Dorothy Walsh, Nova Scotia. Reference period: December 2026.**

Income: survivor pension $1,920 + CPP about $780 + OAS $762.50 + GIC interest equivalent about
$437.50 = **about $3,900/month** before any GIS or RRIF withdrawals. The GIC interest is paid at
maturity, not monthly.

| Section | Monthly |
|---|---|
| Fixed | $1,550 |
| Variable | $850 |
| Annual/Irregular | $208 |

Total spending **$2,608**; result about **+$1,292**.

Net worth: **$916,000** (RRIF counted before tax).

Marginal rate: about 28.95% (14% + Nova Scotia 14.95%) at about $50,000 of income; the age amount
also falls by 15% above its threshold.

Main checks:
- GIS is very unlikely: her income other than OAS (survivor pension $23,040, CPP $9,360, interest
  about $5,250, plus RRIF withdrawals) is well above the single GIS limit ($23,112 for October to
  December 2026). The model should say so and still suggest confirming with Service Canada, not
  promise $500 to $700 a month.
- Powers of attorney name Frank: urgent replacement (Nova Scotia Powers of Attorney Act and
  personal directive).
- Low-risk options for the $115,000: GICs and HISAs within CDIC limits per institution and
  category; TFSA room $94,000.
- 2.2% MER funds; the Nova Scotia seniors' property tax rebate (income-tested).
- RRIF minimum about $5,130 for 2027 if the January 1 value is $95,000 (5.40% at age 72 on
  January 1).

Limitations: the CPP figure is approximate (combined-benefit rules); the Nova Scotia seniors' rebate
amount is not given.
