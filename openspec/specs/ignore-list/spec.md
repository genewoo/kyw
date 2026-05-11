## ADDED Requirements

### Requirement: Ignore projects by name

The system SHALL exclude projects matching ignore-list entries from scanning and organization.

#### Scenario: Exact name match
- **WHEN** the ignore list contains `cabital`
- **THEN** a directory named `cabital` is excluded from all operations

#### Scenario: Nested directory match
- **WHEN** the ignore list contains `cabital`
- **THEN** `managed/cabital/` and all its subdirectories are excluded

### Requirement: Ignore projects by glob pattern

The system SHALL support glob patterns in the ignore list.

#### Scenario: Wildcard pattern
- **WHEN** the ignore list contains `*.worktrees`
- **THEN** directories matching `code-together.worktrees`, `foo.worktrees` are excluded

### Requirement: Ignore list is configurable

The system SHALL read the ignore list from the config file at `~/.config/kyw/config.yaml`.

#### Scenario: Config file exists
- **WHEN** the config file contains `ignore: [cabital, italki]`
- **THEN** those projects are excluded from scanning

#### Scenario: Config file missing
- **WHEN** no config file exists
- **THEN** the system runs with an empty ignore list (no exclusions)

### Requirement: Ignore list takes precedence over scan paths

The system SHALL apply the ignore list after expanding scan paths, so ignored directories under any scan path are excluded.

#### Scenario: Ignored dir under scan path
- **WHEN** scan path is `~/workspaces/managed` and ignore list contains `cabital`
- **THEN** `~/workspaces/managed/cabital/` is not scanned
