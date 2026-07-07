#!/usr/bin/env python3
import argparse
import re
from pathlib import Path
from collections import Counter

TEXT_EXTENSIONS = {".tsx", ".jsx", ".ts", ".js", ".html", ".css", ".mdx", ".vue", ".svelte"}

CHECKS = [
    ("purple/blue gradient default", re.compile(r"(from-(purple|violet|indigo).{0,80}to-(blue|cyan)|linear-gradient\([^)]*(purple|violet|indigo))", re.I | re.S)),
    ("excessive large rounding", re.compile(r"rounded-(2xl|3xl|full)", re.I)),
    ("generic three-column grid", re.compile(r"(grid-cols-3|lg:grid-cols-3)", re.I)),
    ("generic centered hero", re.compile(r"(text-center.{0,300}(max-w-|mx-auto)|mx-auto.{0,300}text-center)", re.I | re.S)),
    ("glassmorphism", re.compile(r"(backdrop-blur|bg-white/10|bg-black/10)", re.I)),
    ("placeholder content", re.compile(r"(lorem ipsum|acme inc|your company|trusted by thousands)", re.I)),
    ("fake proof language", re.compile(r"(\d+[kKmM]\+ users|trusted by \d+|99\.9% uptime)", re.I)),
]

def read_files(root: Path):
    for path in root.rglob("*"):
        if path.is_file() and path.suffix.lower() in TEXT_EXTENSIONS:
            try:
                yield path, path.read_text(errors="ignore")
            except OSError:
                continue

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("path", nargs="?", default="src")
    args = parser.parse_args()
    root = Path(args.path)

    if not root.exists():
        raise SystemExit(f"Path not found: {root}")

    totals = Counter()
    examples = {name: [] for name, _ in CHECKS}

    for path, text in read_files(root):
        for name, pattern in CHECKS:
            matches = list(pattern.finditer(text))
            if matches:
                totals[name] += len(matches)
                if len(examples[name]) < 3:
                    examples[name].append(str(path))

    print("\nAnti-template audit")
    print("===================")
    if not totals:
        print("No obvious template defaults detected. Visual review is still required.")
        return

    severity = 0
    for name, count in totals.most_common():
        severity += count
        print(f"- {name}: {count} occurrence(s)")
        for path in examples[name]:
            print(f"    {path}")

    print("\nInterpretation")
    if severity >= 15:
        print("FAIL: the implementation strongly resembles a generic generated template.")
    elif severity >= 7:
        print("REVISE: multiple defaults need deliberate redesign.")
    else:
        print("REVIEW: a few defaults may be justified, but inspect them visually.")

    print("\nThis script detects patterns, not design quality. Complete the visual QA scorecard.")

if __name__ == "__main__":
    main()
