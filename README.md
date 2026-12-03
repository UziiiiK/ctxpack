# ctxpack

Minimal context packer for LLM coding agents.

## Why

Most coding agents choke on large repositories. `ctxpack` ranks files by
relevance, packs them into a token budget, and writes one context file.

## Install

```bash
pip install ctxpack
```

## Usage

```bash
ctxpack ./src --budget 120000 --out context.md
```

## Example output

```text
$ ctxpack . --budget 1500 --out context.md
wrote context.md (1484 tokens)
```

`context.md` contains one section per included file, each with a header and
the file body inside a fenced block, until the token budget is reached.
Files that would overflow the budget are skipped.

## Why not just concatenate?

Concatenation blows the context window and hides which files mattered.
`ctxpack` stops at the budget, keeps the manifest inspectable with `--json`,
and never writes a partial file.

## License

MIT
