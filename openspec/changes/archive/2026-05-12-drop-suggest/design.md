## Context

`kyw` has two commands that compute and display proposed moves: `suggest` and `move` (without `--confirm`). They share the same purpose — show the user what would happen — but are implemented as separate code paths in `cli.py`. This has led to behavioral drift: `move` checks `target.exists()` but `suggest` does not.

The `move` command already defaults to dry-run and only executes with `--confirm`. This makes `suggest` redundant.

## Goals / Non-Goals

**Goals:**
- Eliminate duplicate move-computation logic
- Single command (`move`) for all move operations

**Non-Goals:**
- Keeping `suggest` as a deprecated alias
- Changing `move` behavior or output format

## Decisions

### Remove `suggest` entirely

**Decision**: Delete the `suggest` subcommand and `cmd_suggest` function. No alias.

**Why**: `move` already defaults to dry-run. An alias adds code for no benefit. A clean break is simpler.

### Delete `workspace-suggest` spec

**Decision**: Remove `openspec/specs/workspace-suggest/` entirely.

**Why**: The capability no longer exists. `workspace-move` spec covers everything.

## Risks / Trade-offs

- **Breaking change** → Users with `kyw suggest` in scripts will get an error. Mitigation: small CLI tool, `move` is the obvious replacement.
