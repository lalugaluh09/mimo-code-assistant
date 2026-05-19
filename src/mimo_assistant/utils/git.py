"""Git utilities for code assistant."""

from __future__ import annotations

import subprocess
from pathlib import Path


def get_staged_diff() -> str:
    """Get the diff of staged changes."""
    result = subprocess.run(
        ["git", "diff", "--cached"],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def get_diff(ref: str = "HEAD~1..HEAD") -> str:
    """Get diff between refs."""
    result = subprocess.run(
        ["git", "diff", ref],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout


def get_repo_root() -> Path | None:
    """Get the git repository root directory."""
    try:
        result = subprocess.run(
            ["git", "rev-parse", "--show-toplevel"],
            capture_output=True,
            text=True,
            check=True,
        )
        return Path(result.stdout.strip())
    except subprocess.CalledProcessError:
        return None


def get_current_branch() -> str:
    """Get the current git branch name."""
    result = subprocess.run(
        ["git", "rev-parse", "--abbrev-ref", "HEAD"],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.strip()
