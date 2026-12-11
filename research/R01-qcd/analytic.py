"""Reproduce the frozen analytic packet with python research/R01-qcd/analytic.py OUTDIR."""

import argparse
import csv
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

for setting in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[setting] = "1"

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
FREEZE = "b67fd796bff9ef79ff2a0f4957aab5cc5b77e4b0"
SEED = 20261211
FIXTURE = {"a": 0.04654, "b": 0.03046, "r": 27.33, "k": 0.93299}


def jacobian(a, b, r, k):
    """Differentiate the five log ratios at zero offsets."""
    nucleon = np.array([a, b, 0, 0, 0])
    light, strange, splitting, electron, alpha = np.eye(5)
    # The reference splitting and kaon squared mass both equal one in normalized units.
    delta_gradient = (1 + k) * splitting - k * alpha
    kaon_gradient = (light + r * strange) / (2 * (1 + r))
    return np.stack([nucleon - electron, light / 2 - nucleon, delta_gradient - nucleon,
                     alpha, kaon_gradient - nucleon])


def spectrum(matrix):
    u, s, vh = np.linalg.svd(matrix, full_matrices=True)
    tolerance = 1e-10 * s[0]
    rank = int(np.count_nonzero(s > tolerance))
    right, left = vh[rank:].T, u[:, rank:]
    return {
        "matrix": matrix.tolist(), "singular_values": s.tolist(),
        "rank": rank, "absolute_cutoff": float(tolerance),
        "retained_condition_number": float(s[0] / s[rank - 1]),
        "right_null_columns": right.tolist(), "left_null_columns": left.tolist(),
        "right_residuals": np.linalg.norm(matrix @ right, axis=0).tolist(),
        "left_residuals": np.linalg.norm(matrix.T @ left, axis=0).tolist(),
    }


def write_json(path, obj):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(obj, stream, indent=2, allow_nan=False)
        stream.write("\n")


def main(output):
    started = time.perf_counter()
    output.mkdir(parents=True, exist_ok=True)
    names = ["analytic.json", "analytic-spectra.csv", "analytic-metadata.json"]
    if any((output / name).exists() for name in names):
        raise FileExistsError("Use a fresh output directory for a repeat.")
    inputs = {}
    for path in ["questions/Q-0001.md", "research/R01-qcd/PROTOCOL.md", "research/R01-qcd/FREEZE.md"]:
        committed = subprocess.check_output(["git", "rev-parse", f"{FREEZE}:{path}"], cwd=ROOT, text=True).strip()
        current = subprocess.check_output(["git", "hash-object", path], cwd=ROOT, text=True).strip()
        if current != committed:
            raise ValueError(f"{path} differs from its frozen Git blob")
        inputs[path] = committed

    j5 = jacobian(**FIXTURE)
    j4 = j5[:4]
    duplicate = np.vstack([np.eye(4), np.eye(4)[0]])
    jd = duplicate @ j4
    cases = {"base": spectrum(j4), "kaon": spectrum(j5), "duplicate": spectrum(jd)}
    for rank in [4, 5]:
        cases[f"planted_{rank}"] = spectrum(np.diag([1., 2., 3., 4., float(rank == 5)]))
    cases["gaussian"] = spectrum(np.random.default_rng(SEED).normal(size=(4, 5)))
    for key in ["a", "b", "r"]:
        for factor in [0.9, 1.1]:
            params = {**FIXTURE, key: FIXTURE[key] * factor}
            result = spectrum(jacobian(**params))
            result["parameters"] = params
            cases[f"{key}_times_{factor}"] = result

    v = np.array(cases["base"]["right_null_columns"])[:, 0]
    v = v / v[1]
    residual = float(np.linalg.norm(j4 @ v))
    base_fisher = j4.T @ j4
    cov = duplicate @ duplicate.T
    correlated_fisher = jd.T @ np.linalg.pinv(cov) @ jd
    independent_fisher = jd.T @ jd
    discrepancy = float(np.max(np.abs(correlated_fisher - base_fisher)))
    expected = {"base": 4, "kaon": 5, "duplicate": 4, "planted_4": 4, "planted_5": 5}
    checks = {name: cases[name]["rank"] == rank for name, rank in expected.items()}
    checks.update(null_residual=residual < 1e-10, duplicate_information=discrepancy < 1e-10)
    write_json(output / names[0], {
        "J4": j4.tolist(), "J5": j5.tolist(), "v": v.tolist(),
        "null_residual": residual, "dlog_kaon_ratio_along_v": float(j5[-1] @ v),
        "fixture": FIXTURE, "cases": cases, "checks": checks,
        "duplicate_information": {
            "D": duplicate.tolist(), "covariance": cov.tolist(), "base": base_fisher.tolist(),
            "correlated_duplicate": correlated_fisher.tolist(), "misspecified_independent": independent_fisher.tolist(),
            "max_abs_difference": discrepancy,
            "misspecified_max_abs_difference": float(np.max(np.abs(independent_fisher - base_fisher))),
        },
    })
    with (output / names[1]).open("x", newline="", encoding="utf-8") as stream:
        writer = csv.writer(stream)
        writer.writerow(["case", "rank", "cutoff", "index", "singular_value"])
        for case, values in cases.items():
            for index, value in enumerate(values["singular_values"], start=1):
                writer.writerow([case, values["rank"], values["absolute_cutoff"], index, value])
    write_json(output / names[2], {
        "input_commit": FREEZE, "input_git_blobs": inputs,
        "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "output_sha256": {name: hashlib.sha256((output / name).read_bytes()).hexdigest() for name in names[:2]},
        "command": ["python", "research/R01-qcd/analytic.py", str(output)],
        "replay": "From repository root, repeat the command using a fresh OUTDIR.",
        "python": sys.version, "numpy": np.__version__, "platform": platform.platform(),
        "processor": platform.processor(), "logical_cpu_count": os.cpu_count(),
        "blas_threads_requested": 1, "gpu_used": False, "precision": "float64",
        "seed": SEED, "rng": "PCG64", "surrogate_evaluations": 0,
        "duration_seconds": time.perf_counter() - started, "passed": all(checks.values()),
    })
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outdir", type=Path)
    sys.exit(main(parser.parse_args().outdir))
