"""Workspace scanning and project discovery."""

import fnmatch
import os
from pathlib import Path

from kyw.detector import detect_language


def is_ignored(name, ignore_list):
    """Check if a name matches any ignore entry (exact or glob)."""
    for pattern in ignore_list:
        if fnmatch.fnmatch(name, pattern):
            return True
        if name == pattern:
            return True
    return False


def scan_workspace(scan_paths, ignore_list, language_rules):
    """Scan directories and classify projects.

    Returns list of dicts: {name, path, language, last_modified}
    """
    projects = []

    for scan_path in scan_paths:
        scan_path = Path(scan_path)
        if not scan_path.is_dir():
            continue

        for entry in sorted(scan_path.iterdir()):
            if not entry.is_dir():
                continue
            if entry.name.startswith("."):
                continue
            if is_ignored(entry.name, ignore_list):
                continue

            language = detect_language(entry, language_rules)
            last_modified = get_last_modified(entry)
            size = get_dir_size(entry)

            projects.append({
                "name": entry.name,
                "path": str(entry),
                "language": language,
                "last_modified": last_modified,
                "size": size,
            })

    return projects


def get_dir_size(path):
    """Get total size of a directory in bytes, recursively."""
    total = 0
    try:
        for dirpath, dirnames, filenames in os.walk(path):
            for f in filenames:
                fp = os.path.join(dirpath, f)
                try:
                    total += os.path.getsize(fp)
                except (OSError, PermissionError):
                    continue
    except (OSError, PermissionError):
        pass
    return total


def get_last_modified(path):
    """Get the most recent modification time of files in a directory (top-level only)."""
    path = Path(path)
    latest = 0

    try:
        for entry in path.iterdir():
            try:
                mtime = entry.stat().st_mtime
                if mtime > latest:
                    latest = mtime
            except (OSError, PermissionError):
                continue
    except (OSError, PermissionError):
        pass

    if latest == 0:
        try:
            latest = path.stat().st_mtime
        except OSError:
            return None

    from datetime import datetime
    return datetime.fromtimestamp(latest).strftime("%Y-%m-%d %H:%M")
