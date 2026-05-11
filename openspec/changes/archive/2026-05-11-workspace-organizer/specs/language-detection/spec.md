## ADDED Requirements

### Requirement: Detect language from marker files

The system SHALL detect a project's primary language by checking for marker files in the project root directory, using a priority-ordered cascade.

#### Scenario: Go project detected
- **WHEN** a directory contains `go.mod`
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

#### Scenario: Node project detected
- **WHEN** a directory contains `package.json`
- **THEN** the project language is classified as `node`

#### Scenario: Rust project detected
- **WHEN** a directory contains `Cargo.toml`
- **THEN** the project language is classified as `rust`

#### Scenario: Java project detected
- **WHEN** a directory contains `pom.xml` or `build.gradle`
- **THEN** the project language is classified as `java`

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
