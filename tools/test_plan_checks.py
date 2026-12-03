#!/usr/bin/env python3
"""Regression tests for scripts/plan_checks.py.

Every expected value below was worked out by hand from the published rules and the facts file,
using hypothetical figures unrelated to the 12 persona fixtures. Run:

    python3 tools/test_plan_checks.py
"""

from __future__ import annotations

import ast
import importlib.util
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()

SCRIPT = os.path.join(ROOT, "scripts", "plan_checks.py")
spec = importlib.util.spec_from_file_location("plan_checks", SCRIPT)
pc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pc)


def text(lines_flags):
    lines, flags = lines_flags
    return "\n".join(lines), "\n".join(flags)


def run_tax(d):
    brackets = pc.load_brackets()
    people = d["people"]
    base = pc.build_scenario(people, None, d["year"], "baseline")
    prop = pc.build_scenario(people, d.get("proposal_changes"), d["year"], "proposal")
    b = pc.household(people, base, d, brackets, d["year"], d["province"])
    p = pc.household(people, prop, d, brackets, d["year"], d["province"])
    return b, p


class Rrsp(unittest.TestCase):
    def test_reconciled_figure_subtracts_only_later_deposits_once(self):
        out, flags = text(pc.rrsp({
            "as_of": "2026-02-20", "figure_basis": "reconciled", "room": 7250, "room_kind": "available",
            "deposits_complete": True, "contributions": [
                {"date": "2026-01-15", "amount": 500},
                {"date": "2026-06-30", "amount": 1200},
                {"date": "2026-10-31", "amount": 800}]}))
        self.assertIn("Available contribution room now = $7,250 - $2,000 = $5,250", out)
        self.assertIn("already in the starting figure, not subtracted: $500 (2026-01-15", out)

    def test_deduction_limit_needs_unused_contributions(self):
        out, flags = text(pc.rrsp({"as_of": "2026-05-01", "room": 9000, "room_kind": "deduction_limit"}))
        self.assertNotIn("Available contribution room now", out)
        self.assertIn("Unused contributions are unknown", flags)
        out, _ = text(pc.rrsp({"as_of": "2026-05-01", "room": 9000, "room_kind": "deduction_limit",
                               "unused_contributions": 2500}))
        self.assertIn("= $6,500", out)
        self.assertIn("not new room", out)

    def test_new_room_uses_next_year_limit_and_pension_adjustment(self):
        out, flags = text(pc.rrsp({"as_of": "2026-03-01", "room": 0, "earned_income": {"2026": 210000}}))
        self.assertIn("2026 earned income $210,000 x 18% = $37,800, capped at $35,390 (2027 limit)", out)
        self.assertIn("2027 new room $35,390 before any pension adjustment", out)
        self.assertIn("Pension adjustment for 2026 is unknown", flags)
        out, _ = text(pc.rrsp({"as_of": "2026-03-01", "room": 0, "earned_income": {"2026": 40000},
                               "pension_adjustment": {"2026": 2600}}))
        self.assertIn("$40,000 x 18% = $7,200", out)
        self.assertIn("2027 new room $4,600", out)

    def test_unpublished_limit_and_unknown_income(self):
        out, _ = text(pc.rrsp({"as_of": "2026-03-01", "room": 100, "earned_income": {"2027": 50000, "2025": None}}))
        self.assertIn("2028 dollar limit is not in the facts file", out)
        self.assertIn("2025 earned income unknown -> 2026 new room unknown", out)

    def test_overdrawn_and_dividends(self):
        _, flags = text(pc.rrsp({"as_of": "2026-03-01", "room": 1000, "dividends": True, "deposits_complete": True,
                                 "contributions": [{"date": "2026-04-01", "amount": 3500, "reflected": False}]}))
        self.assertIn("overdrawn by up to $2,500", flags)
        self.assertIn("Dividends are not earned income", flags)

    def test_bad_input(self):
        with self.assertRaises(pc.InputError):
            pc.rrsp({"room": 1000})
        with self.assertRaises(pc.InputError):
            pc.rrsp({"as_of": "March 2026", "room": 1000})


