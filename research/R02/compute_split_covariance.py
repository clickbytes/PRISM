#!/usr/bin/env python3
"""Compute a conditional covariance envelope from published rounded marginal errors."""

import argparse
import csv
from itertools import product
import hashlib
import json
import math
import platform
import subprocess
import sys
import time
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INPUT = Path(__file__).with_name("split_marginals.json")
PREDICTION = Path(__file__).with_name("split-covariance-prediction.md")
SOURCE_RECORD = ROOT / "workflow/records/sources/S-0003.md"
FROZEN_COMMIT = "c7ac51bfdee837bb7955cf5224f8c1ef1527cf30"


def blob_at(commit, path):
    return subprocess.check_output(
        ["git", "rev-parse", f"{commit}:{path.as_posix()}"],
        cwd=ROOT, text=True,
    ).strip()


def git_blob(path):
    return subprocess.check_output(
        ["git", "hash-object", str(path.relative_to(ROOT))],
        cwd=ROOT, text=True,
    ).strip()


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def summarize(errors, resolution):
    total = errors["total"]
    qcd = errors["qcd"]
    qed = errors["qed"]
    covariance = (total**2 - qcd**2 - qed**2) / 2
    correlation = covariance / (qcd * qed)
    half_unit = resolution / 2
    intervals = {
        label: (value - half_unit, value + half_unit)
        for label, value in errors.items()
    }
    endpoints = []
    for total_value, qcd_value, qed_value in product(
        intervals["total"], intervals["qcd"], intervals["qed"]
    ):
        cov = (total_value**2 - qcd_value**2 - qed_value**2) / 2
        rho = cov / (qcd_value * qed_value)
        endpoints.append({
            "total_error_MeV": total_value,
            "qcd_error_MeV": qcd_value,
            "qed_error_MeV": qed_value,
            "covariance_MeV2": cov,
            "correlation": rho,
        })

    total_low, total_high = intervals["total"]
    qcd_low, qcd_high = intervals["qcd"]
    qed_low, qed_high = intervals["qed"]
    if qed_high**2 >= total_low**2 + qcd_low**2:
        raise ValueError("Cannot certify that correlation decreases with QCD error")

    def correlation_candidates(total_error, qcd_error):
        candidates = []
        for qed_error in (qed_low, qed_high):
            covariance = (
                total_error**2 - qcd_error**2 - qed_error**2
            ) / 2
            candidates.append({
                "qed_error_MeV": qed_error,
                "correlation": covariance / (qcd_error * qed_error),
                "kind": "rounding_endpoint",
            })
        radicand = qcd_error**2 - total_error**2
        if radicand > 0:
            stationary_qed = math.sqrt(radicand)
            if qed_low < stationary_qed < qed_high:
                covariance = (
                    total_error**2 - qcd_error**2 - stationary_qed**2
                ) / 2
                candidates.append({
                    "qed_error_MeV": stationary_qed,
                    "correlation": covariance / (qcd_error * stationary_qed),
                    "kind": "stationary_point",
                })
        return candidates

    correlation_extrema_candidates = []
    for label, total_error, qcd_error in (
        ("minimum_total_qcd", total_low, qcd_high),
        ("maximum_total_qcd", total_high, qcd_low),
    ):
        for candidate in correlation_candidates(total_error, qcd_error):
            correlation_extrema_candidates.append({
                "boundary": label,
                "total_error_MeV": total_error,
                "qcd_error_MeV": qcd_error,
                **candidate,
            })
    correlations = [row["correlation"] for row in correlation_extrema_candidates]
    return {
        "marginal_standard_errors_MeV": errors,
        "rounding_intervals_MeV": {
            name: list(bounds) for name, bounds in intervals.items()
        },
        "conditional_covariance_MeV2": covariance,
        "conditional_correlation": correlation,
        "rounding_covariance_interval_MeV2": [
            min(row["covariance_MeV2"] for row in endpoints),
            max(row["covariance_MeV2"] for row in endpoints),
        ],
        "rounding_correlation_interval": [
            min(correlations),
            max(correlations),
        ],
        "rounding_correlation_extrema_candidates": correlation_extrema_candidates,
        "rounding_corners": endpoints,
    }


def write_new(path, writer):
    with path.open("x", encoding="utf-8", newline="") as stream:
        writer(stream)


