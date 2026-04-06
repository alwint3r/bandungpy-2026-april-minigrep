#!/bin/bash
# Benchmark runner for minigrep

set -e

echo "=== minigrep Benchmark ==="
echo ""

# Setup test files if not exist
if [ ! -d "benchmark_test" ]; then
    echo "Setting up test files..."
    python benchmarks/setup_test_files.py
    echo ""
fi

# Pattern to search
PATTERN="function"
SEARCH_PATH="./benchmark_test"

echo "Search pattern: $PATTERN"
echo "Search path: $SEARCH_PATH"
echo ""

# Run Python version
echo "=== Python (uv run) ==="
/usr/bin/time -l uv run minigrep "$PATTERN" "$SEARCH_PATH" > /dev/null || true
echo ""

# Run PyInstaller version
if [ -f "dist/minigrep-pyinstaller" ]; then
    echo "=== PyInstaller ==="
    /usr/bin/time -l ./dist/minigrep-pyinstaller "$PATTERN" "$SEARCH_PATH" > /dev/null || true
    echo ""
else
    echo "PyInstaller binary not found. Run ./pyinstaller_build.sh first"
fi

# Run Nuitka version
if [ -f "minigrep-nuitka" ]; then
    echo "=== Nuitka ==="
    /usr/bin/time -l ./minigrep-nuitka "$PATTERN" "$SEARCH_PATH" > /dev/null || true
    echo ""
else
    echo "Nuitka binary not found. Run ./nuitka_build.sh first"
fi

echo ""
echo "=== Binary Sizes ==="
if [ -f "dist/minigrep-pyinstaller" ]; then
    ls -lh dist/minigrep-pyinstaller
fi
if [ -f "minigrep-nuitka" ]; then
    ls -lh minigrep-nuitka
fi