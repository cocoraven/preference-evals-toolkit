import importlib.util
import pathlib
import unittest

_path = pathlib.Path(__file__).resolve().parents[1] / "examples" / "07_position_swap.py"
_spec = importlib.util.spec_from_file_location("position_swap", _path)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)


class TestPositionSwapExample(unittest.TestCase):
    def test_headline_hides_position_bias(self):
        r = _mod.audit()
        self.assertEqual(r["pairs"], 100)
        self.assertEqual(r["verdicts"], 200)
        self.assertAlmostEqual(r["consistent_share"], 0.200)
        self.assertAlmostEqual(r["flip_share"], 0.800)
        self.assertAlmostEqual(r["first_slot_win_rate"], 0.700)
        self.assertAlmostEqual(r["a_win_rate_swap_averaged"], 0.500)
        self.assertAlmostEqual(r["a_win_rate_single_order"], 0.700)


if __name__ == "__main__":
    unittest.main()
