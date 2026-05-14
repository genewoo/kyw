## MODIFIED Requirements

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

#### Scenario: Java project detected
- **WHEN** a directory contains `pom.xml` or `build.gradle`
- **THEN** the project language is classified as `java`

#### Scenario: Java Gradle Kotlin DSL detected
- **WHEN** a directory contains `build.gradle.kts` and no `pom.xml` or `build.gradle`
- **THEN** the project language is classified as `java`

#### Scenario: Unknown project
- **WHEN** no marker files are found in the project directory
- **THEN** the project language is classified as `unknown`
