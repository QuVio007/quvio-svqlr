import numpy as np

def random_local_search(objective, theta0=(0.2,0.2), iters=120, step=0.25, seed=7):
    rng = np.random.default_rng(seed)
    th = np.array(theta0, float); best = objective(th[0], th[1])
    for _ in range(iters):
        cand = th + rng.normal(scale=step, size=2)
        val = objective(cand[0], cand[1])
        if val < best:
            th, best = cand, val
        step *= 0.98
    return float(th[0]), float(th[1]), float(best)
