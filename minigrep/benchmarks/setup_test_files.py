"""Generate test files for benchmarking."""

import os
import random


def generate_python_file(filepath: str, lines: int = 500):
    """Generate a realistic Python file."""
    content = []

    imports = [
        "import os",
        "import sys",
        "import json",
        "from typing import List, Dict",
        "import subprocess",
    ]

    content.extend(random.sample(imports, min(5, len(imports))))
    content.append("")

    for i in range(lines - 10):
        if random.random() < 0.1:
            content.append(f"def function_{i}():")
            content.append(f"    # TODO: implement function_{i}")
            content.append(f"    result = {random.randint(1, 1000)}")
            content.append(f"    return result")
            content.append("")
        elif random.random() < 0.05:
            content.append(f"class Class_{i}:")
            content.append(f"    def __init__(self):")
            content.append(f"        self.value = {random.randint(1, 100)}")
            content.append("")
        elif random.random() < 0.3:
            content.append(f"# Comment line {i}")
        else:
            var_name = f"var_{random.randint(1, 1000)}"
            content.append(f"{var_name} = {random.randint(1, 1000)}")

    with open(filepath, "w") as f:
        f.write("\n".join(content))


def generate_js_file(filepath: str, lines: int = 300):
    """Generate a JavaScript file."""
    content = []

    for i in range(lines):
        if random.random() < 0.15:
            content.append(f"function function_{i}() {{")
            content.append(f"  // TODO: implement")
            content.append(f"  return {random.randint(1, 100)};")
            content.append("}")
            content.append("")
        elif random.random() < 0.1:
            content.append(f"const var_{i} = {random.randint(1, 1000)};")
        elif random.random() < 0.05:
            content.append(f"export function export_{i}() {{")
            content.append(f"  return '{random.choice(['data', 'value', 'result'])}';")
            content.append("}")
            content.append("")
        else:
            content.append(f"// Comment {i}")

    with open(filepath, "w") as f:
        f.write("\n".join(content))


def generate_markdown_file(filepath: str, lines: int = 200):
    """Generate a Markdown file."""
    content = []

    content.append(f"# Document Title")
    content.append("")

    for i in range(lines - 5):
        if random.random() < 0.1:
            content.append(f"## Section {i}")
            content.append("")
        elif random.random() < 0.05:
            content.append(f"- List item {i}")
        elif random.random() < 0.02:
            content.append(f"```python")
            content.append(f"print('code example')")
            content.append(f"```")
            content.append("")
        else:
            content.append(f"Regular paragraph content line {i}.")

    with open(filepath, "w") as f:
        f.write("\n".join(content))


def generate_yaml_file(filepath: str, lines: int = 50):
    """Generate a YAML config file."""
    content = [
        "version: '1.0'",
        "name: config_file",
        "",
        "settings:",
        "  debug: true",
        "  timeout: 30",
        "",
        "items:",
    ]

    for i in range(lines - 10):
        content.append(f"  - item_{i}")
        content.append(f"    value: {random.randint(1, 100)}")

    with open(filepath, "w") as f:
        f.write("\n".join(content))


def generate_json_file(filepath: str, lines: int = 30):
    """Generate a JSON data file."""
    import json

    data = {
        "version": "1.0",
        "items": [
            {
                "id": i,
                "name": f"item_{i}",
                "value": random.randint(1, 1000),
                "tags": random.sample(["tag1", "tag2", "tag3", "tag4"], 2),
            }
            for i in range(lines - 10)
        ],
    }

    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)


def main():
    """Generate test directory structure."""
    base_dir = "benchmark_test"

    print(f"Generating test files in {base_dir}/...")

    os.makedirs(base_dir, exist_ok=True)

    src_dir = os.path.join(base_dir, "src")
    os.makedirs(src_dir, exist_ok=True)
    print(f"Generating 3000 Python files in src/...")
    for i in range(3000):
        filepath = os.path.join(src_dir, f"module_{i:04d}.py")
        generate_python_file(filepath, 500)

    lib_dir = os.path.join(base_dir, "lib")
    os.makedirs(lib_dir, exist_ok=True)
    print(f"Generating 2000 JavaScript files in lib/...")
    for i in range(2000):
        filepath = os.path.join(lib_dir, f"script_{i:04d}.js")
        generate_js_file(filepath, 300)

    docs_dir = os.path.join(base_dir, "docs")
    os.makedirs(docs_dir, exist_ok=True)
    print(f"Generating 1000 Markdown files in docs/...")
    for i in range(1000):
        filepath = os.path.join(docs_dir, f"doc_{i:04d}.md")
        generate_markdown_file(filepath, 200)

    config_dir = os.path.join(base_dir, "config")
    os.makedirs(config_dir, exist_ok=True)
    print(f"Generating 500 YAML files in config/...")
    for i in range(500):
        filepath = os.path.join(config_dir, f"config_{i:04d}.yaml")
        generate_yaml_file(filepath, 50)

    print(f"Generating 500 JSON files in config/...")
    for i in range(500):
        filepath = os.path.join(config_dir, f"data_{i:04d}.json")
        generate_json_file(filepath, 30)

    total_files = 3000 + 2000 + 1000 + 500 + 500
    print(f"\nComplete! Generated {total_files} test files")
    print(
        f"Total lines: ~{3000 * 500 + 2000 * 300 + 1000 * 200 + 500 * 50 + 500 * 30:,}"
    )


if __name__ == "__main__":
    main()
