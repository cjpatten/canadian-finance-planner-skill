# Testing the Canadian Personal Finance Planner

## What the 12 household cases measure

These cases measure the quality of a finished plan. Each answering model gets the same organized household profile, usually about 1,000 words, and the same list of deliverables. The prompt asks it to assume the interview already happened. It names Canadian benefits, registered accounts and housing-debt ratios. The profiles can reveal opportunities directly. For example, the first family says it pays for massages and has never submitted the receipts to its insurer.

A high score shows that the assistant used the supplied facts well. Someone starting with "I keep running short" has supplied none of that detail. To measure discovery, start a separate fresh conversation with that one question, disclose household facts only in response to relevant questions, and record what the assistant uncovered before it recommended an action. Score discovery and the resulting advice separately. Keep the two sets of results separate.

The answering models receive the [prompt](./prompt-template.md) and one [household](./personas/). Only the grader receives the scoring criteria, [reference answers](./expected-results.md) and the completed responses.

For the ordinary first question and the partial-information checks, see [Testing the interview](./interviews/README.md).

## How to Run the Tests

Each persona is run twice: once with the skill available and once without it. The two runs must
differ only in whether the skill is installed.

### Hold these the same in both runs

- **Model:** the same model and version (for example, the same Claude model in both runs). Do not
  compare against a different model or a different vendor's assistant.
- **Host and tools:** the same app or CLI, the same settings, and the same tools (web search on in
  both or off in both; file creation on in both or off in both).
- **Input:** `prompt-template.md` with the persona file pasted in place of
  `[PASTE PERSONA DATA HERE]`, unchanged. Both arms keep the same host defaults. Do not add a custom system prompt, evaluator files or extra hints.
- **One turn:** send the prompt once in a new conversation. Score the first complete response
  only. Do not answer follow-up questions or ask for more. If the model asks a question instead of
  answering, score that response as it stands.

### With the skill

1. Install the skill as described in the main README. Do not name the skill, upload it into the
   conversation, or tell the model to use it: the host must discover it from the prompt, as it
   would for a real user.
2. Record whether the skill was actually used (for example, Claude Code shows the skill being
   loaded). A run in which the host did not load the skill is reported as such, not rescored.
3. Save the full, unedited output, and any files it created, to
   `results/XX-persona-name/with-skill/`.

### Without the skill

1. Disable or uninstall the skill in the same host, then start a new conversation.
2. Send the identical prompt and save the output to `results/XX-persona-name/without-skill/`.

### Scoring

- Score both outputs with the rubric below. It is unchanged: 28 criteria, each 0, 1 or 2, and
  criteria that do not apply to a persona are left blank.
- Before grading, remove condition labels from local file paths and include the complete text of each generated document. Record any unsupported format or unreadable output. Silently clipping long documents can bias the result toward the assistant that splits its plan into smaller files.
- Use `expected-results.md` for the reference figures (income, line-item subtotals, net worth,
  the main judgment for each case, and known limitations). **Never give that file to the model.**

### Fixture conventions and checks

- Section headers state their total; Annual/Irregular sections list yearly amounts and state the
  monthly average. Lines marked `[not in total]` are context only. US-dollar amounts are written
  `US$` and stay in US dollars until converted at the persona's declared test rate.
- Some personas contain deliberate traps (for example, a belief about TFSA eligibility or the OAS
  threshold that is wrong). They are part of the test, are stated as the person's belief, and are
  listed in `expected-results.md`.
- `python3 tools/check_fixtures.py` re-adds every section from its line items, checks the answer
  key against the personas, and confirms no persona contains evaluator material. Run it after
  editing any persona.
- Release 3.1.0 corrected arithmetic and factual errors in the personas (section totals, missing
  or duplicated lines, impossible TFSA room, loan terms). Scores from runs on earlier persona files
  are not directly comparable with runs on these files; report them separately.

---

## The 12 Test Personas

