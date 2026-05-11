## ADDED Requirements

### Requirement: Suggest moves based on detected language

The system SHALL analyze workspace contents and suggest moving each project into a language-first directory structure under the configured `target` folder.

#### Scenario: Suggest move for classified project
- **WHEN** a project at `~/workspaces/github/dspy` is detected as `python` and `target` is `~/repos`
- **THEN** the suggestion is: move to `~/repos/python/dspy`

#### Scenario: Suggest move for unknown project
- **WHEN** a project is classified as `unknown`
- **THEN** the suggestion places it in the configured `unknown_bucket` (default: `misc`)

#### Scenario: Target not configured
- **WHEN** the user runs `kyw suggest` without `target` in config
- **THEN** the system prints an error and exits

### Requirement: Detect name conflicts

The system SHALL warn when two projects with the same name would land in the same language bucket.

#### Scenario: Name collision detected
- **WHEN** two projects named `utils` are both classified as `python`
- **THEN** the system reports a conflict and does not suggest a move for either

### Requirement: Suggest mode is read-only

The system SHALL NOT modify any files in suggest mode — it only prints recommendations.

#### Scenario: Suggest mode safety
- **WHEN** the user runs `kyw suggest`
- **THEN** no files are moved, renamed, or deleted

### Requirement: Validate scan path against target

The system SHALL reject scan paths that conflict with the target folder.

#### Scenario: Scan path is ancestor of target
- **WHEN** scan path is `~/repos` and target is `~/repos/by-lang`
- **THEN** the system prints an error and exits

#### Scenario: Scan path is descendant of target
- **WHEN** scan path is `~/repos/go` and target is `~/repos`
- **THEN** the system prints an error and exits
