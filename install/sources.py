"""Select tracked install sources and compare them with the configured plan."""

import hashlib
from pathlib import Path
import re
import subprocess
import sys
import time


# These operating copies have readers even when optional reading is disabled.
RESOURCES = {
    "ORCHESTRATION.md": "ORCHESTRATION.md",
    "adr/011-environment-kinds.md": "adr/011-environment-kinds.md",
    "docs/build-policy.md": "docs/build-policy.md",
    "docs/commit-signing.md": "docs/commit-signing.md",
    "docs/examples/.gitignore": "examples/.gitignore",
    "docs/examples/.linter/environments.toml": "examples/.linter/environments.toml",
    "docs/examples/.linter/imports/orchestration.toml": "examples/.linter/imports/orchestration.toml",
    "docs/examples/.linter/lists.toml": "examples/.linter/lists.toml",
    "docs/examples/.linter/owners.toml": "examples/.linter/owners.toml",
    "docs/examples/.linter/policies.toml": "examples/.linter/policies.toml",
    "docs/examples/.linter/shape.toml": "examples/.linter/shape.toml",
    "docs/examples/README.md": "examples/README.md",
    "docs/examples/infra/README.md": "examples/infra/README.md",
    "docs/examples/infra/root-bootstrap/README.md": "examples/infra/root-bootstrap/README.md",
    "docs/examples/infra/second-ssh-service/20-outside-contributors.conf": "examples/infra/second-ssh-service/20-outside-contributors.conf",
    "docs/examples/infra/second-ssh-service/README.md": "examples/infra/second-ssh-service/README.md",
    "docs/examples/infra/second-ssh-service/external-sshd.service": "examples/infra/second-ssh-service/external-sshd.service",
    "docs/examples/infra/second-ssh-service/sshd_config_outside": "examples/infra/second-ssh-service/sshd_config_outside",
    "docs/examples/instance-contract.toml": "examples/instance-contract.toml",
    "docs/examples/linter/public-pack-burn.toml": "examples/linter/public-pack-burn.toml",
    "docs/examples/meson.build": "examples/meson.build",
    "docs/examples/meson.options": "examples/meson.options",
    "docs/examples/pack/README.md": "examples/pack/README.md",
    "docs/examples/pack/pack-0.1.0-provenance.toml": "examples/pack/pack-0.1.0-provenance.toml",
    "docs/examples/pack/pack-0.1.0.md": "examples/pack/pack-0.1.0.md",
    "docs/examples/permissions/README.md": "examples/permissions/README.md",
    "docs/examples/permissions/classifier-interventions.jsonl": "examples/permissions/classifier-interventions.jsonl",
    "docs/examples/permissions/domain.md": "examples/permissions/domain.md",
    "docs/examples/permissions/door.md": "examples/permissions/door.md",
    "docs/examples/permissions/owner.md": "examples/permissions/owner.md",
    "docs/examples/permissions/permission-triage.env": "examples/permissions/permission-triage.env",
    "docs/examples/plans/README.md": "examples/plans/README.md",
    "docs/examples/plans/backlog.md": "examples/plans/backlog.md",
    "docs/examples/rulebooks/README.md": "examples/rulebooks/README.md",
    "docs/examples/rulebooks/antigravity-map.toml": "examples/rulebooks/antigravity-map.toml",
    "docs/examples/rulebooks/antigravity.md": "examples/rulebooks/antigravity.md",
    "docs/examples/rulebooks/claude.md": "examples/rulebooks/claude.md",
    "docs/examples/rulebooks/environment.md": "examples/rulebooks/environment.md",
    "docs/examples/rulebooks/install-map.toml": "examples/rulebooks/install-map.toml",
    "docs/examples/rulebooks/orchestration.md": "examples/rulebooks/orchestration.md",
    "docs/examples/rulebooks/routine-map.toml": "examples/rulebooks/routine-map.toml",
    "docs/examples/rulebooks/tools-map.toml": "examples/rulebooks/tools-map.toml",
    "docs/examples/servers.md": "examples/servers.md",
    "docs/examples/signing.md": "examples/signing.md",
    "docs/spec.md": "spec/spec.md",
    "docs/spec/architecture.md": "spec/architecture.md",
    "docs/spec/assembly.md": "spec/assembly.md",
    "docs/spec/conformance.md": "spec/conformance.md",
    "docs/spec/deployment.md": "spec/deployment.md",
    "docs/spec/dispatch.md": "spec/dispatch.md",
    "docs/spec/hooks.md": "spec/hooks.md",
    "docs/spec/lanes.md": "spec/lanes.md",
    "docs/spec/mail.md": "spec/mail.md",
    "docs/spec/node-mail.md": "spec/node-mail.md",
    "docs/spec/server.md": "spec/server.md",
    "environment/antigravity.md": "environment/antigravity.md",
    "environment/claude.md": "environment/claude.md",
    "environment/common.md": "environment/common.md",
    "operations.md": "operations.md",
}
LICENCES = {"LICENSE-CODE", "LICENSE-DOCS"}


