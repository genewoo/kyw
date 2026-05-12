## Context

`get_dir_size()` uses `os.walk` to recursively sum file sizes. Currently called for every project during scan, even when size display isn't requested. For large projects this is expensive.

## Goals / Non-Goals

**Goals:**

- Only compute directory size when the user requests it via `--show-size` or `--human`
- Keep scanner.py focused on discovery, not metrics

**Non-Goals:**

- Caching or persisting size between runs
- Parallelizing size computation

## Decisions

### Lazy calculation in CLI

Move `get_dir_size()` call from `scan_workspace()` to `cmd_scan()`. The scanner returns `size=None`; the CLI fills it in only when needed.

Why not a flag on `scan_workspace()`? Keeps the scanner's API simple — it discovers projects, the CLI decides what metadata to enrich.

### Keep `get_dir_size()` in scanner.py

The function stays in `scanner.py` as a utility. The CLI imports and calls it. This avoids moving code around unnecessarily.

## Risks / Trade-offs

- **CLI imports scanner internals** — acceptable since `get_dir_size` is a public utility function, not a private helper
