import importlib.util
import pathlib
import unittest

_path = (
    pathlib.Path(__file__).resolve().parents[1]
    / "examples"
    / "11_judge_bias_scorecard.py"
)
_spec = importlib.util.spec_from_file_location("judge_bias_scorecard", _path)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


class TestJudgeBiasScorecard(unittest.TestCase):
    def test_every_control_recovers_the_coin_flip(self):
        s = _mod.scorecard()
        self.assertEqual(
            [r["bias"] for r in s["rows"]],
            ["position", "verbosity", "self-preference", "sycophancy"],
        )
        for row in s["rows"]:
            self.assertAlmostEqual(row["controlled"], 0.500)
            self.assertGreater(row["naive_headline"], 0.500)
        self.assertAlmostEqual(s["mean_naive_headline"], 0.700)
        self.assertAlmostEqual(s["mean_controlled"], 0.500)
        self.assertAlmostEqual(s["max_headline_inflation"], 0.250)


if __name__ == "__main__":
    unittest.main()
