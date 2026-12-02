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

## Benchmarks

| Repo    | Files | Tokens saved | Time |
|---------|-------|--------------|------|
| fastapi | 1,204 | 63%          | 1.2s |
| django  | 4,881 | 71%          | 3.8s |

## License

MIT
