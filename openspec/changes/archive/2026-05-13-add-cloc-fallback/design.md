## Context

After marker and env dir detection, ~20 directories in misc/ remain "unknown" despite containing actual code. These projects lack standard root-level project files but have code in subdirectories or loose files. `cloc` (Count Lines of Code) can identify the dominant language by scanning the entire project tree.

## Goals / Non-Goals

**Goals:**
- Add cloc-based fallback as Layer 3 for remaining unknowns
- Filter out non-code languages (JSON, YAML, Markdown, etc.)
- Map cloc language names to kyw categories (TS/JS → "node", C/C++ → "cpp")
- Gracefully skip if cloc is not installed

**Non-Goals:**
- Running cloc on projects already identified by markers/env dirs
- Supporting multiple languages per project (pick top one)
- Making cloc a required dependency

## Decisions

- **Exclude common dependency dirs**: `.venv,node_modules,vendor,__pycache__,.git,venv,env,.mypy_cache,.tox,dist,build` — prevents scanning vendored code which would skew results
- **Non-code language filter**: JSON, YAML, TOML, XML, INI, Properties, CSV, Markdown, Text, reStructuredText, make, CMake, Dockerfile, ProGuard — these are config/docs, not programming languages
- **Aggregate by mapped language**: C + C++ + CUDA + Objective-C all aggregate to "cpp". TypeScript + JavaScript both map to "node". Pick the mapped category with the most total code lines.
- **60-second timeout**: Prevents hanging on extremely large directories
- **Optional dependency**: `subprocess.run` with `FileNotFoundError` catch — if cloc isn't installed, return None silently

## Risks / Trade-offs

- **Performance**: cloc scans the full tree, could be slow on large repos. Mitigated by exclusions and timeout. The dspy directory with .venv took 121s without exclusions — with exclusions it should be under 5s.
- **Accuracy on monorepos**: A monorepo with sub-projects in different languages gets classified by the dominant language. This is a simplification but matches the "one project, one language" model.
- **JSON-heavy projects**: Projects like `models` (HuggingFace model files) have massive JSON that gets filtered out, leaving no code — correctly returns None.
