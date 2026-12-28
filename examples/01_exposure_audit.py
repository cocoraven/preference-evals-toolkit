from preference_evals.exposure import coverage, exposure_counts, position_bias

pairs = [('model_a', 'model_b'), ('model_a', 'model_c'), ('model_b', 'model_c')]
print(exposure_counts(pairs))
print(coverage(pairs, ['model_a', 'model_b', 'model_c', 'model_d']))
print(position_bias([{'winner_position': 'A'}, {'winner_position': 'A'}, {'winner_position': 'B'}]))
