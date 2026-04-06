"""Directory traversal with pure Python implementation."""

import os
import re
from typing import Generator


def should_ignore(path: str, ignore_patterns: list[str]) -> bool:
    """Check if a path matches any ignore pattern."""
    basename = os.path.basename(path)
    for pattern in ignore_patterns:
        if pattern.startswith("*."):
            if basename.endswith(pattern[1:]):
                return True
        elif basename == pattern:
            return True
        elif re.match(pattern.replace("*", ".*"), basename):
            return True
    return False


def is_binary_file(filepath: str) -> bool:
    """Check if a file is binary by looking for null bytes."""
    try:
        with open(filepath, "rb") as f:
            chunk = f.read(8192)
            return b"\x00" in chunk
    except (IOError, OSError):
        return True


def walk_directory(
    root_path: str,
    ignore_patterns: list[str],
    max_depth: int | None = None,
    follow_symlinks: bool = False,
) -> Generator[str, None, None]:
    """Walk directory tree manually using a stack.

    Pure Python implementation to demonstrate Nuitka's loop optimization.
    Does not use os.walk for that reason.

    Args:
        root_path: Starting directory path
        ignore_patterns: List of patterns to ignore (e.g., [".git", "*.pyc"])
        max_depth: Maximum depth to traverse (None for unlimited)
        follow_symlinks: Whether to follow symbolic links

    Yields:
        File paths (not directories)
    """
    root_path = os.path.abspath(root_path)
    stack = [(root_path, 0)]

    while stack:
        current_path, depth = stack.pop()

        if max_depth is not None and depth > max_depth:
            continue

        try:
            entries = os.listdir(current_path)
        except (PermissionError, OSError):
            continue

        for entry in entries:
            entry_path = os.path.join(current_path, entry)

            if should_ignore(entry_path, ignore_patterns):
                continue

            try:
                is_dir = os.path.isdir(entry_path)
                if is_dir and not follow_symlinks and os.path.islink(entry_path):
                    continue
            except (PermissionError, OSError):
                continue

            if is_dir:
                stack.append((entry_path, depth + 1))
            else:
                if not is_binary_file(entry_path):
                    yield entry_path
