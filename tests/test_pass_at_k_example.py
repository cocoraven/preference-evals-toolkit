import importlib.util
import pathlib
import unittest

PATH = (
    pathlib.Path(__file__).resolve().parents[1]
    / "examples"
    / "17_pass_at_k_inflation.py"
)
spec = importlib.util.spec_from_file_location("pass_at_k_inflation", PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class PassAtKTest(unittest.TestCase):
    def test_headline_numbers(self):
        result = module.audit()
        self.assertEqual(result["total_samples"], 800)
        self.assertEqual(result["correct_samples"], 400)
        self.assertAlmostEqual(result["pass_at_1"], 0.500)
        self.assertAlmostEqual(result["pass_at_8"], 0.800)

    def test_inflation(self):
        result = module.audit()
        self.assertEqual(result["solved_at_least_once"], 80)
        self.assertAlmostEqual(result["inflation"], 0.300)


if __name__ == "__main__":
    unittest.main()
