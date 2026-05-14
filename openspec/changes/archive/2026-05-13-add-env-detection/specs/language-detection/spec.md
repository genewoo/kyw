## ADDED Requirements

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
