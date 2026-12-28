from preference_evals.drift import population_stability_index, win_rate_shift

print(win_rate_shift([0, 1, 0, 1], [1, 1, 0, 1]))
print('psi', population_stability_index([0.5, 0.5], [0.7, 0.3]))
