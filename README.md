# Canadian Personal Finance Planner

A skill for [Claude](https://claude.ai) that interviews you about your money and builds a
personal budget, a phased action plan and an offline dashboard, using Canadian tax rules,
government benefits and registered accounts.

**Version:** 3.1.0 | **Canadian figures last checked:** December 3, 2026 |
[Release notes](https://github.com/cjpatten/canadian-finance-planner-skill/releases)

This is financial education, not licensed financial, tax or legal advice. Read the
[disclaimer](#disclaimer) before you rely on a plan.

## Explore Northplan

[Northplan.ca](https://northplan.ca/) hosts the free financial planner for Canadians. See how a fictional family closes a monthly shortfall, open its offline dashboard, or download the skill. The [interview page](https://northplan.ca/skill) shows whether the live AI pilot is available before you enter household details. It asks for no name or account. If you choose to save, an encrypted file stays on your device.

Northplan is a project from [Headway](https://headwaydigital.ca/).

## What the skill does

You start a conversation and say "Help me with my finances." Claude asks a few questions at a
time about your household, income, spending, debts, savings, insurance and goals. You can stop
and continue later. From your answers it builds:

| File | What it holds |
|---|---|
| `1-my-profile.md` | Your financial snapshot: income, assets, debts and net worth |
| `2-my-budget.md` | Your monthly budget, with each dollar assigned once |
| `3-my-plan.md` | A phased plan (stabilize, build, accelerate) with dated milestones |
| `4-my-dashboard.html` | Charts and tables that open in any browser with no internet connection |
| `shareable/` | PDF copies and an editable Excel budget to share with an adviser |
| `check-ins/` | One file per monthly check-in |

After the first plan you can come back for monthly check-ins, purchase questions ("Should we
buy a $900 TV?") and life changes ("We're having a baby").

### Topics covered

Budgeting and debt payoff, RRSP, TFSA, FHSA, RESP and RDSP, the Canada Child Benefit and other
benefits, CPP, OAS and GIS timing, retirement income, investing basics, insurance needs, home
buying and mortgage renewal, tax filing, self-employment and incorporation, estate planning,
life events, provincial differences for all 13 provinces and territories (including Quebec),
and cross-border situations such as snowbirds, newcomers and US citizens in Canada.

The skill keeps every dated figure (contribution limits, tax brackets, benefit amounts, rates)
in one facts file, [`references/current-figures.md`](./references/current-figures.md). Each
figure carries the period it applies to and an official source. When a figure's period has
ended, or a rule is not in the facts file, the skill tells Claude to look it up on the
official page, or to say it is unknown, instead of guessing.

Before recommending a contribution, a tax move, a benefit-funded expense, insurance or a
cross-border filing position, the skill shows its working: RRSP and TFSA room ledgers, a
before-and-after household tax comparison for each taxpayer, benefit eligibility gates, the
household and corporate balance sheets kept apart, and the insurance gap with known and unknown
costs. [`references/working-checks.md`](./references/working-checks.md) has the worksheets. Where
Claude can run code, it uses the same steps in `scripts/plan_checks.py`, a small calculator that
uses only the Python standard library, makes no network calls and saves nothing. You can run it
yourself, for example `python3 scripts/plan_checks.py example tax`.

## Before you start

- **Plan:** Anthropic says skills are available on the Free, Pro, Max, Ultra, Team and
  Enterprise plans and need code execution turned on. See
  [Using skills in Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude).
  On Team and Enterprise plans, an Owner may need to enable skills first.
- **Time:** the first interview usually takes 30 to 60 minutes, across one or more sessions.
- **Paperwork that helps:** a recent pay stub, your latest Notice of Assessment, account and
  loan statements, your CPP Statement of Contributions and any benefit notices. Type the
  totals rather than uploading documents where you can.

## Install

Choose one method. Each gives you the same skill.

### Option 1: Claude desktop or web app (upload the .skill file)

1. Download [`financial-planner.skill`](./financial-planner.skill) from this repository. It is
   a ZIP file that contains the `financial-planner` skill folder.
2. In Claude, open **Customize > Skills**.
3. Click **+**, then **Create skill**, then **Upload a skill**, and choose the file.
4. Start a new conversation and say **"Help me with my finances."**

If the upload screen does not accept the `.skill` extension, rename a copy to
`financial-planner.zip` and upload that. The contents are the same.

### Option 2: Claude Code plugin

In Claude Code, run:

```
/plugin marketplace add cjpatten/canadian-finance-planner-skill
/plugin install financial-planner@canadian-finance-planner
```

Run `/plugin` to confirm that `financial-planner` is installed and enabled, then start a new
session and ask for help with your finances. To update later, run
`/plugin marketplace update canadian-finance-planner`. The release checks below cover installation and activation on Linux.

### Option 3: Claude Code personal skill (manual)

Install Claude Code first by following
[Anthropic's setup guide](https://code.claude.com/docs/en/setup). Then, in a terminal, from
the folder where you downloaded the file:

```bash
mkdir -p ~/.claude/skills
unzip financial-planner.skill -d ~/.claude/skills/
```

This creates `~/.claude/skills/financial-planner/SKILL.md` with its `references/` and
`scripts/` folders. On
Windows with WSL, the download is usually under `/mnt/c/Users/<your Windows user name>/Downloads/`.

Next, make a folder for your plan and start Claude Code there:

```bash
mkdir -p ~/Documents/MyFinances && cd ~/Documents/MyFinances
claude
```

### What was tested for this release

| Method | Status for 3.1.0 |
|---|---|
| Option 3: archive layout and the `unzip` command | Tested: unzipping into a skills folder produces `financial-planner/SKILL.md` |
| Option 2: plugin and marketplace manifests | Tested: `claude plugin validate` passes on Claude Code 2.1.334 (Linux) |
| Option 2: `/plugin marketplace add` and `/plugin install` from a local copy of this repository | Tested by the release reviewer in an isolated Claude Code configuration: the plugin installed and listed as 3.1.0, enabled, with `SKILL.md` in the installed plugin folder |
| Option 2: a Claude Code session loading the skill after a plugin install | Tested on Linux in a fresh session. The assistant invoked the installed planner and began a fictional household interview. |
| Option 2: the same commands against GitHub | Tested from a fresh Claude Code configuration. The public marketplace installed version 3.1.0. |
| Option 1: uploading to the Claude desktop or web app | Not tested for this release; steps follow Anthropic's help article |
| Fictional household interviews in Claude Code | Tested with the revised release candidate, starting from one ordinary question. For the final package, all 12 supplied complete household cases ran separately. [Study methods and results](./test-scenarios/2026-12-03-results.md). |
| macOS and Windows | Not tested for this release |

If an install step fails for you, please [open an issue](#support) with the method, your
operating system and the exact error message.

## Privacy

Your financial details are personal information. Before the interview, the skill explains
what is shared and asks for your consent. In summary:

- **What leaves your computer:** everything you type or upload is sent to the service that
  runs Claude for you, to generate replies. With a Claude account (Free, Pro, Max, Team or
  Enterprise) that is Anthropic. If your organization set up Claude Code through another cloud
  provider (for example Amazon Bedrock or Google Cloud Vertex AI), it is that provider, under
  your organization's agreement.
- **Files count too:** in Claude Code and the desktop app, the contents of any file Claude reads
  are sent the same way, including your own plan files when it reads them to update your plan.
- **How Anthropic handles it (Free, Pro and Max accounts):** Anthropic says conversations are
  encrypted in transit and at rest, and that by default its employees cannot access them
  unless you share them as feedback or a review is needed to enforce its Usage Policy, in
  which case only designated Trust and Safety staff may access them. Whether your chats are
  used to train models depends on your privacy settings. See
  [How Anthropic protects your data](https://privacy.claude.com/en/articles/10458704-how-does-anthropic-protect-the-personal-data-of-claude-users)
  and [Model training](https://privacy.claude.com/en/articles/10023555-how-do-you-use-personal-data-in-model-training).
- **Team, Enterprise and API accounts:** your organization's agreement with Anthropic applies.
  Ask your administrator.
- **Where your plan files are stored:**

  | Where you use the skill | Where the files go |
  |---|---|
  | Claude Code | The folder you started `claude` in, on your computer |
  | Claude desktop app with a local folder you selected | That folder |
  | Claude web or app conversation without a local folder | Claude's workspace for that conversation, on Anthropic's systems. Download each file to keep a copy. To continue next time, upload `1-my-profile.md`, `2-my-budget.md`, `3-my-plan.md` and your latest check-in |

- **What the skill never asks for:** your SIN, full account or card numbers, passwords or
  government login details. If a document contains them, cover them before uploading.

You can delete conversations in Claude and delete your plan files at any time.

## Try the demo first

[`demo-sample-plan/`](./demo-sample-plan/) holds a complete plan for a fictional Ontario
family, the Chens (two working parents, two children, a mortgage and some consumer debt).
Open `4-my-dashboard.html` in a browser to see the output. Every file in the demo, including
the PDFs and the Excel budget, is generated from one model, so the numbers agree across
formats. The demo uses example dates in late 2026; its figures are not current rates for
your own plan.

## Check a figure in your plan

Read the date beside a figure, then open the issuing agency's source. A tax year, a July-to-June benefit period and a quarterly pension payment period can all differ. The skill keeps dated figures and source links in [its current figures reference](./references/current-figures.md).

| If you are checking | Start here |
| --- | --- |
| Federal indexed amounts, including the disability amount | [CRA indexation tables](https://www.canada.ca/en/revenue-agency/services/tax/individuals/frequently-asked-questions-individuals/adjustment-personal-income-tax-benefit-amounts.html) |
| Federal and provincial income tax brackets | [CRA income tax rates](https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html) · [Revenu Québec rates](https://www.revenuquebec.ca/en/citizens/income-tax-return/completing-your-income-tax-return/income-tax-rates/) |
| Provincial and territorial family benefits | [CRA family benefit directory](https://www.canada.ca/en/revenue-agency/services/child-family-benefits/provincial-territorial-programs.html) · [Retraite Québec benefit amounts](https://www.retraitequebec.gouv.qc.ca/en/benefits-amounts-key-data) |
| The stress test on an uninsured mortgage | [OSFI qualifying rate and straight-switch exception](https://www.osfi-bsif.gc.ca/en/supervision/financial-institutions/banks/minimum-qualifying-rate-uninsured-mortgages) |

## Test scenarios

The shipped skill scored 579/610, compared with 534/610 for Claude Opus 5.5 without the skill. It scored higher for 11 of 12 fictional households. Both assistants received a completed household profile and a list of topics. A separate small interview study started with one ordinary household question. [Read the final results and the case the skill missed](./test-scenarios/2026-12-03-results.md#shipped-package-final-source-check). [See how the interviews were tested](./test-scenarios/interviews/README.md).

[`test-scenarios/`](./test-scenarios/) holds 12 fictional personas, from a newcomer and a
snowbird to a debt crisis and a widow with an inheritance. Each includes interview answers
you can paste into a conversation. A scoring rubric compares one response with the skill and
one without it, using the same model, host, tools and prompt in a single turn. Evaluators use
a separate answer key (`expected-results.md`) that is never shown to the model. See
[`test-scenarios/README.md`](./test-scenarios/README.md).

## Support

- **Questions, bugs and suggestions:**
  [open a GitHub issue](https://github.com/cjpatten/canadian-finance-planner-skill/issues).
- **Do not post personal financial details** in an issue. Describe the problem with made-up
  numbers or use one of the test personas.
- **A figure looks wrong or out of date:** open an issue with the figure, the file it is in and
  a link to the official page that shows the correct value.

## How releases are made

Each release follows the same steps:

1. Set the new version in `SKILL.md`, `.claude-plugin/plugin.json`,
   `.claude-plugin/marketplace.json`, this README, `tools/build_guide.py` and
   `tools/check_release.py`. Do this first: the package and the guide are built from these files.
2. Update [`references/current-figures.md`](./references/current-figures.md) from the official
   sources it lists, and record the check date.
3. Check the test personas and answer key: `python3 tools/check_fixtures.py`.
4. Rebuild the demo from its model: `python3 tools/build_demo.py`.
5. Check the demo: `python3 tools/check_demo.py`. It recomputes every total, balance and
   milestone independently, recalculates the Excel budget in LibreOffice and reads the PDFs
   with `pdftotext`.
6. Rebuild the guide: `python3 tools/build_guide.py`.
7. Build the skill package: `python3 tools/build_skill_package.py`. The package contains only
   `SKILL.md`, `references/` and `scripts/plan_checks.py`.
8. Check the release: `python3 tools/check_release.py`. It runs the working-checks tests
   (`python3 tools/test_plan_checks.py`, which also executes every case in
   `test-scenarios/working-checks-cases.md`) and checks version numbers, the package
   contents and install layout, the plugin manifests, the Getting Started guide and known stale
   statements. It runs `claude plugin validate` when Claude Code is installed and otherwise
   checks the manifests itself and says so.
9. Publish release notes.

The build tools need Python 3. The full demo check also needs LibreOffice and `pdftotext`
(from Poppler, package `poppler-utils` on Debian and Ubuntu); `python3 tools/check_demo.py
--no-office` skips those two. The GitHub Actions workflow in `.github/workflows/checks.yml`
runs the fixture, demo and release checks on every push and pull request.

## Repository layout

```
SKILL.md                     The skill: conversation flow, consent and validation rules
references/                  Topic guides loaded when needed, current-figures.md and working-checks.md
scripts/plan_checks.py       Standard-library calculator for the working checks (shipped)
financial-planner.skill      The packaged skill (SKILL.md, references/ and scripts/ only)
.claude-plugin/              Plugin and marketplace manifests for Claude Code
demo-sample-plan/            Fictional example plan in every output format
test-scenarios/              12 personas, test protocol and the evaluator answer key
tools/                       Demo builder, checks, script tests and package builder
Getting-Started-Guide.docx   Step-by-step guide for newcomers
```

## Disclaimer

This skill provides financial education and planning tools. It is not licensed financial,
tax, legal or insurance advice, and Claude can make mistakes. Tax rules and benefit amounts
change; confirm any figure you will act on with the official source or your own records. For
complex or high-stakes decisions, such as incorporation, estate plans, large investments,
cross-border tax or insolvency, talk to a qualified professional. The skill suggests this when
it applies.

## License

[MIT](./LICENSE)
