## Why

The `~/workspaces/` directory has grown to 921 subdirectories across multiple top-level folders (`github/`, `managed/`, `pdcn/`, `GolandProjects/`, etc.) with no consistent organization scheme. Projects are scattered by historical accident — some by IDE, some by org, some flat. Finding what's in each folder and deciding where new projects go is manual and error-prone. A tool is needed to scan, classify by language, and help reorganize into a flat language-first structure (`go/`, `python/`, `node/`, etc.).

## What Changes

- Introduce a CLI tool (`kyw`) that scans a target directory and detects each project's primary language
- Supports an ignore list to exclude specific projects/orgs from scanning and organization
- Generates a report showing current state: what's in each folder, detected language, and suggested new location
- Provides a `suggest` mode that recommends moves without executing them
- Provides a `move` mode that actually reorganizes projects into language-first buckets
- Handles "unknown" projects (no clear language marker) with a configurable fallback bucket

## Capabilities

### New Capabilities

- `language-detection`: Detect primary programming language of a project directory based on marker files (go.mod, pyproject.toml, package.json, Cargo.toml, etc.)
- `ignore-list`: Configuration-driven ignore list to exclude specific projects or org-level folders from scanning
- `workspace-report`: Scan and report on workspace contents — project name, detected language, current location
- `workspace-suggest`: Suggest reorganization moves based on detected language, without executing them
- `workspace-move`: Execute reorganization by moving projects into language-first directory structure

### Modified Capabilities

(none — this is a new tool)

## Impact

- New CLI tool — no existing code affected
- Filesystem operations in `move` mode require care (confirmation prompts, dry-run default)
- Configuration file needed for ignore list and custom rules
