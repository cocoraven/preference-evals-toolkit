import importlib.util
import pathlib
import unittest

EXAMPLE = (
    pathlib.Path(__file__).resolve().parents[1]
    / "examples"
    / "13_invalid_extraction_denominator.py"
)
spec = importlib.util.spec_from_file_location("invalid_extraction", EXAMPLE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestInvalidExtractionDenominator(unittest.TestCase):
    def test_headline_numbers(self):
        result = module.audit(correct=120, wrong=40, invalid=40)
        self.assertEqual(result["total"], 200)
        self.assertEqual(result["extracted"], 160)
        self.assertAlmostEqual(result["invalid_rate"], 0.200)
        self.assertAlmostEqual(result["accuracy_dropping_invalid"], 0.750)
        self.assertAlmostEqual(result["accuracy_all_responses"], 0.600)
        self.assertAlmostEqual(result["inflation"], 0.150)

    def test_no_invalid_no_inflation(self):
        result = module.audit(correct=80, wrong=20, invalid=0)
        self.assertAlmostEqual(result["inflation"], 0.0)


if __name__ == "__main__":
    unittest.main()
