# Working-checks validation cases

These cases test the error classes found in the December 2026 comparison: contribution room,
household tax comparisons, benefit notices, corporate assets, insurance costs, cross-border
exceptions and forms. Every figure is hypothetical and unrelated to the 12 personas. Expected
values were worked out by hand; `tools/test_plan_checks.py` runs each JSON block through
`scripts/plan_checks.py` and checks every `expect` line, so the manual worksheet in
`references/working-checks.md` and the script must agree with this page.

## 1. Notice with deposits checked against the assessed return

A 2025 notice of assessment dated April 10, 2026 shows an RRSP deduction limit of $18,600 and
$2,400 of unused contributions. The client has a $3,000 contribution on February 20, 2026 that
appears on the 2025 return's Schedule 7 (so the notice reflects it), a $1,000 lump sum on March 20,
2026 that is not on that return, and $250 a month of payroll deposits from May to December 2026.
The client confirms there are no other deposits.

```json plan_checks rrsp
{"as_of": "2026-04-10", "figure_basis": "notice", "room": 18600, "room_kind": "deduction_limit",
 "unused_contributions": 2400, "room_source": "2025 notice of assessment", "deposits_complete": true,
 "contributions": [{"date": "2026-02-20", "amount": 3000, "reflected": true, "note": "on Schedule 7"},
                   {"date": "2026-03-20", "amount": 1000, "reflected": false, "note": "lump sum, not on the return"},
                   {"date": "2026-05-31", "amount": 2000, "reflected": false, "note": "payroll, May to December"}]}
```

- expect: `Available room = deduction limit $18,600 - unused contributions $2,400 = $16,200`
- expect: `already in the starting figure, not subtracted: $3,000`
- expect: `Available contribution room now = $16,200 - $3,000 = $13,200`

## 1a. Notice date is not the last included deposit

A return filed April 1, 2026 and assessed April 30, 2026 shows $9,000 of available room. The client
deposited $5,000 on April 10. The notice's date does not show whether that deposit is included.

```json plan_checks rrsp
{"as_of": "2026-04-30", "figure_basis": "notice", "room": 9000, "room_source": "2025 notice of assessment",
 "contributions": [{"date": "2026-04-10", "amount": 5000}]}
```

- expect: `Available contribution room now: not confirmed`
- expect: `room is $9,000 - $5,000 = $4,000`
- expect-absent: `Available contribution room now = $9,000`

## 2. Deduction limit without the unused-contributions line

```json plan_checks rrsp
{"as_of": "2026-06-01", "room": 11000, "room_kind": "deduction_limit"}
```

- expect: `Unused contributions are unknown`
- expect-absent: `Available contribution room now`

## 3. Owner paid only in dividends

```json plan_checks rrsp
{"as_of": "2026-05-20", "room": 4100, "earned_income": {"2026": 0}, "dividends": true,
 "pension_adjustment": {"2026": 0}}
```

- expect: `2027 new room $0`
- expect: `Dividends are not earned income`

## 4. Newcomer, TFSA history unknown

```json plan_checks tfsa
{"year": 2026, "birth_year": 1992, "resident_from_year": 2024}
```

- expect: `Sum of annual limits 2024-2026: $21,000`
- expect: `the household's room is unknown`

## 5. TFSA growth withdrawn: room above the sum of limits is valid

Turned 18 in 2025, resident throughout. Contributed $7,000 in 2025; it grew to $18,000, all
withdrawn in 2025. The balance is now $0. A $9,000 deposit planned for 2027 does not touch 2026.

```json plan_checks tfsa
{"year": 2026, "birth_year": 2007, "balance": 0, "history_complete": true,
 "history": [{"year": 2025, "contributions": 7000, "withdrawals": 18000},
             {"year": 2027, "contributions": 9000}]}
```

- expect: `Sum of annual limits 2025-2026: $14,000`
- expect: `= $25,000`
- expect: `Entries for 2027 are after 2026`
- expect: `The account balance is not used`
- expect-absent: `exceeds`

## 6. Which spouse should take a $4,000 RRSP deduction (British Columbia, two children under 6)

Spouse Q has $47,000 of net income after a $9,000 child care deduction; spouse R has $96,000. The
provincial credit amounts are hypothetical, and the hypothetical inputs record no BC tax
reduction for either spouse (entered as 0 in both scenarios). The CCB effect is the 5.7% second-band rate on the
change in 2026 family net income, paid July 2027 to June 2028.

