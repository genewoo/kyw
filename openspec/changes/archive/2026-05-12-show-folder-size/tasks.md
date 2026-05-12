## 1. Scanner: Add size calculation

- [x] 1.1 Add `get_dir_size(path)` function to `scanner.py` using `os.walk`, summing `os.path.getsize()` for all files, catching `OSError`/`PermissionError` per file
- [x] 1.2 Call `get_dir_size()` in `scan_workspace()` and include `"size"` key in each project dict
- [x] 1.3 Add tests for `get_dir_size` — normal dir, empty dir, permission-denied subdirectory

## 2. CLI: Add flags and size column

- [x] 2.1 Add `--show-size` and `--human` arguments to `scan` subparser in `cli.py`
- [x] 2.2 Update `cmd_scan` table formatting to include SIZE column when `--show-size` or `--human` is set
- [x] 2.3 Implement human-readable size formatter (`bytes` → `1.2 GB` style)
- [x] 2.4 Adjust column widths dynamically based on whether SIZE column is present

## 3. Tests

- [x] 3.1 Add test for `--show-size` flag output (SIZE column present, bytes format)
- [x] 3.2 Add test for `--human` flag output (SIZE column present, human-readable format)
- [x] 3.3 Add test confirming size column is absent without flags
