## ADDED Requirements

### Requirement: Calculate directory size recursively

The system SHALL calculate the total size of a directory by summing the byte size of every file recursively, including hidden directories and special folders (`.git`, `node_modules`, `.venv`, `__pycache__`, etc.). Size SHALL only be calculated when the user requests it via `--show-size` or `--human`.

#### Scenario: Project with nested directories
- **WHEN** a project contains `src/main.py` (1000 bytes) and `.venv/lib/foo.py` (50000 bytes)
- **THEN** the reported size is 51000 bytes

#### Scenario: Empty project
- **WHEN** a project directory contains no files
- **THEN** the reported size is 0 bytes

#### Scenario: Permission denied on subdirectory
- **WHEN** a subdirectory cannot be read due to permissions
- **THEN** the system skips that subdirectory and continues calculating size for the rest

#### Scenario: Size not requested
- **WHEN** the user runs `kyw scan` without `--show-size` or `--human`
- **THEN** no directory size calculation is performed

### Requirement: Report size in bytes by default

The system SHALL report directory size as a raw byte count with no formatting (no commas, no unit suffixes).

#### Scenario: Default size output
- **WHEN** a project is 1,200,000,000 bytes
- **THEN** the output shows `1200000000`

### Requirement: Report size in human-readable format

When `--human` is specified, the system SHALL display size using the largest applicable unit with one decimal place (e.g., `1.2 GB`, `340 MB`, `12 KB`).

#### Scenario: Gigabyte range
- **WHEN** a project is 1,200,000,000 bytes and `--human` is set
- **THEN** the output shows `1.2 GB`

#### Scenario: Megabyte range
- **WHEN** a project is 340,000,000 bytes and `--human` is set
- **THEN** the output shows `340 MB`

#### Scenario: Kilobyte range
- **WHEN** a project is 12,000 bytes and `--human` is set
- **THEN** the output shows `12 KB`

#### Scenario: Byte range
- **WHEN** a project is 500 bytes and `--human` is set
- **THEN** the output shows `500 B`
