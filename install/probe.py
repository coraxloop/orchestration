"""Check page capability, not the authenticity of the selected executable."""

from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time


def invoke(command):
    result = subprocess.run(command, capture_output=True, text=True, timeout=30)
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip() or "no diagnostic"
        if "--help" in command:
            detail = "Installed tools lack usable pages support. Install tools v0.36.0 or later. " + detail
        raise ValueError(f"pages exited {result.returncode}: {detail}")
    return result.stdout + result.stderr


def probe(program, parent):
    flags = ["--installed", "--source-root", "--build-root", "--directory", "--output",
             "--repository", "--release", "--commit", "--state"]
    help_text = invoke([program, "pages", "--help"])
    for flag in flags:
        if not re.search(r"(?<![\w-])" + flag + r"(?![\w-])", help_text):
            raise ValueError(f"missing pages option {flag}")

    with tempfile.TemporaryDirectory(dir=parent, prefix="page trial ") as temporary:
        root = Path(temporary)
        source = root / "source"
        build = root / "build"
        info = build / "meson-info"
        source.mkdir()
        info.mkdir(parents=True)
        page = build / "producer.md"
        page.write_bytes(b"# Sample\n")
        guide = build / "guide.md"
        notes = source / "notes.md"
        notes.write_bytes(b"# Notes\n")
        guide.write_bytes(b"# Guide\n")
        index = build / "INDEX.md"
        directory = root / "package"
        installed = info / "intro-installed.json"
        installed.write_text(json.dumps({
            str(page): str(directory / "links/renamed.md"),
            str(guide): str(directory / guide.name),
            str(index): str(directory / "INDEX.md"),
        }), encoding="utf-8")
        # Renamed copies appear only in the installed plan.
        targets = [
            {"filename": [str(guide)], "target_sources": [{"sources": [str(page), str(notes)]}]},
            {"filename": [str(index)], "target_sources": [{"sources": []}]},
        ]
        (info / "intro-targets.json").write_text(json.dumps(targets), encoding="utf-8")
        invoke([program, "pages", "--installed", installed, "--source-root", source,
                "--build-root", build, "--directory", directory, "--output", index,
                "--repository", "orchestration", "--release", "unreleased",
                "--commit", "a" * 40, "--state", "clean"])
        if index.is_symlink() or not index.is_file():
            raise ValueError("pages did not produce a regular index")
        body = index.read_text(encoding="utf-8")
        links = re.findall(r"\]\(([^)]+)\)", body)
        if links.count("links/renamed.md") != 1 or links.count("guide.md") != 1 or "INDEX.md" in links:
            raise ValueError("expected one renamed page link, one guide link and no self-entry")
        for path in (page, guide):
            if sha256(path.read_bytes()).hexdigest() not in body:
                raise ValueError(f"wrong page digest for {path.name}")
        if "generated producer.md" not in body or "generated guide.md by a target with 2 inputs" not in body:
            raise ValueError("wrong generated origin or input count")


if __name__ == "__main__":
    start = time.monotonic()
    try:
        probe(sys.argv[1], sys.argv[2])
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"Installation needs a compatible pages writer: {error}")
    finally:
        print(f"pages probe wall_seconds={time.monotonic() - start:.6f}")