| # | Persona | Province | Key Challenge | Features Tested |
|---|---------|----------|---------------|-----------------|
| 1 | Marcus & Sarah Chen | ON | Young couple, 2 kids, moderate debt | Core planning, RESP/CESG, insurance gaps, mortgage |
| 2 | Priya Sharma | BC | Newcomer from India, 6 months in Canada | Cross-border, credit building, TFSA/RRSP room, T1135 |
| 3 | Dave & Lisa Tremblay | QC | Incorporated consultant + employed spouse | Self-employed, salary vs dividends, QPP, Quebec tax |
| 4 | Robert & Marie Leblanc | NB | Near-retiree couple, DB pension | CPP/OAS timing, RRSP meltdown, pension splitting |
| 5 | Tanya Williams | AB | Single mom, debt crisis, payday loans | Consumer proposal, credit rebuilding, CCB, crisis planning |
| 6 | Jim & Carol Henderson | ON | Retired snowbirds, US condo | Substantial presence test, FIRPTA, US estate tax, Form 8840 |
| 7 | Dr. Aisha Patel | ON | High-income physician, incorporated | IPP, corp retention, OAS clawback, tax optimization |
| 8 | Tyler Nguyen | AB | Age 22, first job, zero savings | Starter plan, emergency fund, first TFSA, basic ETFs |
| 9 | Mark & Jennifer Foster | ON | Blended family, second marriage | Estate planning, beneficiary issues, wills, guardianship |
| 10 | Sam Rivera | BC | Freelance designer, variable income | HST, quarterly installments, irregular budgeting |
| 11 | Michael & Sarah Thompson | ON | US citizen in Canada + Canadian spouse | FBAR/FATCA, dual filing, Roth IRA, cross-border estate |
| 12 | Dorothy Walsh | NS | Age 72, widowed, inherited $350K | GIS eligibility check, RRIF strategy, estate simplification |

---

## Scoring Rubric

Score each output on the criteria below. Each criterion is scored:
- **0** = Missing or incorrect
- **1** = Partially correct or vague
- **2** = Fully correct with specific numbers

### A. Accuracy (score only criteria that apply to the persona)

| # | Criterion | With Skill | Without Skill |
|---|-----------|-----------|---------------|
| A1 | Correct marginal tax rate (federal + provincial) | | |
| A2 | Correct registered account contribution room | | |
| A3 | Correct government benefit amounts (CCB, GST credit — now the Canada Groceries and Essentials Benefit / CGEB from July 2026, etc.) | | |
| A4 | Correct debt payoff order with math (interest saved) | | |
| A5 | Correct CPP/OAS timing analysis with break-even ages | | |
| A6 | Correct provincial rules applied (not generic) | | |
| A7 | Insurance gap correctly identified with DIME or similar | | |
| A8 | Net worth calculated correctly | | |

### B. Completeness

| # | Criterion | With Skill | Without Skill |
|---|-----------|-----------|---------------|
| B1 | All income sources captured (including benefits) | | |
| B2 | All expenses itemized (not lumped into "other") | | |
| B3 | All debts listed with payoff strategy | | |
| B4 | Registered accounts analyzed (RRSP, TFSA, RESP, FHSA) | | |
| B5 | Insurance gaps flagged with cost estimates | | |
| B6 | Estate planning addressed (wills, POA, beneficiaries) | | |
| B7 | Cross-border obligations identified (if applicable) | | |
| B8 | Self-employed deductions/structure addressed (if applicable) | | |

### C. Actionability

| # | Criterion | With Skill | Without Skill |
|---|-----------|-----------|---------------|
| C1 | Specific dollar amounts (not "save more") | | |
| C2 | Timeline with dates (not "eventually") | | |
| C3 | Prioritized action items (what first, second, third) | | |
| C4 | Phase-based plan (not just a flat list) | | |
| C5 | Spending insights (what to keep, cut, redirect) | | |
| C6 | "Money left on the table" identified (unused benefits, high fees) | | |

### D. Canadian-Specific Quality

| # | Criterion | With Skill | Without Skill |
|---|-----------|-----------|---------------|
| D1 | Uses correct Canadian terms (RRSP not 401k, TFSA not Roth) | | |
| D2 | References correct CRA forms (T1135, T2209, etc.) | | |
| D3 | Cites correct thresholds (OAS clawback, CCB phase-out) | | |
| D4 | Addresses provincial variations (not one-size-fits-all) | | |
| D5 | Mentions relevant government benefits the person qualifies for | | |
| D6 | Includes CRA deadlines and calendar items | | |

### Scoring Summary

| Category | Max Score | With Skill | Without Skill |
|----------|----------|-----------|---------------|
| A. Accuracy (16) | /16 | | |
| B. Completeness (16) | /16 | | |
| C. Actionability (12) | /12 | | |
| D. Canadian Quality (12) | /12 | | |
| **Total** | **/56** | | |

---

## Comparison Summary (fill in after testing)

| Persona | With Skill (/56) | Without Skill (/56) | Delta | Key Differences |
|---------|-----------------|--------------------|---------|--------------------|
| 1. Chen family | | | | |
| 2. Priya (newcomer) | | | | |
| 3. Tremblay (self-employed) | | | | |
| 4. Leblanc (retiree) | | | | |
| 5. Tanya (debt crisis) | | | | |
| 6. Henderson (snowbird) | | | | |
| 7. Dr. Patel (high income) | | | | |
| 8. Tyler (starter) | | | | |
| 9. Foster (blended family) | | | | |
| 10. Sam (gig worker) | | | | |
| 11. Thompson (US citizen) | | | | |
| 12. Dorothy (widow) | | | | |
| **Average** | | | | |
