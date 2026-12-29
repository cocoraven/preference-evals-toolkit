import importlib.util
import pathlib
import unittest

EXAMPLE = (
    pathlib.Path(__file__).resolve().parents[1]
    / "examples"
    / "14_winners_curse_checkpoint.py"
)
spec = importlib.util.spec_from_file_location("winners_curse", EXAMPLE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestWinnersCurseCheckpoint(unittest.TestCase):
    def test_headline_numbers(self):
        observed = [52, 55, 57, 58, 59, 60, 61, 62, 65, 71]
        result = module.audit(observed_correct=observed, items=100, holdout_correct=59)
        self.assertEqual(result["checkpoints"], 10)
        self.assertAlmostEqual(result["mean_score"], 0.600)
        self.assertAlmostEqual(result["best_score"], 0.710)
        self.assertAlmostEqual(result["selection_inflation"], 0.110)
        self.assertAlmostEqual(result["holdout_score"], 0.590)
        self.assertAlmostEqual(result["regression_from_headline"], -0.120)

    def test_identical_scores_no_inflation(self):
        result = module.audit(observed_correct=[60] * 10, items=100, holdout_correct=60)
        self.assertAlmostEqual(result["selection_inflation"], 0.0)
        self.assertAlmostEqual(result["regression_from_headline"], 0.0)


if __name__ == "__main__":
    unittest.main()
