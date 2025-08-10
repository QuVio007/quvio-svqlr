import json, matplotlib.pyplot as plt

def plot_zne(json_path, out_png):
    with open(json_path) as f:
        data = json.load(f)
    lam = list(map(int, data["zne"]["by_lambda"].keys()))
    ys = [data["zne"]["by_lambda"][str(s)]["energy"] for s in lam]
    plt.figure()
    plt.scatter(lam, ys); plt.plot(lam, ys)
    plt.xlabel("lambda (folding)"); plt.ylabel("Energy estimate")
    plt.title("ZNE extrapolation")
    plt.savefig(out_png, dpi=140)
