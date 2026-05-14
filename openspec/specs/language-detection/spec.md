## ADDED Requirements

### Requirement: Detect language from marker files

The system SHALL detect a project's primary language by checking for marker files in the project root directory, using a priority-ordered cascade.

#### Scenario: Go project detected
- **WHEN** a directory contains `go.mod`
- **THEN** the project language is classified as `go`

#### Scenario: Go workspace detected
- **WHEN** a directory contains `go.work` and no `go.mod`
- **THEN** the project language is classified as `go`

#### Scenario: Python project detected via pyproject.toml
- **WHEN** a directory contains `pyproject.toml`
- **THEN** the project language is classified as `python`

#### Scenario: Python project detected via requirements.txt
- **WHEN** a directory contains `requirements.txt` and no `pyproject.toml`
- **THEN** the project language is classified as `python`

#### Scenario: Python project detected via setup.py
- **WHEN** a directory contains `setup.py` and no `pyproject.toml` or `requirements.txt`
- **THEN** the project language is classified as `python`

#### Scenario: Python project detected via Pipfile
- **WHEN** a directory contains `Pipfile` and no `pyproject.toml`, `requirements.txt`, or `setup.py`
- **THEN** the project language is classified as `python`

#### Scenario: Node project detected
- **WHEN** a directory contains `package.json`
- **THEN** the project language is classified as `node`

#### Scenario: Rust project detected
- **WHEN** a directory contains `Cargo.toml`
- **THEN** the project language is classified as `rust`

#### Scenario: Kotlin project detected
- **WHEN** a directory contains `build.gradle.kts`
- **THEN** the project language is classified as `kotlin`

#### Scenario: Java project detected
- **WHEN** a directory contains `pom.xml` or `build.gradle`
- **THEN** the project language is classified as `java`

#### Scenario: Java Gradle Kotlin DSL detected
- **WHEN** a directory contains `build.gradle.kts` and no `pom.xml` or `build.gradle`
- **THEN** the project language is classified as `java`

#### Scenario: C/C++ project detected
- **WHEN** a directory contains `CMakeLists.txt`
- **THEN** the project language is classified as `cpp`

#### Scenario: Ruby project detected
- **WHEN** a directory contains `Gemfile`
- **THEN** the project language is classified as `ruby`

#### Scenario: PHP project detected
- **WHEN** a directory contains `composer.json`
- **THEN** the project language is classified as `php`

#### Scenario: Swift project detected
- **WHEN** a directory contains `Package.swift`
- **THEN** the project language is classified as `swift`

#### Scenario: Unknown project
- **WHEN** no marker files are found in the project directory
- **THEN** the project language is classified as `unknown`

### Requirement: Configurable language rules

The system SHALL allow users to define custom marker files for language detection via configuration.

#### Scenario: Custom marker added
- **WHEN** the config defines `ruby: { markers: [Gemfile] }`
- **THEN** a directory containing `Gemfile` is classified as `ruby`

#### Scenario: Override default rules
- **WHEN** the config redefines `python: { markers: [Pipfile, pyproject.toml] }`
- **THEN** the system uses the config-defined markers instead of defaults

### Requirement: Detect language from environment directories

The system SHALL detect a project's language from environment directories when no marker files are found.

#### Scenario: Python virtual environment detected
- **WHEN** a directory contains `.venv` or `venv` as a subdirectory and no marker files match
- **THEN** the project language is classified as `python`

#### Scenario: Node modules directory detected
- **WHEN** a directory contains `node_modules` as a subdirectory and no marker files match
- **THEN** the project language is classified as `node`

#### Scenario: Marker files take priority over environment directories
- **WHEN** a directory contains both a marker file (e.g., `go.mod`) and an environment directory (e.g., `.venv`)
- **THEN** the project language is classified based on the marker file (e.g., `go`), not the environment directory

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
