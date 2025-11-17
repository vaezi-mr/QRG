from qrng.runner import run_qrng

# Generate a random number with 3 qubits and 100 shots
num_outcomes=8
result=run_qrng(num_outcomes, shots= 100,number_of_qubits=8, visualize=False)
print("Raw QRNG outcome:", result)
