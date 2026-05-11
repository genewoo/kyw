"""Configuration loading and defaults."""

import os
from pathlib import Path

import yaml


DEFAULT_CONFIG_DIR = Path.home() / ".config" / "kyw"
DEFAULT_CONFIG_PATH = DEFAULT_CONFIG_DIR / "config.yaml"

DEFAULT_LANGUAGE_RULES = {
    "go": {"markers": ["go.mod"]},
    "python": {"markers": ["pyproject.toml", "requirements.txt", "setup.py"]},
    "node": {"markers": ["package.json"]},
    "rust": {"markers": ["Cargo.toml"]},
    "java": {"markers": ["pom.xml", "build.gradle"]},
}

DEFAULT_CONFIG = {
    "scan_paths": [],
    "ignore": [],
    "language_rules": DEFAULT_LANGUAGE_RULES,
    "unknown_bucket": "misc",
}


def load(config_path=None):
    """Load config from YAML file, falling back to defaults."""
    path = Path(config_path) if config_path else DEFAULT_CONFIG_PATH
    config = dict(DEFAULT_CONFIG)

    if path.exists():
        with open(path) as f:
            user_config = yaml.safe_load(f) or {}
        config.update(user_config)
        # Merge language_rules deeply
        if "language_rules" in user_config:
            config["language_rules"] = {**DEFAULT_LANGUAGE_RULES, **user_config["language_rules"]}

    # Expand ~ in scan_paths
    config["scan_paths"] = [os.path.expanduser(p) for p in config.get("scan_paths", [])]

    return config


def init_config():
    """Create default config file. Returns the path."""
    DEFAULT_CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    if DEFAULT_CONFIG_PATH.exists():
        return DEFAULT_CONFIG_PATH, False

    with open(DEFAULT_CONFIG_PATH, "w") as f:
        yaml.dump(DEFAULT_CONFIG, f, default_flow_style=False, sort_keys=False)

    return DEFAULT_CONFIG_PATH, True
