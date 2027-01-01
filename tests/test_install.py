"""Check selection and installed resource paths independently of the stage."""

import hashlib
import os
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

SOURCE, BUILD, GIT, PAYLOAD = sys.argv[1:]
sys.argv[1:] = []
SOURCE, BUILD = Path(SOURCE), Path(BUILD)
sys.path.insert(0, str(SOURCE / "install"))
from sources import LICENCES, RESOURCES, check_destinations, classify, inventory
import probe


class InstallSources(unittest.TestCase):
    def test_install_destinations(self):
        with tempfile.TemporaryDirectory(dir=BUILD) as folder:
            home = Path(folder).resolve()
            resources = home / ".local/share/orchestration"
            reading = home / ".local/share/doc/orchestration"
            safe = home / ".local/share/orchestration-test"
            alias = home / "alias"
            alias.symlink_to(home, target_is_directory=True)
            with self.subTest(case="linked home"):
                self.assertEqual(check_destinations(alias, resources, safe, safe), (True, resources))
            for name, targets, default, refused in [
                ("equal", (resources, reading, safe), True, resources),
                ("crossed resources", (reading, safe, safe), False, reading),
                ("crossed reading", (safe, resources, safe), False, resources),
                ("nested licence", (safe, safe, reading / "terms"), False, reading / "terms"),
                ("alias", (alias / resources.relative_to(home), safe, safe), True, resources),
                ("missing tail", (safe, alias / resources.relative_to(home) / "new/pages", safe),
                 False, resources / "new/pages"),
                ("sibling", (safe, safe / "docs", safe / "terms"), False, None),
            ]:
                with self.subTest(case=name):
                    self.assertEqual(check_destinations(home, *targets), (default, refused))

    def test_all_declared_inputs(self):
        declared = (BUILD / "declared-paths.txt").read_text().splitlines()
        commit = subprocess.check_output([GIT, "-C", SOURCE, "rev-parse", "HEAD"]).decode().strip()
        inventory(SOURCE.resolve(), GIT, commit, require_clean=False)
        tracked = subprocess.check_output([GIT, "-C", SOURCE, "ls-files", "-z"]).decode().split("\0")
        for path in sorted(set(declared) | set(filter(None, tracked))):
            with self.subTest(path=path):
                classify(path)

    def test_consumers(self):
        self.assertEqual(RESOURCES["docs/spec.md"], "spec/spec.md")
        self.assertEqual(RESOURCES["docs/build-policy.md"], "docs/build-policy.md")
        self.assertEqual(RESOURCES["docs/commit-signing.md"], "docs/commit-signing.md")
        self.assertEqual(RESOURCES["ORCHESTRATION.md"], "ORCHESTRATION.md")
        self.assertIn("Roadmap (Which part to read)", (SOURCE / "ORCHESTRATION.md").read_text())
        self.assertEqual(len(RESOURCES), len(set(RESOURCES.values())))
        self.assertEqual(RESOURCES["operations.md"], "operations.md")
        for name in ("common", "claude", "antigravity"):
            path = f"environment/{name}.md"
            self.assertEqual(RESOURCES[path], path)
        registry = "adr/011-environment-kinds.md"
        self.assertEqual(RESOURCES[registry], registry)
        tracked = subprocess.check_output([GIT, "-C", SOURCE, "ls-files", "-z", "docs/spec/*.md", "docs/examples/"])
        for path in filter(None, tracked.decode().split("\0")):
            self.assertEqual(RESOURCES[path], path.removeprefix("docs/"))

    def test_install_declarations(self):
        plan = BUILD / "expected-files.txt"
        if PAYLOAD == "false":
            self.assertEqual(plan.read_bytes(), b"")
            return
        installed = json.loads((BUILD / "meson-info/intro-installed.json").read_bytes())
        names = plan.read_text().splitlines()
        self.assertEqual(names, sorted(installed.values()))
        root = Path(installed[str(BUILD / "labels.toml")]).parent
        for destination in RESOURCES.values():
            self.assertIn(str(root / destination), names)

    def test_selection_and_drift(self):
        with tempfile.TemporaryDirectory(dir=BUILD) as folder:
            root = Path(folder).resolve()

            def git(*args):
                return subprocess.check_output([GIT, "-C", root, *args], timeout=15).decode().strip()

            def save():
                git("add", "-A")
                git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                    "-c", "commit.gpgsign=false", "commit", "-qm", "Fixture")
                return git("rev-parse", "HEAD")

            git("init", "-q", "--template=")
            git("config", "core.hooksPath", str(root / ".git/no-hooks"))
            git("config", "core.excludesFile", os.devnull)
            for path in RESOURCES.keys() | LICENCES:
                item = root / path
                item.parent.mkdir(parents=True, exist_ok=True)
                item.write_bytes(b"fixture")
            initial = save()
            before = inventory(root, GIT, initial)
            dirty = root / "untracked.txt"
            dirty.write_bytes(b"fixture")
            with self.assertRaisesRegex(ValueError, "requires a clean checkout"):
                inventory(root, GIT, initial)
            dirty.unlink()
            for addition in ("docs/examples/linter/extra.toml", "docs/spec/extra.md"):
                with self.subTest(path=addition), self.assertRaisesRegex(ValueError, "missing resource destination"):
                    classify(addition)
            self.assertEqual(classify("install/extra.py"), "exclude:development")
            self.assertIn("resource\tdocs/examples/.gitignore\texamples/.gitignore", before)
            extra = root / "extra.md"
            extra.write_bytes(b"new")
            added = save()
            self.assertIn("reading\textra.md", inventory(root, GIT, added))
            extra.unlink()
            removed = save()
            self.assertEqual(before.splitlines()[1:], inventory(root, GIT, removed).splitlines()[1:])
            for name, reason in (("bad name.md", "unsafe install path"),
                                 ("extra.bin", "unclassified install input")):
                item = root / name
                item.write_bytes(b"fixture")
                with self.assertRaisesRegex(ValueError, reason):
                    inventory(root, GIT, save())
                item.unlink()
                removed = save()
            licence = root / "LICENSE-DOCS"
            licence.unlink()
            with self.assertRaisesRegex(ValueError, "missing required input"):
                inventory(root, GIT, save())
            licence.write_bytes(b"fixture")
            removed = save()
            with self.assertRaisesRegex(ValueError, "HEAD changed"):
                inventory(root, GIT, initial)
            edited = root / "ORCHESTRATION.md"
            committed = inventory(root, GIT, removed)
            edited.write_bytes(b"changed")
            self.assertEqual(inventory(root, GIT, removed, require_clean=False), committed)
            with self.assertRaisesRegex(ValueError, "requires a clean checkout"):
                inventory(root, GIT, removed)
            git("tag", "v1", removed)
            plan = BUILD / (root.name + ".tsv")
            self.addCleanup(plan.unlink, missing_ok=True)
            plan.write_text(committed, encoding="utf-8")
            edited.write_bytes(b"fixture")
            check = [sys.executable, "-B", SOURCE / "install/sources.py", root, GIT, removed, plan, "v1"]
            subprocess.run(check, check=True, timeout=15)
            short = subprocess.run(check[:-1], capture_output=True, timeout=15)
            self.assertEqual(short.returncode, 1)
            self.assertIn(b"Supply the release name", short.stderr)
            git("tag", "-f", "v1", initial)
            refused = subprocess.run(check, capture_output=True, timeout=15)
            self.assertEqual(refused.returncode, 1)
            self.assertIn(b"Release tag moved", refused.stderr)
            edited.write_bytes(b"changed")
            git("update-index", "--assume-unchanged", edited.name)
            with self.assertRaisesRegex(ValueError, "bytes differ"):
                inventory(root, GIT, removed)
            edited.unlink()
            with self.assertRaisesRegex(ValueError, "unsafe working input"):
                inventory(root, GIT, removed, require_clean=False)


