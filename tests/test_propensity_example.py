import unittest

from preference_evals import effective_sample_size, self_normalised_ipw


def build_logged():
    outcomes, propensities = [], []
    for rows, wins, propensity in [(900, 450, 0.9), (100, 90, 0.1)]:
        outcomes += [1] * wins + [0] * (rows - wins)
        propensities += [propensity] * rows
    return outcomes, propensities


class PropensityExampleTest(unittest.TestCase):
    def test_snipw_recovers_uniform_truth_naive_does_not(self):
        outcomes, propensities = build_logged()
        self.assertAlmostEqual(sum(outcomes) / len(outcomes), 0.54, places=9)
        self.assertAlmostEqual(
            self_normalised_ipw(outcomes, propensities), 0.70, places=9
        )

    def test_effective_sample_size_is_360_of_1000(self):
        _, propensities = build_logged()
        self.assertAlmostEqual(effective_sample_size(propensities), 360.0, places=6)


if __name__ == "__main__":
    unittest.main()
