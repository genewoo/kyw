## Context

Some projects have no marker files at root but have environment directories that signal their language. `.venv`/`venv` strongly indicates Python; `node_modules` strongly indicates Node.js. These are free to check (directory existence) and catch projects missed by marker detection.

## Goals / Non-Goals

**Goals:**
- Add environment directory detection as Layer 2 (after markers, before "unknown")
- `.venv` and `venv` → python
- `node_modules` → node

**Non-Goals:**
- Adding `vendor` (ambiguous: Go vs PHP)
- Adding `target` (Rust, but could be generic build dir)
- Content inspection of env directories

## Decisions

- **Layer ordering**: Env dirs checked after markers, before "unknown". A project with `pyproject.toml` AND `.venv` returns "python" from the marker layer, not the env layer — same result, but the priority is explicit.
- **Only `.venv` and `venv`**: These are the two standard Python venv directory names. `env` is too generic (could be a config directory). `node_modules` is the only standard Node.js indicator.
- **`is_dir()` not `exists()`**: Must be a directory, not a file named `.venv`.

## Risks / Trade-offs

- A directory named `.venv` that isn't a Python venv would cause a false positive — low risk since `.venv` is a strong convention
- `node_modules` could exist in a non-Node project that has a JS dependency — low risk, and the marker layer would catch it first if `package.json` exists
