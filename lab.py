"""V5 · State and memory in Mamba and hybrid models"""
import json

import numpy as np


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def v5():
    """Follow a memory perturbation under alternating keys and queries."""
    alpha, beta = .8, .75
    e1, e2 = np.eye(2)
    change = e1.copy()
    rows = [[0, 1., 1., 1.]]
    for t, (key, query) in enumerate([(e2, e2), (e1, e1), (e2, e1)], 1):
        # TODO change · See README.md for the exercise.
        change = todo("change")
        rows.append([t, np.linalg.norm(change), query @ change, 0.])
    return dict(columns=["step", "state_norm", "memory_edit", "output_edit"], rows=rows)


if __name__ == "__main__":
    print(json.dumps(v5(), default=lambda x: x.tolist(), indent=2, allow_nan=False))
