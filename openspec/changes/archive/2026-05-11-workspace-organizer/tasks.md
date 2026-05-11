## 1. Project Setup

- [x] 1.1 Create project structure: `kyw/` with `__main__.py`, `cli.py`, `detector.py`, `config.py`, `scanner.py`
- [x] 1.2 Create `setup.py` or `pyproject.toml` for the package
- [x] 1.3 Create default config template at `config.example.yaml`

## 2. Configuration

- [x] 2.1 Implement config loader: read `~/.config/kyw/config.yaml` with defaults fallback
- [x] 2.2 Implement `kyw init` command to create default config file
- [x] 2.3 Parse ignore list from config (exact names + glob patterns)

## 3. Language Detection

- [x] 3.1 Implement marker-file cascade detection (go.mod, pyproject.toml, package.json, Cargo.toml, pom.xml, build.gradle)
- [x] 3.2 Support custom language rules from config
- [x] 3.3 Return `unknown` when no markers match

## 4. Workspace Scanner

- [x] 4.1 Implement directory scanner: iterate scan paths, skip non-directories and ignored entries
- [x] 4.2 Apply ignore list (exact match + glob) to filter results
- [x] 4.3 For each project: detect language, collect path and last-modified date

## 5. Report Command

- [x] 5.1 Implement `kyw scan` command: run scanner and print table (name, language, path, last modified)
- [x] 5.2 Add language summary section (count per language)
- [x] 5.3 Support scanning a specific path argument (override config paths)

## 6. Suggest Command

- [x] 6.1 Implement `kyw suggest` command: compute target paths based on detected language
- [x] 6.2 Detect name conflicts (two projects same name, same language bucket)
- [x] 6.3 Print suggestion table: current path → suggested path

## 7. Move Command

- [x] 7.1 Implement `kyw move` with `--dry-run` as default
- [x] 7.2 Implement `--confirm` flag to execute actual moves
- [x] 7.3 Create target language bucket directories if missing
- [x] 7.4 Move project directories preserving all contents (including `.git/`)
- [x] 7.5 Abort and report error if target already exists
- [x] 7.6 Print summary of moves executed (or dry-run planned)

## 8. CLI Wiring

- [x] 8.1 Wire up argparse with subcommands: `scan`, `suggest`, `move`, `init`
- [x] 8.2 Add `--path` argument to override scan paths
- [x] 8.3 Add `--config` argument to specify custom config file
- [x] 8.4 Entry point: `python -m kyw` or `kyw` command

## 9. Testing

- [x] 9.1 Unit tests for language detection (marker file scenarios)
- [x] 9.2 Unit tests for ignore list (exact match, glob, precedence)
- [x] 9.3 Integration test for scan command with temp directory
- [x] 9.4 Integration test for move command (dry-run + confirm)
