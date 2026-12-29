import importlib.util
import pathlib
import unittest

_path = pathlib.Path(__file__).resolve().parents[1] / "examples" / "08_verbosity_bias.py"
_spec = importlib.util.spec_from_file_location("verbosity_bias", _path)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


class TestVerbosityBiasExample(unittest.TestCase):
    def test_headline_is_length_not_quality(self):
        r = _mod.audit()
        self.assertEqual(r["pairs"], 200)
        self.assertAlmostEqual(r["a_win_rate_raw"], 0.650)
        self.assertAlmostEqual(r["longer_answer_win_rate"], 0.750)
        self.assertAlmostEqual(r["a_win_rate_when_longer"], 0.750)
        self.assertAlmostEqual(r["a_win_rate_when_shorter"], 0.250)
        self.assertAlmostEqual(r["a_win_rate_length_controlled"], 0.500)
        self.assertAlmostEqual(r["mean_length_gap_tokens"], 120.0)
        self.assertAlmostEqual(r["a_longer_share"], 0.800)


if __name__ == "__main__":
    unittest.main()
