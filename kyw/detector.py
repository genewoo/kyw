"""Language detection via marker files."""

from pathlib import Path


def detect_language(project_path, language_rules):
    """Detect the primary language of a project directory.

    Checks marker files in order. Returns the first matching language,
    or 'unknown' if no markers found.
    """
    project_path = Path(project_path)

    for lang, rules in language_rules.items():
        markers = rules.get("markers", [])
        for marker in markers:
            if (project_path / marker).exists():
                return lang

    return "unknown"
