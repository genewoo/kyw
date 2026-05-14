## Why

Some projects have no marker files at root but have environment directories that strongly signal their language. A `.venv` or `venv` directory indicates Python; `node_modules` indicates Node.js. These are free to check (directory existence) and catch projects like dspy and deepagents that have virtual environments but no `pyproject.toml` at root.

## What Changes

- Add Layer 2 to detection: after marker files, check for environment directories
- `.venv` or `venv` → `"python"`
- `node_modules` → `"node"`
- Runs after marker check, before returning `"unknown"`

## Capabilities

### New Capabilities

None — this modifies an existing capability.

### Modified Capabilities

- `language-detection`: New detection layer added between marker check and "unknown" fallthrough. Environment directory detection as a secondary signal.

## Impact

- `kyw/detector.py` — new `_detect_by_env()` function, wired into `detect_language()`
- `tests/test_detector.py` — tests for env dir detection and priority ordering
