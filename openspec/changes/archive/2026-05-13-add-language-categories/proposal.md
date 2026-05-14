## Why

The detector only supports 5 language categories: go, python, node, rust, java. Projects using Kotlin, C/C++, Ruby, PHP, or Swift are always classified as "unknown" regardless of their marker files. This blocks detection for common project types like Android (Kotlin), native apps (C++), Rails (Ruby), Laravel (PHP), and server-side Swift.

## What Changes

- Add 5 new language categories to `DEFAULT_LANGUAGE_RULES`: `kotlin`, `cpp`, `ruby`, `php`, `swift`
- Each category has its own marker file(s): `build.gradle.kts`, `CMakeLists.txt`, `Gemfile`, `composer.json`, `Package.swift`

## Capabilities

### New Capabilities

None — this modifies an existing capability.

### Modified Capabilities

- `language-detection`: New language categories added to the default rules. Detection logic unchanged — existing marker-checking loop handles new entries automatically.

## Impact

- `kyw/config.py` — expanded `DEFAULT_LANGUAGE_RULES` dict
- `tests/test_detector.py` — new tests for each language category
