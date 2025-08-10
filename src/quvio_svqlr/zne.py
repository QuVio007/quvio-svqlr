from qiskit import QuantumCircuit

def invert_circuit(c: QuantumCircuit) -> QuantumCircuit:
    inv = QuantumCircuit(c.num_qubits)
    inv.append(c.to_instruction().inverse(), range(c.num_qubits))
    return inv

def fold_global(c: QuantumCircuit, scale: int) -> QuantumCircuit:
    if scale == 1: return c
    if scale in (3,5):
        out = QuantumCircuit(c.num_qubits)
        out.compose(c, inplace=True)
        out.compose(invert_circuit(c), inplace=True)
        out.compose(c, inplace=True)
        if scale == 5:
            out.compose(invert_circuit(c), inplace=True)
            out.compose(c, inplace=True)
        return out
    raise ValueError("scale soportado: 1,3,5")

def richardson_extrapolation(lambdas, values, order: int = 1):
    # order 1: ajuste lineal; order 2: cuadrático
    import numpy as np
    lam = np.array(lambdas, float); val = np.array(values, float)
    if order == 1 or len(lam) < 3:
        A = np.vstack([lam, np.ones_like(lam)]).T
        a,b = np.linalg.lstsq(A, val, rcond=None)[0]
        return float(b)
    # cuadrático
    A = np.vstack([lam**2, lam, np.ones_like(lam)]).T
    a,b,c = np.linalg.lstsq(A, val, rcond=None)[0]
    return float(c)
