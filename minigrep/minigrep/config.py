"""Load default ignore patterns from bundled file."""

import os


def load_default_ignores() -> list[str]:
    """Load default ignore patterns from bundled data file.

    Returns:
        List of ignore patterns (e.g., [".git", "*.pyc"])
    """
    patterns = []

    try:
        config_dir = os.path.dirname(__file__)
        data_file = os.path.join(config_dir, "..", "data", "default_ignores.txt")

        with open(data_file, "r") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    patterns.append(line)
    except (FileNotFoundError, IOError):
        pass

    return patterns
