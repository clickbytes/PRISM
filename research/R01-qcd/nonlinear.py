"""Independent finite differences and four-observation constraint solves for R01."""

import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import platform
import subprocess
import time

# Configure native libraries before importing NumPy.
for variable in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[variable] = "1"

import numpy as np


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PREDICTION = "b67fd796bff9ef79ff2a0f4957aab5cc5b77e4b0"
STEPS = (1e-3, 1e-4, 1e-5, 1e-6)
OFFSETS = (-0.05, -0.01, 0.01, 0.05)


class Model:
    def __init__(self):
        self.evaluations = 0

    def observe(self, point):
        if self.evaluations >= 10_000:
            raise RuntimeError("Surrogate evaluation budget exhausted")
        self.evaluations += 1
        light, strange, splitting, electron, alpha = point
        nucleon = np.exp(0.04654 * light + 0.03046 * strange)
        pion = np.exp(light / 2)
        mass_difference = 1.93299 * np.exp(splitting) - 0.93299 * np.exp(alpha)
        kaon = np.sqrt((np.exp(light) + 27.33 * np.exp(strange)) / 28.33)
        if mass_difference <= 0:
            raise ValueError("Nonpositive neutron-proton splitting")
        return np.log([nucleon / np.exp(electron), pion / nucleon, mass_difference / nucleon,
                       np.exp(alpha), kaon / nucleon])

    def derivatives(self, point, step):
        columns = []
        for delta in np.eye(5) * step:
            columns.append((self.observe(point + delta) - self.observe(point - delta)) / (2 * step))
        return np.column_stack(columns)


def spectrum(matrix):
    left, values, right_t = np.linalg.svd(matrix, full_matrices=True)
    cutoff = values[0] * 1e-10
    rank = int(np.count_nonzero(values > cutoff))
    right_null = right_t[rank:].T
    left_null = left[:, rank:]
    return {
        "singular_values": values.tolist(), "cutoff": float(cutoff), "rank": rank,
        "retained_condition_number": float(values[0] / values[rank - 1]),
        "right_null_columns": right_null.tolist(), "left_null_columns": left_null.tolist(),
        "right_null_residual_frobenius": float(np.linalg.norm(matrix @ right_null)),
        "left_null_residual_frobenius": float(np.linalg.norm(left_null.T @ matrix)),
    }


def scan(model, reference, direction, offset):
    straight = direction * offset
    straight_change = model.observe(straight) - reference
    point = straight.copy()
    free = [0, 2, 3, 4]
    trace = []
    for iteration in range(12):
        change = model.observe(point) - reference
        residual = float(np.linalg.norm(change[:4]))
        trace.append(residual)
        if residual < 1e-14 or iteration == 11:
            break
        slopes = model.derivatives(point, 1e-5)[:4, free]
        point[free] -= np.linalg.solve(slopes, change[:4])
    return {
        "offset": offset, "straight_point": straight.tolist(), "straight_change": straight_change.tolist(),
        "straight_residual": float(np.linalg.norm(straight_change[:4])),
        "straight_kaon_log_change": float(straight_change[4]),
        "straight_kaon_percent": float(100 * np.expm1(straight_change[4])),
        "constrained_point": point.tolist(), "constrained_change": change.tolist(),
        "constrained_residual": residual, "constrained_trace": trace,
        "constrained_kaon_log_change": float(change[4]),
        "constrained_kaon_percent": float(100 * np.expm1(change[4])),
    }


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def input_blobs():
    rows = {}
    for name in ("PROTOCOL.md", "FREEZE.md"):
        rel = (HERE / name).relative_to(ROOT).as_posix()
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()
        expected = git("rev-parse", PREDICTION + ":" + rel)
        if git("hash-object", "--path", rel, rel) != expected:
            raise ValueError(f"{rel} differs from preregistration")
        rows[rel] = expected
    return rows


def write_json(path, data):
    with path.open("x", encoding="utf-8", newline="\n") as out:
        json.dump(data, out, indent=2, allow_nan=False)
        out.write("\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=HERE / "raw")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    result, table, metadata, failure = (args.out / name for name in (
        "nonlinear.json", "nonlinear.csv", "nonlinear-metadata.json", "nonlinear-failure.json"))
    if any(path.exists() for path in (result, table, metadata, failure)):
        parser.error("Archived run exists. Use --out with a new run directory.")
    started = time.perf_counter()
    model = Model()
    try:
        blobs = input_blobs()
        origin = np.zeros(5, dtype=np.float64)
        reference = model.observe(origin)
        derivatives = {str(h): model.derivatives(origin, h).tolist() for h in STEPS}
        matrix = np.array(derivatives[str(STEPS[-1])])
        diagnostics = {name: spectrum(rows) for name, rows in (
            ("base", matrix[:4]), ("kaon", matrix), ("duplicate", np.vstack([matrix[:4], matrix[0]])))}
        direction = np.array(diagnostics["base"]["right_null_columns"])[:, 0]
        direction /= direction[1]
        scans = [scan(model, reference, direction, value) for value in OFFSETS]
        data = {"J5_fd": matrix.tolist(), "v": direction.tolist(), "derivatives": derivatives,
                "reference_outputs": reference.tolist(), "spectra": diagnostics, "scans": scans,
                "normalized_null_residual": float(np.linalg.norm(matrix[:4] @ direction))}
        write_json(result, data)
        keys = ["offset", "straight_residual", "constrained_residual", "straight_kaon_log_change",
                "constrained_kaon_log_change", "straight_kaon_percent", "constrained_kaon_percent"]
        with table.open("x", newline="", encoding="utf-8") as out:
            writer = csv.DictWriter(out, fieldnames=keys, extrasaction="ignore", lineterminator="\n")
            writer.writeheader()
            writer.writerows(scans)
        write_json(metadata, {
            "input_commit": PREDICTION, "input_git_blobs": blobs, "implementation_sha256": sha256(Path(__file__)),
            "output_sha256": {p.name: sha256(p) for p in (result, table)},
            "command": "python research/R01-qcd/nonlinear.py --out <new-directory>",
            "python": platform.python_version(), "numpy": np.__version__, "platform": platform.platform(),
            "machine": platform.machine(), "processor": platform.processor(), "precision": "float64",
            "compute": "CPU", "blas_thread_limit": 1, "gpu_bytes": 0, "seed": 20261211,
            "uses_random_numbers": False, "evaluations": model.evaluations, "max_evaluations": 10000,
            "elapsed_seconds": time.perf_counter() - started, "memory_limit_gib": 80,
            "solver": "Newton with central differences at 1e-5, unit Euclidean norm, target 1e-14",
            "constrained_acceptance": all(s["constrained_residual"] < 1e-9 for s in scans),
        })
    except Exception as exc:
        write_json(failure, {"error": repr(exc), "evaluations": model.evaluations})
        raise


if __name__ == "__main__":
    main()
