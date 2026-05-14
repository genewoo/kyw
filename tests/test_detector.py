"""Unit tests for language detection."""

import tempfile
from pathlib import Path

from kyw.detector import detect_language
from kyw.config import DEFAULT_LANGUAGE_RULES


def _make_project(tmp_dir, name, markers):
    """Helper: create a project dir with marker files."""
    project = Path(tmp_dir) / name
    project.mkdir()
    for marker in markers:
        (project / marker).touch()
    return project


def test_detect_go():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["go.mod"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "go"


def test_detect_python_pyproject():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["pyproject.toml"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "python"


def test_detect_python_requirements():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["requirements.txt"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "python"


def test_detect_python_setup():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["setup.py"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "python"


def test_detect_node():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["package.json"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "node"


def test_detect_rust():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["Cargo.toml"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "rust"


def test_detect_java_pom():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["pom.xml"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "java"


def test_detect_java_gradle():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["build.gradle"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "java"


def test_detect_kotlin():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["build.gradle.kts"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "kotlin"


def test_detect_cpp():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["CMakeLists.txt"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "cpp"


def test_detect_ruby():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["Gemfile"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "ruby"


def test_detect_php():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["composer.json"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "php"


def test_detect_swift():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["Package.swift"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "swift"


def test_detect_go_workspace():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["go.work"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "go"


def test_detect_python_pipfile():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["Pipfile"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "python"


def test_detect_priority_go_mod_over_workspace():
    """go.mod should win over go.work (go.mod is checked first)."""
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["go.mod", "go.work"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "go"


def test_detect_unknown():
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["README.md"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "unknown"


def test_detect_env_venv():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "myapp"
        p.mkdir()
        (p / ".venv").mkdir()
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "python"


def test_detect_env_venv_alt():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "myapp"
        p.mkdir()
        (p / "venv").mkdir()
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "python"


def test_detect_env_node_modules():
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "myapp"
        p.mkdir()
        (p / "node_modules").mkdir()
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "node"


def test_detect_marker_over_env():
    """Marker files should take priority over environment directories."""
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "myapp"
        p.mkdir()
        (p / "go.mod").touch()
        (p / ".venv").mkdir()
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "go"


def test_detect_priority_go_over_python():
    """go.mod should win over pyproject.toml (go is checked first)."""
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["go.mod", "pyproject.toml"])
        assert detect_language(p, DEFAULT_LANGUAGE_RULES) == "go"


def test_custom_rules():
    custom = {
        "ruby": {"markers": ["Gemfile"]},
        "python": {"markers": ["Pipfile"]},
    }
    with tempfile.TemporaryDirectory() as d:
        p = _make_project(d, "myapp", ["Gemfile"])
        assert detect_language(p, custom) == "ruby"
