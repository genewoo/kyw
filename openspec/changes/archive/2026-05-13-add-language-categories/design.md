## Context

The detector supports 5 languages (go, python, node, rust, java). Projects using Kotlin, C/C++, Ruby, PHP, or Swift always return "unknown". The `DEFAULT_LANGUAGE_RULES` dict in `config.py` is the single source of truth for language categories.

## Goals / Non-Goals

**Goals:**
- Add kotlin, cpp, ruby, php, swift as recognized language categories
- Each category has a canonical marker file

**Non-Goals:**
- Changing detection logic (marker loop stays the same)
- Adding cloc or other fallback detection (separate change)
- Adding new markers to existing categories (separate change)

## Decisions

- **Dict order matters**: `kotlin` must come before `java` since `build.gradle.kts` is Kotlin DSL and should match Kotlin first
- **Marker choices**: `build.gradle.kts` for Kotlin, `CMakeLists.txt` for C++, `Gemfile` for Ruby, `composer.json` for PHP, `Package.swift` for Swift — these are the standard project root files for each ecosystem
- **cpp groups C and C++**: `CMakeLists.txt` covers both; the cloc layer (separate change) will map C/C++ variants to "cpp"

## Risks / Trade-offs

- `build.gradle.kts` appears in both kotlin and java rules — Kotlin wins by dict order, which is correct since `.kts` is Kotlin DSL
- `composer.json` could conflict with PHP projects that also have `package.json` (e.g., Laravel with frontend) — but PHP is checked after node, so `package.json` wins for full-stack PHP projects, which is reasonable
