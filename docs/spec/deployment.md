# Build and deployment topology · `spec:deployment:build-and-deployment-topology`

Reading order and parent: (`reg:assembly:specification-assembly`).

This part specifies the agent execution environment and the orchestrator's selection of execution domains, containers, scheduling priority and routine toolchains (`sec:assembly:deployment-outline`). Tool construction, installation, managed-copy semantics and deployment evidence belong to (`[TOOLS-spec:deployment:tool-build-and-install-contracts]`). Replacement and recovery for the generic package follow (`dec:decisions:meson-installs`). For the inputs to a build and the Meson files that describe it, see (`spec:buildpolicy:published-repositories`). Every label minted here has area `deployment`.

## Scope · `sec:deployment:scope`

Meson places the generic package’s files directly. The instance uses managed copies and renders (`dec:decisions:meson-installs`). This part owns the agent container, execution-domain selection, the generic repository's installation source, dedicated tool containers, minimum build priority, interpretation of contention, routine toolchain selection and formatter resolution. Implementation languages, build and install mechanisms, cache and storage contracts, milestone admission, target mappings, copy and backup behavior, and deployment evidence are specified by (`[TOOLS-spec:deployment:tool-build-and-install-contracts]`).

It does not own a helper's externally visible behavior, the hook transition system, or operation of the compute server. A replacement preserves its public bytes and statuses under (`rule:architecture:external-contract-stability`), and the rulebook target preserves the input transition required by (`proto:hooks:rulebook-change-notice`). Server connection, wrapper, callback, and lifecycle behavior remains governed by the server part; this part cites that part only to select and constrain a build domain.

**Definition (Agent container)** · `def:deployment:agent-container`

The agent container is the toolbox container in which an agent's shell runs on the trusted host; it is not the host shell. Host tools and the container engine are not on its path: a host command runs through the host escape, and a project's own containers run on the host's engine, reached through the same escape. Project directories are bind-mounted into those containers, so files are edited at their host paths and only execution passes through the container; a project's own documents name its container, mount point and ports. The container's name, image and escape command are machine-registry values under (`rule:architecture:dynamic-facts-stay-in-registries`).

## Build domains · `sec:deployment:build-domains`

This division governs execution-domain selection, dedicated containers, scheduling priority and routine toolchains. The tool build and install contracts supply the cache and temporary-storage requirements (`[TOOLS-spec:deployment:tool-build-and-install-contracts]`); compute-server operation remains with the server part.

**Rule (Build where executed)** · `rule:deployment:build-where-executed`

An executable shall be built in the execution domain in which its installed or deployed copy will run: server helpers on the server, and trusted-host helpers on the trusted host. Data-only targets come from the tagged tree, whether copied or generated. The trusted host builds every host-executed binary from a clean checkout of the tools repository at the tagged commit. The generic build generates a label export and a record binding its digest to the producer, commit and domain. The build checks the export against its record to generate the resource guide and produces a resource index and an optional reading index. The instance installs copies and renders of tracked files. Neither repository acquires a build domain for these files. Each build domain uses one Meson build directory and one Cargo target directory per purpose, with its own package cache and toolchain selection (`[TOOLS-rule:buildcontracts:build-provenance]`).

An artifact crossing a domain boundary is data for inspection, not an executable candidate. A helper whose execution domain changes must follow the execution-domain rebuild protocol (`[TOOLS-proto:deployment:execution-domain-rebuild]`); copying the old binary or renaming its directory is insufficient.

**Rule (Generic install from a verified tag)** · `rule:deployment:generic-install-from-verified-tag`

Operations verifies that the generic repository's release tag carries a good signature by the publishing key's recorded fingerprint (`alg:signing:establish-a-loop-signing-key`) and that the tag's commit is reachable from the public forge's `main`; publication precedes installation as in the tools' rule (`[TOOLS-rule:deployment:tag-before-install]`). It installs only from a clean checkout of that tag. Generic and instance installs run on the trusted host with the deployed tools from clean tagged checkouts at minimum priority and with a disk-backed temporary root; exact paths remain registry data. The generic share and documentation root refresh only from a verified release tag, never from a development tip between releases. The `server` domain identifies the export record. On the trusted host set `SRC` to the verified checkout, `B` to a new build directory outside it, `HELPERS` to the directory containing the deployed build helper and `COMMIT` to the verified commit. Use the published project version for `X.Y.Z`. For the home layout run ``meson setup "$B" "$SRC" --prefix="$HOME/.local" -Dtools_private_dir="$HELPERS" -Ddomain=server -Drelease_tag=vX.Y.Z``. Check the printed directories, build and test the release and verify two fresh stages and a repeat under (`sec:contributing:verification`). Keep the build fixed and the checkout private through deployment.