def run(output):
    started = time.perf_counter()
    output.mkdir(parents=True, exist_ok=False)
    try:
        frozen_paths = {
            "research/R02/split_marginals.json": INPUT,
            "research/R02/split-covariance-prediction.md": PREDICTION,
            "workflow/records/sources/S-0003.md": SOURCE_RECORD,
        }
        input_blobs = {}
        for name, path in frozen_paths.items():
            frozen = blob_at(FROZEN_COMMIT, Path(name))
            current = git_blob(path)
            if current != frozen:
                raise ValueError(f"{name} differs from its frozen Git blob")
            input_blobs[name] = frozen

        inputs = json.loads(INPUT.read_text(encoding="utf-8"))
        if inputs["additive_relation"] != "T = QCD + QED at the source's stated linear order in alpha and delta_m":
            raise ValueError("Unexpected component identity")
        resolution = float(inputs["quoted_error_resolution_MeV"])
        if resolution != 0.01:
            raise ValueError("Unexpected table rounding resolution")
        results = {
            label: summarize(values, resolution)
            for label, values in inputs["errors"].items()
        }
        covariance_intervals_negative = all(
            result["rounding_covariance_interval_MeV2"][1] < 0
            for result in results.values()
        )
        correlations_valid = all(
            -1 <= bound <= 1
            for result in results.values()
            for bound in result["rounding_correlation_interval"]
        )
        if not covariance_intervals_negative or not correlations_valid:
            raise ValueError("Frozen prediction failed")

        result_path = output / "conditional-covariance.json"
        table_path = output / "conditional-covariance.csv"
        write_new(result_path, lambda stream: (
            json.dump({
                "input": inputs,
                "prediction_commit": FROZEN_COMMIT,
                "input_git_blobs": input_blobs,
                "results": results,
                "conditional_only": True,
                "paired_samples_verified": False,
                "accepted_as_empirical_covariance": False,
                "prediction_passed": True,
            }, stream, indent=2, allow_nan=False),
            stream.write("\n"),
        ))

        def write_table(stream):
            writer = csv.DictWriter(stream, fieldnames=[
                "error_budget",
                "covariance_MeV2",
                "covariance_low_MeV2",
                "covariance_high_MeV2",
                "correlation",
                "correlation_low",
                "correlation_high",
            ], lineterminator="\n")
            writer.writeheader()
            for label, result in results.items():
                writer.writerow({
                    "error_budget": label,
                    "covariance_MeV2": result["conditional_covariance_MeV2"],
                    "covariance_low_MeV2": result["rounding_covariance_interval_MeV2"][0],
                    "covariance_high_MeV2": result["rounding_covariance_interval_MeV2"][1],
                    "correlation": result["conditional_correlation"],
                    "correlation_low": result["rounding_correlation_interval"][0],
                    "correlation_high": result["rounding_correlation_interval"][1],
                })
        write_new(table_path, write_table)

        metadata_path = output / "run-metadata.json"
        metadata = {
            "input_commit": FROZEN_COMMIT,
            "input_git_blobs": input_blobs,
            "implementation_sha256": sha256(Path(__file__)),
            "output_sha256": {
                result_path.name: sha256(result_path),
                table_path.name: sha256(table_path),
            },
            "command": ["python", "research/R02/compute_split_covariance.py", str(output)],
            "python": sys.version,
            "platform": platform.platform(),
            "precision": "IEEE-754 binary64",
            "method": "exhaustive interval-endpoint evaluation, no random draws",
            "elapsed_seconds": time.perf_counter() - started,
            "paired_samples_verified": False,
            "prediction_passed": True,
        }
        write_new(metadata_path, lambda stream: (
            json.dump(metadata, stream, indent=2, allow_nan=False),
            stream.write("\n"),
        ))
        print(json.dumps({
            "central_covariances_MeV2": {
                label: result["conditional_covariance_MeV2"]
                for label, result in results.items()
            },
            "rounding_covariance_intervals_MeV2": {
                label: result["rounding_covariance_interval_MeV2"]
                for label, result in results.items()
            },
            "prediction_passed": True,
            "empirical_covariance_accepted": False,
            "output": str(output),
        }, indent=2, allow_nan=False))
        return 0
    except Exception as exc:
        failure = output / "failure.json"
        if not failure.exists():
            failure.write_text(json.dumps({
                "error": repr(exc),
                "input_commit": FROZEN_COMMIT,
            }, indent=2) + "\n", encoding="utf-8")
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("outdir", type=Path)
    args = parser.parse_args()
    return run(args.outdir)


if __name__ == "__main__":
    raise SystemExit(main())
