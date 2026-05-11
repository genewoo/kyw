## Context

The `~/workspaces/` directory has accumulated 921 subdirectories across multiple top-level folders with no consistent organizational scheme:

```
workspaces/
├── github/           (429 dirs) — flat dump of cloned repos
├── GolandProjects/   (214 dirs) — GoLand IDE projects
├── pdcn/             (101 dirs) — work projects
├── unmanaged/        (96 dirs)
├── managed/          (51 dirs) — org-based (cabital, italki, personal, etc.)
├── IdeaProjects/     (27 dirs) — IntelliJ IDE projects
├── Claude/           (1 dir)
├── openclaw/         (1 dir)
└── misc scripts
```

Current language breakdown (from `github/` alone):
- 16 python, 11 node, 6 makefile-based, 4 go, 16 unknown

The user wants a language-first flat hierarchy: `go/xxx`, `python/xxx`, `node/xxx`.

Existing scripts (`kyf.sh`, `sync2home.sh`) suggest the user is comfortable with shell tooling but the detection/reorganization logic warrants a proper CLI.

## Goals / Non-Goals

**Goals:**
- Scan a directory tree and detect each project's primary language
- Support an ignore list for specific projects or org-level folders
- Generate a human-readable report of workspace contents
- Suggest reorganization moves without executing them
- Execute reorganization with safety guards (dry-run, confirmation)
- Handle unknown/unclassifiable projects gracefully

**Non-Goals:**
- Real-time filesystem monitoring or daemon mode
- Multi-language project classification (pick primary only)
- IDE project file management
- Git operations (branching, syncing, etc.)
- Tagging/labeling system beyond language

## Decisions

### 1. Language: Python

**Decision**: Write the CLI in Python.

**Rationale**: The workspace contains many Python projects already, the user is familiar with the ecosystem, and Python provides good stdlib support for filesystem operations and CLI parsing without external dependencies.

**Alternatives considered**:
- Shell script: simpler but hard to maintain as logic grows
- Go: user has Go experience but adds build step for a management tool

### 2. Language Detection: Marker-file cascade

**Decision**: Detect language by checking for marker files in order of specificity:

```
go.mod → go
pyproject.toml / requirements.txt / setup.py → python
package.json → node
Cargo.toml → rust
pom.xml / build.gradle → java/kotlin
*.swift files → swift
Makefile only → makefile (treat as unknown for organization)
```

**Rationale**: Marker files are reliable, fast to check, and don't require parsing file contents. Order matters — `go.mod` is more specific than `*.go` files.

**Alternative considered**: GitHub Linguist / enry — overkill for this use case, adds dependency.

### 3. Configuration: YAML file

**Decision**: Use `~/.config/kyw/config.yaml` for ignore list and rules.

```yaml
scan_paths:
  - ~/workspaces/github
  - ~/workspaces/managed
  - ~/workspaces/pdcn

ignore:
  - cabital
  - italki
  - backup
  - "*.worktrees"

language_rules:
  go:
    markers: [go.mod]
  python:
    markers: [pyproject.toml, requirements.txt, setup.py]
  node:
    markers: [package.json]

unknown_bucket: misc
```

**Rationale**: YAML is human-readable and supports comments. Config in `~/.config/` follows XDG convention.

### 4. CLI Framework: argparse

**Decision**: Use Python's built-in `argparse` — no external dependencies.

**Commands**:
```
kyw scan [path]        # Report on workspace contents
kyw suggest [path]     # Suggest moves (default: no action)
kyw move [path]        # Execute reorganization (dry-run by default)
kyw init               # Create default config file
```

### 5. Move Safety: Dry-run default + confirmation

**Decision**: `kyw move` defaults to `--dry-run`. Requires `--confirm` to execute. Always shows what will happen before doing it.

**Rationale**: Moving files is destructive. Dry-run by default prevents accidents.

## Risks / Trade-offs

- **False language detection** — A project with `package.json` might primarily be TypeScript, not Node. Marker files detect ecosystem, not exact language. → Mitigation: allow manual overrides in config.
- **Name collisions** — Two projects named `utils` in different languages would collide in `go/utils` vs `python/utils`. → Mitigation: detect conflicts and warn, require user resolution.
- **Broken symlinks / git state** — Moving a project could break relative paths in configs or scripts. → Mitigation: move mode warns about git-ignored files and symlinks.
- **Unknown projects** — Some projects have no clear language marker. → Mitigation: `misc/` bucket + manual classification in config.
