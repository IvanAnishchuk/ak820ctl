#!/usr/bin/env python3
"""Antigravity Stop hook: ensure CHANGELOG.md is updated on feature branches.

Refuses to end the turn (returns ``{"decision": "continue", ...}``) when commits
on a feature branch touch behavior-affecting paths (``src/`` or ``scripts/``)
without updating ``CHANGELOG.md``.

Skipped silently on:
- ``continuationActive`` already True (prevents looping)
- non-normal termination (user cancel, error, max invocations)
- ``main`` branch or detached HEAD
- branches with no commits ahead of ``main``
- branches touching only docs/tests/config (no ``src/`` or ``scripts/`` diffs)
"""

import json
import shutil
import subprocess
import sys
from pathlib import Path


def _git(args: list[str], cwd: Path) -> str:
    git = shutil.which("git")
    if git is None:
        return ""
    proc = subprocess.run(
        [git, *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )
    return proc.stdout.strip() if proc.returncode == 0 else ""


def _repo_root(payload: dict[str, object]) -> Path | None:
    cwd_val = payload.get("cwd")
    fallback = Path(__file__).resolve().parent
    start = Path(cwd_val) if isinstance(cwd_val, str) and cwd_val else fallback
    if not start.is_dir():
        start = fallback
    top = _git(["rev-parse", "--show-toplevel"], start)
    return Path(top) if top else None


def main() -> int:
    try:
        raw = sys.stdin.read()
        payload: dict[str, object] = json.loads(raw) if raw.strip() else {}
    except json.JSONDecodeError:
        payload = {}

    if payload.get("continuationActive"):
        sys.stdout.write("{}\n")
        return 0

    term_reason = payload.get("terminationReason")
    if isinstance(term_reason, str) and term_reason and term_reason != "NO_TOOL_CALL":
        sys.stdout.write("{}\n")
        return 0

    root = _repo_root(payload)
    if root is None:
        sys.stdout.write("{}\n")
        return 0

    branch = _git(["branch", "--show-current"], root)
    if not branch or branch == "main":
        sys.stdout.write("{}\n")
        return 0

    changed_raw = _git(["diff", "--name-only", "main...HEAD"], root)
    changed = [line for line in changed_raw.splitlines() if line]
    if not changed or "CHANGELOG.md" in changed:
        sys.stdout.write("{}\n")
        return 0

    behavior = [path for path in changed if path.startswith(("src/", "scripts/"))]
    if not behavior:
        sys.stdout.write("{}\n")
        return 0

    listed = "\n".join(f"  - {path}" for path in behavior)
    reason = (
        f"CHANGELOG.md was not updated, but branch '{branch}' changes:\n"
        f"{listed}\n\n"
        "Add an entry under ## [Unreleased] in CHANGELOG.md "
        "(Added / Changed / Fixed / Removed) and commit it before finishing."
    )
    sys.stdout.write(json.dumps({"decision": "continue", "reason": reason}) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
