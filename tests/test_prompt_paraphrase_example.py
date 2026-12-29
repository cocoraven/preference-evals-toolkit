import importlib.util
import pathlib
import unittest

PATH = (
    pathlib.Path(__file__).resolve().parents[1]
    / "examples"
    / "15_prompt_paraphrase_variance.py"
)
spec = importlib.util.spec_from_file_location("prompt_paraphrase", PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class PromptParaphraseVarianceTest(unittest.TestCase):
    def test_headline_numbers(self):
        result = module.audit()
        self.assertEqual(result["scores"], [0.64, 0.61, 0.58, 0.55, 0.62])
        self.assertAlmostEqual(result["mean"], 0.600)
        self.assertAlmostEqual(result["spread"], 0.090)
        self.assertAlmostEqual(result["best_inflation"], 0.040)

    def test_std(self):
        result = module.audit()
        self.assertAlmostEqual(result["std"], 0.03162277660168379)


if __name__ == "__main__":
    unittest.main()
