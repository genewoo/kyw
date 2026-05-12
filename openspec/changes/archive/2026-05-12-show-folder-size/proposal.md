## Why

When scanning a workspace, users have no visibility into how much disk space each project occupies. This makes it harder to decide what to clean up or reorganize — a 2 GB project with stale `node_modules` is a very different target than a 50 KB utility.

## What Changes

- Add `--show-size` flag to `kyw scan` — adds a SIZE column showing each project's disk usage in bytes (plain digits, no comma separators)
- Add `--human` flag to `kyw scan` — implies `--show-size`, displays size in human-readable format (e.g., `1.2 GB`, `340 MB`)
- Size is calculated recursively, counting everything under the project folder (including `.git`, `node_modules`, `.venv`, etc.)

## Capabilities

### New Capabilities
- `folder-size`: Calculate and display directory size during workspace scanning

### Modified Capabilities
- `workspace-report`: Add SIZE column to scan output, controlled by `--show-size` and `--human` flags

## Impact

- `scanner.py` — new `get_dir_size()` function, `scan_project` returns size in project dict
- `cli.py` — new `--show-size` and `--human` args on `scan` subcommand, table formatting updated
- No new dependencies — uses `os.walk` or `pathlib` for recursive size calculation
