"""Write the resource return guide from verified, stable build inputs."""

import hashlib
import json
from pathlib import Path
import re
import sys
import time


def write_guide():
    selection, labels, record, output, commit, version, domain, release = sys.argv[1:]
    rows = Path(selection).read_text(encoding="utf-8").splitlines()
    if rows[0] != "commit\t" + commit:
        raise ValueError("the inventory names a different commit")
    digest = hashlib.sha256(Path(labels).read_bytes()).hexdigest()
    evidence = json.loads(Path(record).read_bytes())
    expected = {
        "bin": "labels.toml", "installed_name": "labels.toml",
        "package": "orchestration", "release_group": "orchestration",
        "repository": "orchestration", "source_commit": commit,
        "version": version, "domain": domain, "profile": "generated",
        "sha256": digest,
    }
    for key, value in expected.items():
        if evidence.get(key) != value:
            raise ValueError(f"label record differs at {key}")
    producer = evidence["cargo_version"]
    match = re.search(r"\bsuperloop-lint\s+(\d+\.\d+\.\d+)\b", producer)
    if producer != evidence["rustc_version"] or not match:
        raise ValueError("label record needs matching linter versions")
    # Keep only the version token. Probe output can include machine paths.
    producer_version = match.group(1)
    lines = [
        "# Operating documents",
        "",
        "Start at [Which part to read](ORCHESTRATION.md) for the reading order. "
        "Use the [file index](INDEX.md) to find a resource or return here from the examples.",
        "",
        "## Source record",
        "",
        "- Repository: orchestration",
        f"- Release: {release}",
        f"- Commit: {commit}",
        f"- Domain: {domain}",
        "- Export: `share/orchestration/labels.toml`",
        f"- Producer: superloop-lint {producer_version}",
        f"- SHA-256: `{digest}`",
        "",
        "## Tracked inputs",
        "",
        "Each resource names its source and installed location. Reading and licence "
        "entries give their source paths. Optional reading may be packaged separately.",
        "",
        "```text",
        *sorted(row for row in rows[1:] if not row.startswith("exclude:")),
        "```",
    ]
    Path(output).write_bytes(("\n".join(lines) + "\n").encode())


start = time.monotonic()
try:
    write_guide()
except (ValueError, KeyError, OSError, TypeError) as error:
    sys.exit(f"Cannot write resource guide: {error}")
finally:
    print(f"guide wall_seconds={time.monotonic() - start:.6f}", file=sys.stderr)
