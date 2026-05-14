## 1. Create cloc module

- [x] 1.1 Create `kyw/cloc.py` with `NON_CODE_LANGUAGES` set, `CLOC_LANGUAGE_MAP` dict, and `EXCLUDE_DIRS` string
- [x] 1.2 Implement `_parse_cloc_csv(csv_text)` — parse CSV, filter non-code, aggregate by mapped language, return top
- [x] 1.3 Implement `detect_by_cloc(project_path)` — run cloc subprocess with exclusions and timeout, return parsed result or None

## 2. Wire into detector

- [x] 2.1 Add cloc import and Layer 3 call in `detect_language()` in `kyw/detector.py` — after env dirs, before returning `"unknown"`

## 3. Add tests

- [x] 3.1 Create `tests/test_cloc.py`
- [x] 3.2 Test `_parse_cloc_csv` with Go-only output → "go"
- [x] 3.3 Test `_parse_cloc_csv` with TypeScript output → "node"
- [x] 3.4 Test `_parse_cloc_csv` with C/C++ output → "cpp"
- [x] 3.5 Test `_parse_cloc_csv` with mixed languages → top one wins
- [x] 3.6 Test `_parse_cloc_csv` with only JSON/Markdown → None
- [x] 3.7 Test `_parse_cloc_csv` with empty input → None
- [x] 3.8 Test `detect_by_cloc` integration with a real directory

## 4. Verify

- [x] 4.1 Run `python -m pytest tests/ -v` — all tests pass
- [x] 4.2 Run `python -m kyw scan --path ~/workspaces/misc` — unknown count drops significantly
