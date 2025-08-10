from qiskit import QuantumCircuit
from quvio_svqlr.shadows import sample_pauli_shadows, estimate_many_from_shadows

def test_bell_shadows():
    qc = QuantumCircuit(2); qc.h(0); qc.cx(0,1)
    axes, bits = sample_pauli_shadows(qc, reps=400, seed=3)
    vals = estimate_many_from_shadows(axes, bits, ["ZZ","XX"])
    assert -1.5 <= vals["ZZ"] <= 3.5
    assert -1.5 <= vals["XX"] <= 3.5
