"""Exercise the committed PRISM workflow in a temporary local clone."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[2]
UPSTREAM = "submodules/research-boilerplate"


def run(cwd, *args, must_pass=True):
    result = subprocess.run(args, cwd=cwd, capture_output=True, encoding="utf-8",
                            errors="replace", env={**os.environ, "PYTHONUTF8": "1"})
    if (result.returncode == 0) != must_pass:
        raise RuntimeError(f"{args} returned {result.returncode}\n{result.stdout}\n{result.stderr}")
    print(f"{result.returncode}: {' '.join(map(str, args))}")
    return result.stdout.strip()


def verify(checkout):
    run(ROOT, "git", "clone", "--quiet", "--no-local", str(ROOT), str(checkout))
    run(checkout, "git", "-c", "protocol.file.allow=always", "-c",
        f"submodule.{UPSTREAM}.url={(ROOT / UPSTREAM).as_posix()}",
        "submodule", "update", "--init", "--", UPSTREAM)
    gate = (sys.executable, "workflow/run.py")
    run(checkout, *gate, "check")
    run(checkout, *gate, "test")
    if run(checkout, "git", "status", "--porcelain"):
        raise ValueError("Acceptance gates modified the clean checkout")
    source = checkout / "workflow/records/sources/S-0001.md"
    original = source.read_text(encoding="utf-8")
    lines = original.splitlines(keepends=True)
    index = next(i for i, line in enumerate(lines) if line.startswith("title:"))
    lines[index] = 'title: "Clean checkout source sentinel"\n'
    source.write_text("".join(lines), encoding="utf-8")
    run(checkout, *gate, "check", must_pass=False)
    run(checkout, *gate, "build")
    run(checkout, *gate, "check")
    if "Clean checkout source sentinel" not in (checkout / "workflow/REPORT.md").read_text(encoding="utf-8"):
        raise ValueError("The edited source title did not reach the generated report")
    source.write_text(original.replace("reading_level:", "invalid_field:", 1), encoding="utf-8")
    run(checkout, *gate, "build", must_pass=False)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        verify(Path(folder) / "prism")
