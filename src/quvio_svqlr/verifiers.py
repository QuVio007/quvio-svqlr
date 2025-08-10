import numpy as np

def mean_and_ci95(samples):
    s = np.array(samples, float)
    m = float(np.mean(s))
    se = float(np.std(s, ddof=1) / np.sqrt(len(s))) if len(s) > 1 else 0.0
    return m, 1.96*se

def check_commutator_consistency(e_hp, e_ph, e_hp_ph):
    # chequeo cualitativo: ||[H,P]||_eff ~ 0
    return abs((e_hp - e_ph) - e_hp_ph)
