"""Red/Blue security regression tests for karma-defense-lab."""
from __future__ import annotations

import copy
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

LAB_DIR = Path(__file__).resolve().parent
FUTURE_DIR = LAB_DIR / "future"
if str(LAB_DIR) not in sys.path:
    sys.path.insert(0, str(LAB_DIR))
if str(FUTURE_DIR) not in sys.path:
    sys.path.insert(0, str(FUTURE_DIR))

import karma_defense_lab as kdl
import skycastle_chorus as chorus
import future_karma as fk


class RedBlueKarmaDefenseLabRegressions(unittest.TestCase):
    def test_kdl1_deep_nesting_plan_and_verify_no_traceback(self) -> None:
        deep = (b"[" * 1024) + (b"]" * 1024)
        p_plan = subprocess.run(
            [sys.executable, "-I", "-B", str(FUTURE_DIR / "future_karma.py"), "plan"],
            input=deep,
            capture_output=True,
            check=False,
        )
        self.assertEqual(p_plan.returncode, 2)
        self.assertEqual(p_plan.stderr, b"future-karma: invalid-input\n")

        p_verify = subprocess.run(
            [sys.executable, "-I", "-B", str(FUTURE_DIR / "future_karma.py"), "verify"],
            input=deep,
            capture_output=True,
            check=False,
        )
        self.assertEqual(p_verify.returncode, 1)
        self.assertEqual(p_verify.stdout, b"false\n")
        self.assertEqual(p_verify.stderr, b"")

    def test_kdl2_strict_policy_types_canonical_nan_and_total_verify(self) -> None:
        pol = json.loads((FUTURE_DIR / "policy.json").read_text("utf-8"))
        pol_bad = copy.deepcopy(pol)
        pol_bad["limits"]["max_attempts"] = True
        pol_bad["effects"]["network_calls"] = False
        with self.assertRaises(fk.InvalidBundle):
            fk.validate_policy(pol_bad)

        with self.assertRaises(ValueError):
            fk._canonical({"x": float("nan")})

        bundle = fk.load_bundle()
        corpus = json.loads((FUTURE_DIR / "examples/adversarial-corpus.json").read_text("utf-8"))
        ev = corpus["cases"][0]["event"]
        self.assertFalse(fk.verify_receipt(ev, {"bad": object()}, bundle))

        with self.assertRaises(fk.InvalidBundle):
            fk._safe_read_regular(FUTURE_DIR, "examples/./adversarial-corpus.json", expected_digest=None)

    def test_kdl3_no_ancestor_symlink_hardlink_and_int_note_hz(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            td_path = Path(td)
            real_dir = td_path / "real"
            real_dir.mkdir()
            target = real_dir / "file.json"
            target.write_bytes(b"{}")
            sym_dir = td_path / "sym"
            sym_dir.symlink_to(real_dir)
            with self.assertRaises(kdl.LabInputError):
                kdl.read_regular_bytes(sym_dir / "file.json", limit=1024, label="test")
            hl = td_path / "hl.json"
            os.link(target, hl)
            with self.assertRaises(kdl.LabInputError):
                kdl.read_regular_bytes(hl, limit=1024, label="test")

        cat = json.loads((LAB_DIR / "skycastle-chorus.json").read_text("utf-8"))
        cat_float = copy.deepcopy(cat)
        cat_float["mappings"][0]["note_hz"] = float(cat_float["mappings"][0]["note_hz"])
        with self.assertRaises(chorus.ChorusError):
            chorus.validate_catalog(cat_float)

    def test_kdl4_zwsp_controls_rules_categories_and_nan_rehearse(self) -> None:
        for bad in ["sk\u200b_live", "x\u061cy", "a\u007fb", "a\u2028b"]:
            with self.assertRaises(kdl.LabInputError):
                kdl._validate_safe_tree({"note": bad}, label="test")

        rules = json.loads((LAB_DIR / "rules.json").read_text("utf-8"))
        bad_rules = copy.deepcopy(rules)
        bad_rules["rules"][0]["method"] = "DELETE"
        with self.assertRaises(kdl.LabInputError):
            kdl.validate_rules(bad_rules)

        contract = kdl.load_contract("traditional-nine")
        with self.assertRaises(kdl.LabInputError):
            kdl.rehearse_value(contract, {"x": float("nan")})


if __name__ == "__main__":
    unittest.main()
