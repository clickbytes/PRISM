"""Replay both deposits against the prediction commit in a disposable checkout."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


PILOT = Path(__file__).resolve().parent
ROOT = PILOT.parents[1]
FROZEN = "b67fd796bff9ef79ff2a0f4957aab5cc5b77e4b0"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def replay(folder):
    checkout = folder / "prism"
    subprocess.run(["git", "clone", "--quiet", "--no-local", "--no-checkout", str(ROOT), str(checkout)], check=True)
    subprocess.run(["git", "checkout", "--quiet", "--detach", FROZEN], cwd=checkout, check=True)
    for name in ("analytic", "nonlinear"):
        metadata = json.loads((PILOT / "raw" / f"{name}-metadata.json").read_text())
        script = PILOT / f"{name}.py"
        expected = metadata.get("source_sha256") or metadata["implementation_sha256"]
        if metadata["input_commit"] != FROZEN or digest(script) != expected:
            raise ValueError(f"{name}: implementation or prediction differs from deposit")
        target = checkout / "research/R01-qcd" / script.name
        shutil.copyfile(script, target)
        output = folder / name
        args = ["--out"] if name == "nonlinear" else []
        subprocess.run([sys.executable, target, *args, output], cwd=checkout, check=True)
        for file, checksum in metadata["output_sha256"].items():
            if digest(PILOT / "raw" / file) != checksum or digest(output / file) != checksum:
                raise ValueError(f"{file}: archive or replay differs from recorded bytes")
        print(f"{name}: implementation, archive and replay hashes verified")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        replay(Path(folder))
