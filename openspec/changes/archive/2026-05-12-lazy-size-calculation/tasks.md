## 1. Scanner

- [x] 1.1 Remove `get_dir_size()` call and `"size"` key from `scan_workspace()`
- [x] 1.2 Update scanner tests to expect `size` absent from project dict

## 2. CLI

- [x] 2.1 Import `get_dir_size` in `cli.py` and call it in `cmd_scan()` when `--show-size` or `--human` is set
- [x] 2.2 Verify existing CLI tests still pass
