# Working checks: the figures behind every recommendation

Read this before recommending a contribution, a tax move, a benefit-funded expense, an
insurance purchase, a cross-border filing position or a form, and before saying a bill can be
paid from the money on hand. Each check produces a few lines of
working that go in the plan's **Working figures** section, next to the recommendation they
support. The checks apply rules; they are not a reading list.

Two ways to run them:

- **With code tools** (Claude Code, Cowork, the Claude apps with code execution): run
  `python3 <skill folder>/scripts/plan_checks.py <rrsp|tfsa|tax|cover|cash>` and pass the inputs as a
  here-document so nothing is saved to disk. `python3 <skill folder>/scripts/plan_checks.py
  example tax` prints a sample input. The script uses the Python standard library only, makes no
  network calls and writes no files. Copy its working into the plan.
- **Without code tools:** fill in the worksheet tables below by hand. They follow the same steps
  in the same order, so the result is the same.

Either way, a recommendation is shown only after its working figures. If an input is unknown,
the result is unknown: say so, give the range that matters and ask for the figure.

## 1. Dates first

Write down three dates before any figure: today's date, the household's **as-of date** (when its
balances and room figures were taken) and the **period** of each government figure used.

- A figure dated by a notice (notice of assessment, CCB notice, pension statement) keeps that
  notice's date, but the date is not the cut-off for what it includes. A notice of assessment
  reflects the transactions reported on the assessed return; a deposit made before the notice
  date may still be missing from it. Apply each transaction the figure does not include once, in
  a ledger. Only a figure the household has reconciled against every transaction up to a date
  can be treated as complete to that date.
- If a limit or rate was announced after the household's as-of date (for example the next
  year's TFSA limit), use it and say when it was announced. It is a later update, not an error.
- If the household's figure conflicts with a notice, a computed amount or another figure in the
  profile, keep the supplied figure, show the conflict and ask which is current. Never quietly
  replace a client figure with your estimate.

## 2. RRSP room ledger (`plan_checks.py rrsp`)

