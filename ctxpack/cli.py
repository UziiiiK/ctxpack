import argparse
import pathlib

from ctxpack import __version__


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", action="version", version=f"ctxpack {__version__}")
    parser.add_argument("root")
    parser.add_argument("--budget", type=int, default=120_000)
    parser.add_argument("--out", default="context.md")
    args = parser.parse_args()

    root = pathlib.Path(args.root)
    parts: list[str] = []
    total = 0

    for path in sorted(root.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        text = path.read_text(errors="ignore")
        tokens = len(text) // 4
        if total + tokens > args.budget:
            continue
        parts.append(f"## {path}\n\n```\n{text}\n```")
        total += tokens

    pathlib.Path(args.out).write_text("\n\n".join(parts))
    print(f"wrote {args.out} ({total} tokens)")


if __name__ == "__main__":
    main()
