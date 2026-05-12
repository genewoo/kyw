## Context

The `kyw scan` command currently shows project name, language, last-modified date, and path. Users have no visibility into disk usage, making it hard to identify bloated projects or prioritize cleanup.

## Goals / Non-Goals

**Goals:**
- Let users opt into size display with `--show-size`
- Support human-readable formatting with `--human` (which implies `--show-size`)
- Calculate total recursive size including hidden dirs (`.git`, `node_modules`, etc.)

**Non-Goals:**
- Size caching or persistence between runs
- Size-based filtering or sorting (not yet — can be added later)
- Excluding specific subdirectories from size calculation

## Decisions

### Recursive size via `os.walk`

Use `os.walk` to sum `os.path.getsize()` for every file recursively. This is simple, stdlib-only, and accurate.

Alternatives considered:
- `du -sh` via subprocess — faster on some systems but not cross-platform, adds shell dependency
- `pathlib` recursive glob — slower than `os.walk` for deep trees due to object creation overhead

### Bytes as default, `--human` as opt-in

Default output shows raw byte count (`1200000000`) with no comma separators. `--human` switches to scaled format (`1.2 GB`). This keeps the default machine-parseable while allowing human-friendly display.

### `--human` implies `--show-size`

Typing `--human` without `--show-size` would be confusing. If you ask for human-readable size, you clearly want size shown. No need for both flags.

### Table column placement

SIZE column goes between LANGUAGE and LAST MODIFIED, since it's a project-level attribute like language, not metadata like path.

```
PROJECT      LANGUAGE  SIZE         LAST MODIFIED       PATH
myapp        go        1200000000   2026-05-10 14:30    ~/work/myapp
dashboard    node      340000000    2026-05-09 09:15    ~/work/dashboard
```

With `--human`:
```
PROJECT      LANGUAGE  SIZE      LAST MODIFIED       PATH
myapp        go        1.2 GB    2026-05-10 14:30    ~/work/myapp
dashboard    node      340 MB    2026-05-09 09:15    ~/work/dashboard
```

## Risks / Trade-offs

- **Slow on large projects** → Mitigation: size is opt-in (`--show-size`), so it only runs when requested. Users with huge monorepos accept the cost.
- **Permission errors** → Mitigation: catch `OSError`/`PermissionError` per file, skip and continue (same pattern as `get_last_modified`)
