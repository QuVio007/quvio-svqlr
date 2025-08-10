from qiskit.quantum_info import SparsePauliOp

def ising_1d_transverse(n: int, j: float, h: float) -> SparsePauliOp:
    terms, coeffs = [], []
    # ZZ
    for i in range(n-1):
        p = ['I']*n
        p[i] = 'Z'; p[i+1] = 'Z'
        terms.append(''.join(reversed(p))); coeffs.append(j)
    # X
    for i in range(n):
        p = ['I']*n; p[i] = 'X'
        terms.append(''.join(reversed(p))); coeffs.append(h)
    return SparsePauliOp.from_list(list(zip(terms, coeffs)))
