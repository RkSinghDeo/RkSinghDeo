"""Copy the newest notes from aws-data-notes into this profile README.

aws-data-notes keeps its own index in its README, one line per note:

    - [title](folder/file.md) (YYYY-MM-DD)

This script reads that index, takes the newest few notes across all folders
and writes them between the notes markers here, with absolute links so they
work from the profile page.

    python scripts/update_notes.py                     # fetch the index, rewrite README.md
    python scripts/update_notes.py --source FILE       # read the index from a local file
    python scripts/update_notes.py --source FILE --check  # exit 1 if README.md is stale
"""

from __future__ import annotations

import argparse
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
SOURCE_URL = "https://raw.githubusercontent.com/RkSinghDeo/aws-data-notes/main/README.md"
NOTES_BASE = "https://github.com/RkSinghDeo/aws-data-notes/blob/main/"
START = "<!-- notes:start -->"
END = "<!-- notes:end -->"
LIMIT = 5

# only lines inside the notes repo's index markers count, so a link in its
# intro text can never be mistaken for a note
INDEX_RE = re.compile(r"<!-- index:start -->(.*?)<!-- index:end -->", re.DOTALL)
NOTE_RE = re.compile(
    r"^- \[(?P<title>.+)\]\((?P<path>[\w./-]+\.md)\) \((?P<date>\d{4}-\d{2}-\d{2})\)$"
)


def parse_index(source: str) -> list[tuple[str, str, str]]:
    match = INDEX_RE.search(source)
    if not match:
        raise ValueError("notes index markers not found in the source README")
    notes = []
    for line in match.group(1).splitlines():
        m = NOTE_RE.match(line.strip())
        if m:
            notes.append((m["date"], m["title"], m["path"]))
    if not notes:
        raise ValueError("notes index is empty")
    return notes


def render(notes: list[tuple[str, str, str]], limit: int = LIMIT) -> str:
    # newest first; ties broken by path so the output does not flip between runs
    newest = sorted(notes, key=lambda n: (n[0], n[2]), reverse=True)[:limit]
    return "\n".join(f"- [{title}]({NOTES_BASE}{path}) ({date})" for date, title, path in newest)


def update(readme: str, block: str) -> str:
    if START not in readme or END not in readme:
        raise ValueError("README.md is missing the notes markers")
    head, rest = readme.split(START, 1)
    _, tail = rest.split(END, 1)
    return f"{head}{START}\n{block}\n{END}{tail}"


def fetch(url: str) -> str:
    with urllib.request.urlopen(url, timeout=30) as resp:
        return resp.read().decode("utf-8")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", help="local copy of the aws-data-notes README")
    parser.add_argument("--check", action="store_true", help="fail if README.md is stale")
    parser.add_argument("--readme", default=str(README))
    args = parser.parse_args(argv)

    source = Path(args.source).read_text(encoding="utf-8") if args.source else fetch(SOURCE_URL)
    readme_path = Path(args.readme)
    current = readme_path.read_text(encoding="utf-8")
    new = update(current, render(parse_index(source)))

    if args.check:
        if new != current:
            print("README.md notes list is stale; run scripts/update_notes.py", file=sys.stderr)
            return 1
        return 0
    if new != current:
        readme_path.write_text(new, encoding="utf-8")
        print("README.md updated")
    else:
        print("README.md already current")
    return 0


if __name__ == "__main__":
    sys.exit(main())
