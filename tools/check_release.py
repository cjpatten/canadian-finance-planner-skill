#!/usr/bin/env python3
"""Release checks: version consistency, package layout and contents, install path, plugin
manifests, guide, and a scan for known stale or unsafe statements.

Usage:  python3 tools/check_release.py
Exits non-zero on any failure. Uses `claude plugin validate` when the Claude Code CLI is on PATH.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build_skill_package as pkg  # noqa: E402

VERSION = "3.1.0"
FAIL = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        FAIL.append(msg)


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def docx_text(path):
    with zipfile.ZipFile(path) as z:
        xml = z.read("word/document.xml").decode("utf-8")
    xml = re.sub(r"</w:p>", "\n", xml)
    return re.sub(r"<[^>]+>", "", xml).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">").replace("&quot;", '"').replace("&apos;", "'")


def main():
    # 1. Versions
    skill = read("SKILL.md")
    fm = re.match(r"---\n(.*?)\n---", skill, re.S).group(1)
    check(re.search(r"^name: financial-planner$", fm, re.M) is not None, "SKILL.md frontmatter name is financial-planner")
    check(f"v{VERSION}" in skill and f"Skill version:** {VERSION}" in skill, f"SKILL.md states version {VERSION}")
    plugin = json.loads(read(".claude-plugin/plugin.json"))
    market = json.loads(read(".claude-plugin/marketplace.json"))
    check(plugin["version"] == VERSION and plugin["name"] == "financial-planner", "plugin.json name and version")
    check(plugin.get("skills") == ["./"], "plugin.json points skills at the repository root SKILL.md")
    entry = market["plugins"][0]
    check(entry["name"] == "financial-planner" and entry.get("version") == VERSION and entry["source"] in ("./", "."),
          "marketplace.json lists financial-planner at the repository root with the same version")
    readme = read("README.md")
    check(VERSION in readme, "README states the version")

    # 2. Package
    with tempfile.TemporaryDirectory() as tmp:
        fresh = pkg.build(os.path.join(tmp, "fresh.skill"))
        published = os.path.join(ROOT, "financial-planner.skill")
        same = open(fresh, "rb").read() == open(published, "rb").read()
        check(same, "financial-planner.skill is byte-identical to a fresh deterministic build")
        with zipfile.ZipFile(published) as z:
            names = sorted(n for n in z.namelist() if not n.endswith("/"))
            expected = sorted("financial-planner/" + f for f in pkg.package_files())
            check(names == expected, f"package holds exactly SKILL.md, the reference files and the checks script ({len(expected)} files) under financial-planner/")
            check("financial-planner/scripts/plan_checks.py" in names, "package ships scripts/plan_checks.py")
            for n in names:
                rel = n[len("financial-planner/"):]
                if z.read(n) != open(os.path.join(ROOT, rel), "rb").read():
                    check(False, f"package entry matches source: {rel}")
            check(not any(re.search(r"audit|link|\.csv|\.json|tools/|demo|test-scenarios", n, re.I) for n in names),
                  "package contains no audit, link-check, demo, test or tool files")
            # 3. Install path: the README command `unzip financial-planner.skill -d ~/.claude/skills/`
            skills_dir = os.path.join(tmp, "home", ".claude", "skills")
            os.makedirs(skills_dir)
            z.extractall(skills_dir)
        check(os.path.isfile(os.path.join(skills_dir, "financial-planner", "SKILL.md")),
              "extracting into ~/.claude/skills/ gives ~/.claude/skills/financial-planner/SKILL.md")
        check(not os.path.exists(os.path.join(skills_dir, "SKILL.md")), "no SKILL.md lands directly in ~/.claude/skills/")
        if shutil.which("unzip"):
            d2 = os.path.join(tmp, "u", "skills")
            os.makedirs(d2)
            subprocess.run(["unzip", "-q", published, "-d", d2], check=True)
            check(os.path.isfile(os.path.join(d2, "financial-planner", "SKILL.md")), "real unzip command gives the same layout")
        else:
            print("NOTE unzip not installed; layout checked with Python zipfile extraction")
    check("unzip financial-planner.skill -d ~/.claude/skills/" in readme and "~/.claude/skills/financial-planner/SKILL.md" in readme,
          "README unzip command and the resulting path")

    # 4. Plugin validation. The offline checks always run; `claude plugin validate` runs when the
    # CLI is installed. Pass --require-cli to fail instead of skipping when it is missing.
    semver = re.compile(r"^\d+\.\d+\.\d+$")
    kebab = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
    check(kebab.match(plugin.get("name", "")) is not None and semver.match(plugin.get("version", "")) is not None
          and isinstance(plugin.get("description"), str) and plugin["description"].strip() != "",
          "offline: plugin.json has a kebab-case name, semantic version and description")
    check(all(os.path.isfile(os.path.join(ROOT, s_, "SKILL.md")) for s_ in plugin.get("skills", [])),
          "offline: every plugin.json skills path holds a SKILL.md")
    check(kebab.match(market.get("name", "")) is not None and isinstance(market.get("owner"), dict)
          and market["owner"].get("name") and isinstance(market.get("plugins"), list) and len(market["plugins"]) == 1,
          "offline: marketplace.json has a name, an owner and one plugin entry")
    check(os.path.isdir(os.path.join(ROOT, entry["source"])), "offline: marketplace plugin source folder exists")
    if shutil.which("claude"):
        for target in (".", ".claude-plugin/plugin.json"):
            r = subprocess.run(["claude", "plugin", "validate", target], cwd=ROOT, capture_output=True, text=True)
            check(r.returncode == 0 and "Validation passed" in r.stdout, f"claude plugin validate {target}")
    elif "--require-cli" in sys.argv:
        check(False, "claude CLI required (--require-cli) but not found; CLI validation not run")
    else:
        print("NOTE claude CLI not found; CLI validation skipped, offline manifest checks above still apply")

    # 4b. Generated or cache files must not ship or be committed.
    ignore = read(".gitignore")
    check("__pycache__/" in ignore and "*.pyc" in ignore, ".gitignore excludes Python caches")
    with zipfile.ZipFile(os.path.join(ROOT, "financial-planner.skill")) as z:
        check(not any("__pycache__" in n or n.endswith(".pyc") for n in z.namelist()), "package holds no Python cache files")

    # 4c. Advisory review 3.1.0: mortgage table recomputed with semi-annual compounding.
    re_md = read("references/real-estate.md")
    r_m = (1 + 0.05 / 2) ** (1 / 6) - 1
    pay = {y: 400000 * r_m / (1 - (1 + r_m) ** -(12 * y)) for y in (15, 20, 25, 30)}
    interest = {y: pay[y] * 12 * y - 400000 for y in pay}
    rows_ok = all(f"| {y} years | ${int(pay[y] + 0.5):,} | ${round(interest[y], -2):,.0f} |" in re_md for y in pay)
    check(rows_ok, "real-estate.md amortization table matches a semi-annual-compounding recalculation")
    check(f"${round(interest[25] - interest[15], -2):,.0f} less" in re_md and f"${round(interest[25] - interest[20], -2):,.0f} less" in re_md,
          "real-estate.md interest-saved column equals the table's own differences")
    check("This costs nothing" not in re_md and "Accelerated bi-weekly" in re_md,
          "real-estate.md distinguishes regular and accelerated bi-weekly payments")

    # 4d. Persona fixtures and the evaluator answer key.
    r = subprocess.run([sys.executable, os.path.join(HERE, "check_fixtures.py")], capture_output=True, text=True)
    check(r.returncode == 0, "check_fixtures.py passes (persona subtotals, answer key, no evaluator text in personas)")

    # 4e. Working checks: script regression tests, entry points and the manual path.
    r = subprocess.run([sys.executable, os.path.join(HERE, "test_plan_checks.py")], capture_output=True, text=True)
    check(r.returncode == 0, "test_plan_checks.py passes (room ledgers, tax comparison, cover gap, cash timing, facts-file match)")
    wc = read("references/working-checks.md")
    check("scripts/plan_checks.py" in skill and "references/working-checks.md" in skill and "### 6. Working checks" in skill,
          "SKILL.md names the working checks, the script and the manual worksheet")
    for heading in ("RRSP room ledger", "Tax comparison", "Benefits: notices before estimates", "What belongs to the household",
                    "Insurance gap", "Cross-border: default first", "Forms: only what this household needs", "Calendar",
                    "Cash timing (`plan_checks.py cash`)"):
        check(heading in wc, f"working-checks.md has the '{heading}' worksheet")
    # The hosted interview loads Core principle 6 verbatim, up to the next heading of level 3 or
    # higher, so the cash timing rule must sit inside that section, not in a sub-heading or file.
    p6 = re.search(r"^### 6\. Working checks \(before any recommendation\)\n(.*?)(?=^#{1,3} )", skill, re.S | re.M)
    p6 = p6.group(1) if p6 else ""
    check(all(k in p6 for k in ("**Cash timing.**", "first date money is needed", "unknown, not zero",
                                "\"No other payments\" ends the list", "\"you can afford\"", "shorter period's figures",
                                "shelter,\n   food or safe contact")),
          "Core principle 6 (loaded by the hosted interview) carries the whole cash timing rule")
    check("cash timing check" in read("references/interview-guide.md") and "cash timing check" in read("references/debt-strategy.md")
          and "cash timing check" in skill.split("## Core principles")[0],
          "interview guide, debt triage and the core workflow point to the cash timing check")

    # 5. Getting Started guide
    guide = docx_text(os.path.join(ROOT, "Getting-Started-Guide.docx"))
    check(VERSION in guide, "guide states the version")
    check("unzip financial-planner.skill -d ~/.claude/skills/" in guide and "financial-planner/SKILL.md" in guide,
          "guide has the corrected unzip command and resulting path")
    check("can't access" not in guide and "cannot access your" not in guide, "guide makes no absolute staff-access promise")

    # 6. Stale or unsafe statements anywhere in shipped text
    shipped = ["SKILL.md", "README.md"] + ["references/" + f for f in os.listdir(os.path.join(ROOT, "references"))] \
        + ["test-scenarios/" + f for f in os.listdir(os.path.join(ROOT, "test-scenarios")) if f.endswith(".md")] \
        + ["test-scenarios/personas/" + f for f in os.listdir(os.path.join(ROOT, "test-scenarios", "personas"))] \
        + ["demo-sample-plan/" + f for f in ("1-my-profile.md", "2-my-budget.md", "3-my-plan.md", "4-my-dashboard.html", "README.txt")]
    banned = {
        r"\$751\.97|\$827\.17|\$1,022\.68|\$1,123\.17": "expired July-September 2026 OAS/GIS amounts",
        r"~?\$543 single|\$1,086 couple": "wrong CGEB amounts",
        r"May 27, 2025": "wrong first-time buyer rebate agreement date",
        r"2025 return ONLY|2025 return only": "top-up credit wrongly limited to 2025",
        r"PROPOSED[^\n]{0,80}(NSF|CPP rate|9\.9%)": "NSF cap or CPP rate cut described as proposed",
        r"employees\s+can'?t\s+access|can't access it": "absolute staff-access promise",
        r"cdn\.jsdelivr|<script src=\"http": "dashboard loading code from the internet",
        r"(?<!never `)\b(Income|Expenses|Summary)\.[A-Z]+\d+\b": "non-standard spreadsheet reference",
        r"Repayment starts the 2nd year|withdrawals 2026\+: repayment starts the 2nd": "old HBP repayment rule",
        r"paused until Labour Day": "expired fuel excise pause presented as current",
        r"Sarah's RRSP comes first": "RRSP-first rationale for the lower-rate spouse in the demo",
        r"ChatGPT": "test protocol comparing different models",
        r"upload `1-my-profile\.md` next time to (resume|continue)\b(?! *,)": "web users told to re-upload only the profile",
        r"CMHC GDS[^\n]{0,40}≤32%|CMHC TDS[^\n]{0,40}≤40%|CMHC GDS guideline \(32%\)": "32%/40% presented as the CMHC limits",
        r"Estimate cost of term life to fill the gap": "invented insurance premium instruction",
        r"splitting pension income TO them increases their\s+income and reduces their GIS": "pension splitting said to change a couple's GIS",
    }
    for rel in shipped:
        text = read(rel)
        for pat, why in banned.items():
            m = re.search(pat, text)
            if m:
                check(False, f"{rel}: {why} ({m.group(0)!r})")
    check(True, f"scanned {len(shipped)} shipped files for {len(banned)} known stale or unsafe patterns")
    cf = read("references/current-figures.md")
    check("Last checked against the official sources: December 3, 2026" in cf, "facts file carries its check date")

    print(f"\n{len(FAIL)} failure(s)")
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
