# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What is kyw?

A Python CLI tool that scans workspace directories, detects each project's primary language by marker files, and can suggest or execute reorganization into a flat language-first structure (`go/`, `python/`, `node/`, etc.).

## Commands

```bash
# Setup
uv venv                              # create virtual environment
uv pip install pyyaml pytest         # install dependencies
source .venv/bin/activate            # activate venv

# Run
python -m kyw init                   # create ~/.config/kyw/config.yaml
python -m kyw scan --path ~/workspaces/github
python -m kyw scan --path ~/workspaces/github --show-size  # show size in bytes
python -m kyw scan --path ~/workspaces/github --human      # show size in human-readable format
python -m kyw suggest --path ~/workspaces/github
python -m kyw move --path ~/workspaces/github             # dry-run
python -m kyw move --path ~/workspaces/github --confirm   # execute

# Test
python -m pytest tests/ -v           # run all tests
python -m pytest tests/test_detector.py -v  # run single file
python -m pytest tests/test_detector.py::test_detect_go -v  # run single test
```

## Architecture

Four modules with clear separation:

- **`cli.py`** — argparse with 4 subcommands (`init`, `scan`, `suggest`, `move`). Each command loads config, runs scanner, formats output. `move` defaults to dry-run; requires `--confirm` to execute.
- **`config.py`** — loads YAML from `~/.config/kyw/config.yaml` with hardcoded defaults. Deep-merges `language_rules` so user config extends rather than replaces defaults.
- **`detector.py`** — checks marker files in priority order (go.mod → pyproject.toml → package.json → Cargo.toml → pom.xml → build.gradle). Returns first match or `"unknown"`.
- **`scanner.py`** — iterates scan paths, skips hidden dirs and ignored entries (exact match + fnmatch glob), calls detector for each project. `get_dir_size()` calculates recursive disk usage via `os.walk`.

Data flows: `cli.py` → `config.load()` → `scanner.scan_workspace()` → `detector.detect_language()` per project.

## OpenSpec

This project uses OpenSpec for change management. Specs live in `openspec/specs/`, archived changes in `openspec/changes/archive/`. Use `/opsx:propose` to start a new change, `/opsx:apply` to implement, `/opsx:archive` when done.

## Key Design Decisions

- **No external dependencies** beyond `pyyaml` — stdlib only for CLI, detection, scanning
- **Dry-run by default** for `move` — destructive operations require explicit `--confirm`
- **Language rules are configurable** — users can add custom markers via config YAML
- **Ignore list supports globs** — `*.worktrees` patterns via `fnmatch`
