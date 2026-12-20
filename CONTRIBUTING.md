# Contributing to orchestration · `guide:contributing:orchestration`

This is the first reading for contributors, workers and reviewers in the generic repository: it states how work is done, defines its label and citation form and routes its statements of kind ``inv``. The public introduction (`guide:publicorchestration:orchestration`) describes the repository's purpose; the backlog (`plan:genericbacklog:orchestration-backlog`) and its priorities register (`reg:genericbacklog:priorities`) order its open work. The release procedure is (`sec:contributing:release`). The worker charter and the working letter supply the lane's scope, compute route, budget and gate commands; this guide states the repository's practices without embedding an estate's private values.

## Select and work a slice · `sec:contributing:slice-work`

Clone the supplied workspace bare into a checkout of your own, start your lane branch from the base named by the brief, and push only the lane branch to the workspace bare and the compute mirror explicitly named by the working letter (`rule:dispatch:workers-clone-from-bare-repositories`). A producing worker follows the boxed execution rule and its reported in-harness exception (`rule:dispatch:producing-workers-run-in-boxes`). Lane repositories are provisioned with signing disabled; the loop makes the reviewed commits of record (`rule:signing:superloop-signs-at-import`). A worker's own signing identity remains internal (`inv:signing:worker-identity-stays-internal`), and the loop's private key is never accessible to it.

Read each item's first status paragraph together with the priorities register, including dependencies, reading, verification bar and holdings. Select unheld work. Propose twenty to thirty rows, or the whole backlog when it holds fewer, and stop for the working letter (`proto:dispatch:slice-dispatch`). For each row report its label and repository, order and reason, intended commit or coherent pair, files, tests, wall estimate and contradictions with the tree. Name dependencies on another lane rather than taking its held work.

Make each commit of an authorized working step a named Conventional Commit with a body explaining why, and pass the letter's bar at its tip before shipping. A pushed slice branch is never rebased, squashed, amended or force-pushed: merge a moved base into it and append review corrections as fixup commits (`rule:dispatch:lane-branch-merge-in`). The single-bite lane's squash-and-fold convention does not apply. The review branch is staged by the loop for a reading review or prepared by the reviewer under a grant; the loop remakes the reviewed work on the base, and the producing worker never edits the review branch (`proto:dispatch:review-branch-landing`).

## Text and declarations · `sec:contributing:text-and-declarations`

State rules timelessly; keep dated measurements in records and release history. Write each prose paragraph on one physical line. Keep public examples fictional and keep credentials, private addresses and estate-specific values out of this repository. Backwards compatibility is excluded by the repository's versioning policy (`sec:publicorchestration:versioning`).

Headings and named environments mint labels of their declared kind; each label has one mint and keeps its identity. A same-owner citation is a parenthesized backtick label, as in (`req:dispatch:contributing-guide`). A cross-repository citation includes the imported owner inside brackets, as in (`[TOOLS-spec:outputspec:command-and-output-contracts]`); its target must exist in the declared import snapshot. Do not turn an imported label into a local mint. Use double-backtick mentions for file paths or displayed label syntax in prose, such as ``docs/spec/dispatch.md``; they do not participate as citations. Never write the token made by joining a less-than sign, the four letters c h a r and a greater-than sign in a tracked file, including a fixture or example.

Declare every new tracked file in the appropriate inventory reached from ``meson.build``, give it an owner partition in ``.linter/owners.toml`` and classify it in ``public-set.toml``. A new root guide belongs in the root inventory, prose checks and export inputs, not just in a directory. Add a route from an existing reader-facing document. The fictional examples are a separate nested owner: their declarations and instance contract must remain consistent.

Edit authored specification parts under ``docs/spec`` and regenerate the committed publication ``docs/spec.md`` with the linter's assembly command; never hand-edit the generated copy. Keep source declarations, owner partitions, import snapshots, projections and generated publications consistent in the same commit. A change to the imported tools corpus follows its published export rather than inventing a label absent from that export.

The label form here is ``kind:area:slug``: kind names the statement's form, area its subject and slug its identity; the mint and citation notation is (`ntn:environment:labels`). An Invariant-kind statement uses kind ``inv``. A citation uses parentheses around a single-backtick label, or around the bracketed imported owner and label; a double-backtick mention names text without asserting a citation.

## Invariants and their sources · `sec:contributing:invariants-and-their-sources`

The adopted specification and contract sources below carry the repository's Invariant-kind statements (`rule:dispatch:briefs-cite-the-rules-they-state`). Read the named statement and its argument before asserting it; a label mention alone supplies neither. New or moved ``inv`` mints remain reachable from this section in the same change. These routes preserve each source's scope and status, and generated copies are not additional mints. For these routes, invariant means a statement of kind ``inv``; a property cited under another kind, such as a rule, axiom or requirement, is written authority without an entry here, and its absence is neither a missing route nor an unwritten invariant. The reviewer judges the cited statement and its argument, not whether its kind is ``inv``.

