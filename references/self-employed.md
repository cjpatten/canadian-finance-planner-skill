# Self-Employed & Incorporated — Deep-Dive for Canadian Business Owners

Read this reference when the user is self-employed, incorporated, a freelancer, gig worker,
or considering starting a business. Also read when they ask about salary vs dividends,
business deductions, incorporation, HST/GST, or business succession.

All rates and thresholds should be verified via web search before presenting — they change
annually. Key sources: canada.ca (CRA), taxtips.ca, KPMG corporate tax rates, provincial
business registries. Full URLs in Section 18.

---

## Table of Contents

1. When to Use This Reference
2. Business Structure Decision Tree
3. When to Incorporate (Tax Math)
4. Salary vs Dividends Optimization
5. Small Business Deduction by Province
6. Business Expense Deductions
7. Home Office Deduction
8. Vehicle Expenses
9. HST/GST Registration & ITCs
10. Quarterly Tax Installments
11. Business Startup Planning
12. Business Succession & Sale
13. Employee vs Contractor Classification
14. SRED Tax Credits
15. IPP (Individual Pension Plan)
16. Shareholder Loans & Year-End Planning
17. Gig Economy & Freelancer Issues
18. Source URLs

---

## 1. When to Use This Reference

Load this file when the user:
- Reports self-employment income in the interview (Round 2)
- Asks "should I incorporate?"
- Asks about salary vs dividends
- Needs help with business tax deductions
- Is a freelancer, contractor, or gig worker with no employer benefits
- Is planning to start a business
- Is considering selling or transitioning their business
- Asks about HST/GST, quarterly installments, or CRA obligations
- Is 40+ and incorporated (IPP may apply)

---

## 2. Business Structure Decision Tree

### Sole Proprietorship
- **Simplest structure.** No separate legal entity — you ARE the business.
- Business income reported on your personal T1 return (Form T2125).
- Unlimited personal liability (your personal assets are at risk).
- No separate tax filing or corporate maintenance.
- All business income taxed at your personal marginal rate.
- **Best for:** Side hustles, freelancers earning under $50K-$70K, testing a business idea.

### Partnership
- Two or more people sharing business income/losses.
- Each partner reports their share on their personal T1 return.
- Partnership files an information return (T5013) but doesn't pay tax itself.
- Can be general (shared liability) or limited (limited liability for limited partners).
- **Best for:** Professional practices (law firms, accounting firms), joint ventures.

### Incorporation (CCPC)
- Separate legal entity. The corporation earns income and pays corporate tax.
- You're an employee/shareholder — take salary, dividends, or both.
- Limited liability (personal assets generally protected from business debts).
- More complex: separate tax return (T2), annual filings, legal/accounting costs ($2,000-$5,000/year).
- Access to the Small Business Deduction: a 9% federal rate on eligible active business income,
  generally up to the $500,000 federal business limit, subject to eligibility (see section 5).
- **Best for:** Businesses earning $70K+ net profit, need liability protection, want tax deferral.

### Professional Corporation
- Ontario, BC, Quebec, Alberta allow professionals (doctors, lawyers, accountants, engineers,
  dentists) to incorporate.
- Same tax benefits as regular CCPC (SBD, salary/dividend flexibility).
- Professional liability is NOT limited by incorporation (malpractice still personal).
- Ownership restrictions: only the licensed professional can own voting shares (family members
  can hold non-voting shares in some provinces).
- **Check provincial rules** — each province has different requirements for professional corps.

### Decision Framework
```
Net business income < $50K/year → Sole proprietorship (keep it simple)
Net business income $50K-$70K → Consider incorporation (run the tax math)
Net business income > $70K → Likely incorporate (deferral can matter if profit stays in the corp)
Need liability protection → Incorporate regardless of income
Multiple business owners → Partnership or incorporated partnership
Professional (doctor/lawyer/etc.) → Professional corporation
```

---

## 3. When to Incorporate (Tax Math)

The key question: **does the corporate tax rate save enough to justify the cost of incorporation?**

### The Math: corporate tax deferral only (Ontario example)

The skill's deterministic calculator (`scripts/plan_checks.py`) does not compute a corporate T2
return. Corporate tax figures below are manual arithmetic on the rates in section 5. Label them
as estimates and have the corporation's accountant confirm them before any decision.

**Incorporated CCPC earning $150K, paying $75K salary and retaining $75K**, with the retained
$75K eligible for the small business rate at both the federal and Ontario levels:

| Tax year | Combined rate on eligible income | Corporate tax on $75K retained |
|---|---|---|
| 2025 tax year (historical, do not apply to 2026) | 12.2% (9% federal + 3.2% Ontario) | $9,150 |
| Calendar 2026 tax year (straddles July 1, 2026) | 9% federal + Ontario prorated by days: 3.2% for 181 days, 2.2% for 184 days | about $8,772 |
| Tax year starting on or after July 1, 2026 | 11.2% (9% federal + 2.2% Ontario) | $8,400 |

The amount deferred is the gap between the personal tax the owner would have paid on that $75K
and the corporate tax above. It is a **deferral, not a household saving**: personal tax is due
when the retained earnings are paid out as dividends. Do not present the gap as money the
household keeps.

**Factor in costs:**
- Accounting/tax prep: $2,000-$5,000/year
- Legal/annual filings: $500-$1,000/year
- Bookkeeping: $1,200-$3,600/year (if not DIY)
- **Total overhead: $3,700-$9,600/year**

Compare the overhead with the value of the deferral, which depends on how much profit stays in
the corporation and for how long. Where little profit is retained, overhead can exceed any
deferral benefit.

