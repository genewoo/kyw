## Tasks

### 1. Update config module
- Remove `scan_paths` from `DEFAULT_CONFIG`
- Add `target: ""` to `DEFAULT_CONFIG`
- Add `init_config()` interactive prompt for `target` folder
- Expand `~` in `target` path during load
- Add validation: `target` must be non-empty for `suggest`/`move`

### 2. Update CLI scanning logic
- Default scan path to CWD (`.`) when `--path` not provided and no `scan_paths` in config
- Remove `scan_paths` references from `cmd_scan`, `cmd_suggest`, `cmd_move`

### 3. Update suggest/move to use explicit target
- Read `target` from config instead of deriving from `scan_paths[0].parent`
- Add validation: scan path must not be ancestor/descendant of `target`

### 4. Update tests
- Update config tests for new `target` field
- Update suggest/move tests to use `target` in config
- Add tests for path validation (target vs scan path conflicts)

### 5. Update specs
- Update `workspace-report` spec: scanning from CWD
- Update `workspace-suggest` spec: explicit target
- Update `workspace-move` spec: explicit target
