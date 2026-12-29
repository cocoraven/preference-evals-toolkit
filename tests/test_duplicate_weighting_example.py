import importlib.util
import pathlib
import unittest

PATH = (
    pathlib.Path(__file__).resolve().parents[1]
    / "examples"
    / "16_duplicate_weighting.py"
)
spec = importlib.util.spec_from_file_location("duplicate_weighting", PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class DuplicateWeightingTest(unittest.TestCase):
    def test_headline_numbers(self):
        result = module.audit()
        self.assertEqual(result["total_rows"], 200)
        self.assertEqual(result["unique_items"], 100)
        self.assertAlmostEqual(result["row_accuracy"], 0.750)
        self.assertAlmostEqual(result["unique_accuracy"], 0.600)

    def test_inflation_and_shares(self):
        result = module.audit()
        self.assertEqual(result["extra_duplicate_rows"], 100)
        self.assertAlmostEqual(result["easy_row_share"], 0.750)
        self.assertAlmostEqual(result["easy_unique_share"], 0.500)
        self.assertAlmostEqual(result["inflation"], 0.150)


if __name__ == "__main__":
    unittest.main()
