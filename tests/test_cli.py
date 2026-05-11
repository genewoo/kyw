"""Integration tests for CLI commands."""

import tempfile
from pathlib import Path
from unittest.mock import patch
import sys

from kyw.cli import main


def _setup_workspace(tmp_dir):
    """Create a fake workspace with a few projects."""
    ws = Path(tmp_dir) / "workspaces"
    ws.mkdir()

    go_proj = ws / "mygo"
    go_proj.mkdir()
    (go_proj / "go.mod").touch()

    py_proj = ws / "mylib"
    py_proj.mkdir()
    (py_proj / "pyproject.toml").touch()

    return ws


def test_scan_output(capsys):
    with tempfile.TemporaryDirectory() as d:
        ws = _setup_workspace(d)
        with patch("sys.argv", ["kyw", "scan", "--path", str(ws)]):
            main()
        out = capsys.readouterr().out
        assert "mygo" in out
        assert "go" in out
        assert "mylib" in out
        assert "python" in out
        assert "Total:" in out


def test_suggest_output(capsys):
    with tempfile.TemporaryDirectory() as d:
        ws = _setup_workspace(d)
        with patch("sys.argv", ["kyw", "suggest", "--path", str(ws)]):
            main()
        out = capsys.readouterr().out
        assert "mygo" in out
        assert "go/" in out
        assert "mylib" in out
        assert "python/" in out


def test_move_dry_run(capsys):
    with tempfile.TemporaryDirectory() as d:
        ws = _setup_workspace(d)
        with patch("sys.argv", ["kyw", "move", "--path", str(ws)]):
            main()
        out = capsys.readouterr().out
        assert "DRY RUN" in out
        assert "mygo" in out
        # Verify nothing actually moved
        assert (ws / "mygo").exists()


def test_move_confirm():
    with tempfile.TemporaryDirectory() as d:
        ws = _setup_workspace(d)
        with patch("sys.argv", ["kyw", "move", "--path", str(ws), "--confirm"]):
            main()
        # Project should have moved
        assert not (ws / "mygo").exists()
        assert (ws.parent / "go" / "mygo").exists()
        assert (ws.parent / "go" / "mygo" / "go.mod").exists()
