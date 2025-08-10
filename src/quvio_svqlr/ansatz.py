from qiskit import QuantumCircuit

def linear_edges(n: int):
    return [(i, i+1) for i in range(n-1)]

def trotter_lite_ising_tf(n: int, layers: int, theta_j: float, theta_h: float):
    qc = QuantumCircuit(n)
    edges = linear_edges(n)
    for _ in range(layers):
        for (i,j) in edges:
            qc.rzz(2*theta_j, i, j)
        for q in range(n):
            qc.rx(2*theta_h, q)
    return qc