class Tfsa(unittest.TestCase):
    def test_turned_18_in_2019(self):
        out, flags = text(pc.tfsa({"year": 2026, "birth_year": 2001}))
        self.assertIn("Sum of annual limits 2019-2026: $51,500", out)   # 4 x 6,000 + 6,500 + 3 x 7,000
        self.assertIn("not the household's room and not a maximum", out)
        self.assertIn("the household's room is unknown", flags)

    def test_newcomer_and_later_announced_limit(self):
        out, _ = text(pc.tfsa({"year": 2027, "birth_year": 1980, "resident_from_year": 2025}))
        self.assertIn("Sum of annual limits 2025-2027: $21,500", out)
        self.assertIn("announced later; it is not an error", out)

    def test_history_and_withdrawal_timing(self):
        out, _ = text(pc.tfsa({"year": 2026, "birth_year": 1990, "history_complete": True, "history": [
            {"year": 2015, "contributions": 25000}, {"year": 2020, "contributions": 35000},
            {"year": 2024, "withdrawals": 10000}, {"year": 2026, "withdrawals": 4000}]}))
        self.assertIn("= $59,000", out)   # 109,000 - 60,000 + 10,000
        self.assertIn("Room now = $59,000 - 2026 contributions $0 = $59,000", out)
        self.assertIn("return as room on January 1, 2027", out)

    def test_high_supplied_room_and_balance_are_not_treated_as_errors(self):
        out, flags = text(pc.tfsa({"year": 2026, "birth_year": 2005, "room": 40000}))
        self.assertIn("possible when earlier withdrawals, including growth, were added back", out)
        self.assertNotIn("exceeds", flags)
        out, flags = text(pc.tfsa({"year": 2026, "birth_year": 1970, "room": 0, "balance": 50000}))
        self.assertIn("The account balance is not used", out)
        self.assertNotIn("implied", out + flags)

    def test_unverified_year(self):
        with self.assertRaises(pc.InputError):
            pc.tfsa({"year": 2028, "birth_year": 1990})


class Tax(unittest.TestCase):
    def test_brackets_parse_for_every_jurisdiction(self):
        b = pc.load_brackets()
        self.assertEqual(set(b), {"Federal"} | set(pc.PROVINCES.values()))
        self.assertEqual(b["Federal"][0], (58523.0, 0.14))
        self.assertEqual(b["Federal"][-1], (None, 0.33))
        self.assertEqual(len(b["Newfoundland and Labrador"]), 8)
        self.assertEqual(b["Quebec"][-1], (None, 0.2575))

    def test_deduction_inside_one_band(self):
        d = {"year": 2026, "province": "AB", "people": {"X": {"net_income": 100000,
             "provincial_credits": [{"amount": 22000}]}}, "proposal_changes": {"X": {"net_income": -10000}}}
        (_, bt, _, _, _), (_, pt, _, _, _) = run_tax(d)
        self.assertAlmostEqual(bt, 21408.725, places=2)
        self.assertAlmostEqual(bt - pt, 3050.0, places=2)   # 10,000 x (20.5% + 10%)

    def test_deduction_crossing_bands_is_not_top_rate_times_amount(self):
        d = {"year": 2026, "province": "AB", "people": {"X": {"net_income": 62000,
             "provincial_credits": [{"amount": 22000}]}}, "proposal_changes": {"X": {"net_income": -6000}}}
        (_, bt, _, _, _), (_, pt, _, _, _) = run_tax(d)
        self.assertAlmostEqual(bt - pt, 1562.005, places=2)   # not 6,000 x 28.5% = 1,710

    def test_quebec_abatement(self):
        d = {"year": 2026, "province": "QC", "people": {"X": {"net_income": 80000,
             "provincial_credits": [{"amount": 18000}]}}}
        (rows, total, _, _, _), _ = run_tax(d)
        self.assertAlmostEqual(rows["X"]["fed"], 8594.425, places=2)
        self.assertAlmostEqual(rows["X"]["prov"], 9962.75, places=2)

    def test_pension_split_recomputes_spouse_amount(self):
        d = json.loads(json.dumps(pc.EXAMPLES["tax"]))
        (b_rows, bt, _, _, _), (p_rows, pt, _, _, _) = run_tax(d)
        self.assertAlmostEqual(b_rows["A"]["fed_credit_base"], 16452 + 2000 + 7452, places=2)
        self.assertAlmostEqual(p_rows["A"]["fed_credit_base"], 16452 + 2000, places=2)
        self.assertAlmostEqual(bt, 15872.705, places=2)
        self.assertAlmostEqual(pt, 13484.462, places=2)
        # Without the spouse amount in the baseline the saving would look like $3,432, not $2,388.
        self.assertAlmostEqual(bt - pt, 2388.243, places=2)

    def test_oas_recovery_and_cap(self):
        d = {"year": 2026, "province": "ON", "people": {"X": {"net_income": 105323, "oas_received": 9000,
             "provincial_credits": [{"amount": 12000}]}}}
        (rows, _, _, _, _), _ = run_tax(d)
        self.assertAlmostEqual(rows["X"]["oas_recovery"], 1500.0, places=2)
        d["people"]["X"]["net_income"] = 200000
        (rows, _, _, _, _), _ = run_tax(d)
        self.assertAlmostEqual(rows["X"]["oas_recovery"], 9000.0, places=2)

    def test_federal_bpa_phase(self):
        d = {"year": 2026, "province": "ON", "people": {"X": {"net_income": 220000,
             "provincial_credits": [{"amount": 12000}]}}}
        (rows, _, _, _, _), _ = run_tax(d)
        self.assertAlmostEqual(rows["X"]["fed_credit_base"], 16452 - 1623 * 38560 / 77042, places=2)

    def test_child_benefit_moves_with_family_net_income(self):
        d = {"year": 2026, "province": "SK", "ccb_children": {"under6": 1, "age6to17": 1},
             "people": {"A": {"net_income": 70000, "provincial_credits": [{"amount": 20000}]},
                        "B": {"net_income": 30000, "provincial_credits": [{"amount": 20000}]}},
             "proposal_changes": {"A": {"net_income": -5000}}}
        (_, _, b_afni, b_ccb, period), (_, _, p_afni, p_ccb, _) = run_tax(d)
        self.assertEqual(period, "July 2027 to June 2028")
        self.assertAlmostEqual(b_ccb, 8397.107, places=2)
        self.assertAlmostEqual(p_ccb - b_ccb, 285.0, places=2)

    def test_report_refuses_refund_without_withholding(self):
        out, flags = text(pc.tax({"year": 2026, "province": "ON", "people": {"X": {"net_income": 50000,
                                  "credits_complete": True, "provincial_credits": [{"amount": 12000}]}}}))
        self.assertIn("No refund is estimated", flags)
        self.assertIn("Ontario surtax and Ontario Health Premium", flags)
        self.assertNotIn("refund $", out)
        out, flags = text(pc.tax({"year": 2026, "province": "ON", "people": {"X": {"net_income": 50000,
                                  "withheld": 9000, "refundable_credits": 0, "cpp_ei_due": 0, "credits_complete": True,
                                  "adjustments": {"baseline": 0, "proposal": 0},
                                  "provincial_credits": [{"amount": 12000}]}}}))
        self.assertIn("withheld or paid $9,000", out)
        self.assertNotIn("No refund is estimated", flags)

    def test_missing_provincial_credits_flagged_and_year_guard(self):
        _, flags = text(pc.tax({"year": 2026, "province": "NB", "people": {"X": {"net_income": 40000,
                                                                                    "credits_complete": True}}}))
        self.assertIn("no provincial credits entered", flags)
        with self.assertRaises(pc.InputError):
            pc.tax({"year": 2027, "province": "NB", "people": {"X": {"net_income": 40000}}})
        with self.assertRaises(pc.InputError):
            pc.tax({"year": 2026, "province": "Ontario", "people": {"X": {"net_income": 40000}}})


