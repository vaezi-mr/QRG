from qrng.runner import run_qrng
import math

# Generate a random number with 3 qubits and 100 shots


def generate_random_in_range(start=0, end=10, shots=100, visualize=True):
    """
    Generate a random value in the closed interval [start, end] using the QRNG.
    Returns the mapped float in [start, end]. Raises ValueError on invalid inputs.
    """
    try:
        start = int(start)
        end = int(end)
    except ValueError:
        raise ValueError("Start and end must be integers")

    if start > end:
        start, end = end, start

    range_size = end - start + 1
    if range_size <= 0:
        raise ValueError("Invalid interval: end must be >= start")

    # Choose the smallest number of qubits so that 2**n_qubits >= range_size
    n_qubits = math.ceil(math.log2(range_size))
    state_number = 2 ** n_qubits

    print(f"Using {n_qubits} qubits -> num_outcomes = {state_number} (covers range size {range_size})")

    result = run_qrng(num_outcomes=state_number, shots=shots, visualize=visualize)
    print("Raw QRNG outcome:", result)

    # Normalize and map into [start, end]
    random_01 = result / state_number
    mapped =int(start + (random_01 * range_size))

    # Safety clamp (shouldn't be needed)
    if mapped < start:
        mapped = start
    if mapped > end:
        mapped = end

    print("Mapped random number:", mapped)
    return mapped

start=0
end=100 
random_number=generate_random_in_range(start=start, end=end, shots=100, visualize=True)
print(f"Random number in range [{start}, {end}]: {random_number}")  