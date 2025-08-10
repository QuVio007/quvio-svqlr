from qiskit import QuantumCircuit
from quvio_svqlr.zne import fold_global

def test_fold_scales():
    qc = QuantumCircuit(2); qc.h(0); qc.cx(0,1)
    f1 = fold_global(qc, 1); f3 = fold_global(qc, 3)
    assert f3.size() > f1.size()
