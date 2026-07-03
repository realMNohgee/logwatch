#!/usr/bin/env python3
"""logwatch — Real-time tail with colorized output. Zero dependencies, pure Python stdlib."""

import argparse
import re
import sys
import time
from pathlib import Path


# ANSI color codes
COLORS = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "dim": "\033[2m",
    "reset": "\033[0m",
    "bold": "\033[1m",
}

# Built-in color patterns: (regex, color_name)
PATTERNS = [
    (re.compile(r"ERROR", re.IGNORECASE), "red"),
    (re.compile(r"WARNING|WARN", re.IGNORECASE), "yellow"),
    (re.compile(r"INFO", re.IGNORECASE), "green"),
    (re.compile(r"DEBUG", re.IGNORECASE), "dim"),
    # IP addresses
    (re.compile(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b"), "cyan"),
    # Timestamps (various formats)
    (re.compile(r"\b\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|[+-]\d{2}:?\d{2})?\b"), "dim"),
    (re.compile(r"\b\d{2}:\d{2}:\d{2}(?:\.\d+)?\b"), "dim"),
    # Numbers (standalone, excluding IPs)
    (re.compile(r"(?<!\d\.)(?<!\d)\d+(?:\.\d+)?(?!\.?\d)"), "magenta"),
]


def colorize(line):
    """Apply color patterns to a line. First match wins per character."""
    # We'll track which char ranges are already colored
    covered = set()

    # Collect all matches
    matches = []
    for pattern, color in PATTERNS:
        for m in pattern.finditer(line):
            matches.append((m.start(), m.end(), color))

    # Sort by start position
    matches.sort()

    # Filter overlapping matches (first match wins)
    final_matches = []
    matched_ranges = []
    for start, end, color in matches:
        overlap = False
        for ms, me in matched_ranges:
            if start < me and end > ms:
                overlap = True
                break
        if not overlap:
            final_matches.append((start, end, color))
            matched_ranges.append((start, end))

    # Build colored output
    result = []
    pos = 0
    for start, end, color in final_matches:
        result.append(line[pos:start])
        result.append(COLORS.get(color, ""))
        result.append(line[start:end])
        result.append(COLORS["reset"])
        pos = end
    result.append(line[pos:])

    return "".join(result)


def cmd_patterns(args):
    """Show built-in color rules."""
    if args.format == "json":
        import json
        rules = [
            {"pattern": p.pattern, "color": c}
            for p, c in PATTERNS
        ]
        print(json.dumps(rules, indent=2))
    else:
        print("Built-in color patterns:")
        print()
        for pattern, color in PATTERNS:
            color_display = f"{COLORS.get(color, '')}{color}{COLORS['reset']}"
            print(f"  {color_display:30s}  {pattern.pattern}")


def cmd_parse(args):
    """Colorize a static file."""
    path = Path(args.file)
    if not path.exists():
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    with open(path, "r") as f:
        for line in f:
            line = line.rstrip("\n")
            print(colorize(line))


def cmd_watch(args):
    """Tail and colorize a file in real-time."""
    path = Path(args.file)
    if not path.exists():
        print(f"Error: file not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    # Seek to end initially, then follow
    with open(path, "r") as f:
        if args.follow:
            # Start from current end
            f.seek(0, 2)

        while True:
            line = f.readline()
            if line:
                line = line.rstrip("\n")
                print(colorize(line))
            else:
                if not args.follow:
                    break
                time.sleep(0.1)


def main():
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--format", choices=["text", "json"], default="text")

    p = argparse.ArgumentParser(
        description="logwatch — Real-time tail with colorized output"
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    # watch
    s = sub.add_parser("watch", parents=[common], help="Tail and colorize a file")
    s.add_argument("file", help="Log file to watch")
    s.add_argument("--follow", "-f", action="store_true", help="Follow file in real-time (tail -f mode)")

    # parse
    s = sub.add_parser("parse", parents=[common], help="Colorize a static file")
    s.add_argument("file", help="Log file to parse")

    # patterns
    s = sub.add_parser("patterns", parents=[common], help="Show built-in color rules")

    args = p.parse_args()

    handlers = {
        "watch": cmd_watch,
        "parse": cmd_parse,
        "patterns": cmd_patterns,
    }
    handlers[args.cmd](args)


if __name__ == "__main__":
    main()
