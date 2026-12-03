# Retirement Income Optimization — Deep-Dive for Canadians

Read this reference when the user is 50+, planning retirement, asking about CPP/OAS timing,
RRIF conversion, pension decisions, bridge income strategies, or "when can I retire?" Also
read when the calculations engine runs retirement projections (section 1.6).

For portfolio withdrawal tax efficiency, also read `references/portfolio-management.md`
Section 9. For tax filing in retirement, also read `references/tax-filing.md` Section 11.

All amounts should be verified via web search — government benefits change annually.
Key sources: canada.ca (Service Canada, CRA), FP Canada, Retraite Québec (for QPP).
Full URLs in Section 14.

---

## Table of Contents

1. When to Use This Reference
2. CPP Deep-Dive & Timing Optimization
3. OAS Deferral Decision Tree
4. GIS Optimization Strategies
5. RRSP-to-RRIF Conversion Strategy
6. RRSP Meltdown Strategy
7. Retirement Income Layering (Which Source, Which Year)
8. Pension Decisions (DB vs DC, Commuted Value)
9. Pension Income Splitting (Form T1032)
10. Bridge Income for Early Retirement
11. Annuities as Retirement Income
12. Retirement Budget Planning
13. Retirement for Couples
14. Source URLs

---

## 1. When to Use This Reference

Load this file when the user:
- Is 50+ and asking about retirement timing
- Asks "when can I retire?" or "will I have enough?"
- Asks about CPP timing (60 vs 65 vs 70)
- Asks about OAS, GIS, or clawback
- Is converting RRSP to RRIF (or should be considering it)
- Has a pension decision to make (commuted value vs monthly)
- Is planning early retirement (before 60)
- Wants to optimize retirement income for tax efficiency
- Is already retired and wants to reduce taxes or increase income

---

## 2. CPP Deep-Dive & Timing Optimization

### CPP Timing: The Core Decision

| Start Age | Monthly Reduction/Increase | Break-Even vs 65 | Best If... |
|-----------|---------------------------|-------------------|-----------|
| 60 | -36% (0.6%/month × 60 months) | Age ~74 | Poor health, need income now, no other bridge |
| 65 | 0% (standard) | Standard | Average health, moderate savings |
| 70 | +42% (0.7%/month × 60 months) | Age ~82 | Good health, can bridge with other income, HOOPP/pension |

**Example (2025 — verify):**
If your CPP at 65 would be $1,000/month:
- At 60: $640/month for life (36% less)
- At 65: $1,000/month for life
- At 70: $1,420/month for life (42% more)

**Cumulative received:**
- Start at 60: By age 74 you've received $640 × 168 months = $107,520
- Start at 65: By age 74 you've received $1,000 × 108 months = $108,000 → **break-even at ~74**
- Start at 70: By age 82 you've received $1,420 × 144 months = $204,480
- Start at 65: By age 82 you've received $1,000 × 204 months = $204,000 → **break-even at ~82**

**After the break-even age, the later start wins permanently.** Before it, the earlier start is
ahead. Deferring is a timing trade-off, not a saving: never count the higher deferred payment as
money left on the table, and show the payments given up while waiting. If you live to 90:
- Started at 60: $640 × 360 = $230,400 total
- Started at 65: $1,000 × 300 = $300,000 total (**$70K more**)
- Started at 70: $1,420 × 240 = $340,800 total (**$110K more than 60**)

