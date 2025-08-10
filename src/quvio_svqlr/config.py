from dataclasses import dataclass

@dataclass
class RunConfig:
    n: int = 6
    j: float = 1.0
    h: float = 0.8
    layers: int = 2
    shots: int = 20000
    zne_scales: tuple = (1, 3)
    seed: int = 7
    backend: str = "aer"  # "aer" o nombre IBM si disponible
    output_dir: str = "outputs"
