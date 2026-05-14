"""Language detection via marker files."""

from pathlib import Path

from kyw.cloc import detect_by_cloc

ENV_LANGUAGE_MAP = {
    ".venv": "python",
    "venv": "python",
    "node_modules": "node",
}


def _detect_by_env(project_path):
    """Detect language from environment directories."""
    for dirname, lang in ENV_LANGUAGE_MAP.items():
        if (project_path / dirname).is_dir():
            return lang
    return None


def detect_language(project_path, language_rules):
    """Detect the primary language of a project directory.

    Checks marker files in order, then environment directories.
    Returns the first matching language, or 'unknown' if nothing found.
    """
    project_path = Path(project_path)

    # Layer 1: marker files
    for lang, rules in language_rules.items():
        markers = rules.get("markers", [])
        for marker in markers:
            if (project_path / marker).exists():
                return lang

    # Layer 2: environment directories
    env_lang = _detect_by_env(project_path)
    if env_lang:
        return env_lang

    # Layer 3: cloc fallback
    cloc_lang = detect_by_cloc(project_path)
    if cloc_lang:
        return cloc_lang

    return "unknown"