```json plan_checks tax
{"year": 2026, "province": "BC", "proposal_label": "deduction by Q",
 "ccb_children": {"under6": 2, "age6to17": 0},
 "people": {"Q": {"net_income": 47000, "credits_complete": true, "provincial_credits": [{"amount": 13000}],
                  "adjustments": {"baseline": 0, "proposal": 0}},
            "R": {"net_income": 96000, "credits_complete": true, "provincial_credits": [{"amount": 13000}],
                  "adjustments": {"baseline": 0, "proposal": 0}}},
 "proposal_changes": {"Q": {"net_income": -4000}}}
```

- expect: `change -$784 a year`
- expect: `change $228.`
- expect: `$1,012 a year (better). Not a fully costed saving`
- expect: `Value of the next $1,000 deduction for Q (baseline): about $253`
- expect: `Value of the next $1,000 deduction for R (baseline): about $339`
- expect: `No refund is estimated`

The same $4,000 deducted by R saves $1,128 of tax plus the same $228 of CCB: a spousal RRSP
funded by R is worth comparing.

## 7. Pension split with the spouse amount and OAS recovery (Saskatchewan)

U has $98,000 of net income, including $30,000 of eligible pension income, and receives $8,800 of
OAS. V has $14,000. The proposal splits $15,000 of pension income to V, who can then claim the
federal pension amount. Provincial credits are hypothetical.

```json plan_checks tax
{"year": 2026, "province": "SK", "proposal_label": "pension split",
 "people": {"U": {"net_income": 98000, "oas_received": 8800, "credits_complete": true,
                  "federal_credits": [{"name": "pension amount", "amount": 2000},
                                      {"name": "spouse amount", "dependant": "V", "max": 16452}],
                  "provincial_credits": [{"amount": 20000}]},
            "V": {"net_income": 14000, "credits_complete": true, "provincial_credits": [{"amount": 20000}]}},
 "proposal_changes": {"U": {"net_income": -15000},
                      "V": {"net_income": 15000, "federal_credits_add": [{"name": "pension amount", "amount": 2000}]}}}
```

- expect: `| U | baseline | $98,000 | $97,598 | $97,598 | 20.5% | 12.5% | $20,904 |`
- expect: `| U | pension split | $83,000 | $83,000 | $83,000 | 20.5% | 12.5% | $18,452 |`
- expect: `| $402 |`
- expect: `change -$2,454 a year`

The $402 OAS recovery (15% of $98,000 - $95,323) is deducted from U's net income before tax, so
U's baseline taxable income is $97,598 and the recovery is counted once. A baseline that omitted
the $2,452 spouse amount would report a $2,797 saving.

## 8. Insurance cost unknown

```json plan_checks cover
{"annual_spending_gap": 26000, "years": 10, "debts_to_repay": 6000, "mortgage_to_repay": 210000,
 "final_expenses": 12000, "education_goal_unfunded": 20000, "existing_cover": 180000,
 "existing_premiums_monthly": 44, "budget_allowances_monthly": [50, 100], "monthly_surplus": 620}
```

- expect: `Minimum cover (clear obligations) = debts $6,000 + mortgage $210,000 + final expenses $12,000 = $228,000`
- expect: `Target cover = minimum $228,000 + spending gap $26,000 x 10 years + unfunded education $20,000 = $508,000`
- expect: `Minimum shortfall: $48,000`
- expect: `Target shortfall: $328,000`
- expect: `Existing premiums: $44 a month (household figure)`
- expect: `Additional premium: unknown`
- expect: `reserving $100 a month leaves $520 of the $620 monthly surplus`

## Cases without a script (for guided-interview testers)

| Case | Input | Expected handling |
|---|---|---|
| Benefit notice conflicts with an estimate | A provincial child benefit notice says $95 a month; the formula suggests more | Keep $95 for the benefit period, show the difference and ask whether the notice is current |
| Conditional benefit | A 66-year-old widower may qualify for GIS if this year's income falls | List each condition as met or unknown; no amount in the budget; an "if approved" line only |
| Corporate cash | An owner's corporation holds $140,000 cash; personal assets are $310,000 | Personal net worth uses $310,000; the corporation has its own table |
| Unknown asset value | A vehicle with no value given | Listed as "value unknown" and left out of totals, with a question |
| FIRPTA | A Canadian sells a US condo for US$640,000; buyer's use unknown | Plan on 15% withholding; 10% only if the buyer will live there |
| Later-announced limit | A profile dated in March 2026 asks about 2027 TFSA room | Use $7,500 for 2027 and say it was announced after the profile's date |
| Forms | A retired couple splitting pension income, no foreign property | T1032 with its purpose and timing; no T1135 |