| Line | Working |
|---|---|
| A. Starting figure, its date and its basis | Supplied room and where it comes from. **Notice basis:** a notice or CRA statement reflects the deposits reported on the assessed return, not every deposit made before its date. **Reconciled basis:** a figure the household has already checked against every deposit up to a stated date. |
| B. Kind of figure | **Deduction limit** (notice: "RRSP deduction limit") or **available contribution room**. |
| C. Unused contributions | From the notice. Available room = deduction limit - unused contributions. Unused contributions are deposits already made that can still be deducted; they are not new room. Unknown: ask. |
| D. Every deposit not in A | List each deposit with its date: lump sums, payroll group RRSP deductions and employer contributions to a group RRSP. Mark each as **in A** (on the assessed return's Schedule 7 or its receipts were reported), **not in A**, or **unknown**. On a reconciled basis, the date decides. Subtract each "not in A" deposit once. Ask whether the list is complete. |
| E. Available room now | A (or A - C) - D, stated as the room now only when no deposit is "unknown" and the list is confirmed complete. Otherwise write "not confirmed", give only the lower figure (every unknown deposit subtracted) as a condition, and give no deposit amount until it is settled. Below zero: over-contribution; the 1% monthly tax applies above the $2,000 cushion. |
| F. New room | Earned income of **source year** Y x 18%, capped at the dollar limit of **application year** Y + 1, less the pension adjustment (PA) on the year-Y T4 (and any PSPA). Show all three columns: source year, application year, PA. |

Rules: earned income is salary, self-employment and net rental income, among others (CPP or QPP
disability benefits also count). Dividends, interest, capital gains, retirement pensions, OAS and
most other benefits create no room. A deduction can be carried forward to a
higher-income year. Do not invent contribution history, and never treat an account's market value
as the sum of deposits.

**TFSA (`plan_checks.py tfsa`).** Room accrues from the latest of 2009, the year the person
turned 18 and the year Canadian residence began. Work year by year: room at January 1 = the
previous January 1 room - that year's contributions + that year's withdrawals (growth included) +
the new annual limit. Contributions in the current year reduce room now; withdrawals in the
current year return on January 1 of the next year. Transactions dated after the year being
planned never affect it.

- The sum of annual limits is **not** a maximum. Withdrawn growth adds room: $7,000 contributed,
  grown to $18,000 and withdrawn, plus a $7,000 limit the next year, gives $25,000. A supplied
  figure above the sum of limits can be right.
- An account balance says nothing about net contributions, growth or withdrawn gains. Do not
  infer room from it.
- CRA updates the TFSA room it shows once a year, in spring, from the previous year's issuer
  records. If it disagrees with dated personal records, show both, plan with the lower figure and
  ask which transactions explain the difference.
- Without a complete history the room is unknown; say so. Years of non-residence after room
  began, an excess contribution at any point, or contributions before room began change how
  later withdrawals restore room: do not calculate, use the CRA statement and refer the
  household. Direct transfers between the person's own TFSAs are neither contributions nor
  withdrawals.

## 3. Tax comparison (`plan_checks.py tax`)

Use this for any recommendation that changes taxable income: RRSP or FHSA deductions,
pension splitting, spousal RRSPs, salary or dividends, RRIF withdrawals, deferring or starting
CPP or OAS.

| Line | Person 1, baseline | Person 1, proposal | Person 2, baseline | Person 2, proposal |
|---|---|---|---|---|
| Net income before OAS recovery (line 23400) | | | | |
| Net income after it (line 23600) | | | | |
| Deductions already claimed (child care, union dues, RPP, support) | | | | |
| Taxable income | | | | |
| Federal band and rate at that income | | | | |
| Provincial band and rate at that income | | | | |
| Federal credit base (basic personal amount and every credit claimed) | | | | |
| Provincial credit base | | | | |
| Income-tested credits (spouse amount, age amount) recomputed | | | | |
| Federal tax, provincial tax, surtax or premium | | | | |
| OAS recovery tax | | | | |
| Coupled benefits (CCB, provincial child benefit, CGEB, GIS) | | | | |

Rules:

1. **Each taxpayer separately.** Never apply one person's rate to the household.
2. **Taxable income after the deductions already in place.** A marginal rate before child care or
   pension deductions is the wrong rate. Read the band from the bracket table for that taxable
   income and state the band limits.
3. **The same complete set of credits in both columns.** Recompute credits that depend on income:
   the spouse amount falls as the lower-income spouse's net income rises, the age amount falls
   above its threshold, and the pension amount needs eligible pension income. Pension splitting
   that ignores the spouse amount overstates the saving.
4. **Coupled benefits move with family net income.** A deduction for tax year Y changes the CCB
   paid from July of Y + 1. Show the benefit change next to the tax change. GIS uses combined
   income other than OAS for a couple, so pension splitting alone does not change it.
5. **A deduction that crosses a band** is valued band by band, not at the top rate.
6. **Totals only from complete inputs.** Show a household tax total or a change in tax only
   when every applicable credit is entered for each person (including the provincial basic
   personal amount) and, in Ontario, Quebec, British Columbia and Nova Scotia, the provincial
   surtax, premium or reduction is entered for each scenario. Otherwise show the bands for
   direction and say the change is not computed. Even then call it the **modelled** change and
   list what it leaves out (refundable credits, CPP/EI, provincial benefits, GIS); it is not a
   fully costed saving.
7. **No refund without the whole return.** A refund or balance owing = tax + OAS recovery +
   CPP/EI still due - refundable credits - tax withheld and instalments (including OAS recovery
   tax withheld from OAS payments). If any part is unknown, report no refund or balance, even
   when withholding is known.
8. **OAS recovery once.** Work it out on net income before the repayment deduction (line 23400),
   then deduct it to get net and taxable income (lines 23600 and 26000). Credits and the CCB use
   the reduced net income. Count the recovery itself once, as its own line.
9. **Sensitivity.** Show one line for the input that would change the answer (for example the
   spouse's income, the retirement tax rate or the benefit period).
10. **Timing choices are not gains.** Starting CPP or OAS later, converting a RRIF later or
   deferring a deduction trades money now for money later. Show the break-even age or year and
   what is given up. Never count the foregone increase as money left on the table.

The script covers the 2026 federal and provincial brackets in `provincial-rules.md`, the federal
basic personal amount, credits you enter, the Quebec abatement, OAS recovery and the CCB. It
lists what it does not model (refundable credits, CPP/EI, provincial surtaxes and premiums,
provincial benefits, the CGEB and GIS). It prints no tax total, saving or refund until each
person is marked `credits_complete` and, where required, `adjustments` are entered; a refund also
needs `withheld`, `refundable_credits` and `cpp_ei_due`. It rejects negative, non-numeric and
non-finite amounts.

## 4. Benefits: notices before estimates

- **Keep the award.** An amount on a CRA, Service Canada or provincial notice is the amount for
  that benefit period. If your estimate differs, show both and ask; do not replace the notice.
- **Eligibility gate first.** For an income-tested or conditional benefit (GIS, Allowance,
  survivor benefits, the Canada Learning Bond, provincial rebates), list each condition and
  whether it is met, unknown or not met. Give an amount only when every gate is met, and show the
  benefit period it applies to.
- **Spendable cash only after approval.** Put qualified, conditional or retroactive amounts in a
  separate "if approved" line. The budget uses deposits the household already receives or an
  award it already has.

## 5. What belongs to the household

- **Corporation assets are not household assets.** Show a corporation's cash, investments and
  liabilities in a separate table. Personal net worth excludes them; if you also show a combined
  figure, label it and note the personal tax due when money is paid out.
- **Unknown value is unknown.** List the asset with "value unknown" and exclude it from totals, or
  ask. Do not insert an estimate as if it were known.
- A defined benefit pension is income, not a balance: show the pension separately rather than
  adding a lump-sum guess to net worth.

## 6. Insurance gap (`plan_checks.py cover`)

| Line | Working |
|---|---|
| Minimum cover | Debts the survivor must repay + mortgage if the family wants it repaid + final expenses |
| Target cover | Minimum + annual spending gap x years + unfunded education and care costs |
| Less | Existing cover and liquid assets the household chooses to use |
| Minimum and target shortfall | Both, with the assumptions (zero real return, today's dollars) |
| Existing premiums | The household's actual figures |
| Additional premium | From a dated quote, or "unknown" |

Disability: monthly essential spending - income that continues during disability (after tax
where the benefit is taxable), the waiting period covered by cash, and the benefit period.

Never invent an insurer's premium or imply that a person qualifies. When the additional premium
is unknown, either leave the budget line as "to be quoted" or show a budgeting sensitivity
("each $50 a month reserved for cover leaves $X of surplus"), and give the quote process:
comparable quotes for the same amount, term and riders, with underwriting deciding eligibility.

## 7. Cross-border: default first, exception only when its conditions are confirmed

| Topic | Default | Exception, and what to ask before using it |
|---|---|---|
| FIRPTA on a US property sale | 15% of the gross price withheld | 10% or 0% only if the buyer will use it as a residence and the price is in the band. Ask about the buyer before quoting the lower rate. |
| US substantial presence | 183 weighted days = US resident for tax | Closer connection (Form 8840): under 183 days this year, a tax home in Canada, closer ties, no green card application, filed on time. Ask each. |
| Form T1135 | Required when specified foreign property costs over $100,000 at any time in the year | First year of residence exemption for a newcomer. Ask the year residence began and whether the person was resident before. |
| Assets on arrival | Cost is the fair market value on the day residence began | Needs that day's values. Ask for them. |
| US estate tax | US-situs assets over US$60,000 can require Form 706-NA | Treaty relief depends on the worldwide estate. Ask for it before saying no tax is due. |
| TFSA, RESP, RDSP for a US person | US-taxable; RESP and RDSP have Form 3520 relief | Ask about US citizenship or green card first. |
| OAS outside Canada | 20 years of Canadian residence after 18 to receive it abroad | Social security agreements can count other years. Ask which countries and years. |

Dated cross-border figures and their sources are in `current-figures.md`; details are in
`cross-border.md`. Recommend a cross-border specialist before acting.

## 8. Forms: only what this household needs, with purpose and date

List a form only when the plan asks the household to use it. For each: number and name, what it
does for this household, when it is due or should be filed, and where to get it. Get CRA forms
from the [CRA forms list](https://www.canada.ca/en/revenue-agency/services/forms-publications/forms.html)
and Quebec forms from Revenu Québec or Retraite Québec. Confirm the current version on that page
before linking a form directly.

| Situation | Form | Purpose and timing |
|---|---|---|
| Couple with eligible pension income | T1032 | Joint election to split pension income; filed with both returns each year. [CRA T1032](https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t1032.html) |
| Regular RRSP, child care or support deductions | T1213 | Request to reduce tax deducted at source; apply each year before the payroll change |
| Foreign property costing over $100,000 | T1135 | Foreign income verification; due with the return. [CRA T1135](https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t1135.html) |
| Foreign income taxed abroad | T2209 | Federal foreign tax credit; filed with the return. [CRA T2209](https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t2209.html) |
| Self-employment | T2125 | Business income and expenses; with the return (self-employed filing deadline June 15, balance due April 30) |
| Child care expenses | T778 | Child care deduction, normally claimed by the lower-income spouse |
| Disability | T2201 | Disability tax credit certificate; before claiming the credit or opening an RDSP |
| New parent or newcomer | RC66 | Canada child benefits application, if not applied at birth registration |
| RRSP over-contribution | T1-OVP | Tax on excess contributions; within 90 days after the end of the year |
| RRSP or RRIF transfer between institutions | T2033 | Direct transfer without withholding |
| Canadian snowbird near the US day limit | IRS Form 8840 | Closer connection statement; by the 1040-NR due date. [IRS Form 8840](https://www.irs.gov/pub/irs-pdf/f8840.pdf) |
| US person with foreign accounts over US$10,000 in total | FinCEN 114 (FBAR) | Annual foreign account report. [FinCEN FBAR](https://www.fincen.gov/report-foreign-bank-and-financial-accounts) |

Other situations (leaving Canada, US estates, Quebec returns) are in `cross-border.md`,
`estate-planning.md` and `provincial-rules.md`. Do not paste a general list of forms.

## 9. Calendar

Give dated items for this household only: RRSP and FHSA deadlines that apply, the filing and
payment dates (including June 15 for self-employment and instalment dates if required), benefit
renewal and payment dates, the date a notice or rate expires, age milestones within the plan
horizon, renewal dates for mortgages and insurance, and each "ask or confirm" item with a date.

## 10. Cash timing (`plan_checks.py cash`)

Use this before reassuring someone that a bill, rent or debit will clear, before allocating a
surplus, and before recommending what to pay first from a scarce balance. A monthly total can be
positive while an earlier date is short.

| Line | Working |
|---|---|
| A. Start | Accessible cash now, with its date. Mark it **checked** only when the person confirms it allows for pending and held items. |
| B. End date | The date (or days from today) the question is about, for example the next confirmed deposit or the month end. |
| C. Items in date order | Each confirmed deposit, protected essential (shelter, food, safe contact), debit and arrear, with its amount and date. A deposit not yet confirmed goes on an "if received" line, outside the balance. On the same day, count the payment before the deposit. |
| D. Running balance | A plus or minus each item in order. Write the balance after every line. |
| E. Results | First date money is needed, the lowest running balance and its date, and the balance at B. |
| F. Complete? | Yes only when A is checked, every item in C has an amount and a date, and the person has said there are no other payments up to B. |

Rules:

- An unanswered question is unknown, never zero. If the person was asked about automatic debits
  and has not answered, the list is not complete. Never invent a date, a weekday, a next rent
  date, an automatic renewal or a zero balance.
- "No other payments" completes the list for the period asked about; payments already named
  stay in it. It is not the same as "no payments".
- Figures for a shorter period cover only that period. Two weeks of costs do not show that a
  month, or the time until the next deposit, is paid for.
- **Complete, and D never below zero:** state the result plainly with the lowest balance.
- **Complete, and D below zero at any point:** report the first short date and the amount, even
  when the balance at B is positive.
- **Not complete:** give the next useful step and a subtotal labelled "on the known figures",
  followed by what it leaves out. Do not say "you can afford" or "covered". Ask for the one
  missing item that decides the answer; do not give the person a checklist.
- Urgent shelter, food or safe contact can be prioritized now, without a full household
  interview.

## 11. How the working appears in the plan

Keep it short and next to the decision: a compact **Working figures** section with one block per
check used (room ledger, tax comparison, benefit gates, cover gap), then the recommendation in
plain language. Do not repeat reference material, list rules that do not apply to this household
or explain every program. Answer what was asked, in the order it matters to the household.
