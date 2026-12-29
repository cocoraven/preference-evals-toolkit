import importlib.util
import pathlib
import unittest

PATH = (
    pathlib.Path(__file__).resolve().parents[1]
    / "examples"
    / "18_majority_class_baseline.py"
)
spec = importlib.util.spec_from_file_location("majority_class_baseline", PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class MajorityClassTest(unittest.TestCase):
    def test_headline_numbers(self):
        result = module.audit()
        self.assertEqual(result["total"], 200)
        self.assertAlmostEqual(result["positive_rate"], 0.100)
        self.assertAlmostEqual(result["accuracy"], 0.900)
        self.assertAlmostEqual(result["positive_recall"], 0.000)

    def test_balanced_accuracy(self):
        result = module.audit()
        self.assertAlmostEqual(result["negative_recall"], 1.000)
        self.assertAlmostEqual(result["balanced_accuracy"], 0.500)
        self.assertAlmostEqual(result["accuracy_minus_balanced"], 0.400)


if __name__ == "__main__":
    unittest.main()
