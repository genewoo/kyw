## ADDED Requirements

### Requirement: Scan workspace and report project details

The system SHALL scan a target path and produce a report listing each project with its detected language, current location, and last-modified date.

#### Scenario: Standard report output
- **WHEN** the user runs `kyw scan`
- **THEN** the system scans the current working directory and outputs a table with columns: project name, detected language, current path, last modified

#### Scenario: Scan specific path
- **WHEN** the user runs `kyw scan --path ~/workspaces/github`
- **THEN** the system scans the specified path instead of CWD

#### Scenario: Report respects ignore list
- **WHEN** the ignore list contains `backup`
- **THEN** the `backup` project does not appear in the report

### Requirement: Report shows language summary

The system SHALL include a summary section showing the count of projects per detected language.

#### Scenario: Language breakdown
- **WHEN** the scan finds 16 python, 11 node, 4 go projects
- **THEN** the report includes a summary: `python: 16, node: 11, go: 4, unknown: N`