class Cover(unittest.TestCase):
    def test_minimum_target_and_unknown_premium(self):
        out, flags = text(pc.cover({"annual_spending_gap": 18000, "years": 8, "debts_to_repay": 12000,
                                    "mortgage_to_repay": 150000, "final_expenses": 10000, "existing_cover": 250000,
                                    "liquid_assets_for_this": 20000, "budget_allowances_monthly": [60],
                                    "monthly_surplus": 300}))
        self.assertIn("= $172,000", out)
        self.assertIn("= $316,000", out)
        self.assertIn("Minimum shortfall: $0", out)
        self.assertIn("Target shortfall: $46,000", out)
        self.assertIn("Existing premiums: unknown", out)
        self.assertIn("Additional premium: unknown", out)
        self.assertIn("reserving $60 a month leaves $240", out)
        self.assertIn("underwriting", flags)

    def test_quoted_premium_is_reported_with_source(self):
        out, _ = text(pc.cover({"annual_spending_gap": 0, "years": 0, "final_expenses": 5000,
                                "quoted_premium_monthly": 31, "quote_source": "broker quote 2026-11-20"}))
        self.assertIn("$31 a month from a dated quote (broker quote 2026-11-20)", out)


class FactsFile(unittest.TestCase):
    """The script's figures must match references/current-figures.md."""

    @classmethod
    def setUpClass(cls):
        with open(os.path.join(ROOT, "references", "current-figures.md"), encoding="utf-8") as fh:
            cls.cf = fh.read()

    def test_figures_appear_in_facts_file(self):
        F = pc.FIGURES
        for y, v in F["rrsp_dollar_limit"].items():
            self.assertIn(f"${v:,}", self.cf, f"RRSP {y}")
        lim = F["tfsa_annual_limit"]
        self.assertEqual(sum(v for y, v in lim.items() if y <= 2026), 109000)
        self.assertEqual(sum(lim.values()), 116500)
        self.assertIn("2026 **$7,000**; 2027 **$7,500**", self.cf)
        self.assertIn("$109,000 in 2026, $116,500 in 2027", self.cf)
        self.assertIn("2026 $16,452 maximum / $14,829 minimum", self.cf)
        self.assertIn("**14% for 2026 and later**", self.cf)
        self.assertIn("**$95,323** of individual net income for 2026", self.cf)
        self.assertIn("($97,801 for 2027)", self.cf)
        self.assertIn("**$8,157** per child", self.cf)
        self.assertIn("**$6,883** per child", self.cf)
        self.assertIn("**$38,237**", self.cf)
        self.assertIn("**$82,847**", self.cf)
        self.assertIn("$8,369 / $7,062", self.cf)
        self.assertIn("$39,231 / $85,001", self.cf)
        self.assertIn("Two children: 13.5% of income between the thresholds", self.cf)
        self.assertIn("One child: 7% then 3.2%. Three: 19% then\n  8%. Four or more: 23% then 9.5%", self.cf)
        self.assertIn("Quebec abatement", self.cf)
        self.assertIn("16.5%", self.cf)

    def test_federal_table_matches_facts_file(self):
        self.assertIn("14% to $58,523; 20.5% to $117,045; 26% to $181,440; 29% to\n  $258,482; 33% above", self.cf)
        fed = pc.load_brackets()["Federal"]
        self.assertEqual([u for u, _ in fed], [58523.0, 117045.0, 181440.0, 258482.0, None])


