## 1. Add language categories to config

- [x] 1.1 Add `kotlin`, `cpp`, `ruby`, `php`, `swift` entries to `DEFAULT_LANGUAGE_RULES` in `kyw/config.py`
- [x] 1.2 Verify `kotlin` comes before `java` in dict order (since both use `build.gradle.kts`)

## 2. Add tests

- [x] 2.1 Add test for `build.gradle.kts` → `kotlin` in `tests/test_detector.py`
- [x] 2.2 Add test for `CMakeLists.txt` → `cpp` in `tests/test_detector.py`
- [x] 2.3 Add test for `Gemfile` → `ruby` in `tests/test_detector.py`
- [x] 2.4 Add test for `composer.json` → `php` in `tests/test_detector.py`
- [x] 2.5 Add test for `Package.swift` → `swift` in `tests/test_detector.py`

## 3. Verify

- [x] 3.1 Run `python -m pytest tests/test_detector.py -v` — all tests pass
