#!/usr/bin/env bash
# Remove generated build artifacts and caches.

set -euo pipefail

shopt -s nullglob

echo "Cleaning build artifacts..."

targets=(
  build
  dist
  *.build
  *.dist
  *.onefile-build
  *.spec
  minigrep-nuitka
  .pytest_cache
  benchmark_test
)

for target in "${targets[@]}"; do
  if [ -e "$target" ] || [ -L "$target" ]; then
    rm -rf -- "$target"
  fi
done

for root in minigrep tests benchmarks; do
  if [ -d "$root" ]; then
    find "$root" -type d -name '__pycache__' -prune -exec rm -rf {} +
    find "$root" -type f -name '*.pyc' -delete
  fi
done

echo "Clean complete."
