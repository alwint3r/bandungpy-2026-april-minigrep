#!/bin/bash
# Build minigrep with Nuitka

set -e

echo "Building minigrep with Nuitka..."

# Clean previous build
rm -rf minigrep-nuitka.build minigrep-nuitka.dist minigrep-nuitka.onefile-build

# Build with Nuitka
uv run nuitka \
  --standalone \
  --onefile \
  --follow-imports \
  --include-package=rich \
  --include-data-dir=data=data \
  --output-filename=minigrep-nuitka \
  --lto=yes \
  --python-flag=nosite \
  --noinclude-unittest-mode=error \
  --noinclude-pydoc-mode=error \
  minigrep

echo "Build complete: minigrep-nuitka"
ls -lh minigrep-nuitka