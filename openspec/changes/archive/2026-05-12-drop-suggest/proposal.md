## Why

The `suggest` and `move` commands implement the same logic (compute moves, check conflicts, display results) as separate code paths. They've already diverged — `move` checks if the target already exists but `suggest` does not. Keeping them in sync is unnecessary work when `move` already defaults to dry-run mode.

## What Changes

- **BREAKING**: Remove `suggest` subcommand entirely
- `kyw move` (which defaults to dry-run) replaces all suggest use cases
- Remove `cmd_suggest` function and its duplicate validation logic
- Remove suggest-related tests

## Capabilities

### New Capabilities

_None._

### Modified Capabilities

- `workspace-suggest`: Removed — `move` (dry-run) covers all use cases.
- `workspace-move`: No requirement changes — move already handles dry-run correctly.

## Impact

- `cli.py`: Remove `cmd_suggest`, add `suggest` as alias in argparse
- `tests/`: Update suggest tests to verify alias behavior
- Users who run `kyw suggest` will get an error — they should use `kyw move` instead