class ReviewFindings(unittest.TestCase):
    """Independent regressions for the December 3, 2026 review. Hand-worked synthetic figures."""

    NOTICE = {"as_of": "2026-04-30", "figure_basis": "notice", "room": 9000,
              "room_source": "2025 notice of assessment"}

    def rr(self, **extra):
        return text(pc.rrsp({**self.NOTICE, **extra}))

    def test_notice_date_does_not_prove_a_deposit_is_included(self):
        # Filed April 1, assessed April 30; a $5,000 deposit on April 10 may or may not be in the $9,000.
        out, flags = self.rr(contributions=[{"date": "2026-04-10", "amount": 5000}], deposits_complete=True)
        self.assertNotIn("Available contribution room now =", out)
        self.assertIn("not confirmed", out)
        self.assertIn("room is $9,000 - $5,000 = $4,000", out)       # only the lower, conditional figure
        self.assertNotIn("$9,000 - $0", out)
        self.assertIn("Give no deposit amount", flags)

    def test_unreflected_deposit_subtracted_once_reflected_not_at_all(self):
        out, _ = self.rr(contributions=[{"date": "2026-04-10", "amount": 5000, "reflected": False}], deposits_complete=True)
        self.assertIn("Available contribution room now = $9,000 - $5,000 = $4,000", out)
        out, _ = self.rr(contributions=[{"date": "2026-02-15", "amount": 5000, "reflected": True}], deposits_complete=True)
        self.assertIn("Available contribution room now = $9,000 - $0 = $9,000", out)
        # An undated deposit counts only when it is known not to be in the figure.
        out, _ = self.rr(contributions=[{"amount": 1500}], deposits_complete=True)
        self.assertIn("not confirmed", out)

    def test_unconfirmed_deposit_list_gives_no_unconditional_ceiling(self):
        out, flags = self.rr()
        self.assertNotIn("Available contribution room now =", out)
        self.assertIn("If the deposits above are the only ones", out)
        self.assertIn("any other RRSP deposit", flags)

    def test_reconciled_figure_uses_dates_and_rejects_contradictions(self):
        base = {"as_of": "2026-04-30", "figure_basis": "reconciled", "room": 9000, "deposits_complete": True}
        out, _ = text(pc.rrsp({**base, "contributions": [{"date": "2026-04-10", "amount": 5000},
                                                         {"date": "2026-05-20", "amount": 2000}]}))
        self.assertIn("Available contribution room now = $9,000 - $2,000 = $7,000", out)
        with self.assertRaises(pc.InputError):
            pc.rrsp({**base, "contributions": [{"date": "2026-05-20", "amount": 2000, "reflected": True}]})

    def test_invalid_amounts_are_rejected_not_absorbed(self):
        for bad in (-5000, float("nan"), float("inf"), True, "5000"):
            with self.assertRaises(pc.InputError, msg=repr(bad)):
                pc.rrsp({**self.NOTICE, "contributions": [{"amount": bad, "reflected": False}]})
        with self.assertRaises(pc.InputError):
            pc.cover({"annual_spending_gap": float("nan"), "years": 10, "final_expenses": 1000})
        with self.assertRaises(pc.InputError):
            pc.cover({"annual_spending_gap": 1000, "years": -3, "final_expenses": 1000})
        with self.assertRaises(pc.InputError):
            pc.tfsa({"year": 2026, "birth_year": 1990, "history_complete": True,
                     "history": [{"year": 2020, "contributions": -1000}]})
        with self.assertRaises(pc.InputError):
            pc.tax({"year": 2026, "province": "AB", "people": {"X": {"net_income": float("inf")}}})
        r = subprocess.run([sys.executable, "-I", SCRIPT, "cover"], capture_output=True, text=True,
                           input='{"annual_spending_gap": NaN, "years": 10, "final_expenses": 1}')
        self.assertEqual(r.returncode, 2)
        self.assertNotIn("shortfall", r.stdout)

    def test_tfsa_withdrawn_growth_adds_room_above_sum_of_limits(self):
        # 2025: $7,000 in, grew to $18,000, all withdrawn. 2026 room = 0 + 18,000 + 7,000 = 25,000.
        out, flags = text(pc.tfsa({"year": 2026, "birth_year": 2007, "history_complete": True,
                                   "history": [{"year": 2025, "contributions": 7000, "withdrawals": 18000}]}))
        self.assertIn("Room now = $25,000 - 2026 contributions $0 = $25,000", out)
        self.assertEqual(flags, "")
        out, flags = text(pc.tfsa({"year": 2026, "birth_year": 2007, "room": 25000, "room_source": "CRA"}))
        self.assertIn("not an error by itself", out)

    def test_tfsa_later_year_entries_never_change_the_target_year(self):
        hist = [{"year": 2022, "contributions": 6000}, {"year": 2026, "contributions": 2000}]
        a, _ = text(pc.tfsa({"year": 2026, "birth_year": 2000, "history_complete": True, "history": hist}))
        b, _ = text(pc.tfsa({"year": 2026, "birth_year": 2000, "history_complete": True,
                             "history": hist + [{"year": 2027, "contributions": 7500, "withdrawals": 3000}]}))
        # 2018-2026 limits 5,500 + 4 x 6,000 + 6,500 + 3 x 7,000 = 57,000; less 6,000 = 51,000; less 2,000 = 49,000.
        self.assertIn("Room now = $51,000 - 2026 contributions $2,000 = $49,000", a)
        self.assertIn("Room now = $51,000 - 2026 contributions $2,000 = $49,000", b)

    def test_tfsa_same_year_withdrawal_waits_for_january(self):
        out, _ = text(pc.tfsa({"year": 2026, "birth_year": 2007, "history_complete": True,
                               "history": [{"year": 2025, "contributions": 7000},
                                           {"year": 2026, "contributions": 7000, "withdrawals": 9000}]}))
        self.assertIn("Room now = $7,000 - 2026 contributions $7,000 = $0", out)
        self.assertIn("return as room on January 1, 2027", out)

    def test_tfsa_cra_figure_does_not_override_dated_records(self):
        # Ledger: 2025 limit 7,000 - 7,000 + 2026 limit 7,000 = 7,000. CRA shows 14,000 (prior-year deposit not yet posted).
        _, flags = text(pc.tfsa({"year": 2026, "birth_year": 2007, "room": 14000, "room_source": "CRA My Account",
                                 "history_complete": True, "history": [{"year": 2025, "contributions": 7000}]}))
        self.assertIn("Plan with the lower figure, $7,000", flags)
        # A CRA figure for January 1, 2025 carried forward with complete records: 7,000 - 7,000 + 18,000 + 7,000.
        out, _ = text(pc.tfsa({"year": 2026, "birth_year": 2007, "room": 7000, "room_year": 2025,
                               "history_complete": True,
                               "history": [{"year": 2025, "contributions": 7000, "withdrawals": 18000}]}))
        self.assertIn("= $25,000 at January 1, 2026", out)

    def test_tfsa_unsupported_timelines_are_declined(self):
        cases = [
            {"nonresident_years": [2022], "history": []},                        # full year abroad
            {"history": [{"year": 2025, "contributions": 9000}]},                  # 2,000 excess in 2025
            {"history": [{"year": 2023, "contributions": 1000}]},                  # before turning 18
        ]
        for extra in cases:
            out, flags = text(pc.tfsa({"year": 2026, "birth_year": 2007, "history_complete": True, **extra}))
            self.assertNotIn("Room now", out, extra)
            self.assertNotIn("Ledger room", out if "excess" not in flags else "", extra)
            self.assertTrue("not calculated" in flags or "excess" in flags, extra)
        out, flags = text(pc.tfsa({"year": 2026, "birth_year": 2007,
                                   "history": [{"year": 2025, "contributions": 7000}]}))       # not marked complete
        self.assertNotIn("Room now", out)
        self.assertIn("not marked complete", flags)
        out, _ = text(pc.tfsa({"year": 2026, "birth_year": 2007, "history_complete": True,
                               "history": [{"year": 2025, "contributions": 7000, "direct_transfers": 7000}]}))
        self.assertIn("Room now = $7,000", out)                                 # transfer neither adds nor uses room

    def test_no_tax_saving_without_confirmed_credits(self):
        d = {"year": 2026, "province": "AB", "people": {"X": {"net_income": 20000}},
             "proposal_changes": {"X": {"net_income": -5000}}}
        out, _ = text(pc.tax(d))
        self.assertNotIn("$897", out)
        self.assertNotIn("Modelled household tax", out)
        self.assertIn("not computed", out)
        d["people"]["X"]["provincial_credits"] = [{"amount": 1000}]               # a partial list hides nothing
        out, flags = text(pc.tax(d))
        self.assertNotIn("Modelled household tax", out)
        self.assertIn("credits_complete", flags)
        # Confirmed credits (hypothetical Alberta amount 22,000): federal 0.14 x (20,000 - 16,452) = 496.72; AB nil.
        d["people"]["X"].update(credits_complete=True, provincial_credits=[{"amount": 22000}])
        out, _ = text(pc.tax(d))
        self.assertIn("change -$497 a year", out)
        self.assertIn("Not a fully costed saving", out)

    def test_unmodelled_provincial_adjustments_block_totals(self):
        d = {"year": 2026, "province": "ON", "people": {"X": {"net_income": 90000, "credits_complete": True,
             "provincial_credits": [{"amount": 12000}]}}, "proposal_changes": {"X": {"net_income": -5000}}}
        out, flags = text(pc.tax(d))
        self.assertNotIn("Modelled household tax", out)
        self.assertIn("Ontario surtax and Ontario Health Premium in each scenario", flags)
        d["people"]["X"]["adjustments"] = {"baseline": 700, "proposal": 600}
        (b, *_), (p, *_) = run_tax(d)
        self.assertAlmostEqual(b["X"]["total"] - p["X"]["total"], b["X"]["fed"] + b["X"]["prov"] - p["X"]["fed"] - p["X"]["prov"] + 100, places=6)

    def test_oas_recovery_deducted_once_and_in_the_balance(self):
        # Net income before the recovery 105,323: recovery 0.15 x 10,000 = 1,500; net and taxable income 103,823.
        # Federal: 58,523 x 14% + 45,300 x 20.5% - 14% x 16,452 = 15,176.44.
        d = {"year": 2026, "province": "SK", "people": {"X": {"net_income": 105323, "oas_received": 9000,
             "credits_complete": True, "provincial_credits": [{"amount": 20000}],
             "withheld": 20000, "refundable_credits": 0, "cpp_ei_due": 0}}}
        (rows, total, afni, _, _), _ = run_tax(d)
        r = rows["X"]
        self.assertAlmostEqual(r["oas_recovery"], 1500.0, places=2)
        self.assertAlmostEqual(r["taxable"], 103823.0, places=2)
        self.assertAlmostEqual(afni, 103823.0, places=2)
        self.assertAlmostEqual(r["fed"], 15176.44, places=2)
        self.assertAlmostEqual(total, r["fed"] + r["prov"] + 1500.0, places=6)
        out, _ = text(pc.tax(d))
        bal = r["fed"] + r["prov"] + 1500.0 - 20000
        self.assertIn(f"+ OAS recovery $1,500 + CPP/EI due $0 - refundable credits $0 - withheld or paid $20,000 = "
                      f"balance owing {pc.money(bal)}", out)

    def test_no_refund_when_return_components_unknown_even_with_withholding(self):
        base = {"net_income": 60000, "withheld": 12000, "provincial_credits": [{"amount": 20000}]}
        out, flags = text(pc.tax({"year": 2026, "province": "SK", "people": {"X": dict(base)}}))
        self.assertNotIn("refund $", out)
        self.assertNotIn("balance owing $", out)
        self.assertIn("although tax withheld was entered", flags)
        out, flags = text(pc.tax({"year": 2026, "province": "SK",
                                  "people": {"X": {**base, "credits_complete": True, "refundable_credits": 0}}}))
        self.assertNotIn("balance owing $", out + flags)
        self.assertIn("CPP/EI still due", flags)


