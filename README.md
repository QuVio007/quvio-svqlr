# QuVio SV‑QLR

**Symmetry‑Verified Quantum Linear Response (SV‑QLR)** – *static release*
Reproducible protocol for estimating **energy** and **static observables** of the 1D Ising model with transverse field on NISQ hardware, using:
- **Slow-depth Trotter‑Lite ansatz**.
- Vectorized **Pauli shadows**.
- **Error mitigation (ZNE)** by gate‑folding (λ=1, 3, 5).
- **Symmetry checking (X parity)** with post‑selection.
- **Bounds** and commutator checks for verification.

> **Honest scopeability:** This release covers *static observables*. The **dynamic** linear response (Kubo/Hadamard test) is planned in `docs/ROADMAP.md`.

## Instalación
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -e .
pytest -q

Fast execution (Aer simulator)
quvio-svqlr ising \
  --n 6 --j 1.0 --h 0.8 --layers 2 \
  --shots 20000 --zne-scales 1 3 5 --seed 7 \
  --output-dir outputs

Outputs:

outputs/ising_results.json (energy, <Xᵢ>, <ZᵢZⱼ>, ZNE, symmetry)

outputs/ising_shadows.npz (shadow samples)

outputs/plots/*.png (if Matplotlib is installed)

Real hardware (optional, IBM)
pip install qiskit-ibm-runtime

Export your credentials (see official IBM docs).

Add --backend ibmq_qasm_simulator or a real backend --backend ibm_<name>.
If no credentials are present, the system automatically uses Aer.

Structure
See docs/OVERVIEW.md for details.

License

## `docs/OVERVIEW.md`
```markdown
# Technical Overview

This repo implements **SV‑QLR (static)**:
1) Trotter‑Lite ansatz construction alternating ZZ and X layers.
2) Simple variational optimization for energy.
3) Measurement with **classical shadows** (Pauli) — vectorized for many observables.
4) **Symmetry checking (X parity)**: global Hadamard + post‑selection.
5) **ZNE (λ=1,3,5)** with linear/quadratic extrapolation.
6) Bounds and checks.

## Known Limitations
- **Dynamic** linear response (Kubo/Hadamard) not included in this release.
- Integrations with other quantum providers require external plugins.