class Pages(unittest.TestCase):
    def test_writer_failure(self):
        failed = subprocess.CompletedProcess(["writer"], 2, "", "unsupported")
        with patch.object(subprocess, "run", return_value=failed):
            with self.assertRaisesRegex(ValueError, "pages exited 2"):
                probe.probe("writer", BUILD)

    def test_missing_flag(self):
        with patch.object(probe, "invoke", return_value="--installed --source-root"):
            with self.assertRaisesRegex(ValueError, "missing pages option --build-root"):
                probe.probe("writer", BUILD)

    def test_page_contract(self):
        def clean(page):
            return page

        def simulate(args):
            if "--help" in args:
                return "--installed --source-root --build-root --directory --output --repository --release --commit --state"
            output = args[args.index("--output") + 1]
            installed = json.loads(args[args.index("--installed") + 1].read_bytes())
            directory = args[args.index("--directory") + 1]
            producer = output.parent / "producer.md"
            guide = output.parent / "guide.md"
            self.assertEqual(installed[str(producer)], str(directory / "links/renamed.md"))
            self.assertEqual(installed[str(guide)], str(directory / "guide.md"))
            targets = json.loads((output.parent / "meson-info/intro-targets.json").read_bytes())
            self.assertEqual([target["filename"] for target in targets], [[str(guide)], [str(output)]])
            self.assertEqual([target["target_sources"] for target in targets], [
                [{"sources": [str(producer), str(output.parent.parent / "source/notes.md")]}],
                [{"sources": []}],
            ])
            digest = hashlib.sha256(producer.read_bytes()).hexdigest()
            guide_digest = hashlib.sha256(guide.read_bytes()).hexdigest()
            page = (f"[page](links/renamed.md) generated producer.md {digest}\n"
                    f"[guide](guide.md) generated guide.md by a target with 2 inputs {guide_digest}")
            output.write_text(render(page), encoding="utf-8")
            return ""

        with patch.object(probe, "invoke", side_effect=simulate):
            render = clean
            probe.probe("writer", BUILD)
            for reason, render in [
                ("page digest", lambda page: page.rsplit(" ", 1)[0]),
                ("generated origin", lambda page: page.replace("generated producer.md", "source")),
                ("generated origin", lambda page: page.replace("guide.md by", "other.md by")),
                ("input count", lambda page: page.replace("2 inputs", "1 input")),
                ("renamed page link", lambda page: page + " [self](INDEX.md)"),
            ]:
                with self.subTest(reason=reason), self.assertRaisesRegex(ValueError, reason):
                    probe.probe("writer", BUILD)


if __name__ == "__main__":
    start = time.monotonic()
    try:
        unittest.main()
    finally:
        print(f"install suite wall_seconds={time.monotonic() - start:.6f}")
