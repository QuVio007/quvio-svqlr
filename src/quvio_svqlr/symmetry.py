from qiskit import QuantumCircuit

def hadamard_global(n: int):
    qc = QuantumCircuit(n)
    for q in range(n): qc.h(q)
    return qc

def x_parity_from_bitstring(bits: str) -> int:
    ones = bits.count('1')
    return 1 if (ones % 2 == 0) else -1

def postselect_counts_by_x_parity(counts: dict, desired_parity: int = 1):
    kept = {}
    total = 0
    for b, c in counts.items():
        if x_parity_from_bitstring(b) == desired_parity:
            kept[b] = c
            total += c
    return kept, total
