## ADDED Requirements

### Requirement: Detect Kotlin projects

The system SHALL classify a project as `kotlin` when it contains `build.gradle.kts` at the project root.

#### Scenario: Kotlin Gradle project detected
- **WHEN** a directory contains `build.gradle.kts`
- **THEN** the project language is classified as `kotlin`

### Requirement: Detect C/C++ projects

The system SHALL classify a project as `cpp` when it contains `CMakeLists.txt` at the project root.

#### Scenario: CMake project detected
- **WHEN** a directory contains `CMakeLists.txt`
- **THEN** the project language is classified as `cpp`

### Requirement: Detect Ruby projects

The system SHALL classify a project as `ruby` when it contains `Gemfile` at the project root.

#### Scenario: Ruby Bundler project detected
- **WHEN** a directory contains `Gemfile`
- **THEN** the project language is classified as `ruby`

### Requirement: Detect PHP projects

The system SHALL classify a project as `php` when it contains `composer.json` at the project root.

#### Scenario: PHP Composer project detected
- **WHEN** a directory contains `composer.json`
- **THEN** the project language is classified as `php`

### Requirement: Detect Swift projects

The system SHALL classify a project as `swift` when it contains `Package.swift` at the project root.

#### Scenario: Swift Package Manager project detected
- **WHEN** a directory contains `Package.swift`
- **THEN** the project language is classified as `swift`
