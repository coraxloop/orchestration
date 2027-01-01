# Build policy for published repositories · `spec:buildpolicy:published-repositories`

Reading order and parent: (`guide:docnav:documentation`). Installed reading order: (`preview:orch:which-part-to-read`).

**Preamble (Scope)** · `pref:buildpolicy:scope`

This policy applies to every repository published under the publisher’s forge account. A distribution packaging a release under its own dependency policy is outside this policy. The area ``buildpolicy`` covers the document and its scope. The area ``dependencies`` covers every outside input to builds and checks, including registry packages, other repositories of the publisher (siblings), copied source, compilers, build tools and programs called by the product. The area ``meson`` covers the design and review of Meson files in all those repositories.

## Dependencies · `sec:dependencies:inputs`

**Definition (Requirement and resolution)** · `def:dependencies:requirement-and-resolution`

A requirement is the version range a manifest or build file accepts. A resolution is the set of exact package versions and sibling commits that one build, or one whole-tree check run on its own, selects under the requirements. A lock is the file that holds it, such as ``Cargo.lock``. A build comprises the work from resolving dependencies through the steps that compile, test, stage or install the result. A whole-tree check runs the repository’s full set of checks on a revision. The checker is the released program used to check the tree against the repository’s rules. A release candidate opens when the maintainer begins preparing a tree for release, before its checker is chosen, and ends at release or abandonment.

**Rule (No tracked resolution)** · `rule:dependencies:untracked-resolution`

Keep every branch free of dependency locks and of lists of resolved versions or checksums in build files, ledgers and documents. Such lists silently age. A hold, a sibling revision, the origin of copied code and the versions a caller has measured record individual decisions about use and stay tracked separately from the resolution.

## Meson · `sec:meson:standard`

**Principle (Readable build files)** · `prin:meson:readability`

Aim for exceptionally clean, modern and beautiful files. Use advanced Meson idioms where they help a newcomer find a target quickly and understand its place in the project.
