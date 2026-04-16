# minigrep - Minimal ripgrep Clone

A minimal ripgrep clone demonstrating **Nuitka vs PyInstaller** compilation and packaging.

## Purpose

This tool demonstrates two key aspects of Python compilation:

1. **Dependency Bundling**: How external packages (rich) and data files are bundled into executables
2. **Performance Comparison**: The speed difference between PyInstaller (bytecode packaging) and Nuitka (C compilation)

## Installation

```bash
cd minigrep
uv venv --python 3.12
uv pip install -e . --group dev
```

## Usage

```bash
# Basic search
uv run minigrep "pattern" ./path

# Case-insensitive search
uv run minigrep -i "todo" ./src

# Filter by file type
uv run minigrep -t py "def" ./src

# Show only filenames
uv run minigrep -l "import" ./lib

# Show match counts
uv run minigrep -c "function" ./src

# Context lines
uv run minigrep -C 3 "error" ./logs
```

## Features

- Regex pattern matching
- Recursive directory traversal (pure Python, no os.walk)
- File extension filtering (`-t`)
- Case-insensitive search (`-i`)
- Colored output with rich
- Files-only mode (`-l`)
- Match count mode (`-c`)
- Context lines (`-C`)
- Bundled ignore patterns (.git, __pycache__, node_modules, etc.)

## Building

### PyInstaller

```bash
./pyinstaller_build.sh
./dist/minigrep-pyinstaller "pattern" ./path
```

### Nuitka

```bash
./nuitka_build.sh
./minigrep-nuitka.dist/minigrep-nuitka "pattern" ./path
```

### Clean

```bash
./clean.sh
```

Removes generated build directories, packaged binaries, `*.spec` files, `__pycache__` folders, and `.pyc` files.

## Benchmarking

```bash
cd benchmarks
python setup_test_files.py  # Generate 7000 test files (~3.5M lines)
./run_benchmark.sh           # Compare Python vs PyInstaller vs Nuitka
```

Expected results:
- Python (uv run): 4-5 seconds
- PyInstaller: 4-5 seconds (minimal overhead)
- Nuitka: 1-2 seconds (2-4x faster on pure Python loops)

## Project Structure

```
minigrep/
├── minigrep/           # Python package (~240 lines)
│   ├── cli.py          # CLI interface
│   ├── searcher.py     # Search logic
│   ├── walker.py       # Directory traversal (pure Python)
│   ├── matcher.py      # Pattern matching
│   └── config.py       # Ignore patterns loader
├── data/
│   └── default_ignores.txt  # Bundled data
├── tests/              # Unit tests (18 tests)
├── benchmarks/         # Performance testing
├── pyproject.toml      # uv project config
├── nuitka_build.sh
└── pyinstaller_build.sh
```

## Demo Highlights

### Dependency Bundling
- `rich` library bundled in both binaries
- `default_ignores.txt` data file included
- Works on clean systems without Python installed

### Performance Comparison
- Pure Python directory traversal (no os.walk C optimization)
- Shows Nuitka's loop optimization benefit
- Easy to benchmark with generated test files

## Dependencies

Runtime: `rich>=13.0.0`

Dev: `pytest`, `nuitka`, `pyinstaller`
