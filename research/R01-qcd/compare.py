"""Compare independently archived pilot outputs under FREEZE.md."""
import json
from pathlib import Path

import numpy as np


RAW = Path(__file__).with_name("raw")


def read(name):
    return json.loads((RAW / name).read_text(encoding="utf-8"))


def main():
    analytic = read("analytic.json")
    nonlinear = read("nonlinear.json")
    j = np.asarray(analytic["J5"])
    fd = np.asarray(nonlinear["J5_fd"])
    if j.shape != (5, 5) or fd.shape != j.shape:
        raise ValueError("Both implementations must supply a five-by-five matrix")
    diff = np.abs(j - fd)
    directions = [np.asarray(result["v"]) for result in (analytic, nonlinear)]
    projectors = [np.outer(v, v) / (v @ v) for v in directions]
    scans = nonlinear["scans"]
    residual = max(float(row["constrained_residual"]) for row in scans)
    null_residuals = [float(np.linalg.norm(j[:4] @ v)) for v in directions]
    fd_null_residual = float(np.linalg.norm(fd[:4] @ directions[1]))
    normalized = all(abs(v[1] - 1) < 1e-10 for v in directions)
    passed = (np.all((diff <= 1e-8) | (diff <= 1e-6 * np.abs(j)))
              and sorted(s["offset"] for s in scans) == [-0.05, -0.01, 0.01, 0.05]
              and residual < 1e-9 and null_residuals[0] < 1e-10
              and fd_null_residual < 1e-10 and normalized)
    print(json.dumps({"max_derivative_difference": float(diff.max()),
                      "null_residuals_against_analytic": null_residuals,
                      "fd_native_null_residual": fd_null_residual,
                      "projector_distance": float(np.linalg.norm(projectors[0] - projectors[1])),
                      "max_constrained_residual": residual,
                      "comparison_passed": bool(passed)}, indent=2, allow_nan=False))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
