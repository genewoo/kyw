## ADDED Requirements

### Requirement: Detect language via cloc fallback

The system SHALL detect a project's language by running `cloc` (Count Lines of Code) when marker files and environment directory detection fail.

#### Scenario: cloc identifies dominant language
- **WHEN** no marker files or environment directories match and `cloc` identifies programming language code in the project
- **THEN** the project language is classified as the language with the most code lines

#### Scenario: cloc filters non-code languages
- **WHEN** `cloc` reports only non-programming languages (JSON, YAML, Markdown, XML, CSV, Text, reStructuredText, make, CMake, Dockerfile, ProGuard, TOML, INI, Properties)
- **THEN** the project language is classified as `unknown`

#### Scenario: cloc maps language variants
- **WHEN** `cloc` reports TypeScript or JavaScript
- **THEN** the project language is classified as `node`

#### Scenario: cloc maps C variants
- **WHEN** `cloc` reports C, C++, C/C++ Header, CUDA, Objective-C, or Objective-C++
- **THEN** the project language is classified as `cpp`

#### Scenario: cloc not installed
- **WHEN** the `cloc` command is not available on the system
- **THEN** the system skips cloc detection and the project language is classified as `unknown`

#### Scenario: cloc timeout
- **WHEN** `cloc` does not complete within 60 seconds
- **THEN** the system skips cloc detection and the project language is classified as `unknown`

#### Scenario: cloc excludes dependency directories
- **WHEN** running `cloc`, the system excludes `.venv`, `node_modules`, `vendor`, `__pycache__`, `.git`, `venv`, `env`, `.mypy_cache`, `.tox`, `dist`, `build`
- **THEN** code in excluded directories is not counted toward language detection