|Document|Place of the invariant mints|
|--------|----------------------------|
|[environment/common.md](environment/common.md)|(`inv:environment:git-identity-per-repository`)|
|[adr/011-environment-kinds.md](adr/011-environment-kinds.md)|(`sec:kinds:invariants`), (`sec:kinds:attestation`)|
|[adr/014-label-calculus.md](adr/014-label-calculus.md)|(`sec:labels:warrants-and-citations`)|
|[adr/015-test-label-profile.md](adr/015-test-label-profile.md)|(`sec:profiles:test-census`)|
|[docs/commit-signing.md](docs/commit-signing.md)|(`sec:signing:one-keyring-per-superloop`), (`sec:signing:generation-and-purge`), (`sec:signing:letters-and-worker-verification`)|
|[docs/spec/architecture.md](docs/spec/architecture.md)|(`sec:architecture:authority-layers`), (`sec:architecture:harness-boundaries`), (`sec:architecture:trust-and-state`)|
|[docs/spec/conformance.md](docs/spec/conformance.md)|(`sec:conformance:scope`)|
|[docs/spec/dispatch.md](docs/spec/dispatch.md)|(`sec:dispatch:supervision`)|
|[docs/spec/hooks.md](docs/spec/hooks.md)|(`sec:hooks:shared-machine-contract`), (`sec:hooks:orchestration-injection`)|
|[docs/spec/lanes.md](docs/spec/lanes.md)|(`sec:lanes:work-and-verification`)|
|[docs/spec/mail.md](docs/spec/mail.md)|(`sec:mail:domain-and-names`)|
|[docs/spec/node-mail.md](docs/spec/node-mail.md)|(`sec:nodemail:service-properties`)|
|[docs/spec/server.md](docs/spec/server.md)|(`sec:server:identity-and-isolation`), (`sec:server:bootstrap-and-storage`)|

Concept and proposal sources are kept separately from the adopted-part routes. The concept's layered-authority and common-evidence invariants are explicitly accepted at (`inv:architecture:layered-authority`) and (`inv:architecture:two-harnesses-one-evidence-path`); this route adopts no other proposal claim.

|Concept or proposal document|Place of its invariant mints|
|----------------------------|----------------------------|
|[docs/proposals/spec-concept.md](docs/proposals/spec-concept.md)|(`sec:spec:subject`)|

The authored specification parts carry the mints; `docs/spec.md` repeats them as an assembled publication. The source concept's adoption and scope are read with its use in the specification, not inferred from its directory name.

## Verification on the named compute node · `sec:contributing:verification`

Use the compute node, tool paths, temporary root and gate form in the working letter. Do not build or run checks in a worker sandbox that the charter reserves for editing. Run the repository's node gate chain over each candidate: root lint in public-pack mode with the externally held burn input, format and projection checks, assembly and census, the Meson lint and template suites, and staged installation twice to prove the second pass changes no file. The gate's conditional Cargo and bootstrap checks apply only when their source trees exist; report an absent branch as inapplicable, not as a test passed. A code-class letter requires the whole bar it names.

The following forms name the linter operations; ``LINTER``, ``BURN_INPUT`` and ``BUILDDIR`` are supplied by the working letter. The burn input stays outside the checkout: pass its path to the linter, never print or copy its contents.

```sh
"$LINTER" --public-pack --burn-input "$BURN_INPUT" check --root .
"$LINTER" --public-pack --burn-input "$BURN_INPUT" project --root .
"$LINTER" fmt --check .
"$LINTER" assemble --root . --write
meson setup -Ddomain=server -Dburn_input="$BURN_INPUT" "$BUILDDIR" .
ninja -C "$BUILDDIR"
meson test -C "$BUILDDIR" --suite lint --suite template --print-errorlogs
git diff --check
```

Before importing a generic shape into an instance, configure with ``-Drulebook_instance_root=/path/to/instance-checkout`` and run the template suite. The render-bound test invokes the production renderer with that instance's render target, reports the UTF-8 byte length and verifies the named `rendered_size` refusal one byte below the render without publishing overlay contents. An empty option checks the fictional instance only and is not evidence for a real instance. The bound is the hook's 9,500 bytes (`rule:hooks:rulebook-size-bound`).

The assembly write precedes the final checks and commit. Keep staged installs in the letter's temporary root, not in a live prefix. If the deployed tools refuse a shape they predate, report the exact mismatch; do not add compatibility aliases or change an unrelated build contract to hide it. For a base failure, retain the same-test base and tip results; for a load retry, retain the rerun evidence and use the letter's classification rule.

## Release · `sec:contributing:release`

The maintainer releases the generic rules for operations and public readers from one signed source. The build identity is (`sec:publicorchestration:build-identity`), the version policy is (`sec:publicorchestration:versioning`), and the generic installation source is (`rule:deployment:generic-install-from-verified-tag`). The release command and its refusals are specified in the companion repository superloop-tools (`sec:publicorchestration:tools-and-documents`), ``packages/superloop-pack/README.md`` at ``[TOOLS-sec:publicpack:release]``.

