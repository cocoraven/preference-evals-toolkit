import importlib.util
import pathlib
import unittest

EXAMPLE = (
    pathlib.Path(__file__).resolve().parents[1]
    / "examples"
    / "12_sticky_state_audit.py"
)


def load_example():
    spec = importlib.util.spec_from_file_location("sticky_state", EXAMPLE)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class StickyStateExampleTest(unittest.TestCase):
    def test_buggy_wrapper_keeps_poisoned_state(self):
        module = load_example()
        flag, tokenizer = module.audit(module.BuggyWrapper)
        self.assertTrue(flag)
        self.assertEqual(tokenizer, "proc")

    def test_fixed_wrapper_rolls_back(self):
        module = load_example()
        flag, tokenizer = module.audit(module.FixedWrapper)
        self.assertFalse(flag)
        self.assertEqual(tokenizer, "tok")


if __name__ == "__main__":
    unittest.main()
