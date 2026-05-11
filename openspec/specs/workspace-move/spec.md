## ADDED Requirements

### Requirement: Move defaults to dry-run

The system SHALL default to dry-run mode when executing moves, showing what would happen without modifying the filesystem.

#### Scenario: Dry-run by default
- **WHEN** the user runs `kyw move`
- **THEN** the system prints the planned moves but does not execute them

### Requirement: Move requires explicit confirmation

The system SHALL require a `--confirm` flag to execute actual file moves.

#### Scenario: Confirm flag provided
- **WHEN** the user runs `kyw move --confirm`
- **THEN** the system executes the moves and reports the results

#### Scenario: No confirm flag
- **WHEN** the user runs `kyw move` without `--confirm`
- **THEN** the system operates in dry-run mode

### Requirement: Create target directories

The system SHALL create language bucket directories (e.g., `go/`, `python/`) under the configured `target` folder if they do not exist before moving projects.

#### Scenario: Target directory missing
- **WHEN** moving a project to `~/repos/python/dspy` and `~/repos/python/` does not exist
- **THEN** the system creates `~/repos/python/` before moving

### Requirement: Preserve project directory structure

The system SHALL move entire project directories without modifying their internal structure.

#### Scenario: Move preserves contents
- **WHEN** moving `~/workspaces/github/dspy` to `~/repos/python/dspy`
- **THEN** all files, subdirectories, and hidden files (including `.git/`) are preserved

### Requirement: Handle move conflicts

The system SHALL abort and report an error when the target directory already exists.

#### Scenario: Target already exists
- **WHEN** `~/repos/python/dspy` already exists
- **THEN** the system does NOT overwrite it and reports the conflict

### Requirement: Validate scan path against target

The system SHALL reject scan paths that conflict with the target folder.

#### Scenario: Scan path is ancestor of target
- **WHEN** scan path is `~/repos` and target is `~/repos/by-lang`
- **THEN** the system prints an error and exits

#### Scenario: Scan path is descendant of target
- **WHEN** scan path is `~/repos/go` and target is `~/repos`
- **THEN** the system prints an error and exits