### Key Concept: Tax Deferral, Not Tax Elimination
Corporate tax is lower than personal tax, so you **defer** tax on retained earnings. But when
you eventually take the money out as dividends, you pay personal tax on it. The "integration"
system means total tax (corporate + personal) is designed to be roughly equal to what you'd
pay as a sole proprietor. The advantage is **timing** — you control WHEN you pay the personal
portion.

**Possible advantages, none guaranteed (each depends on the household's facts):**
1. Leaving money in the corp to grow (tax-deferred investing)
2. Taking money out in low-income years (lower marginal rate)
3. Amounts received by family members only where the TOSI conditions in section 4 exclude them
4. Accessing IPP (higher pension contributions than RRSP)
5. Using the LCGE on sale (2026 exemption $1,275,000 — current figure in references/current-figures.md)

### Corporation and household are separate balance sheets
The corporation's cash, investments, receivables and debts belong to the corporation. Show them
in their own table and keep them out of personal net worth and the household's emergency fund.
The household owns the shares; if you show a combined figure, label it and note that money paid
out to the owner is taxed personally first. An asset whose value is not given is listed as
"value unknown", not estimated into either total.

---

## 4. Salary vs Dividends Optimization

This is the most common question from incorporated business owners. There's no universal
answer — it depends on their specific situation.

### Salary Advantages
- Creates RRSP contribution room for the following year (18% of salary, up to that year's RRSP
  dollar limit, less any pension adjustment; current figures in references/current-figures.md)
- Builds CPP credits (employee 5.95% + employer 5.95% = 11.9% on earnings up to the YMPE, plus
  CPP2 on earnings between the YMPE and YAMPE; current ceilings in references/current-figures.md)
- Check whether the employment is insurable. A controlling shareholder can be excluded even when paid a salary. Self-employed EI special benefits have distinct advance registration and eligibility rules; Quebec has its own parental insurance plan. [Service Canada eligibility](https://www.canada.ca/en/services/benefits/ei/ei-self-employed-workers/eligibility.html).
- **Mortgage qualification:** Lenders strongly prefer T4 income. Salary makes qualifying easier.
- Corporate deduction is immediate (reduces corporate taxable income)
- Childcare expense deduction based on earned income (salary counts, dividends don't)

### Dividend Advantages
- Dividends are not pensionable earnings. Compare future CPP or QPP entitlement as well as both employer and employee contributions.
- Dividends do not create insurable employment earnings. Check which insurance regime and rules apply to the shareholder.
- Simpler admin (no payroll, no T4, no source deductions)
- Dividend tax credit makes effective tax rate roughly equivalent to salary (integration)
- Flexible timing (declare dividends when beneficial, not on a payroll schedule)
- Can pay dividends to family shareholders (within TOSI rules — see below)

### Comparing a salary and dividend mix
Build two after-tax household and corporate cash-flow scenarios. Salary earned this year generally creates RRSP room **next year**, subject to the next year's dollar limit and pension adjustments. For example, $90,000 of qualifying 2026 salary could generate $16,200 of 2027 room before adjustments. Dividends alone create no earned-income room. Use the CRA notice and account for contributions already made. [CRA RRSP limits](https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/rrsps-related-plans/contributing-a-rrsp-prpp/contributions-affect-your-rrsp-prpp-deduction-limit.html).

**Example (Ontario, 2025 tax year, historical rates; do not apply to 2026):**
- Corp earns $200K net profit
- Pay $90K salary (deductible to the corp): creates $16,200 RRSP room, builds CPP, qualifies for mortgage
- The remaining $110K ($200K − $90K salary) is taxed **in the corporation first** — at the 2025 combined small business rate (12.2% Ontario, historical) = ~$13,400 corporate tax — leaving ~$96,600 of after-corporate-tax dollars. For a tax year starting on or after July 1, 2026, the combined rate on income eligible at both levels is 11.2% (~$12,300); a tax year that straddles July 1, 2026 prorates the Ontario rate by days (section 5)
- Dividends are paid from those after-tax dollars. Because the income was taxed at the SBD rate, they are **non-eligible (ordinary) dividends**, NOT eligible dividends (eligible dividends come only from general-rate / GRIP income): declare ~$46,600 in non-eligible dividends, lowering effective personal tax via the dividend tax credit
- Retain the other ~$50,000 in the corporation, available for future use
- **Total personal income: ~$136,600** ($90K salary + ~$46,600 non-eligible dividends). Integration means the corporate tax already paid is recognized, so the same dollars aren't taxed twice.

### Tax on Split Income (TOSI) Rules
Since 2018, paying dividends to family members (spouse, adult children) who don't meaningfully
contribute to the business is heavily penalized — dividends are taxed at the top marginal rate.

**Statutory exclusions (each has conditions; none is a blanket exemption by age or relationship):**
- **Excluded business:** the individual (18 or older) is actively engaged on a regular,
  continuous and substantial basis in the business in the year or in any five prior years. The
  CRA treats an average of at least 20 hours a week during the part of the year the business
  operates as meeting this test.
- **Excluded shares:** the individual is 25 or older and owns shares with at least 10% of the
  votes and value, and the corporation is not a professional corporation, earns less than 90% of
  its business income from services, and meets the other statutory conditions.
- **Spouse of a source individual who is 65 or older:** an amount the spouse receives is
  excluded only if it would have been excluded for the source individual (the family member who
  contributed to the business). The test turns on that individual's age and their own exclusion,
  not on the spouse's age.
- **Reasonable return (25 or older)** or **safe-harbour capital return (18 to 24):** based on
  work performed, property contributed, risks assumed and prior returns, or on arm's-length
  capital contributed under the conditions in the guidance. Contributed capital alone does not
  exclude every amount.
- Salary is employment income, not split income, so TOSI does not apply to it. It must still be
  reasonable for the work performed to be deductible.

Present these as conditions to check against the family's facts, not as a recommendation to pay
dividends to family members. Whether an amount is excluded is a question for the corporation's
accountant.

(Source: https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/federal-government-budgets/income-sprinkling/guidance-split-income-rules-adults.html, taxtips.ca)

---

## 5. Small Business Deduction by Province

The federal small business deduction gives a CCPC a **9% federal rate** on eligible active
business income, generally up to the **$500,000 federal business limit**. Eligibility, checked
against the corporation's facts:
- The corporation is a Canadian-controlled private corporation throughout the tax year.
- The income is active business income earned in Canada, not investment income.
- Associated corporations share one business limit.
- The federal business limit is reduced when the associated group's taxable capital or its
  passive investment income is high (see Passive Income Grind below).

A province can set its own limit. A larger provincial limit does **not** expand the federal 9%
band: income above the federal limit is taxed at the federal general rate even where the
provincial lower rate still applies.

### Current rates: look them up, do not use a stored table

The earlier combined-rate table for every province was removed: it was dated 2025, came from
secondary sources, and several rows could not be verified. Look up the current rate for the
corporation's tax year at the official source:

| Jurisdiction | Official source |
|---|---|
| Federal, and the lower and higher rates of provinces and territories the CRA administers | [CRA corporation tax rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/corporation-tax-rates.html) |
| Ontario | [CRA Ontario provincial corporation tax](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/provincial-territorial-corporation-tax/ontario-provincial-corporation-tax.html) and the [Ontario statute that changed the rate](https://www.ontario.ca/laws/statute/s26002) |
| Alberta (administers its own corporate tax) | [Alberta corporate income tax](https://www.alberta.ca/corporate-income-tax) |
| Quebec (administers its own corporate tax; its small business rate changed in 2026) | [Revenu Québec: increase in the small business deduction rate](https://www.revenuquebec.ca/en/press-room/tax-news/details/2026-05-04/increase-in-the-small-business-deduction-rate/) |

Sources checked December 3, 2026.

### Ontario from July 1, 2026
Ontario's small business rate fell from **3.2% to 2.2% effective July 1, 2026**. On income that
qualifies at both the federal and Ontario levels, the combined rate falls from **12.2% to
11.2%**.
- Tax year starting on or after July 1, 2026: 2.2% Ontario, 11.2% combined.
- Tax year that straddles July 1, 2026: prorate the Ontario rate by the number of days in the
  tax year before and after July 1, 2026. A December 31, 2026 year-end has 181 days at 3.2% and
  184 days at 2.2%, an Ontario rate of about 2.70% and a combined rate of about 11.70%.
- Days before July 1, 2026, including the whole 2025 tax year: 3.2% Ontario, 12.2% combined.
  Use these only for historical periods.

### The SBD Cliff
Above the federal business limit (or a lower provincial limit), income is taxed at the
**general corporate rate** for that level, which is much higher than the small business rate.
Look up both general rates at the sources above.

**Planning:** If your business is approaching $500K, consider:
- Accelerating expenses to reduce income below the limit
- Paying bonuses/salary to bring active income under the threshold
- If well above, the cliff doesn't matter — you're paying general rate regardless

### Passive Income Grind
If your CCPC earns more than $50,000 in passive investment income (interest, dividends,
capital gains on investments), the SBD limit is reduced. For every $1 over $50K in passive
income, the SBD limit drops by $5. At $150K passive income, the SBD is eliminated entirely.

**Impact:** If you've accumulated investments inside your corporation, the passive income may
cost you the SBD on your active business income. This is the "grind" — it grinds down your
SBD limit.

**Strategy:** Keep passive investments in personal accounts (TFSA, RRSP) when possible.
If investments must be in the corp, consider a holding company to separate passive from active.

(Source: canada.ca, KPMG)

---

## 6. Business Expense Deductions

### Fully Deductible Expenses
- **Advertising & marketing:** Website, social media ads, business cards, signage, SEO
- **Professional fees:** Accountant, lawyer, consultant, bookkeeper
- **Office supplies:** Paper, pens, printer ink, postage
- **Software & subscriptions:** Accounting software, CRM, cloud storage, professional tools
- **Insurance:** Business liability, professional liability (E&O), business interruption
- **Interest on business debt:** Loans used to earn business income (fully deductible)
- **Rent:** Office or workspace rent (not home office — see Section 7)
- **Wages & salaries:** Employees, subcontractors (must issue T4s or T4As)
- **Bank charges & merchant fees:** Business account fees, credit card processing
- **Professional development:** Courses, conferences, certifications related to your business
- **Business licenses & permits:** Annual renewals, professional dues
- **Bad debts:** Amounts owed to you that are uncollectable (must have been included in income)

### 50% Deductible
- **Meals & entertainment:** Business meals, client entertainment, team lunches
  - Must be for business purposes (document the business reason)
  - Keep receipts with notes: who, where, business purpose
  - Does NOT include personal meals while working late (that's personal)

### Capital Expenses (CCA — Depreciated Over Time)
- **Equipment:** Computers, printers, machinery → Class 50 (55% for computers) or Class 8 (20%)
- **Furniture:** Desks, chairs, shelving → Class 8 (20%)
- **Vehicles:** → Class 10 (30%) or Class 10.1 for luxury vehicles
- **Leasehold improvements:** → Class 13 (straight-line over lease term)
- **Buildings:** → Class 1 (4%)

**Half-year rule:** In the year you acquire an asset, you can only claim CCA on 50% of the
net addition to the class (unless accelerated CCA applies — verify current rules).

**CCA is optional:** You can claim any amount from $0 to the maximum. Useful in low-income
years (save the deduction for high-income years).

### NOT Deductible
- Personal expenses (groceries, personal clothing, personal travel)
- Mortgage principal payments (interest is deductible, principal is not)
- Capital improvements (add to CCA class, depreciate over time)
- Fines and penalties (CRA, regulatory, parking tickets)
- Club memberships (golf, social clubs — even if used for business meetings)
- Political contributions (separate tax credit, not business deduction)

### Record-Keeping Requirements
- Keep ALL receipts and invoices for **6 years** (CRA audit standard)
- Digital copies acceptable (scan or photograph receipts)
- Vehicle mileage log is **mandatory** if claiming vehicle expenses
- Home office usage records (square footage, hours of use)

(Source: https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4002.html, T4002 guide)

---

## 7. Home Office Deduction

### Eligibility
You can deduct home office expenses if your home office is:
- Your **principal place of business** (you work from home more than 50% of the time), OR
- Used **exclusively** for earning business income AND used on a regular and continuous basis
  for meeting clients/customers

### Calculation Method — Detailed Actual Costs (Form T2125)
Self-employed people claim business-use-of-home on **Form T2125 using actual costs**. The
temporary $2/day flat-rate ("simplified") method was a COVID-era measure for **employees** and
applied only to the 2020–2022 tax years — **it no longer exists and was never available to the
self-employed.** Always use the detailed calculation below.

Calculate the percentage of your home used for business:
- Square footage of office / total home square footage = business use %
- OR: Number of rooms used / total rooms = business use %

Apply this percentage to eligible expenses:
- Rent (if renting)
- Mortgage **interest** (not principal — if you own)
- Property tax
- Utilities (hydro, gas, water, internet)
- Home insurance
- Maintenance and repairs (proportional)

**Example:** 150 sq ft office in 1,500 sq ft home = 10%
- Rent: $2,000/month × 10% = $200/month = $2,400/year
- Internet: $85/month × 50% (shared use) = $510/year
- Utilities: $300/month × 10% = $360/year
- **Total: $3,270/year deduction**

### Important Warnings
- **Sole proprietors:** Home office deduction CANNOT create a business loss. Can only reduce
  business income to $0 (carry unused portion forward).
- **Incorporated:** The corporation can pay you rent for use of your home office. This is
  taxable to you but may be more tax-efficient depending on your situation. Consult your CPA.
- **CRA audit risk:** Claims over 30-40% of home raise red flags. Keep detailed records.
- **Capital gains impact:** If you claim CCA (depreciation) on the home office portion of
  your home, that portion loses the principal residence exemption. **Most accountants recommend
  NOT claiming CCA on a home office for this reason.**

(Source: https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/report-business-income-expenses/completing-form-t2125/calculating-business-use-home-expenses.html, T2125)

---

## 8. Vehicle Expenses

### Tracking Requirements
CRA requires a **vehicle mileage log** showing:
- Date of each trip
- Destination and purpose (client name, business reason)
- Kilometres driven (start and end odometer readings)
- Total business km / total km for the year = business use %

**Apps like MileIQ, Drivvo, or a simple spreadsheet work.** CRA accepts digital logs.

### Deductible Vehicle Costs (Business % of)
- Fuel
- Insurance
- Maintenance and repairs
- Licence and registration
- Loan interest (capped — see below)
- Lease payments (capped)
- CCA (depreciation on owned vehicle)
- Parking (business-related, 100% deductible — not subject to business %)
- Car washes (business %)

### CRA Limits on Luxury Vehicles (2025 — verify)
- **CCA limit:** Maximum cost for CCA purposes: ~$38,000 + tax (Class 10.1 ceiling). If vehicle costs
  more, you can only depreciate on the capped amount. (Verify current.)
- **Lease limit:** Maximum deductible lease payment: ~$1,100/month + tax. (Verify current.)
- **Interest limit:** Maximum deductible interest on vehicle loan: ~$300/month.

### Employee vs Self-Employed
- **Self-employed:** Deduct actual costs × business %, OR use CRA per-km rate
- **Employee (with T2200):** Deduct actual costs × business %, OR use CRA per-km rate
  (current first-5,000-km and after rates in references/current-figures.md)
- **Corporation-owned vehicle:** Corporation deducts all costs. Personal use is a taxable
  benefit (standby charge + operating cost benefit). Complex — consult CPA.

(Source: https://www.canada.ca/en/revenue-agency/services/tax/businesses/small-businesses-self-employed-income/business-income-tax-reporting/business-expenses/motor-vehicle-expenses.html, T4002)

---

## 9. HST/GST Registration & Input Tax Credits (ITCs)

### $30,000 Registration Threshold
- **Mandatory registration:** If your revenue exceeds $30,000 in any rolling 4 consecutive
  calendar quarters (or single calendar quarter), you MUST register for GST/HST.
- **Voluntary registration:** You CAN register below $30,000 if it benefits you.
- **Exempt supplies:** Some services are exempt from GST/HST (medical, financial, educational).
  If you only provide exempt supplies, you don't register.

### When Voluntary Registration Makes Sense
- You buy significant equipment/supplies with GST/HST → claim ITCs and get money back
- Your clients are businesses who expect invoices with HST (B2B)
- You expect to exceed $30K soon and want to start claiming ITCs now

### When Voluntary Registration Does NOT Make Sense
- All your clients are consumers (B2C) and you're under $30K → HST increases your prices by 5-13%
- Your expenses are low (not much ITC to claim)
- You provide exempt supplies

### How ITCs Work
- You collect HST on sales (13% in Ontario; 15% in NB/NL/PEI, 14% in Nova Scotia since Apr 2025; 5% GST-only provinces)
- You pay HST on business purchases
- **Net HST = collected - paid (ITCs)**
- If ITCs > collected: you get a **refund** from CRA
- File quarterly (or annually if revenue < $1.5M)

### Quick Method (Simplified Accounting)
- Eligible if your annual worldwide taxable supplies (GST/HST-**included**) are **$400,000 or less** — this single threshold applies to **all business types** (there is no separate, lower "services" tier)
- **Not available to certain professionals:** accountants, bookkeepers, financial consultants, lawyers, and notaries are excluded from the Quick Method
- Instead of tracking every ITC, you remit a flat percentage of revenue
- Rates vary by province and type of business (typically 3.6-8.8%)
- Often results in LESS HST remitted than the regular method (you keep the difference)
- **Example (Ontario, services):** Collect 13% HST, remit 8.8% under quick method = keep 4.2%
  as a bonus. On $100K revenue = $4,200 extra.

### Common Mistakes
1. **Not registering when hitting $30K** — CRA will back-assess HST plus penalties
2. **Collecting HST but not remitting** — this is a trust issue, CRA treats it seriously
3. **Not claiming all ITCs** — every business purchase with HST is claimable (keep receipts)
4. **Registering too early for B2C businesses** — you're just adding cost for your customers
5. **Missing the quick method** — many small businesses would benefit but don't know about it

(Source: canada.ca/gst-hst, RC4022 guide)

---

## 10. Quarterly Tax Installments

### Who Must Pay
Required if you owe **more than $3,000** in net tax for the current year AND either of the
two prior years. (Quebec threshold: $1,800 to Revenu Québec.)

### Due Dates
- **March 15, June 15, September 15, December 15**
- These are HARD deadlines — CRA charges compound daily interest on late payments.

### Calculation Methods (CRA allows you to choose)
1. **Prior-year method:** 1/4 of last year's net tax owing × 4 payments. Simplest if income
   is stable.
2. **Current-year estimate:** 1/4 of what you expect to owe this year. Better if income dropped.
3. **CRA-suggested method:** Based on your Notice of Assessment. CRA sends reminders but
   they're not always accurate.

### Interest & Penalties
- CRA charges **compound daily interest** at the prescribed rate (~7-10%, verify quarterly)
  on late or insufficient installments.
- If your installments fall short of what was owed, interest accrues from the installment due
  date, not the filing date.
- **Set up automatic quarterly payments** or calendar reminders — there's no grace period.

### Self-Employed Specific
- Self-employed income is reported on your personal T1 but doesn't have source deductions
  (no employer withholding tax). This means your tax bill at filing time can be large.
- Quarterly installments prevent the year-end shock.
- File by **June 15** (self-employed filing deadline) but taxes owing are still due **April 30.**
  Interest on an unpaid balance starts the day after the payment deadline. [CRA business deadlines](https://www.canada.ca/en/services/taxes/resources-for-small-and-medium-businesses/2026-tax-deadlines-canadian-businesses-self-employed-individuals.html).

(Source: https://www.canada.ca/en/revenue-agency/services/payments/payments-cra/individual-payments/income-tax-instalments.html)

---

## 11. Business Startup Planning

### Runway Calculation
Before launching, calculate how long your savings can sustain you:

```
Personal monthly expenses (rent, food, insurance, debt payments, etc.)
+ Business monthly fixed costs (rent, software, insurance, marketing)
= Total monthly burn rate

Savings available for business / monthly burn rate = months of runway
```

**Rule of thumb:** Have 6-12 months of runway before launching. 12-24 months for businesses
with longer sales cycles (consulting, SaaS, manufacturing).

### Cash Flow vs Profit
- **Profit** (accounting): Revenue - expenses. Can be positive on paper.
- **Cash flow** (reality): Money in - money out. Can be negative even when profitable.
- **Why it matters:** If clients pay in 60 days but you pay suppliers in 30 days, you need
  working capital to bridge the gap. Many profitable businesses fail due to cash flow problems.

### Break-Even Analysis
```
Fixed costs per month (rent, salaries, insurance, software)
÷ Contribution margin per unit (sale price - variable cost per unit)
= Break-even units per month

OR for service businesses:
Fixed costs per month ÷ (hourly rate × billable hours per month) = months to break even
```

### Financing Options
- **Personal savings:** Simplest, no debt. Risk: your savings are at risk.
- **HELOC:** Low interest (~prime + 0.5-2%), secured by home. Risk: your home is collateral.
- **Business Development Bank (BDC):** Government-backed loans for Canadian small businesses.
  Typically higher rates than banks but more flexible approval.
- **Canada Small Business Financing Program (CSBFP):** Government-guaranteed loans up to
  $1.15M for equipment, leasehold improvements, and real property. Banks are more willing to
  lend because the government guarantees 85%.
- **Friends/family:** Document everything. Use a promissory note. Set interest rate and
  repayment schedule. Don't mix friendship with business informally.
- **Credit cards:** Last resort. 20%+ interest makes this the most expensive financing option.

### Pre-Launch Tax Items
- Choose a fiscal year-end (Dec 31 most common for sole proprietors — required by CRA.
  Corporations can choose any date.)
- Register for GST/HST if expected revenue > $30K
- Set up a separate business bank account (not legally required for sole props, but strongly
  recommended for record-keeping)
- Get a business number from CRA (required if incorporating, hiring employees, or registering
  for HST)

(Source: https://www.canada.ca/en/revenue-agency/services/tax/businesses/small-businesses-self-employed-income.html, BDC.ca)

---

## 12. Business Succession & Sale

### Lifetime Capital Gains Exemption (LCGE)
The most valuable tax benefit available to Canadian business owners.

- **Amount:** $1,275,000 per person (2026; indexed for inflation — current figure in
  references/current-figures.md)
- **Applies to:** Sale of Qualified Small Business Corporation (QSBC) shares
- **Tax savings:** At 50% capital gains inclusion and ~33% marginal rate, the LCGE can save
  up to ~$210,000 in tax per person (on the 2026 $1,275,000 exemption — see
  references/current-figures.md).
- **Per person:** Both spouses can each claim the exemption (current figure in
  references/current-figures.md) if they both own shares. Total family exemption: 2× that
  amount (2026: $2,550,000).

### QSBC Share Requirements (All Must Be Met)
1. Corporation is a **Canadian-Controlled Private Corporation (CCPC)**
2. At time of sale: **90%+ of fair market value** of assets are used in active business
   (not passive investments)
3. During the 24 months before sale: shares were held by the seller (or related person) AND
   50%+ of assets were used in active business
4. Shares were not held by a non-resident or public corporation at any time

### Share Sale vs Asset Sale

| Factor | Share Sale | Asset Sale |
|--------|-----------|------------|
| LCGE available? | YES | NO |
| Tax to seller | Capital gains (50% inclusion) | Depends on asset type |
| Buyer inherits liabilities? | YES (all) | NO (only chosen) |
| Simplicity | Simpler for seller | Simpler for buyer |
| Buyer preference | Usually dislikes (hidden risks) | Usually prefers (clean start) |
| Double taxation? | NO | YES (corporate tax on asset gain + personal tax on distribution) |

**Negotiation:** Sellers prefer share sale (LCGE + simplicity). Buyers prefer asset sale
(control + clean start). Often resolved with a price adjustment.

### Estate Freeze
If you want to pass the business to the next generation while locking in your current value:

1. You exchange your common shares for **preferred shares** with a fixed value (= current FMV)
2. Your children (or a trust for them) subscribe for new **common shares** at nominal value
3. All future growth accrues to the common shares (children's shares)
4. Your preferred shares can be redeemed over time (you get your money out gradually)

**Result:** You lock in today's value for your estate planning. Future growth is in the next
generation's hands, potentially multiplying the LCGE (current per-person figure in
references/current-figures.md).

**Requires:** Lawyer + accountant. Cost: $5,000-$15,000.

### Buy-Sell Agreements
If you have a business partner, document what happens if one of you:
- Wants to leave the business
- Dies
- Becomes disabled
- Gets divorced (spouse claims business interest)

**Funded by insurance:** Each partner owns a life insurance policy on the other. Death triggers
the buyout using insurance proceeds. Cost: depends on partner ages and coverage amount.

(Source: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/personal-income/line-12700-capital-gains/calculating-reporting-your-capital-gains-losses.html, taxtips.ca, BDO corporate tax planning)

---

## 13. Employee vs Contractor Classification

### CRA's Classification Factors
CRA uses a multi-factor test. No single factor is decisive — they look at the overall relationship.

| Factor | Employee | Contractor |
|--------|---------|-----------|
| Control | Payer controls what, how, when | Worker controls their own method |
| Tools & equipment | Payer provides | Worker provides their own |
| Financial risk | Payer bears profit/loss risk | Worker can profit or lose |
| Integration | Work is integral to payer's business | Worker has own business identity |
| Multiple clients | Works only for one payer | Has multiple clients |
| Invoicing | Receives T4 (payroll) | Sends invoices, receives T4A |

### Misclassification Penalties
If CRA determines a "contractor" is actually an employee:
- **Employer liable for:** Unpaid CPP (employer + employee portions), EI premiums, income tax
  that should have been withheld
- **Penalties:** Up to 10% of the unpaid amounts + interest
- **Example:** 3 "contractors" at $50K each for 2 years = ~$30K-$50K in back-assessed CPP/EI
  + $5K-$10K penalties + interest

### Protecting Yourself
**As the hiring business:**
- Use a written contract specifying scope, deliverables, payment terms
- Contractor should invoice you (not be on payroll)
- Contractor should have multiple clients (not just you)
- Don't control their schedule or methods
- Don't provide tools/equipment
- Contract should have a termination clause (not an employment-style dismissal)

**As the contractor:**
- Have a business number, HST registration (if applicable), and business insurance
- Issue invoices (not timesheets)
- Have multiple clients
- Provide your own tools
- Deduct your own business expenses

(Source: https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll/determine-relationship-employer-payer.html)

---

## 14. SRED Tax Credits

### What Is SRED?
Scientific Research and Experimental Development — a federal + provincial tax incentive for
Canadian businesses doing R&D. One of the most generous R&D incentive programs in the world.

### Federal Credit Rates (2025 — verify, recent changes)
- **CCPCs (enhanced rate):** 35% refundable credit on first $4.5M of qualified expenditures
  (increasing to $6M — verify). Expenditures above the limit: 15%.
- **Other corporations:** 15% non-refundable credit.
- **Maximum refundable credit (CCPC):** Up to ~$2.1M annually at the 35% rate.

### Provincial Credits (Selected — verify)
| Province | Rate | Refundable? |
|----------|------|------------|
| Ontario (OITC) | 8% | Yes |
| Ontario (ORDTC) | 3.5% | No |
| Quebec | 14-30% | Yes (varies by size) |
| BC | 10% | Yes (for CCPCs) |
| Alberta | 10% | Yes |

**Combined federal + provincial:** 43-65% effective credit rate for qualifying CCPCs.

### Eligible Activities
- Developing new software (novel algorithms, new architectures — NOT standard coding)
- Designing new products or processes
- Experimental development to resolve technological uncertainty
- Testing hypotheses through systematic experimentation

### NOT Eligible
- Routine software development, maintenance, or updates
- Market research, sales, or marketing
- Quality control or testing (unless part of an experiment)
- Social science or humanities research
- Prospecting or exploring for minerals

### Documentation (Critical)
CRA denies many SRED claims due to poor documentation. You need:
- Project descriptions (what technological uncertainty were you resolving?)
- Timeline of work (dates, hours spent by each person)
- Records of hypotheses tested and results (including failures — these strengthen claims)
- Salary records for employees who worked on SRED projects
- Materials and supplies used for R&D

### Professional Help
Many firms specialize in SRED claims. They typically charge 15-25% of the credit obtained
(contingency fee). Worth it if you're unfamiliar with the program — a well-prepared claim
can be worth $50K-$500K+ per year for tech companies.

(Source: https://www.canada.ca/en/revenue-agency/services/scientific-research-experimental-development-tax-incentive-program.html, thinkaccounting.ca)

---

## 15. IPP (Individual Pension Plan)

### What Is an IPP?
A defined benefit pension plan set up by an incorporated business owner for themselves.
Allows higher tax-deductible contributions than an RRSP, especially for people 40+.

### When It Makes Sense
- **Age 40+** (contributions increase with age — the older you are, the bigger the advantage)
- **Incorporated** with stable T4 income of $100K+
- **Already maxing RRSP** and want to shelter more income
- **Plan to stay incorporated 10+ years** (need time to recoup setup costs)

### Contribution Comparison (Max RRSP = current dollar limit in references/current-figures.md, 2026 = $33,810; IPP figures approximate — verify)
| Age | Max RRSP | Approx IPP Contribution | IPP Advantage (IPP − RRSP) |
|-----|---------|------------------------|---------------|
| 40 | $33,810 | ~$28,000 | None (RRSP is higher at this age) |
| 45 | $33,810 | ~$33,000 | None (roughly equal — RRSP is slightly higher) |
| 50 | $33,810 | ~$41,000 | ~$7,200/year |
| 55 | $33,810 | ~$51,000 | ~$17,200/year |
| 60 | $33,810 | ~$65,000 | ~$31,200/year |

*These IPP contribution figures are rough estimates only — the actual amount requires an
actuarial calculation based on your salary history, age, and plan design. The "advantage" is
simply IPP minus RRSP and is negative until roughly age 45-47.*

**The advantage grows significantly with age.** At 55+, the IPP allows nearly double the RRSP.

### Costs
- **Setup:** $2,500-$3,500 (actuarial design)
- **Annual administration:** $800-$1,200
- **Actuarial valuations:** $2,000-$3,000 every 3 years
- **Total annual cost:** ~$1,500-$2,200/year

### Payback Analysis
At age 50, extra ~$7,200/year contribution × 43% marginal rate = ~$3,100/year tax savings.
Costs ~$1,800/year. **Net benefit: ~$1,300/year** + tax-deferred investment growth.
Payback period: ~1 year. Over 15 years to age 65: ~$20,000+ in net benefit.

### Restrictions
- Must have T4 income (salary, not dividends) to fund the IPP
- Contributions are a corporate deduction (corporation pays into the plan)
- Benefits are locked-in at retirement (can't access early like RRSP — similar to LIRA)
- Past service contributions possible (can fund for years of service before the IPP existed)
- Spousal benefits limited compared to RRSP flexibility

(Source: canada.ca, https://www.canada.ca/en/revenue-agency/services/tax/registered-plans-administrators/registered-pension-plans-glossary.html)

---

## 16. Shareholder Loans & Year-End Planning

### Shareholder Loans (Section 15(2))
If you borrow money from your corporation and don't repay it in time, CRA includes the loan in your income.

**The rule:** If a shareholder loan is NOT repaid within **one full taxation year** after the
year it was advanced, the full amount is included in your income under **section 15(2)** — taxed
as **ordinary income** (no gross-up, no dividend tax credit), NOT as a deemed dividend.

**Example:**
- Corp fiscal year: January 1 – December 31
- You borrow $50,000 on March 15, 2026
- Must repay by December 31, 2027 (one full year after the end of the year the loan was made)
- If not repaid: $50,000 is included in your income as ordinary income (under s.15(2)) on your 2026 personal tax return

**Proper documentation:** Promissory note, reasonable interest rate (at least CRA prescribed
rate), repayment schedule, both parties sign.

**Legitimate uses:** Short-term bridge loans between salary/dividend payments. Always repay
within the deadline.

### Year-End Planning Strategies

**Bonus Declaration (Tax Deferral):**
- Declare a bonus on December 31 (corporate deduction for year X)
- Pay the bonus in January-February (personal income for year X, within 180 days)
- Corporation gets the deduction in year X, you report income in year X
- **Must be paid within 180 days of corporate year-end** or the deduction is denied

**Dividend Timing:**
- Declare and pay dividends before corporate year-end to extract surplus cash
- Or declare in December, pay in January — personal income shifts to the following year

**RRSP Deadline Coordination:**
- Personal RRSP deadline: 60 days after calendar year-end (March 1 or March 2)
- If paying yourself a bonus in January, contribute the RRSP amount before the March deadline
  to offset the personal tax on the bonus

**Passive Income Check:**
- If corporate passive income is approaching $50,000, consider extracting investments as
  dividends before year-end to avoid the SBD grind next year

(Source: canada.ca, ITA section 15(2), ITA section 78)

---

## 17. Gig Economy & Freelancer Issues

### Income Volatility Management
- Budget based on your **lowest-earning month**, not your average
- Emergency fund: **6-12 months** of personal expenses (higher than T4 employees who need 3-6)
- Track income monthly — if 3 months below average, adjust spending
- Consider a "paycheck" system: transfer a fixed amount to personal account monthly, let
  business account absorb the peaks and troughs

### No Employer Benefits
Gig workers have NO employer-provided:
- Health/dental insurance → buy individual plan (Blue Cross, Green Shield, professional
  association group plans)
- Life insurance → buy personal term life if dependents
- Disability insurance → **CRITICAL** — buy individual own-occupation disability. You have
  zero income replacement if you can't work.
- Retirement savings → no employer match, no pension. Self-directed RRSP/TFSA only.
- EI → self-employed can opt into EI Special Benefits (maternity, parental, sickness, caregiver)
  for ~$1,000/year premium (2025 — verify). Regular EI (job loss) is NOT available.

### CPP for Self-Employed
- Self-employed pay **BOTH** the employee AND employer portions of CPP
- **Base CPP:** 11.9% (both portions) on net self-employment income between the $3,500 basic
  exemption and the YMPE (first ceiling; current figure in references/current-figures.md)
- **CPP2 (second tier):** since 2024 there is an additional 8% (both portions) on earnings
  between the YMPE and the YAMPE second ceiling — do NOT omit this. (current YMPE/YAMPE in
  references/current-figures.md)
- **Maximum annual self-employed CPP contribution: base + CPP2 combined** (current total in
  references/current-figures.md — it is materially higher than the old base-only ~$8,068
  figure once CPP2 is included)
- This is a significant cost — but it builds retirement pension credits
- Claimed as a deduction (the employer-equivalent half is deducted; the employee half yields a
  tax credit)

### Multiple Income Sources
Common for gig workers: Uber + Airbnb + freelance design + part-time employment
- Track EACH source separately
- Employment income: T4 issued by employer (tax already withheld)
- Self-employment income: reported on T2125 (no tax withheld — quarterly installments needed)
- Rental income: reported on T776
- All flow into your personal T1 return

### CRA Scrutiny
Gig workers face **higher audit risk** because:
- Income reporting relies on self-reporting (no employer T4)
- Platforms (Uber, Airbnb, DoorDash) now report earnings to CRA
- Home office and vehicle deductions are commonly over-claimed
- **Protect yourself:** Keep meticulous records, use accounting software (Wave, QuickBooks,
  FreshBooks), separate business and personal banking

(Source: https://www.canada.ca/en/revenue-agency/services/tax/businesses/small-businesses-self-employed-income.html, T2125)

---

## 18. Source URLs

### CRA Business Resources
- Starting a Business: https://www.canada.ca/en/revenue-agency/services/tax/businesses/small-businesses-self-employed-income.html
- Business Expenses (T4002): https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4002.html
- GST/HST for Business: https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses.html
- Home Office Expenses: https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/report-business-income-expenses/completing-form-t2125/business-use-home-expenses.html
- Vehicle Expenses: https://www.canada.ca/en/revenue-agency/services/tax/businesses/small-businesses-self-employed-income/business-income-tax-reporting/business-expenses/motor-vehicle-expenses.html
- Employee vs Self-Employed: https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll/determine-relationship-employer-payer.html
- Installment Payments: https://www.canada.ca/en/revenue-agency/services/payments/payments-cra/individual-payments/income-tax-instalments.html
- SRED Program: https://www.canada.ca/en/revenue-agency/services/scientific-research-experimental-development-tax-incentive-program.html

### Corporate Tax Rates
- CRA corporation tax rates: https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/corporation-tax-rates.html
- CRA Ontario provincial corporation tax: https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/provincial-territorial-corporation-tax/ontario-provincial-corporation-tax.html
- Ontario statute changing the small business rate: https://www.ontario.ca/laws/statute/s26002
- Alberta corporate income tax: https://www.alberta.ca/corporate-income-tax
- Revenu Québec small business deduction rate change: https://www.revenuquebec.ca/en/press-room/tax-news/details/2026-05-04/increase-in-the-small-business-deduction-rate/

### LCGE & Business Sale
- LCGE: https://www.taxtips.ca/smallbusiness/lifetime-capital-gains-exemption.htm
- QSBC Shares: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/personal-income/line-12700-capital-gains/calculating-reporting-your-capital-gains-losses.html

### Business Financing
- BDC (Business Development Bank): https://www.bdc.ca/
- Canada Small Business Financing Program: https://ised-isde.canada.ca/site/canada-small-business-financing-program/en

### IPP
- CRA registered pension plan glossary: https://www.canada.ca/en/revenue-agency/services/tax/registered-plans-administrators/registered-pension-plans-glossary.html

### TOSI Rules
- CRA TOSI: https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/federal-government-budgets/income-sprinkling/guidance-split-income-rules-adults.html
