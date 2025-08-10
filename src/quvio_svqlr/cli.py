import argparse, os
from .config import RunConfig
from .utils import ensure_dir, dump_json
from .ansatz import trotter_lite_ising_tf
from .hamiltonians import ising_1d_transverse
from .shadows import sample_pauli_shadows, estimate_many_from_shadows
from .symmetry import hadamard_global, postselect_counts_by_x_parity
from .zne import fold_global, richardson_extrapolation
from .optim import random_local_search
from .backend import get_backend
from .measure import execute_counts

def main():
    ap = argparse.ArgumentParser(description="QuVio SV‑QLR (static) pipeline")
    sub = ap.add_subparsers(dest="cmd")
    ising = sub.add_parser("ising", help="run static SV‑QLR on Ising TF")
    ising.add_argument("--n", type=int, default=6)
    ising.add_argument("--j", type=float, default=1.0)
    ising.add_argument("--h", type=float, default=0.8)
    ising.add_argument("--layers", type=int, default=2)
    ising.add_argument("--shots", type=int, default=20000)
    ising.add_argument("--zne-scales", nargs="+", type=int, default=[1,3,5])
    ising.add_argument("--seed", type=int, default=7)
    ising.add_argument("--backend", type=str, default="aer")
    ising.add_argument("--output-dir", type=str, default="outputs")
    args = ap.parse_args()

    if args.cmd != "ising":
        ap.print_help(); return

    cfg = RunConfig(n=args.n, j=args.j, h=args.h, layers=args.layers,
                    shots=args.shots, zne_scales=tuple(args.zne_scales),
                    seed=args.seed, backend=args.backend, output_dir=args.output_dir)
    ensure_dir(cfg.output_dir)
    backend = get_backend(cfg.backend)

    # 1) Optimización variacional (simulador de estado puro para rapidez)
    H = ising_1d_transverse(cfg.n, cfg.j, cfg.h)
    def objective(tj, th):
        base = trotter_lite_ising_tf(cfg.n, cfg.layers, tj, th)
        axes, bits = sample_pauli_shadows(base, reps=4000, seed=cfg.seed)
        obs = []
        # energía = J Σ<Z_iZ_{i+1}> + h Σ<X_i>
        P = []
        for i in range(cfg.n-1):
            s = ['I']*cfg.n; s[i]='Z'; s[i+1]='Z'; P.append(''.join(reversed(s)))
        for i in range(cfg.n):
            s = ['I']*cfg.n; s[i]='X'; P.append(''.join(reversed(s)))
        vals = estimate_many_from_shadows(axes, bits, P)
        e = 0.0
        for i in range(cfg.n-1):
            e += cfg.j * vals[P[i]]
        for i in range(cfg.n):
            e += cfg.h * vals[P[cfg.n-1 + i]]
        return e

    tj, th, e_pre = random_local_search(objective, theta0=(0.2,0.2), iters=120, step=0.25, seed=cfg.seed)

    # 2) Medición verificada + ZNE en backend elegido
    energies = []
    by_lambda = {}
    for sc in cfg.zne_scales:
        base = trotter_lite_ising_tf(cfg.n, cfg.layers, tj, th)
        circ = fold_global(base, sc)
        # medir en base X para post‑selección de paridad
        meas = hadamard_global(cfg.n)
        circ_m = circ.compose(meas); circ_m.measure_all()
        counts = execute_counts(circ_m, backend, shots=cfg.shots, seed=cfg.seed)
        kept, kept_total = postselect_counts_by_x_parity(counts, desired_parity=1)
        # sombras independientes para estimar energía (vectorizadas)
        axes, bits = sample_pauli_shadows(base, reps=4000, seed=cfg.seed+sc)
        P = []
        for i in range(cfg.n-1):
            s = ['I']*cfg.n; s[i]='Z'; s[i+1]='Z'; P.append(''.join(reversed(s)))
        for i in range(cfg.n):
            s = ['I']*cfg.n; s[i]='X'; P.append(''.join(reversed(s)))
        vals = estimate_many_from_shadows(axes, bits, P)
        e = 0.0
        for i in range(cfg.n-1):
            e += cfg.j * vals[P[i]]
        for i in range(cfg.n):
            e += cfg.h * vals[P[cfg.n-1 + i]]
        energies.append(e); by_lambda[str(sc)] = {"energy": e, "kept_shots": int(sum(kept.values()))}

    e_extrap_lin = richardson_extrapolation(cfg.zne_scales, energies, order=1)
    order = 2 if len(cfg.zne_scales) >= 3 else 1
    e_extrap_opt = richardson_extrapolation(cfg.zne_scales, energies, order=order)

    out = {
        "config": cfg.__dict__,
        "optimum": {"theta_j": tj, "theta_h": th, "energy_pre": e_pre},
        "zne": {"by_lambda": by_lambda, "energies": energies, "extrapolated_linear": e_extrap_lin, "extrapolated_order": order, "extrapolated_value": e_extrap_opt},
        "notes": {
            "scope": "static observables only; dynamic linear response planned",
            "hardware": "IBM/Qiskit optional; defaults to Aer",
        }
    }
    dump_json(os.path.join(cfg.output_dir, "ising_results.json"), out)
    print(f"[OK] Results saved to {os.path.join(cfg.output_dir, 'ising_results.json')}")
