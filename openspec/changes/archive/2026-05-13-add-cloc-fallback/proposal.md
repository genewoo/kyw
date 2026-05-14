## Why

38% of directories in `~/workspaces/misc/` have neither marker files nor environment directories. These projects (gwcom, study, shtdu.skills, langgraph, overleaf, etc.) contain actual code but no standard project files at root. Running `cloc` (Count Lines of Code) as a fallback can identify the dominant programming language by analyzing file contents recursively, catching ~18 more directories that the other layers miss.

## What Changes

- New module `kyw/cloc.py` with `detect_by_cloc()` function
- Runs `cloc --csv` with exclusions for common dependency dirs (`.venv`, `node_modules`, `vendor`, `__pycache__`, `.git`)
- Filters out non-code languages (JSON, YAML, Markdown, etc.)
- Maps cloc language names to kyw categories (TS/JS → "node", C/C++ → "cpp")
- Picks top language by code line count
- Optional: gracefully skipped if `cloc` is not installed
- Wired as Layer 3 in `detect_language()`, after env dirs

## Capabilities

### New Capabilities

None — this modifies an existing capability.

### Modified Capabilities

- `language-detection`: New fallback detection layer using cloc content analysis. Activates only when marker and env dir detection fail.

## Impact

- New `kyw/cloc.py` — cloc subprocess integration and CSV parsing
- `kyw/detector.py` — wire in cloc as Layer 3
- New `tests/test_cloc.py` — tests for CSV parsing, language mapping, non-code filtering, missing cloc fallback
- External dependency: `cloc` CLI tool (optional)
