import json
import sys
from pathlib import Path

from ctxpack.cli import main


def run(tmp_path: Path, monkeypatch, *args: str) -> Path:
    out = tmp_path / "context.md"
    monkeypatch.setattr(sys, "argv", ["ctxpack", str(tmp_path), "--out", str(out), *args])
    main()
    return out


def test_writes_context_file(tmp_path, monkeypatch):
    (tmp_path / "a.py").write_text("print('a')\n")
    (tmp_path / "b.py").write_text("print('b')\n")

    out = run(tmp_path, monkeypatch)
    text = out.read_text()

    assert "## " in text
    assert "print('a')" in text
    assert "print('b')" in text


def test_respects_budget(tmp_path, monkeypatch):
    (tmp_path / "small.py").write_text("x = 1\n")
    (tmp_path / "large.py").write_text("y = 2\n" * 10_000)

    out = run(tmp_path, monkeypatch, "--budget", "50")
    text = out.read_text()

    assert "small.py" in text
    assert "large.py" not in text


def test_ignores_git_directory(tmp_path, monkeypatch):
    (tmp_path / "keep.py").write_text("keep = True\n")
    git_dir = tmp_path / ".git"
    git_dir.mkdir()
    (git_dir / "config").write_text("secret = True\n")

    out = run(tmp_path, monkeypatch)
    text = out.read_text()

    assert "keep.py" in text
    assert "secret = True" not in text


def test_json_manifest(tmp_path, monkeypatch, capsys):
    (tmp_path / "a.py").write_text("a = 1\n")
    monkeypatch.setattr(sys, "argv", ["ctxpack", str(tmp_path), "--json"])

    main()

    payload = json.loads(capsys.readouterr().out)
    assert payload["total_tokens"] > 0
    assert payload["files"][0]["path"].endswith("a.py")

