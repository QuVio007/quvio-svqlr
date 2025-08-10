from qiskit import transpile

def execute_counts(circ, backend, shots=20000, seed=7):
    tc = transpile(circ, backend=backend, optimization_level=1, seed_transpiler=seed)
    res = backend.run(tc, shots=shots).result()
    return res.get_counts()
