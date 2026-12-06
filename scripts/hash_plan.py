"""Read-only exact-hash migration planner; Python 3.11+."""
import argparse
import hashlib
import json
from pathlib import Path

def index(root):
    if not root.is_dir():
        raise ValueError(f"Not a directory: {root}")
    result = {}
    for path in sorted(root.rglob("*")):
        if path.is_symlink() or not path.is_file():
            continue
        if path.suffix.lower() in {".json", ".xmp"}:
            continue
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        result.setdefault(digest, []).append(str(path.relative_to(root)))
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    source = index(args.source)
    destination = index(args.destination)
    missing = sorted(source.keys() - destination.keys())
    print(json.dumps({
        "source_files": sum(map(len, source.values())),
        "source_unique": len(source),
        "destination_unique": len(destination),
        "already_present": len(source.keys() & destination.keys()),
        "missing": [{"sha256": h, "representative": source[h][0]} for h in missing]
    }, indent=2))

if __name__ == "__main__":
    main()
