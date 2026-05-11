## Why

The current design silently derives the target folder from `scan_paths[0].parent`, which breaks when:
- Multiple scan paths exist (only the first one's parent is used)
- The parent is ambiguous (e.g., scanning `~/code` → parent is `~`)
- Users want to scan from CWD but move to a fixed destination

The user's mental model: "I scan wherever I am, but always move into the same target." This requires making `target` an explicit, required config field — and removing `scan_paths` from config in favor of CWD-based scanning.

## What Changes

- **Config**: Replace `scan_paths` with a required `target` field in config.yaml
- **`init`**: Interactively prompt for `target` folder instead of generating a static default
- **Scanning**: Default to CWD when no `--path` is provided
- **`suggest`/`move`**: Read `target` from config instead of deriving from `scan_paths[0].parent`
- **Validation**: Reject scan paths that are ancestors/descendants of `target` (prevent self-scan or moving into self)

## Capabilities

### Modified Capabilities

- `workspace-report`: Scanning defaults to CWD; `scan_paths` config removed
- `workspace-suggest`: Target folder read from config `target` field, not derived from scan path
- `workspace-move`: Target folder read from config `target` field, not derived from scan path

### New Capabilities

(none — this modifies existing config and CLI behavior)

## Impact

- **Breaking change**: Existing config.yaml files with `scan_paths` will need updating
- `target` must be set before `suggest`/`move` work
- `scan` can run without `target` (it's read-only)
- `--path` CLI flag preserved as override for scanning
