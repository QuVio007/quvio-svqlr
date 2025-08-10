from quvio_svqlr.ansatz import trotter_lite_ising_tf

def test_ansatz_qubits():
    qc = trotter_lite_ising_tf(4, 2, 0.2, 0.1)
    assert qc.num_qubits == 4
    assert qc.size() > 0
