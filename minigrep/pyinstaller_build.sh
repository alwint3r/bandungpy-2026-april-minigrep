#!/bin/bash
# Build minigrep with PyInstaller

set -e

echo "Building minigrep with PyInstaller..."

# Clean previous build
./clean.sh

# Build with PyInstaller
uv run pyinstaller \
	--onefile \
  --name minigrep-pyinstaller \
  --add-data "data:." \
  --hidden-import rich \
  --hidden-import rich.console \
  --hidden-import rich.syntax \
  minigrep/__main__.py

echo "Build complete: dist/minigrep-pyinstaller"
ls -lh dist/minigrep-pyinstaller
