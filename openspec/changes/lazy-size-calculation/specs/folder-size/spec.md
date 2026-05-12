## MODIFIED Requirements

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
