from preference_evals.propensity import effective_sample_size, ipw_estimate, self_normalised_ipw

outcomes = [1, 0, 1, 1]
propensities = [0.5, 0.25, 0.8, 0.4]
print('ipw', ipw_estimate(outcomes, propensities))
print('snipw', self_normalised_ipw(outcomes, propensities))
print('ess', effective_sample_size(propensities))
