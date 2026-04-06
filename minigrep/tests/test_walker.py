"""Tests for directory walker."""

import os
import tempfile
from minigrep.walker import walk_directory, should_ignore, is_binary_file


def test_should_ignore_exact_match():
    assert should_ignore("/path/.git", [".git"])
    assert should_ignore("/path/__pycache__", ["__pycache__"])


def test_should_ignore_wildcard():
    assert should_ignore("/path/file.pyc", ["*.pyc"])
    assert should_ignore("/path/file.pyo", ["*.pyo"])


def test_should_not_ignore():
    assert not should_ignore("/path/main.py", ["*.pyc"])
    assert not should_ignore("/path/src", [".git"])


def test_is_binary_file():
    with tempfile.NamedTemporaryFile(mode="wb", delete=False) as f:
        f.write(b"Hello\x00World")
        temp_path = f.name

    assert is_binary_file(temp_path)
    os.unlink(temp_path)


def test_is_not_binary_file():
    with tempfile.NamedTemporaryFile(mode="w", delete=False) as f:
        f.write("Hello World")
        temp_path = f.name

    assert not is_binary_file(temp_path)
    os.unlink(temp_path)


def test_walk_directory_basic():
    with tempfile.TemporaryDirectory() as tmpdir:
        test_file = os.path.join(tmpdir, "test.py")
        with open(test_file, "w") as f:
            f.write("print('hello')")

        files = list(walk_directory(tmpdir, []))
        assert test_file in files


def test_walk_directory_with_ignore():
    with tempfile.TemporaryDirectory() as tmpdir:
        git_dir = os.path.join(tmpdir, ".git")
        os.makedirs(git_dir)

        test_file = os.path.join(tmpdir, "test.py")
        with open(test_file, "w") as f:
            f.write("print('hello')")

        files = list(walk_directory(tmpdir, [".git"]))
        assert test_file in files
        assert not any(".git" in f for f in files)
