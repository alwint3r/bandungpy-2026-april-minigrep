"""Tests for pattern matcher."""

from minigrep.matcher import compile_pattern, match_line


def test_compile_pattern_basic():
    matcher = compile_pattern("hello")
    matches = match_line("hello world", matcher)
    assert len(matches) == 1
    assert matches[0] == (0, 5)


def test_compile_pattern_regex():
    matcher = compile_pattern("def.*\(")
    matches = match_line("def my_function(arg):", matcher)
    assert len(matches) == 1
    assert matches[0][0] == 0


def test_compile_pattern_case_sensitive():
    matcher = compile_pattern("Hello")
    matches = match_line("hello world", matcher)
    assert len(matches) == 0

    matches = match_line("Hello world", matcher)
    assert len(matches) == 1


def test_compile_pattern_ignore_case():
    matcher = compile_pattern("hello", ignore_case=True)
    matches = match_line("HELLO world", matcher)
    assert len(matches) == 1

    matches = match_line("Hello World", matcher)
    assert len(matches) == 1


def test_match_line_multiple_matches():
    matcher = compile_pattern("test")
    matches = match_line("test this test here test", matcher)
    assert len(matches) == 3


def test_match_line_no_matches():
    matcher = compile_pattern("xyz")
    matches = match_line("hello world", matcher)
    assert len(matches) == 0
