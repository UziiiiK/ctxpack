import argparse
import json
import pathlib

from ctxpack import __version__


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", action="version", version=f"ctxpack {__version__}")
    parser.add_argument("root")
    parser.add_argument("--budget", type=int, default=120_000)
    parser.add_argument("--out", default="context.md")
    parser.add_argument("--json", action="store_true", help="emit a JSON manifest")
    args = parser.parse_args()

    root = pathlib.Path(args.root)
    parts: list[str] = []
    manifest: list[dict[str, object]] = []
    total = 0

    for path in sorted(root.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        text = path.read_text(errors="ignore")
        tokens = len(text) // 4
        if total + tokens > args.budget:
            continue
        parts.append(f"## {path}\n\n```\n{text}\n```")
        manifest.append({"path": str(path), "tokens": tokens})
        total += tokens

    if args.json:
        print(json.dumps({"total_tokens": total, "files": manifest}, indent=2))
        return

    pathlib.Path(args.out).write_text("\n\n".join(parts))
    print(f"wrote {args.out} ({total} tokens)")


if __name__ == "__main__":
    main()
