from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest

from aletheia.families import check_family_result
from aletheia.ids import mint_id, validate_id
from aletheia.records import load_record, new_question, validate_record, write_record


class IdentifierTests(unittest.TestCase):
    def test_ids_are_random_six_hex_and_validate(self) -> None:
        value = mint_id("RQ", "graph coloring")
        self.assertTrue(validate_id(value, "RQ"))
        self.assertFalse(validate_id(value, "EXP"))
        self.assertRegex(value, r"^RQ-GRAPH-COLORING-[0-9a-f]{6}$")

    def test_invalid_ids_fail_closed(self) -> None:
        self.assertFalse(validate_id("RQ-ALGEBRA-001"))
        self.assertFalse(validate_id("RQ-ALGEBRA-zzzzzz"))


class RecordTests(unittest.TestCase):
    def test_question_has_explicit_distribution_and_scope(self) -> None:
        record = new_question(
            title="Does the heuristic scale?",
            statement="Does the heuristic avoid the baseline on structured graphs?",
            domain="algorithms",
            problem_type="empirical-algorithm",
            scaling_parameter="vertices",
            distributions=["structured"],
        )
        self.assertEqual(validate_record(record), [])
        self.assertEqual(record["distributions"], ["structured"])
        self.assertEqual(record["status"], "open")

    def test_invalid_question_is_rejected(self) -> None:
        record = new_question(
            title="A question",
            domain="number-theory",
            problem_type="conjecture",
            scaling_parameter="bits",
        )
        record["distributions"] = []
        self.assertTrue(any("distributions" in error for error in validate_record(record)))

    def test_write_is_append_only(self) -> None:
        record = new_question(
            title="A question",
            domain="combinatorics",
            problem_type="counterexample-search",
            scaling_parameter="n",
        )
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "question.json"
            write_record(record, target)
            self.assertEqual(load_record(target), record)
            with self.assertRaises(FileExistsError):
                write_record(record, target)


class FamilyTests(unittest.TestCase):
    def test_family_verifier_must_pass(self) -> None:
        check_family_result({"valid": True, "reason": "certificate checked"})
        with self.assertRaises(ValueError):
            check_family_result({"valid": False, "reason": "counterexample"})


class SchemaTests(unittest.TestCase):
    def test_all_public_schemas_are_valid_json(self) -> None:
        root = Path(__file__).parents[1]
        schema_paths = sorted((root / "schemas").glob("*.schema.json"))
        self.assertGreaterEqual(len(schema_paths), 8)
        for path in schema_paths:
            with self.subTest(path=path.name):
                value = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(value["type"], "object")
                self.assertIn("required", value)

    def test_problem_catalog_is_broad_and_non_claiming(self) -> None:
        root = Path(__file__).parents[1]
        catalog = json.loads((root / "families" / "catalog.json").read_text(encoding="utf-8"))
        entries = catalog["entries"]
        ids = [entry["id"] for entry in entries]
        self.assertGreaterEqual(len(entries), 40)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(catalog["coverage"], "representative-not-exhaustive")
        self.assertIn("does not claim", catalog["claim_boundary"])


if __name__ == "__main__":
    unittest.main()
