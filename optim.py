from qrng.runner import run_qrng
from cost_fun_for_be_normal import run_multiple_and_show_distribution
import math
from collections import Counter
import argparse
import random
import time
#################################################################
import matplotlib.pyplot as plt


def optimize_run_multiple_and_show_distribution(runs,
                                                    outcomes=2,
                                                     shots_min=10, shots_max=1000,
                                                     qubits_min=1, qubits_max=12,
                                                     iterations=50, seed=None):
        """
        Simple random-search optimizer for run_multiple_and_show_distribution.
        - runs: how many times run_multiple_and_show_distribution should execute per evaluation
        - shots_min/max, qubits_min/max, outcomes_min/max: integer search bounds
        - iterations: number of random trials
        - seed: optional RNG seed for reproducibility

        Returns best (cost, params) found.
        """
        if seed is not None:
            random.seed(seed)

        best = (math.inf, None)  # (cost, params)
        start = time.time()

        for i in range(iterations):
            qubits = random.randint(qubits_min, qubits_max)
            shots = random.randint(shots_min, shots_max)

            try:
                cost = run_multiple_and_show_distribution(runs, outcomes, shots=shots, number_of_qubits=qubits)
            except Exception as e:
                # if a configuration is invalid for the underlying function, skip it
                print(f"Trial {i+1}/{iterations}: invalid config q={qubits}, s={shots} -> {e}")
                continue

            if cost < best[0]:
                best = (cost, qubits, shots)
                print(f"New best (iter {i+1}): cost={cost} params={best[1]}")

        elapsed = time.time() - start
        print(f"Optimization finished in {elapsed:.1f}s. Best: cost={best[0]} best_qubits={best[1]} best_shots = {best[2]}")
        return best
    
    
    # Hook into CLI: optional --optimize flag and search bounds
# best_cost, best_qubits,best_shots = optimize_run_multiple_and_show_distribution(runs=10,shots_min=100,shots_max=1000,
#                                                                          qubits_min=4,qubits_max=2*4,
#                                                                          iterations= 50,seed= None)



