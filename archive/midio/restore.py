"""Check out the original source commit corresponding to a midio-all revision."""

import argparse
import csv
import re
import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
STAGES = {"midio-5", "midio-pixel", "midio-best"}
SHA = re.compile(r"[0-9a-f]{40}")


def original_commit(revision):
    with (HERE / "commits.tsv").open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        if reader.fieldnames != ["stage", "original", "archived"]:
            raise ValueError("Unexpected header in commits.tsv")
        rows = list(reader)

    for row in rows:
        if row["original"] == revision.lower():
            return row

    result = subprocess.run(
        ["git", "-C", str(HERE), "rev-parse", "--verify", "--quiet",
         "--end-of-options", revision + "^{commit}"],
        capture_output=True, text=True,
    )
    if result.returncode:
        raise ValueError(f"Unknown archive revision or original commit: {revision}")
    for row in rows:
        if row["archived"] == result.stdout.strip():
            return row
    raise ValueError(f"No original commit is mapped to {revision}. Use a stage ref or a mapped commit.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", help="archived Git revision or full original commit SHA")
    parser.add_argument("destination", type=Path, help="new or empty checkout directory")
    parser.add_argument("--source", type=Path, help="fetch from a local upstream repository")
    args = parser.parse_args()

    row = original_commit(args.revision)
    stage, commit = row["stage"], row["original"]
    if stage not in STAGES or not SHA.fullmatch(commit or ""):
        raise ValueError("Invalid source repository or commit in commits.tsv")
    source = f"https://github.com/aepler315/{stage}.git"
    if args.source is not None:
        source = str(args.source.expanduser().resolve(strict=True))

    target = args.destination.expanduser()
    if target.is_symlink() or (target.exists() and (not target.is_dir() or any(target.iterdir()))):
        raise ValueError(f"Destination must be a new or empty directory: {target}")
    target.mkdir(parents=True, exist_ok=True)
    # Reserve the repository before initializing it if two restores race.
    (target / ".git").mkdir()
    git = ["git", "-C", str(target.resolve())]
    try:
        subprocess.run([*git, "init", "--quiet"], check=True)
        subprocess.run([*git, "fetch", "--no-tags", "--depth=1", source, commit], check=True)
        subprocess.run([*git, "checkout", "--quiet", "--detach", commit], check=True)
        head = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()
        if head != commit:
            raise ValueError(f"Checkout verification failed in {target}: expected {commit}, got {head}")
    except subprocess.CalledProcessError as error:
        raise ValueError(f"Git {error.cmd[3]} failed. Partial checkout retained at {target}") from error
    print(f"Restored {stage}@{commit} to {target.resolve()}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        sys.exit(f"restore: {error}")
