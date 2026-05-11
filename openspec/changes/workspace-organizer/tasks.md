## 1. Project Setup

- [ ] 1.1 Create project structure: `kyw/` with `__main__.py`, `cli.py`, `detector.py`, `config.py`, `scanner.py`
- [ ] 1.2 Create `setup.py` or `pyproject.toml` for the package
- [ ] 1.3 Create default config template at `config.example.yaml`

## 2. Configuration

- [ ] 2.1 Implement config loader: read `~/.config/kyw/config.yaml` with defaults fallback
- [ ] 2.2 Implement `kyw init` command to create default config file
- [ ] 2.3 Parse ignore list from config (exact names + glob patterns)

## 3. Language Detection

- [ ] 3.1 Implement marker-file cascade detection (go.mod, pyproject.toml, package.json, Cargo.toml, pom.xml, build.gradle)
- [ ] 3.2 Support custom language rules from config
- [ ] 3.3 Return `unknown` when no markers match

## 4. Workspace Scanner

- [ ] 4.1 Implement directory scanner: iterate scan paths, skip non-directories and ignored entries
- [ ] 4.2 Apply ignore list (exact match + glob) to filter results
- [ ] 4.3 For each project: detect language, collect path and last-modified date

## 5. Report Command

- [ ] 5.1 Implement `kyw scan` command: run scanner and print table (name, language, path, last modified)
- [ ] 5.2 Add language summary section (count per language)
- [ ] 5.3 Support scanning a specific path argument (override config paths)

## 6. Suggest Command

- [ ] 6.1 Implement `kyw suggest` command: compute target paths based on detected language
- [ ] 6.2 Detect name conflicts (two projects same name, same language bucket)
- [ ] 6.3 Print suggestion table: current path → suggested path

## 7. Move Command

- [ ] 7.1 Implement `kyw move` with `--dry-run` as default
- [ ] 7.2 Implement `--confirm` flag to execute actual moves
- [ ] 7.3 Create target language bucket directories if missing
- [ ] 7.4 Move project directories preserving all contents (including `.git/`)
- [ ] 7.5 Abort and report error if target already exists
- [ ] 7.6 Print summary of moves executed (or dry-run planned)

## 8. CLI Wiring

- [ ] 8.1 Wire up argparse with subcommands: `scan`, `suggest`, `move`, `init`
- [ ] 8.2 Add `--path` argument to override scan paths
- [ ] 8.3 Add `--config` argument to specify custom config file
- [ ] 8.4 Entry point: `python -m kyw` or `kyw` command

## 9. Testing

- [ ] 9.1 Unit tests for language detection (marker file scenarios)
- [ ] 9.2 Unit tests for ignore list (exact match, glob, precedence)
- [ ] 9.3 Integration test for scan command with temp directory
- [ ] 9.4 Integration test for move command (dry-run + confirm)
