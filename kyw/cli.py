"""CLI entry point with subcommands."""

import argparse
import os
import shutil
import sys
from collections import Counter
from pathlib import Path

from kyw.config import load, init_config
from kyw.scanner import scan_workspace


def cmd_init(args):
    """Create default config file."""
    path, created = init_config()
    if created:
        print(f"Created config at {path}")
    else:
        print(f"Config already exists at {path}")


def cmd_scan(args):
    """Scan workspace and print report."""
    config = load(args.config)
    scan_paths = [args.path] if args.path else config["scan_paths"]

    if not scan_paths:
        print("No scan paths configured. Run 'kyw init' or specify --path.", file=sys.stderr)
        sys.exit(1)

    projects = scan_workspace(scan_paths, config["ignore"], config["language_rules"])

    if not projects:
        print("No projects found.")
        return

    # Table
    header = f"{'PROJECT':<35} {'LANGUAGE':<12} {'LAST MODIFIED':<18} {'PATH'}"
    print(header)
    print("-" * len(header))

    for p in sorted(projects, key=lambda x: (x["language"], x["name"])):
        print(f"{p['name']:<35} {p['language']:<12} {p['last_modified']:<18} {p['path']}")

    # Summary
    print()
    lang_counts = Counter(p["language"] for p in projects)
    summary = ", ".join(f"{lang}: {count}" for lang, count in sorted(lang_counts.items(), key=lambda x: -x[1]))
    print(f"Total: {len(projects)} projects — {summary}")


def cmd_suggest(args):
    """Suggest reorganization moves."""
    config = load(args.config)
    scan_paths = [args.path] if args.path else config["scan_paths"]

    if not scan_paths:
        print("No scan paths configured. Run 'kyw init' or specify --path.", file=sys.stderr)
        sys.exit(1)

    projects = scan_workspace(scan_paths, config["ignore"], config["language_rules"])
    unknown_bucket = config.get("unknown_bucket", "misc")

    # Compute target paths
    base_dir = Path(scan_paths[0]).parent  # workspaces/
    suggestions = []
    conflicts = []

    # Check for name conflicts per language bucket
    buckets = {}
    for p in projects:
        lang = p["language"] if p["language"] != "unknown" else unknown_bucket
        key = (lang, p["name"])
        buckets.setdefault(lang, []).append(p)

    for p in projects:
        lang = p["language"] if p["language"] != "unknown" else unknown_bucket
        target = base_dir / lang / p["name"]

        # Check conflict
        same_bucket = [x for x in buckets[lang] if x["name"] == p["name"]]
        if len(same_bucket) > 1:
            conflicts.append((p, same_bucket))
            continue

        suggestions.append({
            "name": p["name"],
            "current": p["path"],
            "target": str(target),
            "language": p["language"],
        })

    if not suggestions and not conflicts:
        print("Nothing to suggest.")
        return

    if suggestions:
        header = f"{'PROJECT':<35} {'LANG':<10} {'CURRENT':<50} {'TARGET'}"
        print("Suggested moves:")
        print(header)
        print("-" * 120)
        for s in sorted(suggestions, key=lambda x: (x["language"], x["name"])):
            print(f"{s['name']:<35} {s['language']:<10} {s['current']:<50} {s['target']}")

    if conflicts:
        print("\nConflicts (skipped):")
        seen = set()
        for p, group in conflicts:
            key = (p["language"], p["name"])
            if key in seen:
                continue
            seen.add(key)
            paths = [x["path"] for x in group]
            print(f"  {p['name']} ({p['language']}): {', '.join(paths)}")


def cmd_move(args):
    """Execute reorganization (dry-run by default)."""
    config = load(args.config)
    scan_paths = [args.path] if args.path else config["scan_paths"]

    if not scan_paths:
        print("No scan paths configured. Run 'kyw init' or specify --path.", file=sys.stderr)
        sys.exit(1)

    projects = scan_workspace(scan_paths, config["ignore"], config["language_rules"])
    unknown_bucket = config.get("unknown_bucket", "misc")
    base_dir = Path(scan_paths[0]).parent

    # Compute moves
    buckets = {}
    for p in projects:
        lang = p["language"] if p["language"] != "unknown" else unknown_bucket
        buckets.setdefault(lang, []).append(p)

    moves = []
    skipped = []

    for p in projects:
        lang = p["language"] if p["language"] != "unknown" else unknown_bucket
        target = base_dir / lang / p["name"]

        # Check conflict
        same_bucket = [x for x in buckets[lang] if x["name"] == p["name"]]
        if len(same_bucket) > 1:
            skipped.append((p, "name conflict"))
            continue

        if target.exists():
            skipped.append((p, "target exists"))
            continue

        moves.append({"project": p, "target": target})

    if not moves:
        print("Nothing to move.")
        return

    dry_run = not args.confirm

    if dry_run:
        print("DRY RUN — no files will be moved. Use --confirm to execute.\n")

    for m in moves:
        p = m["project"]
        target = m["target"]
        if dry_run:
            print(f"  {p['path']}  →  {target}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(p["path"], str(target))
            print(f"  Moved: {p['name']} → {target}")

    if skipped:
        print(f"\nSkipped ({len(skipped)}):")
        for p, reason in skipped:
            print(f"  {p['name']}: {reason}")

    action = "planned" if dry_run else "executed"
    print(f"\n{len(moves)} moves {action}, {len(skipped)} skipped.")


def main():
    parser = argparse.ArgumentParser(
        prog="kyw",
        description="Workspace organizer — scan, suggest, and reorganize projects by language.",
    )
    parser.add_argument("--config", help="Path to config file")

    sub = parser.add_subparsers(dest="command")

    # init
    sub.add_parser("init", help="Create default config file")

    # scan
    p_scan = sub.add_parser("scan", help="Scan workspace and report")
    p_scan.add_argument("--path", help="Override scan path")

    # suggest
    p_suggest = sub.add_parser("suggest", help="Suggest reorganization moves")
    p_suggest.add_argument("--path", help="Override scan path")

    # move
    p_move = sub.add_parser("move", help="Execute reorganization (dry-run by default)")
    p_move.add_argument("--path", help="Override scan path")
    p_move.add_argument("--confirm", action="store_true", help="Actually move files")

    args = parser.parse_args()

    if args.command == "init":
        cmd_init(args)
    elif args.command == "scan":
        cmd_scan(args)
    elif args.command == "suggest":
        cmd_suggest(args)
    elif args.command == "move":
        cmd_move(args)
    else:
        parser.print_help()
