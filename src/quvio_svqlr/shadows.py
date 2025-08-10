import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# Ejes: Z=0 (I), X=1 (H), Y=2 (S†H)
def _axis_circ(ax: int):
    qc = QuantumCircuit(1)
    if ax == 0:
        pass
    elif ax == 1:
        qc.h(0)
    else:
        qc.sdg(0); qc.h(0)
    return qc

def sample_pauli_shadows(base: QuantumCircuit, reps: int, seed: int = 7):
    n = base.num_qubits
    rng = np.random.default_rng(seed)
    sv = Statevector.from_instruction(base)
    axes_list, bits_list = [], []
    for _ in range(reps):
        qc = QuantumCircuit(n)
        axes = rng.integers(0, 3, size=n).tolist()
        for q in range(n):
            qc.append(_axis_circ(axes[q]).to_instruction(), [q])
        qc.measure_all()
        probs = np.abs((sv.evolve(qc)).data)**2
        idx = rng.choice(len(probs), p=probs)
        bits = format(idx, f'0{n}b')
        axes_list.append(axes); bits_list.append(bits)
    return axes_list, bits_list

def _inv_factor(pauli_string: str) -> float:
    k = sum(1 for c in pauli_string if c in "XYZ")
    return 3**k

def estimate_many_from_shadows(axes_list, bits_list, pauli_strings):
    # pauli_strings: lista de strings tipo "ZIXXI"
    n = len(pauli_strings[0])
    # map char->axis
    amap = {'Z':0, 'X':1, 'Y':2}
    estimates = {P: [] for P in pauli_strings}
    for axes, bits in zip(axes_list, bits_list):
        for P in pauli_strings:
            ok = True; v = 1.0
            for q in range(n):
                p = P[n-1-q]  # endianness
                if p == 'I': continue
                if axes[q] != amap[p]:
                    ok = False; break
                v *= (1.0 if bits[-1-q]=='0' else -1.0)
            estimates[P].append((_inv_factor(P) * v) if ok else 0.0)
    return {P: float(np.mean(vals)) if vals else 0.0 for P, vals in estimates.items()}
