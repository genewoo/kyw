## Why

Several common marker files are missing from the default rules. Go workspaces use `go.work` (not `go.mod`), Python projects using Pipenv have `Pipfile`, and Kotlin DSL Gradle projects use `build.gradle.kts`. Without these markers, projects like code-together (Go workspace), firebase/pyeth (Pipfile), and monica-android (Gradle Kotlin DSL) are classified as "unknown".

## What Changes

- Add `go.work` to the `go` marker list
- Add `Pipfile` to the `python` marker list
- Add `build.gradle.kts` to the `java` marker list

## Capabilities

### New Capabilities

None — this modifies an existing capability.

### Modified Capabilities

- `language-detection`: Additional marker files for existing language categories. Detection logic unchanged — the existing loop checks all markers in order.

## Impact

- `kyw/config.py` — expanded marker lists in `DEFAULT_LANGUAGE_RULES`
- `tests/test_detector.py` — new tests for each additional marker
