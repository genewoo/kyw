## 1. Add environment directory detection

- [x] 1.1 Add `ENV_LANGUAGE_MAP` dict to `kyw/detector.py` (`.venv` → python, `venv` → python, `node_modules` → node)
- [x] 1.2 Add `_detect_by_env(project_path)` helper function to `kyw/detector.py`
- [x] 1.3 Wire `_detect_by_env` into `detect_language()` after marker check, before returning `"unknown"`

## 2. Add tests

- [x] 2.1 Add test for `.venv` directory → `python` in `tests/test_detector.py`
- [x] 2.2 Add test for `venv` directory → `python` in `tests/test_detector.py`
- [x] 2.3 Add test for `node_modules` directory → `node` in `tests/test_detector.py`
- [x] 2.4 Add test that marker files take priority over env dirs (e.g., `go.mod` + `.venv` → `go`) in `tests/test_detector.py`

## 3. Verify

- [x] 3.1 Run `python -m pytest tests/test_detector.py -v` — all tests pass