**Algorithm (Release orchestration)** · `alg:contributing:release`

1. Read the Unreleased entries and their Compatibility accounts, the current public version and the last tag. Under (`sec:publicorchestration:versioning`), advance the minor number for a big new feature and the patch number for corrections, documentation and other changes. Resolve an unclear installation obligation or version classification before writing the candidate.
2. In one version commit, move ``public-set.toml``'s `[public] version`, ``meson.build``'s project version and its `script_version_roster` entry for ``share/orchestration/labels.toml`` to the chosen number. The roster is the label export's non-Cargo version authority (`sec:publicorchestration:build-identity`); a release with a stale roster would misidentify installed rules. Write the commit message's Compatibility account from the Unreleased entries, stating each installation obligation and the effect on readers of changed rules, labels, maps and template formats. Check and land the version commit under (`sec:contributing:verification`), retaining its full identity.
3. Stamp the matching dated changelog section and compare links, leaving `## [Unreleased]` empty; check and land the stamp. The stamp date is the day the release source was fixed and stays with that source if transport is delayed. Without an explicit date override, the release merge and tag use D's committer date and offset as ``[TOOLS-sec:publicpack:release]`` specifies.
4. In a clean public clone, fetch the forge remote FORGE with `git fetch FORGE main development --tags`; require local `main` and `development` to equal the fetched `FORGE/main` and `FORGE/development` before checking. Configure commit and tag signing with the publishing key and run `superloop-pack release --repository DIR --version X.Y.Z --manifest public-set.toml --author "AUTHOR" --check`. DIR is the public clone; AUTHOR, FORGE and the publishing key and its recorded signing-subkey fingerprint are registry values (`alg:signing:establish-a-loop-signing-key`). Retain the report's full `main` M and `development` D, require `signing` to be `commit,tag`, require the Unreleased section at D to be empty, and require the version commit to be an ancestor of D. A refusal stops apply. If development gains entries after the stamp, move them into the version section, revisit the number and Compatibility account, repeat steps 2–3 if the number changes, record added obligations in the new stamp commit's message, and obtain new pins from a new check.
5. Apply `superloop-pack release --repository DIR --version X.Y.Z --manifest public-set.toml --author "AUTHOR" --expected-main M --expected-development D`. A moved branch, conflicting tag, missing pin or signing failure refuses; reconcile a conflicting tag as ``[TOOLS-sec:publicpack:release]`` requires, without replacing it or changing numbers to evade it. Recheck a moved development branch and restamp if needed. Correct a signing failure or missing pin and rerun apply with the same checked pins. Require the apply report's `signing_key` to name the expected publishing key before transport. The result is a signed merge on `main` and its signed `vX.Y.Z` tag, while `development` advances to that merge as ``[TOOLS-sec:publicpack:release]`` specifies.
6. Publish with `git push --atomic FORGE refs/heads/main refs/heads/development refs/tags/vX.Y.Z`; refuse a remote without atomic push support. Pack does not push, and this repository defines no transport lock; an instance that registers one holds it from the forge-tip fetch through remote acknowledgement. After failed transport, revalidate local and remote tips before retrying the same objects as ``[TOOLS-sec:publicpack:release]`` specifies. Name the published tag and every obligation from the version and any restamp commit to operations. Operations fetches the forge refs, checks the tag with `git verify-tag --raw vX.Y.Z`, requires its verified signing-subkey fingerprint to match the publishing key's recorded fingerprint (`alg:signing:establish-a-loop-signing-key`), and requires `git merge-base --is-ancestor 'vX.Y.Z^{commit}' FORGE/main` to succeed. It installs only the clean tagged checkout (`rule:deployment:generic-install-from-verified-tag`), configuring it with `meson setup -Ddomain=server -Drelease_tag=vX.Y.Z BUILDDIR` and running `meson install -C BUILDDIR`. The install map requires the `server` record domain even though installation runs on the trusted host; the release tag guard refuses a different HEAD or dirty tree. The generic share and documentation root refresh only at releases. Correct a failed installation with a newly numbered release, not by rewinding a published one as ``[TOOLS-sec:publicpack:release]`` specifies.

## Close and report · `sec:contributing:close-and-report`

A completed item leaves the backlog and its priorities row in the same commit that meets it; adjust the count and preserve the remaining items' order. Put its met claim under Unreleased in ``CHANGELOG.md``, citing the lasting rule or guide rather than the removed backlog mint. An already-met item needs evidence of the check that proves it, not a second implementation. The loop owns the release stamp under (`alg:contributing:release`) and the manager's allocation of holdings.

End each working step with one section per named commit: full hash, repository, subject, files and line counts; a table of check commands, wall seconds and results; the start and wait form of every server round; the items closed and their backlog or changelog locations; deviations or NONE; and the ready or blocked word required by the letter (`proto:dispatch:slice-dispatch`). Time substantive commands and distinguish editing, transport and node work. A detached round retains its PID, log and end marker and is awaited in the foreground until that marker; after a lost wait, reconnect to the same round instead of starting it again.