class CashTiming(unittest.TestCase):
    """Chronology: the balance on each date decides, not the end-of-period total. Amounts are
    fictional and unrelated to the personas and to the example in plan_checks.py."""

    WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday")

    def base(self, **over):
        d = {"as_of": "2026-08-10", "through": "2026-08-24", "cash": 210, "cash_reconciled": True,
             "no_other_payments_through": "2026-08-24",
             "items": [{"label": "car insurance", "kind": "debit", "amount": 185, "when": "2026-08-12"},
                       {"label": "rent", "kind": "essential", "amount": 1340, "when": "2026-08-14"},
                       {"label": "pay", "kind": "deposit", "amount": 1610, "when": "2026-08-21", "confirmed": True},
                       {"label": "groceries", "kind": "essential", "amount": 120, "when": "2026-08-22"}]}
        d.update(over)
        return d

    def assertNotReassuring(self, out):
        for word in ("Confirmed", "covered", "afford"):
            self.assertNotIn(word, out)

    def test_positive_end_total_with_an_earlier_shortfall(self):
        # 210 - 185 = 25; 25 - 1,340 = -1,315; -1,315 + 1,610 = 295; 295 - 120 = 175.
        out, flags = text(pc.cash(self.base()))
        self.assertIn("2026-08-14   rent (essential) -$1,340, balance -$1,315", out)
        self.assertIn("First date money is needed: 2026-08-12 (car insurance, $185)", out)
        self.assertIn("Short: $1,315 is missing on 2026-08-14 (rent), even though the balance at the end is $175", out)
        self.assertIn("end-of-period total is positive but an earlier date is short", flags)
        self.assertNotReassuring(out)

    def test_first_short_date_is_not_the_lowest_point(self):
        d = self.base(cash=1300)
        d["items"] = [{"label": "rent", "kind": "essential", "amount": 1340, "when": "2026-08-14"},
                      {"label": "loan", "kind": "debit", "amount": 260, "when": "2026-08-18"},
                      {"label": "pay", "kind": "deposit", "amount": 1610, "when": "2026-08-21", "confirmed": True}]
        out, _ = text(pc.cash(d))  # -40 on Aug 14, -300 on Aug 18, 1,310 at the end
        self.assertIn("Short: $40 is missing on 2026-08-14 (rent), even though the balance at the end is $1,310. "
                      "Lowest running balance -$300 on 2026-08-18 (loan).", out)

    def test_missing_debit_timing_gives_only_a_conditional_subtotal(self):
        d = self.base(cash=1500)
        d["items"].append({"label": "phone", "kind": "debit", "amount": 70, "when": None})
        out, flags = text(pc.cash(d))
        self.assertIn("Conditional subtotal, not a confirmed result", out)
        self.assertIn("phone (debit): date unknown", out)
        self.assertIn("(car insurance, $185) (earliest dated item; some dates are unknown)", out)
        self.assertIn("balance at 2026-08-24 $1,465", out)  # 1,500 - 185 - 1,340 + 1,610 - 120; phone left out
        self.assertIn("Do not say an amount is covered or affordable", flags)
        self.assertNotReassuring(out)

    def test_unknown_amount_is_not_zero(self):
        d = self.base(cash=1500)
        d["items"].append({"label": "gym", "kind": "debit", "amount": None, "when": "2026-08-15"})
        out, _ = text(pc.cash(d))
        self.assertIn("gym (debit): amount unknown", out)
        self.assertNotIn("gym (debit) -$0", out)
        self.assertNotReassuring(out)

    def test_unreconciled_balance_gives_only_a_conditional_subtotal(self):
        out, _ = text(pc.cash(self.base(cash=1500, cash_reconciled=False)))
        self.assertIn("NOT yet checked against pending or held items", out)
        self.assertIn("Leaves out: pending or held items not yet checked against the cash figure.", out)
        self.assertNotReassuring(out)

    def test_unanswered_question_about_other_payments_is_unknown(self):
        out, _ = text(pc.cash(self.base(cash=1500, no_other_payments_through=None)))
        self.assertIn("any other payments: the person has not said there are none", out)
        self.assertNotReassuring(out)

    def test_figures_for_a_shorter_period_do_not_reach_the_end_date(self):
        out, _ = text(pc.cash(self.base(cash=1500, no_other_payments_through="2026-08-17")))
        self.assertIn("other payments after 2026-08-17: none confirmed only up to then", out)
        self.assertNotReassuring(out)

    def test_unknown_cash_shows_no_balance(self):
        out, _ = text(pc.cash(self.base(cash=None)))
        self.assertIn("Accessible cash now: unknown", out)
        self.assertNotIn("balance $", out)
        self.assertNotIn("balance -$", out)
        self.assertIn("the balance cannot be worked out", out)
        self.assertNotReassuring(out)

    def test_unconfirmed_deposit_stays_outside_the_balance(self):
        d = self.base(cash=300)
        d["items"][2]["confirmed"] = False
        out, _ = text(pc.cash(d))
        self.assertIn("unconfirmed deposit pay $1,610 on 2026-08-21", out)
        self.assertIn("balance at 2026-08-24 -$1,345", out)  # 300 - 185 - 1,340 - 120
        self.assertIn("Even on the known figures, money runs short on 2026-08-14 (rent)", out)
        self.assertIn("lowest running balance -$1,345 on 2026-08-22 (groceries)", out)
        self.assertNotReassuring(out)

    def test_confirmed_positive_result_with_day_relative_timing(self):
        # 640 + 900 = 1,540; - 1,100 = 440; - 45 = 395. No weekday is named or needed.
        d = {"through": 14, "cash": 640, "cash_reconciled": True, "no_other_payments_through": 14,
             "items": [{"label": "transit", "kind": "debit", "amount": 45, "when": 8},
                       {"label": "rent", "kind": "essential", "amount": 1100, "when": 5},
                       {"label": "pay", "kind": "deposit", "amount": 900, "when": 3, "confirmed": True},
                       {"label": "bonus", "kind": "deposit", "amount": 300, "when": 20, "confirmed": True}]}
        out, flags = text(pc.cash(d))
        self.assertIn("First date money is needed: day 5 (rent, $1,100)", out)
        self.assertIn("Confirmed for the period: each listed amount is paid in date order through day 14. "
                      "Lowest running balance $395 on day 8 (transit); balance at the end $395.", out)
        self.assertIn("After the period, not counted: bonus $300 on day 20.", out)
        self.assertEqual(flags, "")
        for w in self.WEEKDAYS:
            self.assertNotIn(w, out)

    def test_same_day_payment_counts_before_deposit(self):
        d = self.base(cash=50)
        d["items"] = [{"label": "hydro", "kind": "debit", "amount": 90, "when": "2026-08-13"},
                      {"label": "pay", "kind": "deposit", "amount": 400, "when": "2026-08-13", "confirmed": True}]
        out, _ = text(pc.cash(d))
        self.assertIn("Short: $40 is missing on 2026-08-13 (hydro)", out)
        self.assertIn("Same-day deposit and payment on 2026-08-13", out)

    def test_bad_inputs_fail_closed(self):
        for bad in (self.base(through=None), self.base(as_of=None),
                    self.base(through="2026-02-30"), self.base(through="2026-08-01"),
                    self.base(items=[{"label": "x", "kind": "loan", "amount": 5, "when": 1}]),
                    self.base(cash=-5)):
            with self.assertRaises(pc.InputError):
                pc.cash(bad)
        self.assertEqual(pc.date_number("2026-03-01", "d") - pc.date_number("2026-02-28", "d"), 1)
        self.assertEqual(pc.date_number("2028-03-01", "d") - pc.date_number("2028-02-28", "d"), 2)
        self.assertEqual(pc.date_number("2027-01-01", "d") - pc.date_number("2026-12-31", "d"), 1)


