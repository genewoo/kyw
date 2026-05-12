"""Unit tests for ignore list and scanner."""

import tempfile
from pathlib import Path

from kyw.scanner import get_dir_size, is_ignored, scan_workspace
from kyw.config import DEFAULT_LANGUAGE_RULES


def test_ignore_exact_match():
    assert is_ignored("cabital", ["cabital", "italki"]) is True


def test_ignore_no_match():
    assert is_ignored("dspy", ["cabital", "italki"]) is False


def test_ignore_glob():
    assert is_ignored("code-together.worktrees", ["*.worktrees"]) is True


def test_ignore_glob_no_match():
    assert is_ignored("code-together", ["*.worktrees"]) is False


def test_ignore_empty_list():
    assert is_ignored("anything", []) is False


def test_scan_respects_ignore():
    with tempfile.TemporaryDirectory() as d:
        # Create projects
        (Path(d) / "keep").mkdir()
        (Path(d) / "keep" / "go.mod").touch()
        (Path(d) / "skip_me").mkdir()
        (Path(d) / "skip_me" / "go.mod").touch()

        projects = scan_workspace([d], ["skip_me"], DEFAULT_LANGUAGE_RULES)
        names = [p["name"] for p in projects]
        assert "keep" in names
        assert "skip_me" not in names


def test_scan_detects_language():
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "aproject").mkdir()
        (Path(d) / "aproject" / "pyproject.toml").touch()

        projects = scan_workspace([d], [], DEFAULT_LANGUAGE_RULES)
        assert len(projects) == 1
        assert projects[0]["language"] == "python"


def test_scan_skips_hidden_dirs():
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / ".hidden").mkdir()
        (Path(d) / ".hidden" / "go.mod").touch()
        (Path(d) / "visible").mkdir()
        (Path(d) / "visible" / "go.mod").touch()

        projects = scan_workspace([d], [], DEFAULT_LANGUAGE_RULES)
        names = [p["name"] for p in projects]
        assert "visible" in names
        assert ".hidden" not in names


def test_get_dir_size_normal():
    with tempfile.TemporaryDirectory() as d:
        sub = Path(d) / "project" / "src"
        sub.mkdir(parents=True)
        (sub / "main.py").write_bytes(b"x" * 100)
        (Path(d) / "project" / "readme.md").write_bytes(b"y" * 50)
        assert get_dir_size(Path(d) / "project") == 150


def test_get_dir_size_empty():
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "empty").mkdir()
        assert get_dir_size(Path(d) / "empty") == 0


def test_get_dir_size_nonexistent():
    assert get_dir_size(Path("/nonexistent/path")) == 0
