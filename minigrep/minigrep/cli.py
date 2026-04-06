"""CLI interface for minigrep."""

import argparse
import sys
from typing import Callable

from rich.console import Console

from minigrep.config import load_default_ignores
from minigrep.matcher import compile_pattern
from minigrep.searcher import search_files
from minigrep.walker import walk_directory


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Minimal ripgrep clone for demonstrating Nuitka vs PyInstaller",
        prog="minigrep",
    )

    parser.add_argument("pattern", help="Search pattern (regex)")

    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="Path to search (default: current directory)",
    )

    parser.add_argument(
        "-i", "--ignore-case", action="store_true", help="Case-insensitive search"
    )

    parser.add_argument(
        "-t", "--type", dest="file_type", help="File extension filter (e.g., py, js)"
    )

    parser.add_argument(
        "-l",
        "--files-only",
        action="store_true",
        help="Show only filenames with matches",
    )

    parser.add_argument(
        "-c", "--count", action="store_true", help="Show match count per file"
    )

    parser.add_argument(
        "-C",
        type=int,
        default=0,
        dest="context",
        help="Number of context lines (before and after)",
    )

    return parser.parse_args()


def filter_by_type(filepath: str, file_type: str | None) -> bool:
    """Check if file matches the type filter."""
    if not file_type:
        return True

    ext = file_type if file_type.startswith(".") else f".{file_type}"
    return filepath.endswith(ext)


def main() -> None:
    """Main entry point."""
    args = parse_args()
    console = Console()

    ignore_patterns = load_default_ignores()

    matcher = compile_pattern(args.pattern, args.ignore_case)

    filepaths = walk_directory(args.path, ignore_patterns)

    if args.file_type:
        filepaths = (fp for fp in filepaths if filter_by_type(fp, args.file_type))

    results = search_files(
        filepaths,
        matcher,
        context_lines=args.context,
        files_only=args.files_only,
        count_only=args.count,
    )

    current_file = None

    for result in results:
        filepath = result["filepath"]

        if args.files_only:
            console.print(filepath)
        elif args.count:
            console.print(f"[bold green]{filepath}[/bold green]: {result['count']}")
        else:
            if filepath != current_file:
                console.print(f"\n[bold green]{filepath}[/bold green]")
                current_file = filepath

            for match in result["matches"]:
                line_num = match["line_num"]
                line = match["line"]
                matches = match["matches"]
                context_before = match.get("context_before", [])
                context_after = match.get("context_after", [])

                for ctx_line in context_before:
                    console.print(f"  [dim]{ctx_line}[/dim]")

                if matches:
                    last_end = 0
                    output_parts = []

                    for start, end in matches:
                        if start > last_end:
                            output_parts.append(line[last_end:start])
                        output_parts.append(f"[bold red]{line[start:end]}[/bold red]")
                        last_end = end

                    if last_end < len(line):
                        output_parts.append(line[last_end:])

                    console.print(
                        f"[yellow]{line_num}[/yellow]:" + "".join(output_parts)
                    )
                else:
                    console.print(f"[yellow]{line_num}[/yellow]:{line}")

                for ctx_line in context_after:
                    console.print(f"  [dim]{ctx_line}[/dim]")


if __name__ == "__main__":
    main()