class ValidationCases(unittest.TestCase):
    """test-scenarios/working-checks-cases.md: every JSON block and its expect lines."""

    def test_documented_cases(self):
        import re
        doc = read(os.path.join(ROOT, "test-scenarios", "working-checks-cases.md"))
        blocks = re.findall(r"```json plan_checks (\w+)\n(.*?)```\n(.*?)(?=\n## |\Z)", doc, re.S)
        self.assertGreaterEqual(len(blocks), 8)
        for cmd, body, tail in blocks:
            lines, flags = pc.COMMANDS[cmd](json.loads(body))
            out = "\n".join(lines + flags)
            expects = re.findall(r"^- expect: `(.*)`$", tail, re.M)
            absent = re.findall(r"^- expect-absent: `(.*)`$", tail, re.M)
            self.assertTrue(expects or absent, body[:60])
            for e in expects:
                self.assertIn(e, out, f"{cmd} case missing: {e}")
            for e in absent:
                self.assertNotIn(e, out, f"{cmd} case should not show: {e}")


class Portability(unittest.TestCase):
    def test_standard_library_only_and_no_network(self):
        tree = ast.parse(read(SCRIPT))
        mods = {a.name.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
        mods |= {n.module.split(".")[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
        self.assertLessEqual(mods, {"__future__", "json", "math", "os", "re", "sys"})
        src = read(SCRIPT)
        for word in ("socket", "urllib", "http.client", "requests", "open(argv[2], \"w"):
            self.assertNotIn(word, src)

    def test_cli_reads_stdin_and_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            before = set(os.listdir(os.path.dirname(SCRIPT)))
            for cmd in ("rrsp", "tfsa", "tax", "cover", "cash"):
                ex = subprocess.run([sys.executable, "-I", SCRIPT, "example", cmd], cwd=tmp,
                                    capture_output=True, text=True, check=True).stdout
                r = subprocess.run([sys.executable, "-I", SCRIPT, cmd], input=ex, cwd=tmp,
                                   capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, r.stderr)
                self.assertTrue(r.stdout.strip())
            self.assertEqual(os.listdir(tmp), [])
            self.assertEqual(set(os.listdir(os.path.dirname(SCRIPT))), before)
            bad = subprocess.run([sys.executable, "-I", SCRIPT, "rrsp"], input="{}", cwd=tmp,
                                 capture_output=True, text=True)
            self.assertEqual(bad.returncode, 2)
            self.assertIn("Input problem", bad.stderr)
            help_ = subprocess.run([sys.executable, "-I", SCRIPT, "--help"], cwd=tmp, capture_output=True, text=True)
            self.assertEqual(help_.returncode, 0)
            self.assertIn("references/working-checks.md", help_.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=1)
