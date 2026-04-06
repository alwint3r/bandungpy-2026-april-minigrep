"""Pattern matching with regex support."""

import re
from typing import Callable


def compile_pattern(
    pattern: str, ignore_case: bool = False
) -> Callable[[str], list[tuple[int, int]]]:
    """Compile a pattern into a matcher function.

    Args:
        pattern: Regex pattern string
        ignore_case: Whether to ignore case

    Returns:
        Function that takes a line and returns list of (start, end) match positions
    """
    flags = re.IGNORECASE if ignore_case else 0
    compiled = re.compile(pattern, flags)

    def matcher(line: str) -> list[tuple[int, int]]:
        """Find all matches in a line."""
        matches = []
        for match in compiled.finditer(line):
            matches.append((match.start(), match.end()))
        return matches

    return matcher


def match_line(
    line: str, matcher: Callable[[str], list[tuple[int, int]]]
) -> list[tuple[int, int]]:
    """Apply a matcher to a line.

    Args:
        line: Text line to match
        matcher: Matcher function from compile_pattern

    Returns:
        List of (start, end) positions of matches
    """
    return matcher(line)
