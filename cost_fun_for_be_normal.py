from qrng.runner import run_qrng
import math
from collections import Counter
import argparse
#################################################################
import matplotlib.pyplot as plt

def run_multiple_and_show_distribution(runs, num_outcomes, shots=100, number_of_qubits=8, visualize=False):
    outcomes = []
    for i in range(runs):
        r = run_qrng(num_outcomes, shots=shots, number_of_qubits=number_of_qubits, visualize=visualize)
        # normalize outcome to a string for counting
        outcomes.append(str(r))
    
    counts = Counter(outcomes)
    total = sum(counts.values())

    # Ensure we have counts for every integer 1..num_outcomes (fill zeros if missing)
    counts_int = Counter()
    for out_str, cnt in counts.items():
        try:
            key = int(out_str)  # try decimal
        except ValueError:
            s = out_str.strip()
            if s and set(s) <= {"0", "1"}:  # binary string -> parse as base-2
                key = int(s, 2)
            else:
                # skip non-numeric outcomes
                continue
        # if outcomes are 0-based (0..num_outcomes-1), shift to 1..num_outcomes
        if 0 <= key < num_outcomes:
            key = key + 1
        counts_int[key] += cnt

    # build counts mapping with string keys for plotting and ensure all 1..num_outcomes present
    counts = {str(i): counts_int.get(i, 0) for i in range(1, num_outcomes + 1)}
    total = sum(counts.values())

    # expected count per outcome (avoid division by zero)
    expected_count = runs / num_outcomes if num_outcomes else 0
    cost_func = 0.0
    print(f"Ran run_qrng {runs} times. Distribution:")
    for i in range(1, num_outcomes + 1):
        cnt = counts.get(str(i), 0)
        pct = (cnt / total) if total else 0
        cost = abs(cnt - expected_count)/expected_count
        cost_func += cost
        print(f"{i}: {cnt} ({pct:.2%})")
    cost_func_normal=cost_func/num_outcomes
    # optionally show the aggregate cost
    print(f"Total cost: {cost_func_normal}")
    print("################################################################")


    if visualize:
            # plot distribution (if matplotlib is available)
     labels = list(counts.keys())
     values = [counts[l] for l in labels]
     plt.figure(figsize=(max(6, len(labels)*0.6), 4))
     plt.bar(labels, values)
     plt.xlabel("Outcome")
     plt.ylabel("Count")
     plt.title(f"QRNG outcomes distribution over {runs} runs")
     plt.xticks(rotation=45, ha="right")
     plt.tight_layout()
     plt.show()

    return cost_func_normal

##########################################test 
# if __name__ == "__main__":
#     parser = argparse.ArgumentParser(description="Run run_qrng multiple times and show distribution")
#     parser.add_argument("-x", "--runs", type=int, default=10, help="Number of times to run run_qrng")
#     parser.add_argument("--shots", type=int, default=100, help="Shots per run")
#     parser.add_argument("--qubits", type=int, default=8, help="Number of qubits passed to run_qrng")
#     parser.add_argument("--num_outcomes", type=int, default=8, help="Number of outcomes to expect from run_qrng")

#     args = parser.parse_args()

#     cost = run_multiple_and_show_distribution(args.runs, args.num_outcomes, shots=args.shots, number_of_qubits=args.qubits)
#     print(f"Aggregate cost: {cost}")




