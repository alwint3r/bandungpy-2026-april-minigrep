"""Tests for file searcher."""

import os
import tempfile
from minigrep.matcher import compile_pattern
from minigrep.searcher import search_file, search_files


def test_search_file_basic():
    with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".py") as f:
        f.write("def hello():\n")
        f.write("    print('hello')\n")
        f.write("def world():\n")
        f.write("    print('world')\n")
        temp_path = f.name

    matcher = compile_pattern("def")
    results = search_file(temp_path, matcher)

    assert len(results) == 2
    assert results[0]["line_num"] == 1
    assert results[1]["line_num"] == 3

    os.unlink(temp_path)


def test_search_file_with_context():
    with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".py") as f:
        f.write("line 1\n")
        f.write("line 2\n")
        f.write("TARGET line\n")
        f.write("line 4\n")
        f.write("line 5\n")
        temp_path = f.name

    matcher = compile_pattern("TARGET")
    results = search_file(temp_path, matcher, context_lines=2)

    assert len(results) == 1
    assert results[0]["line_num"] == 3
    assert len(results[0]["context_before"]) == 2
    assert len(results[0]["context_after"]) == 2
    assert results[0]["context_before"][0] == "line 1"
    assert results[0]["context_after"][0] == "line 4"

    os.unlink(temp_path)


def test_search_files_generator():
    with tempfile.TemporaryDirectory() as tmpdir:
        file1 = os.path.join(tmpdir, "test1.py")
        file2 = os.path.join(tmpdir, "test2.py")

        with open(file1, "w") as f:
            f.write("import os\n")

        with open(file2, "w") as f:
            f.write("import sys\n")

        def file_gen():
            yield file1
            yield file2

        matcher = compile_pattern("import")
        results = list(search_files(file_gen(), matcher))

        assert len(results) == 2
        assert results[0]["filepath"] == file1
        assert results[1]["filepath"] == file2


def test_search_files_files_only():
    with tempfile.TemporaryDirectory() as tmpdir:
        file1 = os.path.join(tmpdir, "test1.py")

        with open(file1, "w") as f:
            f.write("import os\nimport sys\n")

        def file_gen():
            yield file1

        matcher = compile_pattern("import")
        results = list(search_files(file_gen(), matcher, files_only=True))

        assert len(results) == 1
        assert results[0]["filepath"] == file1
        assert results[0]["type"] == "filename"


def test_search_files_count_only():
    with tempfile.TemporaryDirectory() as tmpdir:
        file1 = os.path.join(tmpdir, "test1.py")

        with open(file1, "w") as f:
            f.write("import os\nimport sys\nimport json\n")

        def file_gen():
            yield file1

        matcher = compile_pattern("import")
        results = list(search_files(file_gen(), matcher, count_only=True))

        assert len(results) == 1
        assert results[0]["filepath"] == file1
        assert results[0]["count"] == 3
        assert results[0]["type"] == "count"
