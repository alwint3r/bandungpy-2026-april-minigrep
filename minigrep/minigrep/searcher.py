"""File search logic with context support."""

from typing import Callable, Generator


def search_file(
    filepath: str,
    matcher: Callable[[str], list[tuple[int, int]]],
    context_lines: int = 0,
) -> list[dict]:
    """Search a single file for matches.

    Args:
        filepath: Path to file
        matcher: Pattern matcher function
        context_lines: Number of context lines before/after matches

    Returns:
        List of match dictionaries with 'line_num', 'line', 'matches', 'context_before', 'context_after'
    """
    results = []
    context_before = []

    try:
        with open(filepath, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()
    except (IOError, OSError):
        return results

    for i, line in enumerate(lines, start=1):
        line = line.rstrip("\n\r")
        matches = matcher(line)

        if matches:
            context_after = []
            if context_lines > 0:
                for j in range(i, min(i + context_lines, len(lines))):
                    context_after.append(lines[j].rstrip("\n\r"))

            results.append(
                {
                    "line_num": i,
                    "line": line,
                    "matches": matches,
                    "context_before": list(context_before),
                    "context_after": context_after,
                }
            )

        context_before.append(line)
        if len(context_before) > context_lines:
            context_before.pop(0)

    return results


def search_files(
    filepaths: Generator[str, None, None],
    matcher: Callable[[str], list[tuple[int, int]]],
    context_lines: int = 0,
    files_only: bool = False,
    count_only: bool = False,
) -> Generator[dict, None, None]:
    """Search multiple files for matches.

    Args:
        filepaths: Generator of file paths
        matcher: Pattern matcher function
        context_lines: Number of context lines
        files_only: Only return filenames (not match details)
        count_only: Only return match counts

    Yields:
        Match dictionaries with 'filepath' and match data
    """
    for filepath in filepaths:
        results = search_file(filepath, matcher, context_lines)

        if results:
            if files_only:
                yield {"filepath": filepath, "type": "filename"}
            elif count_only:
                yield {"filepath": filepath, "count": len(results), "type": "count"}
            else:
                yield {"filepath": filepath, "matches": results, "type": "matches"}
