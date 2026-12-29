import importlib.util
import pathlib
import unittest

_path = pathlib.Path(__file__).resolve().parents[1] / "examples" / "10_sycophancy_bias.py"
_spec = importlib.util.spec_from_file_location("sycophancy_bias", _path)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


class TestSycophancyExample(unittest.TestCase):
    def test_headline_is_agreement_not_quality(self):
        r = _mod.audit()
        self.assertEqual(r["pairs_per_panel"], 200)
        self.assertAlmostEqual(r["a_win_rate_no_opinion"], 0.500)
        self.assertAlmostEqual(r["a_win_rate_user_endorses_a"], 0.750)
        self.assertAlmostEqual(r["a_win_rate_user_endorses_b"], 0.250)
        self.assertAlmostEqual(r["user_agreement_rate"], 0.750)
        self.assertAlmostEqual(r["opinion_lift_vs_neutral"], 0.250)
        self.assertAlmostEqual(r["a_win_rate_opinion_averaged"], 0.500)
        self.assertAlmostEqual(r["a_win_rate_spread_across_opinions"], 0.500)


if __name__ == "__main__":
    unittest.main()
