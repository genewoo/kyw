"""Language detection via cloc (Count Lines of Code)."""

import csv
import subprocess
from io import StringIO

# Languages to ignore — not actual programming languages
NON_CODE_LANGUAGES = {
    "JSON", "YAML", "TOML", "XML", "INI", "Properties",
    "CSV", "Markdown", "Text", "reStructuredText",
    "make", "CMake", "Dockerfile", "ProGuard",
}

# Map cloc language names → kyw language categories
CLOC_LANGUAGE_MAP = {
    "TypeScript": "node",
    "JavaScript": "node",
    "Go": "go",
    "Python": "python",
    "Cython": "python",
    "Rust": "rust",
    "Java": "java",
    "Kotlin": "kotlin",
    "C++": "cpp",
    "C": "cpp",
    "C/C++ Header": "cpp",
    "CUDA": "cpp",
    "Objective-C": "cpp",
    "Objective-C++": "cpp",
    "Ruby": "ruby",
    "PHP": "php",
    "Swift": "swift",
    "Scala": "scala",
    "Elixir": "elixir",
    "Haskell": "haskell",
    "Dart": "dart",
    "R": "r",
    "Lua": "lua",
    "Perl": "perl",
}

EXCLUDE_DIRS = ".venv,node_modules,vendor,__pycache__,.git,venv,env,.mypy_cache,.tox,dist,build"


def detect_by_cloc(project_path):
    """Detect language by running cloc on the project.

    Returns language string or None if cloc unavailable or no code found.
    """
    try:
        result = subprocess.run(
            ["cloc", "--quiet", "--exclude-dir=" + EXCLUDE_DIRS, "--csv", str(project_path)],
            capture_output=True, text=True, timeout=60,
        )
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None

    if result.returncode != 0:
        return None

    return _parse_cloc_csv(result.stdout)


def _parse_cloc_csv(csv_text):
    """Parse cloc CSV output, return top language category or None."""
    reader = csv.DictReader(StringIO(csv_text))
    candidates = []

    for row in reader:
        lang = row.get("language", "")
        if lang == "SUM":
            continue
        if lang in NON_CODE_LANGUAGES:
            continue
        try:
            code = int(row.get("code", 0))
        except (ValueError, TypeError):
            continue
        if code <= 0:
            continue
        mapped = CLOC_LANGUAGE_MAP.get(lang)
        if mapped:
            candidates.append((mapped, code))

    if not candidates:
        return None

    # Aggregate by mapped language, pick top by total code lines
    totals = {}
    for lang, code in candidates:
        totals[lang] = totals.get(lang, 0) + code

    return max(totals, key=totals.get)
