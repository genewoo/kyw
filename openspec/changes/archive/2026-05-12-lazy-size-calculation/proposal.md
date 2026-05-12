## Why

`get_dir_size()` is called unconditionally in `scan_workspace()`, running `os.walk` on every project even when the user doesn't ask for size info. This adds unnecessary scan time for large projects (monorepos, JS projects with `node_modules`).

## What Changes

- Remove `get_dir_size()` call from `scan_workspace()` — scanner no longer computes size
- `scan_workspace()` returns `size=None` by default
- CLI computes size on-demand when `--show-size` or `--human` is set

## Capabilities

### New Capabilities
_None_

### Modified Capabilities
- `folder-size`: Size calculation moves from scanner to CLI, computed only when requested

## Impact

- `scanner.py` — remove size computation from `scan_workspace()`
- `cli.py` — add lazy size calculation in `cmd_scan()` when flags are set
- `tests/test_scanner.py` — update tests to expect `size=None` by default