### When to Take CPP Early (Age 60)
- **Poor health** or family history of short lifespan (under ~74)
- **No other income** and need the money to survive
- **Significant debt** that CPP can help eliminate
- **Spouse passed away** and you need income immediately
- **After starting:** An early start generally reduces ongoing payments. Service Canada allows cancellation within 12 months of starting if its conditions, including repayment, are met. [Receiving CPP benefits](https://www.canada.ca/en/services/benefits/publicpensions/cpp/receive-benefits.html).

### When to Defer CPP (Age 70)
- **Good health** and family longevity (parents lived to 85+)
- **Have bridge income** (TFSA, pension, savings, part-time work) to cover ages 60-70
- **Have a DB pension** (like HOOPP) that provides base income — don't need CPP early
- **Note on survivor benefit:** Deferring your CPP does NOT increase the survivor's pension.
  The survivor benefit is calculated from the contributor's *unadjusted age-65* pension, so
  deferral raises only your own lifetime pension, not what a surviving spouse would receive.
- **The math:** Each month of deferral after 65 adds 0.7% of the age-65 pension, to a maximum 42% at 70. During deferral the person forgoes payments. Compare cumulative after-tax income, benefits and liquidity under different lifespans. [Service Canada CPP start ages](https://www.canada.ca/en/services/benefits/publicpensions/cpp/when-start.html).

### CPP Features Most People Don't Know

**Post-Retirement Benefit (PRB):**
If you continue working after starting CPP (ages 60-70), your ongoing CPP contributions
earn additional PRB credits. Each year of work adds a small permanent increase:
- Max PRB at age 65 per year of maximum contributions (current figure in
  references/current-figures.md)
- Contributions are mandatory ages 60-65 (if employer), optional 65-70
- Small amounts but they're permanent, inflation-indexed additions to your CPP

**Child-Rearing Provision:**
Years spent out of the workforce caring for children under 7 can be excluded from your CPP
calculation. This prevents those low/zero-earning years from dragging down your average.
- Applies automatically if you received Family Allowance or CCB
- Can boost CPP by hundreds of dollars/month for parents who took years off

**Credit Splitting on Divorce:**
CPP credits earned during a marriage/common-law relationship can be split equally between
former spouses. Apply to Service Canada — this is separate from pension division.
- Applies to years of cohabitation only
- Can significantly affect both parties' CPP (increases one, decreases other)

**Disability-to-Retirement Transition:**
If receiving CPP-Disability, it automatically converts to CPP-Retirement at age 65.
No action needed — the transition is seamless.

(Source: canada.ca/cpp, service-canada.gc.ca)

---

## 3. OAS Deferral Decision Tree

### The Math
OAS increases by **0.6% per month** deferred past age 65, up to age 70.
- Maximum deferral bonus: 0.6% × 60 months = **36% increase**
- Max OAS at 65 (age 65-74), the age-75+ amount, and the deferred max at 70 (current figures in
  references/current-figures.md; OAS is indexed quarterly)

**Break-even age for OAS deferral (65 vs 70): approximately age 82-83.**
If you expect to live past 83, deferral wins.

### When to Defer OAS
- Good health, expect to live past 83
- Have other income to bridge ages 65-70
- Income is near or above the OAS clawback threshold (current figure in
  references/current-figures.md) → deferring avoids the clawback during high-income years

### When NOT to Defer OAS
- **GIS-eligible:** If your income is low enough to qualify for GIS, take OAS at 65.
  GIS is income-tested and can provide a substantial monthly top-up on top of OAS (current
  max in references/current-figures.md).
  Deferring OAS means losing GIS for those years — the GIS loss usually exceeds the OAS gain.
- **Poor health** or short life expectancy
- **Need the income** to cover basic expenses
- **Already receiving GIS** — deferral makes no sense

### OAS Clawback Math
- Clawback starts at a net-income threshold indexed annually (current figure in
  references/current-figures.md)
- For every $1 above the threshold, you lose $0.15 in OAS (15% recovery tax)
- Full clawback occurs at a higher income ceiling that differs for ages 65-74 vs 75+ (current
  figures in references/current-figures.md)

**Strategies to minimize clawback:**
1. **TFSA withdrawals** don't count as income → use TFSA instead of RRIF when near threshold
2. **Pension income splitting** (Form T1032) → shift up to 50% of eligible pension to spouse
3. **Capital gains timing** → only 50% of capital gains count as income
4. **RRSP meltdown** in early 60s → reduce RRIF balance before OAS starts (see Section 6)
5. **Non-registered investments** → return of capital from REITs/ETFs doesn't count as income

(Source: canada.ca/oas, taxtips.ca)

---

## 4. GIS Optimization Strategies

GIS is the most underused retirement benefit in Canada. Billions go unclaimed every year.

### Who Qualifies
Check each gate and give an amount only when all are met; until Service Canada approves it, keep
GIS in an "if approved" line outside the spending budget.
- Must be receiving OAS
- Individual annual income (excluding OAS) below the single income cutoff (current figure in
  references/current-figures.md)
- Couple combined income below the couple income cutoff (current figure in
  references/current-figures.md)
- Maximum benefit for singles (current figure in references/current-figures.md)

### What Counts as Income for GIS (and What Doesn't)

| Income Source | Counts for GIS? | Notes |
|--------------|----------------|-------|
| CPP/QPP | YES | Full amount |
| RRIF/RRSP withdrawals | YES | Full amount |
| Employment income | PARTIALLY | First $5,000 exempt, next $10,000 at 50% |
| Pension (DB/DC) | YES | Full amount |
| Interest, dividends | YES | Full amount |
| Capital gains | YES | But only 50% inclusion |
| OAS | NO | Excluded from GIS calculation |
| TFSA withdrawals | **NO** | Completely invisible to GIS |
| GIS itself | NO | Not counted |
| Inheritance (lump sum) | NO | Not income |
| Principal residence sale | NO | PRE-exempt capital gain |

### The TFSA Strategy for GIS
**This is the single most powerful GIS optimization:**
- Every dollar in RRIF that could be in TFSA costs ~$0.50 in GIS clawback
- Before turning 65, shift as much as possible from RRSP/non-reg to TFSA
- TFSA withdrawals generate ZERO income for GIS purposes
- Example: $20,000 RRIF withdrawal = $10,000 GIS clawback. $20,000 TFSA withdrawal = $0 impact

### GIS Clawback Rate
- For every $1 of "other income," GIS is reduced by **$0.50** (50% clawback)
- This means the effective marginal tax rate for GIS recipients can exceed 70%:
  - $1 RRIF withdrawal → ~$0.15 income tax + $0.50 GIS clawback = $0.65 lost
- **This is why RRSP meltdown before 65 is so important for low-income seniors**

### Must File Tax Return
GIS eligibility is recalculated annually based on your tax return. If you don't file, you
lose GIS. File every year, even if income is $0.

(Source: canada.ca/gis, service-canada.gc.ca)

---

## 5. RRSP-to-RRIF Conversion Strategy

### The Rules
- RRSP must convert to RRIF by **December 31 of the year you turn 71**
- You can convert earlier (any age) — sometimes beneficial
- Once converted, minimum annual withdrawals are mandatory (see table below)

### RRIF Minimum Withdrawal Table

The minimum for a year is the prescribed factor times the RRIF's value on **January 1** of that
year. There is no minimum in the calendar year the RRIF is set up. Ask for the January 1 value,
the year the RRIF began and whether the younger spouse's age was elected before stating a
required amount.


| Age | Minimum % | On $500K = | On $1M = |
|-----|----------|-----------|---------|
| 72 | 5.40% | $27,000 | $54,000 |
| 75 | 5.82% | $29,100 | $58,200 |
| 78 | 6.36% | $31,800 | $63,600 |
| 80 | 6.82% | $34,100 | $68,200 |
| 85 | 8.51% | $42,550 | $85,100 |
| 90 | 11.92% | $59,600 | $119,200 |
| 95+ | 20.00% | $100,000 | $200,000 |

(Prescribed RRIF factors; verify against references/current-figures.md. Age 71 = 5.28%,
age 72 = 5.40%; the 20% factor applies at age 95+. Under age 71 the factor is 1/(90−age),
e.g. age 70 = 5.00%.)

**The problem:** At 90+ with a large RRIF, forced withdrawals push you into high tax brackets
and trigger full OAS clawback. A $1M RRIF at age 90 forces $119,200 withdrawal — that's
~$40,000+ in tax and full OAS clawback.

### Spouse's Age Election
You can base RRIF minimums on your **younger spouse's age** instead of your own.
- If you're 75 and spouse is 70: minimum is 5.00% (age 70) instead of 5.82% (age 75)
- On $500K: $25,000 vs $29,100 = **$4,100 less forced withdrawal**
- Must elect at time of RRIF setup — can't change later
- **Best for:** Large RRIF balances where you don't need the income

### Over-Withdrawal Strategy
In low-income years (first years of retirement, before CPP/OAS at full strength):
- Withdraw MORE than the RRIF minimum (you're in a low tax bracket)
- This reduces the RRIF balance, which means lower forced minimums in later high-income years
- **Example:** Age 63, income $30K. Withdraw $40K from RRIF (tax ~$8K). At age 80, RRIF is
  $40K smaller = $2,700 less forced withdrawal each year. Over 15 years = $40K less taxable income.

### Withholding Tax on RRIF
Withdrawals above the minimum trigger withholding:
- 10% on amounts up to $5,000
- 20% on $5,001-$15,000
- 30% on amounts over $15,000
- Quebec: additional provincial withholding

This is NOT a final tax — it's a prepayment. Your actual tax is determined when you file.

(Source: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/registered-retirement-income-fund-rrif.html, taxtips.ca)

---

## 6. RRSP Meltdown Strategy

### What It Is
Deliberately withdrawing RRSP/RRIF in your early 60s (when income is low) to reduce the
balance before mandatory minimums and OAS/GIS kick in at 65+.

### Why It Works
- In your early 60s, if you've retired and have no employment income, you're in a **low
  tax bracket** (potentially 0% on first ~$16K via basic personal amount)
- Withdrawing RRSP at this low rate is much cheaper than being forced to withdraw at 80+
  when CPP + OAS + RRIF minimums push you into 40-50% brackets
- Also prevents OAS clawback and preserves GIS eligibility

### Example
**Without meltdown:**
- Age 63-65: Income $0. RRSP sits at $400K growing.
- Age 72: RRSP converts to RRIF at $550K. Minimum = $29K. Plus CPP $18K + OAS $9K = $56K total. Tax ~$12K.
- Age 85: RRIF at $500K. Minimum = $42.5K. Plus CPP $18K + OAS $9K = $69.5K. OAS clawback: $0. Tax ~$16K.

**With meltdown:**
- Age 63: Withdraw $50K from RRSP. Tax ~$7K (low bracket, basic personal amount offsets first $16K).
- Age 64: Withdraw $50K. Tax ~$7K.
- Age 72: RRSP converts to RRIF at $400K (instead of $550K). Minimum = $21K. Plus CPP $18K + OAS $9K = $48K. Tax ~$8K.
- **Saved ~$4K/year in tax from age 72 onward** = $60K+ over 15 years.

### When It Makes Sense
- You're retiring before 65 with low income
- Your RRSP/RRIF balance is $300K+ and growing
- You expect CPP + OAS + minimum withdrawals to push you near the OAS clawback threshold
- You're GIS-eligible and RRIF withdrawals would reduce your GIS

### When It Doesn't
- You need the RRSP money to stay invested (can't afford to withdraw)
- Your income in early 60s is already high (from pension, employment, etc.)
- Your RRSP is small enough that minimums won't cause problems

### The TFSA Twist
Withdraw from RRSP, pay the tax, and contribute the after-tax amount to your TFSA (if you
have room). The money moves from a taxable account to a tax-free account. Every dollar in
TFSA instead of RRIF saves future tax AND preserves GIS.

(Source: taxtips.ca, FP Canada retirement planning guides)

---

## 7. Retirement Income Layering (Which Source, Which Year)

### The Sequencing Framework

| Age | Primary Income Sources | Strategy |
|-----|----------------------|----------|
| **55-60** | TFSA + non-registered + part-time work | Meltdown RRSP at low rates. No government benefits yet. |
| **60-65** | CPP (if taken early) + TFSA + non-reg + RRSP meltdown | Bridge to OAS. Consider partial CPP at 60 if needed. |
| **65-70** | OAS + CPP (if taken at 65) + GIS (if eligible) + TFSA | Minimize RRIF to preserve GIS. TFSA is invisible to clawback. |
| **70-72** | Full CPP (if deferred) + OAS + TFSA + non-reg | CPP at maximum. OAS at maximum if deferred. |
| **72+** | CPP + OAS + RRIF (forced minimum) + TFSA buffer | Manage RRIF minimums. Use TFSA to smooth income spikes. |
| **85+** | CPP + OAS + RRIF (increasing minimums) + estate drawdown | RRIF minimums are now very high. LTC costs may appear. |

### General Rules
1. **Non-registered first** — stop the annual tax drag (interest, dividends, capital gains)
2. **RRSP/RRIF second** — meltdown in low-income years, then forced minimums at 72+
3. **TFSA last** — tax-free growth as long as possible, invisible to clawbacks
4. **Exception for GIS:** If GIS-eligible, flip the RRSP/TFSA order — use TFSA first to
   preserve GIS, keep RRIF withdrawals minimal

### OAS Clawback Zone Management
If total income is approaching the OAS clawback threshold (current figure in
references/current-figures.md):
- Stop RRIF withdrawals (take only the minimum)
- Use TFSA for additional income needs
- Split pension income with spouse (Form T1032)
- Time capital gains realization to low-income years

(Source: FP Canada, https://www.canada.ca/en/services/benefits/publicpensions/cpp/retirement-income-calculator.html)

---

## 8. Pension Decisions (DB vs DC, Commuted Value)

### DB Pension: Monthly vs Commuted Value

**Monthly pension:** Receive $X/month for life, starting at retirement.
- **Pros:** Guaranteed, inflation-indexed (some plans), no investment risk, survivor options
- **Cons:** Locked in, no flexibility, dies with you (except survivor %, typically 60%)

**Commuted value:** Take a lump sum (PV of future pension payments) transferred to a LIRA/RRSP.
- **Pros:** Full control, can pass to heirs, investment flexibility
- **Cons:** Investment risk is yours, can outlive the money, complex to manage

### When to Take the Monthly Pension
- You expect to live a long time (family longevity)
- You're risk-averse and want guaranteed income
- The pension is indexed to inflation
- You have a spouse who benefits from the survivor option
- You don't want to manage investments in your 80s+

### When to Take Commuted Value
- Poor health (short life expectancy — get the lump sum now)
- Interest rates are low (commuted value is HIGH when rates are low)
- You're confident in your investment ability (or have a fee-only advisor)
- You want to leave the full amount to heirs (monthly pension dies with you/survivor)
- You're leaving Canada (pension may not be portable)

### Commuted Value Sizing
Rough rule: commuted value ≈ 10-15× annual pension (varies by age, discount rate, interest rates).
- $40,000/year pension → commuted value ~$400,000-$600,000
- At higher interest rates: commuted value is LOWER (discount rate is higher)
- At lower interest rates: commuted value is HIGHER

### DC Pension: LIRA Rules
On departure, check the transfer options in the pension administrator's statement and which pension law governs the money. Possible options include leaving funds in the plan or transferring them to an eligible locked-in account. Access ages, maximum withdrawals and exceptions depend on the governing law.

In Ontario an owner aged 55 or older can apply under Form 5 when the **combined value of every Ontario locked-in account they own** is strictly less than 40% of that year's YMPE. For a 2026 application, the threshold is $29,840. A combined balance of exactly $29,840 does not qualify under this rule. Financial hardship and shortened life expectancy use different tests. [FSRA Form 5 guide, Part 2B](https://www.fsrao.ca/industry/pensions/pensions-all-forms/user-guide-form-5-application-withdraw-or-transfer-money-ontario-locked-account)

---

## 9. Pension Income Splitting (Form T1032)

### What Can Be Split
**Age 65+:** Up to 50% of eligible pension income:
- RRIF withdrawals
- Life annuity from RPP (defined benefit pension payments)
- DPSP payments
- Some PRPP payments

**Under 65:** Only life annuity payments from RPP qualify. RRIF and RRSP withdrawals do NOT
qualify until age 65.

### What Cannot Be Split
- CPP/QPP (use CPP pension sharing instead — different program)
- OAS
- Employment income
- Investment income
- RRSP withdrawals (any age)
- RRIF withdrawals (under 65)

### How It Saves Tax
Calculate the saving with the tax comparison in `references/working-checks.md` (or
`scripts/plan_checks.py tax`): each spouse's tax before and after the split, with the same
complete credits in both scenarios. Three credits change with the split and must be recomputed:

- **Spouse amount:** the higher-income spouse's claim falls as the other spouse's net income
  rises. A baseline that leaves it out can overstate the saving substantially.
- **Pension amount:** the receiving spouse can claim it on eligible split pension income (age
  rules above).
- **Age amount and OAS recovery:** both depend on each spouse's own net income; the split can
  lower the recovery tax for the transferring spouse.

Report the household tax change for the tax year, not a refund: a refund depends on tax withheld
and instalments.

### Interaction with GIS
For a couple, GIS is based on combined income other than OAS, so moving eligible pension income
between spouses with the election does not change GIS. What does reduce GIS is extra income the
couple takes, such as a larger RRIF withdrawal: GIS falls by roughly 50 cents per dollar of other
income (more in the top-up range). Check the couple income limits for the current quarter in
`references/current-figures.md` before modelling it.

### CPP Pension Sharing (Different from Splitting)
- Both spouses must be 60+ and receiving (or eligible for) CPP retirement pension
- Redistributes the **pension amount** earned during the relationship between the two spouses
  for tax purposes — it does NOT transfer or split CPP *credits*
- This is **distinct from CPP credit splitting**, which divides the CPP *credits* accumulated
  during the relationship and applies on relationship breakdown / divorce (see "Credit Splitting
  on Divorce" in Section 2)
- Apply to Service Canada (not CRA — this is a pension adjustment, not a tax election)
- Reduces tax if one spouse has much higher CPP than the other
- **Can be combined with pension income splitting** for maximum benefit

### How to File
- Both spouses must agree and sign Form T1032
- File with BOTH tax returns
- Must be elected annually (not permanent)
- Can choose different split percentages each year (0% to 50%)

(Source: canada.ca/pension-splitting, Form T1032)

---

## 10. Bridge Income for Early Retirement

### The Challenge
Retiring before 60 means 5-10+ years with no CPP, no OAS, no GIS. You need to fund the
gap entirely from savings, investments, and/or part-time work.

### Bridge Income Sources (Ranked by Tax Efficiency)

| Source | Tax Impact | GIS Impact | Best For |
|--------|-----------|-----------|----------|
| TFSA | Tax-free | No impact | Primary bridge source |
| Non-registered (capital gains) | 50% taxable | 50% counts | When gains are modest |
| Part-time work | Fully taxable | First $5K exempt | Supplemental income |
| RRSP meltdown | Fully taxable | Counts | Low-bracket years only |
| HELOC | Not income (loan) | No impact | Short-term bridge |
| CPP at 60 (reduced) | Fully taxable | Counts | Last resort |

### Example: Retire at 58, Need $70K/Year

| Source | Annual Amount | Tax |
|--------|-------------|-----|
| TFSA withdrawal | $25,000 | $0 |
| Non-reg capital gains (sell $40K, $15K gain) | $25,000 | ~$2,500 |
| RRSP meltdown | $20,000 | ~$3,000 |
| **Total** | **$70,000** | **~$5,500** |

At age 60, add CPP ($15K/year reduced). At 65, add OAS ($9K/year). Portfolio withdrawal
decreases as government income layers in.

### Part-Time Work in Retirement
- **CPP Post-Retirement Benefit:** If you work and contribute to CPP after starting your
  pension (ages 60-70), you earn additional PRB credits per year of maximum contributions
  (current figure in references/current-figures.md). Small but permanent.
- **Tax implication:** Employment income is fully taxable. At $20K/year part-time, tax is
  ~$3,000-$4,000 (depending on other income).
- **Psychological benefit:** Studies show part-time work in early retirement significantly
  improves well-being and cognitive health.

### FIRE (Financial Independence, Retire Early) — Canadian Context
Retiring at 40-50 requires a much larger portfolio because you can't access CPP/OAS for
15-25 years:
- **With government income at 65:** Portfolio needed = **25× the annual expenses you must cover
  yourself** (the 4% rule — withdraw ~4%/year). Example: $80K expenses, $35K from CPP/OAS at 65,
  need $45K/year from the portfolio → $45K × 25 = ~$1.125M.
- **Without government income (ages 40-60):** Need full $80K from portfolio = ~$2M at 4%.
- **Strategy:** Heavy TFSA and non-registered (RRSP creates RRIF problems at 72). Maintain
  low expenses. Plan for 50+ year retirement horizon.

(Source: FP Canada, taxtips.ca, Vanguard retirement research)

---

## 11. Annuities as Retirement Income

### Life Annuity
Exchange a lump sum for guaranteed monthly income for life.

Request dated quotes for the same premium, start age, guarantee period, indexing and survivor option. Compare the initial monthly payment and income at later ages. Identify cash that must remain accessible and what the contract pays after an early death. A life-only contract and a joint-and-survivor contract can give the family very different results.

### When Annuities Make Sense
- Age 75+ and tired of managing investments
- Want to de-risk completely
- No heirs or don't need to leave an inheritance
- Already have TFSA and non-reg for flexible needs
- Supplement to CPP/OAS for guaranteed base income

### When They Don't
- Under 70 (too early — lock in at low rates, miss growth)
- Need flexibility (health costs, travel, emergencies)
- Want to leave money to heirs
- Interest rates are very low (annuity payouts are poor)

### Prescribed Annuity (Non-Registered Only)
For money in non-registered accounts, a prescribed annuity offers better tax treatment:
- Each payment is split: part is return of capital (tax-free), part is interest (taxable)
- The split is leveled over the annuity term (constant taxable portion each year)
- Much more tax-efficient than RRIF withdrawals from non-registered investments

### Partial Annuitization
Don't annuitize everything. Consider annuitizing enough to cover essential fixed expenses
(housing, food, utilities, insurance) and keep the rest invested for flexibility.

**Example:** Essential expenses = $3,000/month. CPP + OAS = $2,200/month. Gap = $800/month.
Request current quotes for $800/month. The premium depends on age, guarantees, survivor coverage and rates. Keep remaining portfolio invested for variable
expenses, travel, emergencies, and inheritance.

(Source: https://www.canada.ca/en/financial-consumer-agency/services/retirement-planning/annuities.html, lifeannuities.com, Sun Life)

---

## 12. Retirement Budget Planning

### How Expenses Change in Retirement

**Expenses that typically DECREASE:**
- Commuting and work-related transportation
- Work clothing, professional wardrobe
- Workplace meals and coffee
- Professional dues, continuing education
- Mortgage (if paid off by retirement — plan for this)
- RRSP/pension contributions (you're now withdrawing, not contributing)
- CPP/EI premiums (no longer working)
- Childcare (kids are adults)

### Build the retirement budget from household costs

List ongoing essentials, costs that disappear, and costs that begin when employer coverage ends. For drugs, dental and vision, subtract confirmed coverage and use expected out-of-pocket spending. Home repairs, family support, travel and future paid care need separate lines. Check whether the person will rent, own, move or pay for home care in each scenario.

Use a monthly baseline and a care-needs scenario. For example, if existing essentials are $3,000/month, work travel ends ($180/month), and the retiree budgets $1,200/year for uncovered care, the new baseline is $2,920/month before new travel, tax or housing changes. This is an illustration. Use local quotes for actual care costs and model inflation and uncertain expenses explicitly. [Provincial and territorial drug programs](https://www.canada.ca/en/health-canada/services/health-care-system/prescription-drugs/provincial-territorial-public-drug-benefit-programs.html)

---

## 13. Retirement for Couples

### Coordinated CPP Timing
If one spouse earned significantly more, their CPP is more valuable to defer:
- **High earner:** Defer to 70 (bigger *own* lifetime pension)
- **Lower earner:** Take at 65 (or 60 if needed for bridge income)
- **Why:** Deferring boosts the high earner's own pension by 42% for as long as they live.
- **Survivor caveat:** Deferral does NOT boost the survivor's pension. The survivor benefit is
  based on the deceased's *unadjusted age-65* pension, so deferring is about maximizing the
  high earner's income while both are alive — not about leaving a larger survivor benefit.

### Income Equalization Strategy
Equalize incomes between spouses to minimize household tax:
- **Spousal RRSP:** Higher earner contributes, lower earner withdraws in retirement
- **TFSA gifting:** Give money to lower-income spouse to fill their TFSA (no attribution)
- **Pension splitting:** Form T1032, up to 50% of eligible pension income
- **CPP sharing:** Both 60+, share retirement pension based on cohabitation years

### Survivor Planning
When one spouse dies, the household income drops but expenses don't drop proportionally:
- Housing stays the same (or similar)
- Utilities, insurance, property tax stay the same
- Only food and some personal expenses decrease
- **CPP survivor pension** partially replaces deceased's CPP (based on the deceased's
  unadjusted age-65 pension — the deceased's deferral past 65 does not enlarge it)
- **CPP death benefit** — a one-time lump sum to the estate (current amount in
  references/current-figures.md; since Jan 2025 the max is higher when the deceased never
  collected CPP and left no surviving spouse)
- **OAS** is individual — surviving spouse keeps theirs
- **RRSP/RRIF** rolls to surviving spouse tax-free
- **Life insurance** provides a lump sum buffer

**Plan for the "survivor gap"** — the difference between two-income household and one-income
household. This is why adequate life insurance matters even in retirement.

### Two-Pension Household
If both spouses have DB pensions:
- Each pension has survivor options (typically 60% to surviving spouse)
- Consider: if both pensions provide $30K/year each, survivor gets $30K (own) + $18K (60% of
  deceased's) = $48K. Plus CPP survivor + OAS. Usually adequate.
- If only one has a pension: survivor planning is more critical.

(Source: FP Canada, service-canada.gc.ca)

---

## 14. Source URLs

### Government Programs
- CPP Retirement Pension: https://www.canada.ca/en/services/benefits/publicpensions/cpp.html
- CPP Post-Retirement Benefit: https://www.canada.ca/en/services/benefits/publicpensions/cpp/cpp-post-retirement.html
- CPP Payment Amounts: https://www.canada.ca/en/services/benefits/publicpensions/cpp/payment-amounts.html
- OAS Payment & Deferral: https://www.canada.ca/en/services/benefits/publicpensions/old-age-security/payments.html
- OAS Clawback (Recovery Tax): https://www.canada.ca/en/services/benefits/publicpensions/old-age-security/recovery-tax.html
- GIS Eligibility: https://www.canada.ca/en/services/benefits/publicpensions/old-age-security/guaranteed-income-supplement/eligibility.html
- RRIF Rules: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/registered-retirement-income-fund-rrif.html
- Pension Income Splitting (T1032): https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t1032.html
- CPP Credit Splitting: https://www.canada.ca/en/services/benefits/publicpensions/cpp/cpp-split-credits.html

### Retirement Planning
- FP Canada Projection Guidelines: https://www.fpcanada.ca/projection-assumption-guidelines
- TaxTips.ca Retirement: https://www.taxtips.ca/rrsp/rrifminimumwithdrawal.htm
- Annuity Rates: https://lifeannuities.com/annuity-rates/
- Sun Life Annuity Calculator: https://www.sunlife.ca/en/tools-and-resources/tools-and-calculators/annuity-calculator/

### Quebec
- QPP (Retraite Québec): https://www.retraitequebec.gouv.qc.ca/en/
- QPP Pension Amounts: https://www.rrq.gouv.qc.ca/en/programmes/regime_rentes/Pages/regime_rentes.aspx
