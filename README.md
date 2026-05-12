# kyw

A CLI tool that scans your workspace, detects each project's language, and reorganizes them into a flat language-first structure (`go/`, `python/`, `node/`, etc.).

## Install

```bash
# Install globally with uv
git clone <repo-url> && cd kyw
uv tool install -e .
```

## Quick Start

```bash
# 1. Initialize config (prompts for target folder)
kyw init

# 2. Scan a directory
kyw scan --path ~/workspaces/github
kyw scan --path ~/workspaces/github --human  # with disk usage

# 3. See what would be reorganized
kyw suggest --path ~/workspaces/github

# 4. Execute (dry-run by default)
kyw move --path ~/workspaces/github              # preview
kyw move --path ~/workspaces/github --confirm    # execute
```

## Commands

| Command | Description |
|---------|-------------|
| `kyw init` | Create config file at `~/.config/kyw/config.yaml` |
| `kyw scan` | Scan current directory, report projects by language |
| `kyw suggest` | Show where each project would be moved |
| `kyw move` | Move projects (dry-run unless `--confirm`) |

### Options

- `--path <dir>` — Scan a specific directory instead of CWD
- `--confirm` — Actually execute moves (required for `move`)
- `--config <file>` — Use a custom config file
- `--show-size` — Show project disk usage in bytes (scan only)
- `--human` — Show project disk usage in human-readable format, e.g. `1.2 GB` (implies `--show-size`, scan only)

## Configuration

Config lives at `~/.config/kyw/config.yaml`. Example:

```yaml
target: ~/repos

ignore:
  - my-secret-project
  - "*.worktrees"

language_rules:
  go:
    markers: [go.mod]
  python:
    markers: [pyproject.toml, requirements.txt, setup.py]
  node:
    markers: [package.json]
  rust:
    markers: [Cargo.toml]
  java:
    markers: [pom.xml, build.gradle]

unknown_bucket: misc
```

| Field | Required | Description |
|-------|----------|-------------|
| `target` | Yes | Destination folder for organized projects |
| `ignore` | No | Projects to skip (exact name or glob) |
| `language_rules` | No | Override or extend language detection markers |
| `unknown_bucket` | No | Folder name for unrecognized projects (default: `misc`) |

## How It Works

1. **Scan** — Recursively finds directories containing marker files
2. **Detect** — First matching marker determines language (go.mod → Go, package.json → Node, etc.)
3. **Organize** — Moves each project to `target/<language>/<project-name>`

```
Before:                          After (target: ~/repos):
~/workspaces/                    ~/repos/
  github/                          go/
    myapi/  (go.mod)                 myapi/
    mylib/  (pyproject.toml)       python/
  personal/                          mylib/
    mycli/  (Cargo.toml)           rust/
                                     mycli/
```

## Development

```bash
uv venv && source .venv/bin/activate
uv pip install -e ".[dev]"
python -m pytest tests/ -v
```
