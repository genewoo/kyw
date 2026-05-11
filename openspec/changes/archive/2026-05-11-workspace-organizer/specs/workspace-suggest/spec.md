## ADDED Requirements

### Requirement: Suggest moves based on detected language

The system SHALL analyze workspace contents and suggest moving each project into a language-first directory structure.

#### Scenario: Suggest move for classified project
- **WHEN** a project at `~/workspaces/github/dspy` is detected as `python`
- **THEN** the suggestion is: move to `~/workspaces/python/dspy`

#### Scenario: Suggest move for unknown project
- **WHEN** a project is classified as `unknown`
- **THEN** the suggestion places it in the configured `unknown_bucket` (default: `misc`)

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
