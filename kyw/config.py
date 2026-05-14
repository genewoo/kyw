"""Configuration loading and defaults."""

import os
import sys
from pathlib import Path

import yaml


DEFAULT_CONFIG_DIR = Path.home() / ".config" / "kyw"
DEFAULT_CONFIG_PATH = DEFAULT_CONFIG_DIR / "config.yaml"

DEFAULT_LANGUAGE_RULES = {
    "go": {"markers": ["go.mod", "go.work"]},
    "python": {"markers": ["pyproject.toml", "requirements.txt", "setup.py", "Pipfile"]},
    "node": {"markers": ["package.json"]},
    "rust": {"markers": ["Cargo.toml"]},
    "kotlin": {"markers": ["build.gradle.kts"]},
    "java": {"markers": ["pom.xml", "build.gradle", "build.gradle.kts"]},
    "cpp": {"markers": ["CMakeLists.txt"]},
    "ruby": {"markers": ["Gemfile"]},
    "php": {"markers": ["composer.json"]},
    "swift": {"markers": ["Package.swift"]},
}

DEFAULT_CONFIG = {
    "target": "",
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

    # Expand ~ in target
    if config.get("target"):
        config["target"] = os.path.expanduser(config["target"])

    return config


def init_config():
    """Create default config file. Prompts for target folder. Returns the path."""
    DEFAULT_CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    if DEFAULT_CONFIG_PATH.exists():
        return DEFAULT_CONFIG_PATH, False

    target = input("Target folder for organized projects: ").strip()
    if not target:
        print("Target folder is required.", file=sys.stderr)
        sys.exit(1)

    config = dict(DEFAULT_CONFIG)
    config["target"] = target

    with open(DEFAULT_CONFIG_PATH, "w") as f:
        yaml.dump(config, f, default_flow_style=False, sort_keys=False)

    return DEFAULT_CONFIG_PATH, True