For direct replacement stop writers and readers, compare outgoing files with the previous inventory where available and rehearse restoration of a verified backup. If a map installed the outgoing files, follow the v0.13.0 changelog entry on replacing the map (`sec:publicorchestration:versioning`) for the old provenance file before replacing the export. Recheck the tag and clean tree. Run the exact input check printed at setup immediately before copying the accepted build, with staging variables unset: ``python3 "$SRC/install/sources.py" "$SRC" git "$COMMIT" "$B/install-sources.tsv" vX.Y.Z && meson install -C "$B" --no-rebuild``. A refusal after copying can leave a partial installation. Keep access closed on failure and restore the old tree and reader settings together. Verify the complete installed set against the stage and ownership policy before activation, including bytes, modes, types, owners, links and parent directories. For distribution packages use the package manager’s transaction and verification rules (`dec:decisions:meson-installs`).

**Rule (Dedicated tool containers)** · `rule:deployment:dedicated-tool-containers`

A tool the host lacks runs in a registered dedicated toolbox, entered through the host escape with the disk-backed temporary root and the project directory explicit. A tool absent from every toolbox is installed into a new dedicated toolbox, never onto the host and never into the agent container (`def:deployment:agent-container`), which stays as provisioned. A new toolbox receives the disk-backed temporary-root profile before first use, and after a toolbox is created or changed its inventory is refreshed from the host's container listing, which is the inventory of record.

**Rule (Minimum build priority)** · `rule:deployment:minimum-build-priority`

Every compile, link, code-generation action, and gate that may rebuild shall start in the lowest-priority scheduling class available in its execution domain, and all expensive descendants shall inherit that class. This applies to server development builds, tagged host builds, and the vendored-checker exception. Priority is established before the first expensive child and its effective class is captured in evidence.

The semantic minimum is a durable constraint; the scheduler name, wrapper, slice, weights, and other mechanism are current machine-registry values. If the selected domain cannot establish or demonstrate the minimum, the build fails before expensive work. Server-side enforcement remains governed by (`rule:server:minimum-build-priority`).

**Remark (Contention slowdown)** · `rem:deployment:contention-slowdown`

Idle scheduling bites only under contention: on an idle machine a minimum-priority build still receives the whole processor. A build slowed by interactive use is therefore the priority rule working as intended; its report notes the contention, and the slower wall is not a regression finding.

**Convention (Routine toolchain)** · `conv:deployment:routine-toolchain`

Routine Rust development, meaning every routine build, test, gate, and formatter run, uses one designated routine toolchain, which is nightly unless a project records another designation with its reason in its own documents; every routine run reuses that designation, so toolchains never alternate between routine runs. Stable and minimum-supported-version runs are not development toolchains: they are reserved for tags, releases, and other significant verification moments, alongside the full multi-toolchain sweeps, and never serve a routine lane or a per-merge gate. Formatter and lint configurations may use nightly-only keys, because the nightly formatter is the formatter of record and a stable run's silent fallback is no verdict.

**Remark (A shared default is not an account pin)** · `rem:deployment:shared-default-and-account-pin`

A management-updated floating toolchain and a project's registered account-owned pin have different update boundaries. The shared installation remains read-only to loops (`rule:server:shared-toolchains-private-caches`); an account override selects its own executable and tool home before the first invocation. Record the actual compiler, formatter and other build tools in the run environment. A wrapper that forces the shared tool home can defeat an environment-only override, and an operating-system interpreter update can invalidate a pinned package environment. Probe the selected tools after updates rather than assuming an unchanged project tree implies an unchanged execution environment (`sec:rootserver:toolchains-hubs-and-lane-surfaces`).

**Hint (Formatter resolution)** · `hint:deployment:formatter-resolution`

`cargo fmt` resolves through the cargo home's `bin` shims before `PATH`, so inside a toolbox it can run a different rustfmt than the one on `PATH`. Recipes therefore invoke the binary form `cargo-fmt`, which resolves the formatter on `PATH` deterministically.
