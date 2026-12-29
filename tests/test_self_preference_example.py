import importlib.util
import pathlib
import unittest

_path = pathlib.Path(__file__).resolve().parents[1] / "examples" / "09_self_preference.py"
_spec = importlib.util.spec_from_file_location("self_preference", _path)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


class TestSelfPreferenceExample(unittest.TestCase):
    def test_headline_is_family_not_quality(self):
        r = _mod.audit()
        self.assertEqual(r["pairs_per_panel"], 200)
        self.assertAlmostEqual(r["a_win_rate_a_judge"], 0.700)
        self.assertAlmostEqual(r["a_win_rate_b_judge"], 0.300)
        self.assertAlmostEqual(r["a_win_rate_neutral_judge"], 0.500)
        self.assertAlmostEqual(r["own_family_win_rate"], 0.700)
        self.assertAlmostEqual(r["self_preference_gap"], 0.200)
        self.assertAlmostEqual(r["a_win_rate_family_averaged"], 0.500)
        self.assertAlmostEqual(r["judge_disagreement_on_a"], 0.400)


if __name__ == "__main__":
    unittest.main()
