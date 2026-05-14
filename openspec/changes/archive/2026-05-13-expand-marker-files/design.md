## Context

The default markers for go, python, and java miss common variants. Go workspaces use `go.work` instead of `go.mod`. Python projects using Pipenv have `Pipfile`. Kotlin DSL Gradle projects use `build.gradle.kts` instead of `build.gradle`.

## Goals / Non-Goals

**Goals:**
- Add `go.work` to go markers
- Add `Pipfile` to python markers
- Add `build.gradle.kts` to java markers

**Non-Goals:**
- Adding new language categories (separate change)
- Adding env dir or cloc detection (separate changes)
- Changing priority order of existing markers

## Decisions

- **Append, don't prepend**: New markers go after existing ones in each list. `go.mod` is checked before `go.work` (standard Go module vs workspace). `pyproject.toml` before `Pipfile` (modern vs legacy). `pom.xml`/`build.gradle` before `build.gradle.kts`.
- **No marker removal**: All existing markers stay. This is purely additive.

## Risks / Trade-offs

- A project with both `go.mod` and `go.work` would match `go.mod` first — this is correct since `go.mod` is the primary module file and `go.work` is the workspace overlay
- `Pipfile` is less common than `pyproject.toml` in modern Python, but catches Pipenv users who haven't migrated