# Taking roles from the build arrays would lose an independent check of Git
# membership and payload bytes for files outside the prose census.
def classify(path):
    if path in RESOURCES:
        return "resource"
    if path.startswith("docs/examples/") or (path.startswith("docs/spec/") and path.endswith(".md")):
        raise ValueError(f"missing resource destination: {path}. Add its destination to install/sources.py.")
    if path in LICENCES:
        return "licence"
    if path.startswith(".linter/") or path == "docs/public/unpublished-labels.toml":
        return "exclude:policy"
    if path.startswith(("tests/", "maps/", "install/")) or path in {
        ".gitignore", "public-set.toml", "meson.options",
    } or Path(path).name == "meson.build":
        return "exclude:development"
    if path.endswith(".md"):
        return "reading"
    raise ValueError(f"unclassified install input: {path}. Classify this path in install/sources.py or remove it from the commit.")


def inventory(root, git, commit, *, require_clean=True):
    def read_git(*args):
        return subprocess.check_output([git, "--no-optional-locks", "-C", root, *args])

    if read_git("rev-parse", "HEAD").decode().strip() != commit:
        raise ValueError("HEAD changed since setup. Reconfigure at the intended commit.")
    if require_clean and read_git("status", "--porcelain", "--untracked-files=all"):
        raise ValueError("installation requires a clean checkout. Commit or set aside local changes before setup.")

    return tracked_inputs(root, read_git("ls-tree", "-rz", commit), commit, verify_bytes=require_clean)


def tracked_inputs(root, tree, commit, *, verify_bytes):
    rows = [f"commit\t{commit}"]
    paths = set()
    for entry in tree.removesuffix(b"\0").split(b"\0"):
        header, raw = entry.split(b"\t", 1)
        mode, kind, oid = header.split()
        if mode not in (b"100644", b"100755") or kind != b"blob":
            raise ValueError(f"expected regular blob: {ascii(raw.decode('utf-8', 'backslashreplace'))}. Replace this entry with a regular file.")
        if not re.fullmatch(rb"[A-Za-z0-9._/-]+", raw) or any(
            part in (b"", b".", b"..") for part in raw.split(b"/")
        ):
            raise ValueError(f"unsafe install path: {ascii(raw.decode('utf-8', 'backslashreplace'))}. Rename it using letters, digits, dot, underscore or hyphen in each component.")
        path = raw.decode("ascii")
        role = classify(path)
        source = root / path
        if source.is_symlink() or not source.is_file() or source.resolve() != source:
            raise ValueError(f"unsafe working input: {path}. Restore a regular file at this path.")
        if verify_bytes:
            # Git status alone can miss filtered or assume-unchanged worktree bytes.
            data = source.read_bytes()
            digest = hashlib.new("sha1" if len(oid) == 40 else "sha256", usedforsecurity=False)
            digest.update(f"blob {len(data)}\0".encode())
            digest.update(data)
            if digest.hexdigest() != oid.decode():
                raise ValueError(f"working bytes differ from Git: {path}. Restore the committed bytes before reconfiguring.")
        paths.add(path)
        row = f"{role}\t{path}"
        if role == "resource":
            row += "\t" + RESOURCES[path]
        rows.append(row)

    missing = (RESOURCES.keys() | LICENCES) - paths
    if missing:
        raise ValueError("missing required input: " + ", ".join(sorted(missing)) +
                         ". Restore the listed files before setup.")
    return "\n".join(rows) + "\n"


def check_destinations(home, resources, reading, licences):
    """Return default resource placement and the first destination inside either live tree."""
    share = home / ".local/share"
    roots = [(share / name).resolve() for name in ("orchestration", "doc/orchestration")]
    default = resources.resolve() == roots[0]
    for path in (resources, reading, licences):
        destination = path.resolve()
        if any(destination.is_relative_to(root) for root in roots):
            return default, destination
    return default, None


def main():
    if sys.argv[1:2] == ["--destinations"]:
        default, live = check_destinations(Path.home(), *map(Path, sys.argv[2:]))
        print("default" if default else "custom")
        if live is not None:
            print(live)
        return
    root, git, commit, *expected = sys.argv[1:]
    current = inventory(Path(root).resolve(), git, commit)
    if not expected:
        sys.stdout.write(current)
    elif Path(expected[0]).read_bytes() != current.encode():
        raise ValueError("install selection changed since setup. Reconfigure to regenerate the inventory.")
    if not expected:
        return
    if len(expected) == 1 or not expected[1] or expected[1].startswith("--"):
        raise ValueError("Supply the release name after the inventory: the configured tag or unreleased.")
    release, *action = expected[1:]
    if release != "unreleased":
        ref = f"refs/tags/{release}^{{commit}}"
        tagged = subprocess.run([git, "-C", root, "rev-parse", "--verify", "--quiet", ref],
                                capture_output=True, check=False)
        if tagged.returncode or tagged.stdout.decode().strip() != commit:
            raise ValueError("Release tag moved. Verify the release and configure again.")
    if action[:1] == ["--pages"]:
        subprocess.run(action[1:], check=True, timeout=120)


if __name__ == "__main__":
    start = time.monotonic()
    try:
        main()
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        if "--after-copy" in sys.argv[5:]:
            print("Discard this stage because files may already have been copied.", file=sys.stderr)
        print(error, file=sys.stderr)
        sys.exit(1)
    finally:
        action = "page generation" if "--pages" in sys.argv[5:] else "install selection"
        print(f"{action} wall_seconds={time.monotonic() - start:.6f}", file=sys.stderr)
