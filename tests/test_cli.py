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


def _mock_config(target_dir):
    """Return a config dict with the given target."""
    return {
        "target": str(target_dir),
        "ignore": [],
        "language_rules": {
            "go": {"markers": ["go.mod"]},
            "python": {"markers": ["pyproject.toml", "requirements.txt", "setup.py"]},
            "node": {"markers": ["package.json"]},
            "rust": {"markers": ["Cargo.toml"]},
            "java": {"markers": ["pom.xml", "build.gradle"]},
        },
        "unknown_bucket": "misc",
    }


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
        target = Path(d) / "repos"
        config = _mock_config(target)
        with patch("sys.argv", ["kyw", "suggest", "--path", str(ws)]), \
             patch("kyw.cli.load", return_value=config):
            main()
        out = capsys.readouterr().out
        assert "mygo" in out
        assert "go/" in out
        assert "mylib" in out
        assert "python/" in out


def test_move_dry_run(capsys):
    with tempfile.TemporaryDirectory() as d:
        ws = _setup_workspace(d)
        target = Path(d) / "repos"
        config = _mock_config(target)
        with patch("sys.argv", ["kyw", "move", "--path", str(ws)]), \
             patch("kyw.cli.load", return_value=config):
            main()
        out = capsys.readouterr().out
        assert "DRY RUN" in out
        assert "mygo" in out
        # Verify nothing actually moved
        assert (ws / "mygo").exists()


def test_move_confirm():
    with tempfile.TemporaryDirectory() as d:
        ws = _setup_workspace(d)
        target = Path(d) / "repos"
        config = _mock_config(target)
        with patch("sys.argv", ["kyw", "move", "--path", str(ws), "--confirm"]), \
             patch("kyw.cli.load", return_value=config):
            main()
        # Project should have moved to target/go/mygo
        assert not (ws / "mygo").exists()
        assert (target / "go" / "mygo").exists()
        assert (target / "go" / "mygo" / "go.mod").exists()
