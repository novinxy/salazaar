import argparse
from pathlib import Path
import shutil
import subprocess


PYTHON_VERSIONS = ("3.11", "3.12", "3.13", "3.14", "3.15")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the test suite on supported Python versions using uv.")
    parser.add_argument(
        "--python", choices=PYTHON_VERSIONS, action="append", help="Test only this version (repeatable)."
    )
    args = parser.parse_args()

    uv = shutil.which("uv")
    if uv is None:
        parser.error("uv is required; install it before running this script.")

    results: list[tuple[str, int]] = []
    for version in args.python or PYTHON_VERSIONS:
        print(f"\n=== Python {version} ===", flush=True)
        result = subprocess.run(
            [
                uv,
                "run",
                "--isolated",
                "--locked",
                "--python",
                version,
                "python",
                "-m",
                "pytest",
                "-W",
                "default::DeprecationWarning",
            ],
            cwd=Path(__file__).resolve().parent.parent,
            check=False,
        )
        results.append((version, result.returncode))

    print("\n=== Summary ===", flush=True)
    for version, returncode in results:
        status = "PASS" if returncode == 0 else f"FAIL (exit {returncode})"
        print(f"Python {version}: {status}", flush=True)
    return int(any(returncode != 0 for _, returncode in results))


if __name__ == "__main__":
    raise SystemExit(main())
