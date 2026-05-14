## 1. Expand marker lists in config

- [x] 1.1 Add `"go.work"` to the `go` markers list in `kyw/config.py`
- [x] 1.2 Add `"Pipfile"` to the `python` markers list in `kyw/config.py`
- [x] 1.3 Add `"build.gradle.kts"` to the `java` markers list in `kyw/config.py`

## 2. Add tests

- [x] 2.1 Add test for `go.work` → `go` in `tests/test_detector.py`
- [x] 2.2 Add test for `Pipfile` → `python` (when no pyproject.toml/requirements.txt/setup.py) in `tests/test_detector.py`
- [x] 2.3 Add test for `build.gradle.kts` → `kotlin` (kotlin takes priority over java by dict order) in `tests/test_detector.py`
- [x] 2.4 Add test that `go.mod` takes priority over `go.work` in `tests/test_detector.py`

## 3. Verify

- [x] 3.1 Run `python -m pytest tests/test_detector.py -v` — all tests pass
