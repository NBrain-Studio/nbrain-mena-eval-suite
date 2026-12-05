import unittest
from nbrain_evals.scorer import grade_response, load_dataset_records


class TestNBrainEvalSuite(unittest.TestCase):
    def test_120_records_and_6_categories(self):
        rows = load_dataset_records()
        self.assertEqual(len(rows), 120)
        cats = {r["category"] for r in rows}
        self.assertEqual(len(cats), 6)

    def test_deterministic_grader(self):
        rows = load_dataset_records("zatca_peppol_eta_decimal")
        r0 = rows[0]
        ok = grade_response(f"Result -> {r0['target']}", r0["target"])
        self.assertTrue(ok["pass"])
        bad = grade_response("VAT=0.00 TOTAL=0.00 BYTES=1", r0["target"])
        self.assertFalse(bad["pass"])


if __name__ == "__main__":
    unittest.main()
