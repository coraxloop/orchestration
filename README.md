# Orchestration · `guide:publicorchestration:orchestration`

Orchestration is a philosophy for running software loops with agent workers. This repository contains rulebooks, a specification, architecture decision records, guides and instance templates: a shared vocabulary for assigning work, reviewing evidence and preserving decisions.

## Rulebooks and instances · `sec:publicorchestration:rulebooks-and-instances`

A rulebook states an agent's responsibilities, boundaries and working practices. The generic shapes in [environment/common.md](environment/common.md) and [ORCHESTRATION.md](ORCHESTRATION.md) leave explicit overlay slots for the values of an instance. The environment target adds its harness's shape after the common shape. This separates reusable rules from the environment in which they apply.

The fictional [instance templates](docs/examples/README.md) illustrate those overlays, installation maps and supporting records. Their [instance contract](docs/examples/instance-contract.toml) names the required and optional files. The [specification](docs/spec.md) explains how the parts fit together, and the [decision records](adr/) preserve the reasons behind the design.

## Tools and documents · `sec:publicorchestration:tools-and-documents`

The companion repository [superloop-tools](https://github.com/coraxloop/superloop-tools) implements the tooling that reads these documents' labels and maps. Orchestration supplies the rules and shapes; its instance templates show how to supply the values for a particular installation.

[Report a problem with a rule or suggest a change](CONTRIBUTING.md).

Slice workers start with the contributing guide (`guide:contributing:orchestration`), then read the backlog and its priorities register.

## Checking the documents · `sec:publicorchestration:checking-the-documents`

[superloop-lint](https://github.com/coraxloop/superloop-lint) is a separate project. It checks the label discipline: every label has one mint, every citation resolves, and document headings conform to their declared environment kinds. The repository's declarations also account for its files and check that the assembled specification agrees with its parts.

The burn input is optional. A public consumer can configure with ``meson setup BUILDDIR`` and run ordinary lint checks without an estate burn register. Supplying ``-Dburn_input=PATH`` selects public-pack checks using that external input. Configure reports `Lint mode: ordinary (no burn input supplied)` or `Lint mode: public-pack (external burn input supplied)`; the message does not disclose the supplied path or contents. An ordinary-mode pass does not establish the instance's burn-value check.

## Build identity · `sec:publicorchestration:build-identity`

For the inputs to a build and the Meson files that describe it, see the [build policy](docs/build-policy.md) (`spec:buildpolicy:published-repositories`). Use a Git checkout and a build directory outside it. Setup requires Meson 1.12 or later, Git, Python 3, `superloop-lint`, `superloop-install` and the private `build-sync` helper. Meson looks for the helper in `superloop` under the configured prefix and libexec directory. If the tools are installed elsewhere, for example under `~/.local` while Meson keeps its default prefix, add `-Dtools_private_dir=PATH` with the directory that holds the helper to every setup command in these guides. Use tools v0.36.0 or later with `superloop-install pages` for both indexes. When a build installs files, setup tests the installed writer with a generated page. The instance examples and render checks still use the installer. Git identifies the commit. For a build that installs files, Python checks tracked inputs against the commit at setup and again during installation. The tests also use Git and Python to check installation, build records and rulebook rendering. Publication uses `superloop-pack` separately.

The label export has exactly one configured program row in ``dependency-ledger.jsonl``. Its non-Cargo version authority is ``meson.build``'s script roster, using the build-sync shell form for generated output: package and release group `orchestration`, identity ``share/orchestration/labels.toml``, and the project's release version. The record beside ``labels.toml`` binds its digest, producer version, execution domain and source commit to that identity. A new commit or checkout reconfigures the build through Git's HEAD and branch ref, so the record names the checked-out commit. Changing the data directory leaves the program identity fixed. The resource guide checks the built export against the record. Keep the record in the build evidence. For a release, setup requires the `server` domain even on the trusted host. Compare the staged and installed export with the accepted digest and commit before use.

The Meson lint suite tests the built export's record, repeated-record stability and named refusals for absent, duplicate and inconsistent identities. Invalid identity tests assert the diagnostic text as well as failure and absence of a record. The instance estate's separate build must declare its own generated identities when it produces them.

**What will Meson install?** With the default setup, ``meson install`` installs no files. Leave ``licensedir`` unset for checks. To install files, start with a clean Git checkout and a fresh build directory. Use absolute paths for `SRC` (the checkout), `B` (the build directory) and `HELPERS` (the directory holding `build-sync`).

- **Release.** Verify the published tag, signature and commit using the [release procedure](CONTRIBUTING.md) (`alg:contributing:release`). Set `SRC` to that checkout, `COMMIT` to its verified full commit, `B` to the new build directory and `HELPERS` to the directory containing the deployed helper. Substitute the release version for `X.Y.Z` throughout. Run ``meson setup "$B" "$SRC" --prefix="$HOME/.local" -Dtools_private_dir="$HELPERS" -Ddomain=server -Drelease_tag=vX.Y.Z``. Check the printed directories before compiling. The prefix keeps the operating files under `~/.local/share/orchestration`. Omitting it can put them under `/usr/local` while readers keep using the old copies.
- **Development check.** Use a clean committed tree. Set `COMMIT` to its full commit and choose a disposable absolute `PREFIX` outside the source, build and live trees. Run ``meson setup "$B" "$SRC" --prefix="$PREFIX" -Dtools_private_dir="$HELPERS" -Dinstall_unreleased=true``. Build and test first. Set `STAGE` to a new private absolute directory. Run ``python3 "$SRC/install/sources.py" "$SRC" git "$COMMIT" "$B/install-sources.tsv" unreleased && meson install -C "$B" --no-rebuild --destdir "$STAGE"``. Look under the stage followed by the configured prefix and data directory. Discard a failed stage. Always isolate development copies as [Contributing](CONTRIBUTING.md) explains.
- **Packaging.** Use the release setup above with your own `--prefix` because a default setup produces an empty package. Stage under a separate temporary directory. Resources go in ``datadir/orchestration``. Start at ``README.md`` there for the reading order, source commit, producer, domain, export digest and tracked inputs. The guide traces renamed resources to their sources. Its release field reads `unreleased` in a development build. Exclusions stay in ``install-sources.tsv`` in the build directory. Use ``INDEX.md`` in each selected tree to check files and digests.
- **Reading and licences.** Optional reading defaults to ``datadir/doc/orchestration``. Set ``-Ddocdir=PATH`` to the full reading directory, disjoint from the resource tree. Both licences go there even with ``-Dinstall_docs=false``, which omits the reading index and optional documents. An explicit ``licensedir`` moves the licences and adds Meson’s ``depmf.json`` on a full install. Inspect all three resolved paths, including absolute overrides.

For a release run ``meson compile -C "$B"``, test the build and verify two fresh stages and a repeat under the [deployment rule](docs/spec/deployment.md) (`rule:deployment:generic-install-from-verified-tag`). Use a new private absolute `STAGE` for each fresh copy. Run the preflight printed by setup immediately before each install. For a release stage use ``python3 "$SRC/install/sources.py" "$SRC" git "$COMMIT" "$B/install-sources.tsv" vX.Y.Z && meson install -C "$B" --no-rebuild --destdir "$STAGE"``. Recheck the tag, clean checkout and installed paths and follow the [upgrade procedure](CHANGELOG.md) before deployment. With staging variables unset, deploy the accepted build on the trusted host (`rule:deployment:generic-install-from-verified-tag`) with ``python3 "$SRC/install/sources.py" "$SRC" git "$COMMIT" "$B/install-sources.tsv" vX.Y.Z && meson install -C "$B" --no-rebuild``.

For another layout follow [Estate operations](operations.md) (`reg:oper:placement-purposes`). Register the final resource directory in the instance profile and the orchestrator’s document register. Record the tools directory separately and the reading index or its absence. Replace literal home paths in the local overlays. The generic rulebooks name the home layout in four places. Correct those paths in each rendered file after every render because rendering restores the original paths. Keep the stage out of every reader path. Check real readers with stale home copies hidden and render every bounded rulebook before activation. If the required instructions do not fit, keep the current layout.

## Versioning · `sec:publicorchestration:versioning`

Minor releases introduce big new features; patch releases cover everything else, including corrections and documentation changes. There is no 1.0 release planned. Backwards compatibility is explicitly excluded: every release may change the rules, labels, maps or template formats. Compatibility code for an earlier shape is a defect. The [changelog](CHANGELOG.md) records each release.

## Acknowledgements · `sec:publicorchestration:acknowledgements`

We thank the Torrust developers for the tooling that this philosophy grew beside.

## Licensing · `sec:publicorchestration:licensing`

Code and configuration are licensed under the GNU General Public License version 3 or any later version (`GPL-3.0-or-later`); see `LICENSE-CODE`. Documents are licensed under CC0 1.0 Universal (`CC0-1.0`); see `LICENSE-DOCS`. Third-party notices retain their own terms.

## Documentation reading order · `sec:docnav:root-reading-order`

The documentation entry in the orchestrator rulebook is (`preview:orch:which-part-to-read`).

|Read in order|Label|
|-------------|-----|
|[Contributing to orchestration](CONTRIBUTING.md)|(`guide:contributing:orchestration`)|
|[Reporting a security fault](SECURITY.md)|(`guide:security:reporting-a-security-fault`)|
|[ORCHESTRATION.md](ORCHESTRATION.md)|(`spec:orch:repository-orchestration-policy`)|
|[Estate operations](operations.md)|(`spec:oper:estate-operations`)|
|[Environment (applies to every project on this machine)](environment/common.md)|(`spec:environment:global-project-environment`)|
|[Claude environment](environment/claude.md)|(`spec:environment:claude-environment`)|
|[Antigravity environment](environment/antigravity.md)|(`spec:environment:antigravity-environment`)|
|[Documentation reading order](docs/README.md)|(`guide:docnav:documentation`)|
|[Corpus Philosophy Records](adr/README.md)|(`reg:records:philosophy-records`)|
|[Changelog](CHANGELOG.md)||

The generic checkout carries no project instruction file; contributors read (`guide:contributing:orchestration`). Claude sessions using the default configuration directory load their global ``~/.claude/CLAUDE.md`` and any applicable parent-directory instructions. Each harness global file composes the common environment shape with its own harness shape.
