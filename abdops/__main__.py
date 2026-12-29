import argparse
import json
from datetime import date
from pathlib import Path
from .core import analyze, digest, normalize
from .feeds import collect

def main():
    parser = argparse.ArgumentParser(description="AbdOps evidence-first radar")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--input", type=Path)
    group.add_argument("--fetch", action="store_true", help="Opt in to public GitHub Atom requests")
    parser.add_argument("--as-of", default=date.today().isoformat())
    parser.add_argument("--format", choices=["json", "digest", "records"], default="json")
    args = parser.parse_args()
    try:
        if args.fetch:
            records = collect()
        else:
            if args.input.stat().st_size > 5_000_000:
                raise ValueError("Input exceeds 5 MB")
            records = json.loads(args.input.read_text(encoding="utf-8"))
        if args.format == "records":
            print(json.dumps(normalize(records), indent=2, ensure_ascii=False))
        else:
            report = analyze(records, args.as_of)
            print(digest(report) if args.format == "digest" else json.dumps(report, indent=2, ensure_ascii=False))
    except (ValueError, OSError) as exc:
        parser.exit(2, f"AbdOps: {exc}\n")

if __name__ == "__main__":
    main()
