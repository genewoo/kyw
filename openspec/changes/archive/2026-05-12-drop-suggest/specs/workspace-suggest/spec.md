## REMOVED Requirements

### Requirement: Suggest moves based on detected language
**Reason**: `suggest` command removed. Use `kyw move` (dry-run) instead.
**Migration**: `kyw move` computes and displays the same moves without needing a separate command.

### Requirement: Detect name conflicts
**Reason**: `suggest` command removed. Move already detects name conflicts.
**Migration**: Inherited by `move`.

### Requirement: Suggest mode is read-only
**Reason**: `suggest` command removed. Move defaults to dry-run mode.
**Migration**: `kyw move` (without `--confirm`) is read-only.

### Requirement: Validate scan path against target
**Reason**: `suggest` command removed. Move already validates scan path against target.
**Migration**: Inherited by `move`.
