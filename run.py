from qrng.runner import run_qrng
from cost_fun_for_be_normal import run_multiple_and_show_distribution
from optim import optimize_run_multiple_and_show_distribution
import math
from collections import Counter
import argparse
import random
import time
#################################################################
import matplotlib.pyplot as plt

outcomes=8
    # Hook into CLI: optional --optimize flag and search bounds
best_cost, best_qubits,best_shots = (optimize_run_multiple_and_show_distribution
                                     (runs=10,outcomes=outcomes,
                                      shots_min=100,shots_max=1000,
                                       qubits_min=4,qubits_max=2*4,
                                       iterations= 50,seed= None))

run_qrng = run_qrng(num_outcomes=outcomes, shots=best_shots, number_of_qubits=best_qubits, visualize=True)


