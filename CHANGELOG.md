# Changelog

Reading order and parent: (`guide:publicorchestration:orchestration`).

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.13.0] - 2027-01-02

### Added

- The architecture specification adds a principle on what separation between accounts inside one installation is for (`prin:architecture:separation-inside-an-installation`). The separation guards against mistakes and unintended reach. It promises no protection against someone already working there, including a contributor from outside who has an account. This relaxes nothing: whatever the motive, every boundary, check and hold still binds as written, and the trust boundary with the compute server stays intact. Compatibility: if two parties who must be beyond each other’s reach share an installation, give each its own installation on its own account or machine, as the [security guide](SECURITY.md) already asks. Otherwise installing the release is enough for this change. Existing labels still resolve.

- Add a [build policy](docs/build-policy.md) for the repositories published under this publisher's forge account. It separates the versions a build accepts from the exact versions and commits one build selects, and asks that dependency locks and lists of the selected versions or checksums stay off every branch (`rule:dependencies:untracked-resolution`). It also asks for Meson files in which a newcomer can find their way (`prin:meson:readability`). This is a first part: it does not yet say how to choose or approve dependencies and gives no detailed Meson rules. Compatibility: a repository published by anyone else needs no change, and a distribution that packages a release under its own dependency policy keeps that policy. If you offer a change to one of the publisher's repositories, leave such locks and lists out. You can still record a single decision, such as the commit of another repository you build against. Installing this release adds the page to the resources and to the optional reading. Existing labels still resolve.

### Fixed

- The rulebook render test stopped with `production-render-refused (exit 6)` when the path of the temporary directory included a symbolic link. The installer refuses a stage behind a link, so the test ended before it measured any rulebook, your own instance's included. Run it again from this release's checkout. On v0.12.0 or earlier, first set `TMPDIR` to the directory's physical path. No reinstall is needed. Thanks to MonkV2222 for reporting the fault and proposing the fix.

- The rule for building host tools asked for `--release --locked` without saying what to do when a commit carries no lock, and Cargo refuses to build such a checkout that way (`alg:environment:host-tools-build-in-the-build-toolbox`). Resolve the dependencies for that build first. Where the commit has its own lock, keep using it. Compatibility: after installing, render and install each harness's environment file again, check any size bound you set and start new sessions, because every session loads this rule. If you copied the example build recipe, add the same step.

### Changed

- Reopening after a rebuild no longer depends on each exposed account’s authority accepting continued process exposure. v0.12.0 kept accounts closed for a missing answer, although an answer cannot show whether a rebuild widened access, and asked for proof of the exposure’s cause even where a dated check showed what peers could read. One sentence of (`inv:server:per-loop-isolation`) changes. An exposure shown to have existed on the replaced system and verified under step 7 of (`proto:server:ephemeral-bootstrap`) can remain a failed check without keeping accounts closed on that ground alone. Added or unproved exposure still closes affected accounts and everyone if its reach is uncertain.

  Compatibility: read these instructions before applying the recovery steps for v0.12.0. If upgrading from before v0.12.0, skip its instructions to collect exposure acceptances and to hold accounts without one. Skip its demand for proof of the cause where checks made before the rebuild already show what peers could read. Keep the other recovery checks. If already on v0.12.0, stop collecting acceptances when you upgrade, stop holding accounts only because one is missing or withdrawn, and retain existing records under their retention rules. Use the latest applicable dated records of actual checks on the old system made before loss or replacement and kept on the trusted host, even outside the registry. Where a record shows what allowed access but leaves its extent partly or wholly open, you can fill the gap with a later controlled test of the replaced system’s definition with the same cause. Copy that evidence into the registry with its original dates. Check current access on each node now for future replacements. Record each result in the registry by interface and by class of reader and subject, with the date, which kinds of contents peers could read and which they were denied, and what allowed access if known. Keep findings that bar inheritance. Install the revised rules and update admission procedures. Before admitting anyone, probe the process filesystem, the service manager and each platform service able to inspect peers’ processes. Use ordinary test accounts for each distinct set of access restrictions. Before releasing a hold, complete the missing steps from current host inputs and repeat affected checks, including isolation. For each account admitted under an exposure, tell its owning loop or recorded owning authority what peers can read unless it already knows. Proceed without waiting for a reply. At the first check under this release, compare live results with that evidence from before the last rebuild by interface, class of reader and subject and kind of contents. Count any wider access as added, even within a kind. A more detailed description of access already shown is no wider access. An account created later may be admitted under the same exposure if the comparison covers it as reader and as subject. On a node never rebuilt nothing is inherited. After each later restart, repeated setup or rebuild compare with what step 7 last let stand, less what a repair has since closed. Operations must now pursue repair of continuing exposures independently of admission, apply the repair at the first safe opportunity and verify closure. An exposure at a first setup, or one that an earlier finding barred from inheritance, still closes affected accounts.

- A worker passes the cheap checks of its change at each named commit, the formatter, the linter and `git diff --check`, instead of the gate, and may run at most one test the design names where it needs no build from scratch (`conv:dispatch:two-commit-tracks`). The gate follows the review and no longer runs beside it. It runs once on the tree that lands, before that tree is pushed to a forge. The loop declares its checks before the run and reports afterwards what it left out and why (`proto:dispatch:review-branch-landing`). This repository's own landings can take a shorter check (`sec:contributing:verification`). It leaves out the second installation and the repeat, the refusal cases, the installations without optional reading and the default setup that installs nothing. It is open only while nothing but the text of existing Markdown files has changed since the whole chain last passed. A changed tool or verifier closes it, and so does a stated reason to doubt that it is enough. The publisher always runs the whole chain on version commits, stamps, the development tip a release is made from and the verified release tag. Compatibility: if your worker charter, briefs or gate form ask for a gate at each named commit, or start one beside the review, move it to the landing, after the review. Declare its checks before the run and report omissions afterwards. A gate form that cannot select checks keeps running all of them. The shorter check concerns only this repository. This change alters no rulebook text and by itself needs no new render. Existing labels still resolve.

- Meson now installs the generic documents directly under the prefix you choose, so distributions can package them. We removed ``maps/generic-map.toml``. Keep the instance maps. The v0.12.0 release command gave no prefix because the map always wrote under `~/.local`. With this release that command uses Meson’s default prefix, usually `/usr/local`, and readers can keep using the old files. A default setup without a release tag or development selection can succeed and install nothing.

  Compatibility: if upgrading from before v0.12.0, follow its steps marked “before installing” before these steps, with the exceptions for process exposure above. Do its other steps at the moments they name.

  1. Install superloop-tools v0.36.0 or later. On the trusted host use minimum priority and a disk-backed temporary directory. Verify the published tag’s signature against the publishing key’s recorded fingerprint and check that the tag’s commit is reachable from the public forge’s `main`. Keep the clean checkout of that tag private through deployment. Use a fresh build directory outside it.
  2. Update scripts that use the generic map or the old command. Follow the [release setup](README.md) with `--prefix="$HOME/.local"` to keep the rulebooks’ resource paths. For another layout register the new paths and correct the four home paths after each render as the README describes. Packagers set their own prefix and use their package manager’s transaction and verification rules.
  3. Check the printed resource, reading and licence directories before compiling. Both licences and the optional reading now go by default under `~/.local/share/doc/orchestration` in the home layout. The map never wrote there. Identify the owners of files already there and save a verified copy. Meson replaces files with the same name without a backup. Files can acquire a new modification time even when their bytes match.
  4. Build and test the release. Keep the build fixed through deployment. Install into two fresh private staging directories and repeat into the first. Verify all three copies (`rule:deployment:generic-install-from-verified-tag`). Run the preflight printed by setup immediately before each install. For each pass use ``INDEX.md`` in the resource tree and in the optional reading tree when present to verify paths and digests. Compare the label export with the accepted digest and commit. Record the accepted stage with `superloop-install inventory` and keep the report. Before replacing anything, render each rulebook from the verified checkout with your overlays into a private directory and check each configured size bound. If required instructions do not fit, keep the current installation.
  5. For direct replacement stop readers and writers. Save the outgoing tree and reader settings, verify the backup and rehearse restoring it. Before replacing ``labels.toml``, save the old export, its sibling ``labels.toml.provenance``, their modes and ownership. Check ownership and links. In the live record ``source-commit`` must name the old tag's commit, ``dirty`` must be ``no`` and ``sha256-prefix`` must equal the first 16 digits of the SHA-256 of the live ``labels.toml``. A rebuilt record can differ in ``built:``, ``source-repo:`` and ``build:``. Resolve discrepancies before activation.
  6. Compare outgoing files with the accepted inventory from the build that supplied them if available. v0.12.0 did not ask you to keep one. If you lack that inventory but still have the verified build directory and its checkout, stage that build again with `--no-rebuild` in a fresh private directory before replacement. If the bytes and modes match the outgoing files, record the old stage with `superloop-install inventory`. Otherwise stop and investigate. Never make an inventory from the live bytes to authorize removal. Use the same prefix for both inventories. Reconcile different prefixes separately.
  7. Recheck the signature, tag and clean checkout on the trusted host. Unset staging variables, run the printed preflight and immediately install the accepted build with `--no-rebuild`. A refusal can leave a partial copy. Before activation compare the complete installation with the stage and ownership policy, including bytes, modes, types, owners, links and parent directories. Check the installed export against the accepted digest and commit.
  8. Before activation check real readers, with stale copies hidden if you moved the files. If installation or verification fails, keep access closed and restore the old tree and reader settings together.
  9. If you have both inventories at the same prefix, wait until the new files and readers pass verification. Review every path that only the old inventory names. Pass ``--destination share/orchestration/labels.toml.provenance`` to `superloop-install retire` with both inventories and a private recovery directory. Without a destination it selects every old-only file. Keep the report.
  10. If neither the original inventory nor a verified matching stage is available, keep the old record in place and identify it as legacy in the installation register. Save a private copy. Hold activation if a reader could mistake it for evidence about the new export.
  11. After verification install each harness's rendered environment file, reopen access and start new sessions to load it.

  In either case keep ``.pre-deploy`` copies through the recovery window for their owner to review separately.

  Test record: on 31 December 2026 we staged the map's build at commit `f2baf34` twice, one directly after the other, from the same build directory with `--no-rebuild` and found identical paths, contents and modes for all 60 files. The upgrade passed between private stages with both inventories in hand, the old one taken from the second stage, but we did not test a restage made later, compare either stage with live files or attempt an upgrade on live files or without both inventories.

## [0.12.0] - 2026-12-31

### Fixed

- The contributing guide said both public branches moved at release time. Base your proposed change on `development`, which advances after each checked change. Only `main` waits for a release.

- The [specification outline](docs/spec/assembly.md) omitted labelled heads, and its fenced rows hid the omissions from the linter. When you add, relabel or remove a labelled head, including a part title, add, update or remove its row in the part’s outline table with its full label, repository-relative path, displayed title and one-line scope (`conv:assembly:displayed-outline`). Run ``superloop-lint check --root .`` to check coverage and compare the title with the authored head by hand whenever it changes. Operators need take no action for this correction.

- The [move guide](docs/moving-an-occupied-node.md) in v0.11.0 through v0.11.2 allowed a silent holder’s files to be saved elsewhere even when services needed them at their usual paths. If you prepared a move from that guide, revise the copy plan to keep every silent holder's home at its usual path where the restore rule permits it, and otherwise keep it unopened with the account closed (`rule:server:host-is-restore-source`). If you already moved, check each account whose home you put in a store. Look for services that stopped during the move and follow the guide’s instructions for putting the home back (`sec:nodemove:copy`). Before closing entry, save the firewall rules and plan how holders will retrieve stored files. Check the rules again before opening. Verify who is watching each service when it starts. Check what you promised each recipient and tell everyone you notified how the move turned out.

- The installed documents lacked the pages for both specification parts on mail. The [specification reading order](docs/spec/assembly.md) linked to one of them and omitted the other. The installed [examples](docs/examples/README.md) lacked the directory pages for infrastructure, pack records, permissions, plans and rulebooks. First complete the steps marked 'before installing' in the entries below. To get all seven pages, reinstall the generic documents from a clean checkout of the verified release tag containing this fix (`rule:deployment:generic-install-from-verified-tag`).

### Changed

- The [backlog](docs/backlog.md) now distinguishes supplying a held account’s input from rehearsing recovery on a carried hub. It also tracks the comparison of displayed outline titles. The installation items describe the checks still needed before replacing the map. Compatibility stays the same for existing installations.
- The restore rule through v0.11.2 allowed direct transfer of declared durable data to a replacement, called a retiring node’s other files discardable unless they returned through review, and did not say whether working homes could stay or move with the node (`rule:server:host-is-restore-source`). The setup guide no longer promises to carry durable data across every replacement. Bootstrap now admits each account on its own checks; before, one missing hub input kept the whole node closed (`proto:server:ephemeral-bootstrap`). Server evidence now includes trials that withhold one hub object and one account's key selection (`verif:server:server-evidence`). Two sentences added to (`inv:server:per-loop-isolation`), and step 7 of (`proto:server:ephemeral-bootstrap`), now say when a process exposure the replaced system already had need not by itself keep an account closed. Before, it kept the affected accounts closed. Compatibility: install the updated rules and revise recovery plans before the next setup, rebuild or move. Plan separately for loss of a node. Record the destination, account assignments, owning authorities and root custody in the registry. Ask each loop for its reviewed hub object and record its identity, supplier and availability. Hold the account for a missing object or login key selection. Even without a move, reconcile each compute account and test admission and refusal after setup and replay. Run the two trials separately on a disposable instance and prove holds, peer admission and release. Before scheduling, rehearse holds and release. Record custody, available access history and writers for working files. Treat a provider change as a change of root custody. Check each transfer and placement against the rule, including the management account’s role before admission. A node handed over in place keeps its data. Copy working data to another machine only in an eligible move under unchanged root custody, and exclude it after suspected compromise. Keep direct durable recovery available across changes of control. Verify independent restores, configured readers, bootstrap after copying and the route back after new writes. Check each recovery route before erasure and hold any transfer that lacks authority. Before a rebuild or move, record dated readings of what peers can read through each process interface and what allows it. Ask each exposed account’s owning loop or recorded owning authority whether it accepts continued exposure, and record the answer. After replacement, repeat the readings and probe from an ordinary account. A later controlled test of the replaced system’s definition with the same cause can show what peers could read. The cause still needs evidence from before replacement. Before opening, check shared controls and isolation across held and admitted accounts. Keep everyone closed if a shared recovery input is missing, a shared check fails, boundaries are uncertain or you cannot tell whom a failure affects. At first setup, and for every added exposure, close every account the exposure reaches or could reach. Count any exposure you cannot prove inherited as added. On a node never rebuilt, no exposure is inherited, even after restart or repeated setup. Its first rebuild can inherit an exposure shown to have existed before, unless that exposure closed accounts at a first setup. Rebuilding again does not make an exposure inherited if it counted as added after an earlier rebuild. An inherited exposure still fails isolation (`inv:server:per-loop-isolation`). Under step 7 of (`proto:server:ephemeral-bootstrap`) it need not by itself block admission if every exposed account you admit has its authority’s recorded acceptance. Hold accounts with missing or withdrawn acceptance and obtain separate acceptance for later accounts before admitting them under the same exposure. Record the interfaces, cause, dated readings and who accepted when. After each restart, repeated setup or rebuild treat any increase over the accepted access as added. Compare admitted keys with the registry and retain the result for every account.
- Repeated setup or a rebuild could erase undeclared settings, and moving storage could leave a silent holder’s services without their files at the usual paths (`req:server:compare-before-replacing-a-running-system`). Compatibility: before installing, pause planned moves, rebuilds and repeated setup until you revise their procedures. Reinstall the generic rules and documents and refresh the label export. Compare live and installed settings before applying the definition, record decisions and tests, and plan preservation for each account by name. Check completed changes for missing access rules, homes and service supervision. Record who authorized each repair. Before scheduling, collect fingerprints and restrictions or plan a hold for each missing selection. Management may now place non-loop homes before admission and restore them after admission for holders unable to act or silent past a recorded deadline under (`rule:server:management-account-boundary`). Treat additional accounts of a loop as its own. Protect recovery access when disabling inherited logins and startup for held accounts. Check held keys across accounts and expect refusal on held routes. For holder repairs check the managed path first. Use one controlled repair session or, for a store without login, one unit as the account at its loop’s request. Check for new work before copying and compare afterwards. Prove access under the holder’s confinement. After admission leave a silent loop's account as it stands, retain the store and refer the repair to its loop. Skip recursive relabeling on preserved homes. Verify retained host keys before first start. Verify admitted keys against the registry and retain the result before opening.
- The [backlog](docs/backlog.md) now distinguishes preparation for native Meson installation from the release checks it still needs. It also tracks missing installed pages, restart checks and the scope of a worker’s authorization on resume. Compatibility: no installation or dispatch procedure changes with these entries.
- The [specification reading order](docs/spec/assembly.md) now lists the missing part on mail among compute-node accounts. The [infrastructure index](docs/examples/infra/README.md) now lists the second SSH service example it omitted. Two [example pages](docs/examples/README.md) linked to guides that readers of separate copies could not reach. Both pages now tell readers to look in the generic repository. Compatibility: reinstall the generic documents to get the corrected pages.
- Removed a resolved backlog item about sandbox validation. Launch and recovery already apply sandbox checks where applicable (`def:lanes:sandbox-modes`), (`proto:lanes:fresh-launch`), (`proto:lanes:read-back-resume`). No change to worker settings is needed. Remove citations of ``prob:docs:sandbox-validation-scope-agrees-across-recovery`` from your documents when you refresh the label export.
- Closed the move guidance items covering ordinary restarts and rescue (`sec:nodemove:route`), rehearsal evidence, inventory seals and attendance (`sec:nodemove:rehearse`). Whether the rescue test may ever depend on the circumstances stays open.
- The launch instructions gave `~/.local/runs` as the default for a binary in `~/.local/bin`. There is no default. The person registers the loop’s runs root (`rule:oper:loop-owner-inputs`). Compatibility: pass its absolute path in `LANE_RUNS_ROOT` on every fresh launch (`term:lanes:fresh-launch`). An absent, empty or relative value prevents launch. Existing runs stay in place.
- Place files by purpose (`rule:environment:standard-locations`). [Estate operations](operations.md) lists the purposes (`reg:oper:placement-purposes`) and the defaults on systems that follow XDG (`tab:oper:unix-locations`). Packagers can use the purposes with their own platform's directories. The same document tells the face, worker tree, lane bare and node work area apart. Where your overlays and charters say “launch directory” for the top-level session, use “face”. Replace “workspace” with the specific place it meant, including “worker tree” for the worker’s files. Reworded statements keep their labels, the signing invariants among them. This release still installs its files in `~/.local/share/orchestration`, whatever build prefix you choose. The environment rule keeps the warnings a session needs before it writes and sends it to the installed table for the place itself, because one client reads only the beginning of a long rulebook and silently drops the rest. The Antigravity example's bound falls from 24,000 to 23,000 bytes for the same reason. Compatibility: registered places stay where they are, and this change moves no file. Use the list for new files. This release's generic install does not support installing for a whole machine. Its paths are fixed to the home directory, and an installation must come from the unchanged release (`rule:deployment:generic-install-from-verified-tag`). Verify the release tag. If you copied the Antigravity example map, lower its bound to 23,000 bytes. Before installing, render every rulebook with your own overlays against its configured bound. If one exceeds its bound, keep the current installation, shorten redundant overlay text and render again. If required instructions still do not fit, report the size and bound and wait for a correction. After installing, render and install each harness’s environment file again and start new sessions to load the revised placement rules. Read the [move guide](docs/moving-an-occupied-node.md), [server setup guide](docs/root-full-server-setup.md) and [CoreOS pages](docs/coreos/README.md) in the verified release checkout. The generic install omits all three.
- The Claude memory example gave a path outside the loop home. The build recipe now puts Cargo home, targets and temporary files under the account’s `.cache` directory. The shared Rust example now uses the root-owned directory `/usr/local/lib/rustup` with wrappers in `/usr/local/bin`. Compatibility: if you copied the examples, update the settings and recipes together. A shared Rust installation stays at its registered place. Move existing memory before changing the setting. Point `autoMemoryDirectory` at the loop’s `memory/` directory using its absolute path. Keep credentials and lasting settings out of the disposable Cargo home.
- Before [moving an occupied node](docs/moving-an-occupied-node.md), reconcile accounts with the sealed inventory and confirm rescue attendance. Time one verified copy to estimate the window. You can also measure transfers together to see whether they can overlap.
- The [move rehearsal](docs/moving-an-occupied-node.md#test-before-setting-a-date--secnodemoverehearse) pairs controls with recorded outcomes. Use the [CoreOS partition checks](docs/coreos/frictions.md) to resolve conflicting disk and kernel readings.
- [Moving an occupied node](docs/moving-an-occupied-node.md) traces ordinary restarts and interrupted boot changes. Read back the surviving boot path before erasure and test it where firmware permits. Test outside routes under timed undo. Whether an account may open before its holder answers depends on whether a return is still possible. Track outstanding holder logins.
- [Root-full server setup](docs/root-full-server-setup.md) shows how to reserve recovery and growth space before sizing working pools. Check degraded access, temporary storage and accounting coverage, including named exceptions, before opening accounts.
- Compute nodes now account for the use of every filesystem from before it enters service, or name an exception with its ground and bound (`rule:server:filesystem-quota-accounting`). A filesystem’s own usage suffices where it belongs wholly to one compute account or to the system and no other compute account can write there. Limits stay your choice. The old storage-classes wording made an extra mirror look like a violation. Persistent nodes may mirror working data (`rule:server:persistent-node-storage-classes`). The declared durable directory still holds all and only irreplaceable account data.
- Compatibility: before installing, list each node’s filesystems in the initial mount namespace, the kinds mounted in other namespaces and storage never mounted in service. Reinstall the generic rules and documents on the trusted host and refresh the label export. Installing this release adopts the rule for every compute node in your registry. Running work stays in place, and neither the installation, nor recording a node's first entries, nor a restart alone requires a check. At first and repeated setup routine work waits until the check passes. When the registry's storage selections change later, the check runs again and only the storage whose selection changed waits, until its own comparison passes. This repository ships no program for the check. At adoption record in the registry how each accounts, or its exception with ground and bound. Where quotas apply, trace every charge for assigned storage, including those of subordinate identities, to its account. For storage already in service at adoption or when an update removes the ground of an exception, record any transition exception with the change it waits for. It ends when the filesystem is next remade or a planned outage allows the change, whichever comes first. A memory filesystem is remade at every start. Move irreplaceable files in homes into the declared durable directory. Compare planned moves with the revised guide. Extra mirrors may stay.

## [0.11.2] - 2026-12-27

### Changed

- The [contributing guide](CONTRIBUTING.md) now opens with how to report a fault, suggest a change or offer a fix, and what happens next. [SECURITY.md](SECURITY.md) explains when to write privately and what to leave out. If you want credit in the changelog, tell us the name to use, even for a private fix.
- Where the estate writes a public repository’s contributing guide, it must open with six answers (`req:dispatch:contributing-guide`). Tell visitors where to write, what to include, how to report safely, what happens next, how you accept code and what they can expect on another system. State which branches receive changes and whether published commits are signed.
- When a fix ships, the release procedure (`alg:contributing:release`) asks us to say in the changelog what was wrong and what the user should do.
- Compatibility: if your loop writes a public repository’s guide, add the six answers now. You can start before the owner decides what to promise. Write “not decided yet” for open questions. If posting could put someone at risk and there is no private route, ask visitors to keep the details until the guide names one. Reinstall the generic rules to refresh the specification, common environment and label export. Render each harness environment file again so every session knows it may credit a sender who agrees. Read the security guide in the released source tree. The install map does not copy it.

## [0.11.1] - 2026-12-27

### Changed

- Add a common rule for every loop: public text must stay true and safe on another installation (`rule:environment:public-text-describes-no-installation`). Compatibility: refresh the label export and render the environment file of every harness again because every session loads it. Apply the rule to new public text and commit messages. In this repository, a reviewer checks each landing and a reader other than the author reviews the changes before release (`alg:contributing:release`).

- Explain how to check registry permissions, distinguish a missing grant from an uplink outage and tell a finished step from a stalled one (`scenario:lanes:stalled-step`). The direct SSH example uses a private harness home. Compatibility: use the provisioned route for boxed workers. Existing labels still resolve.

## [0.11.0] - 2026-12-26

### Changed

- Compatibility: before launch, record each awaited step and gate in the loop’s notes (`inv:dispatch:callbacks-before-watchdog`). Include what you await, where the end will show and the absolute UTC deadline for looking. Ask workers to record any work that may outlive the step before they detach it and to name it in their reports. Add those waits to the same notes.

- Inspect changes and check whether work still runs before repeating it (`inv:dispatch:silence-settles-nothing`). Update server procedures to include that check (`rule:server:read-back-before-repeat`). A bootstrap that checks its own postconditions before writing already supplies the read-back. Before giving up a recovery route, prove the next one works or record that those who bear the risk accept it (`rule:server:next-recovery-route`).

- Refresh the label export for the revised invariant title and new labels. Observer coverage and the ban on session watch scripts move from (`inv:dispatch:callbacks-before-watchdog`) to (`rule:dispatch:lane-callback-coverage`). Every awaited result still needs an observer. A loop with one watcher per lane can keep that arrangement.

- At a usage limit either the affected loop or its instance’s operations loop may select a provisioned fallback without asking the person. Only one loop acts at a time. Notify the other loop first and keep probe copies in the affected loop’s private tier (`rule:oper:loop-owner-inputs`).

- Move the CoreOS design into the example introduction, service increments and backup steps (`guide:coreos:design`). Keep the [friction list](docs/coreos/frictions.md) on the update path. Compatibility: replace links to the retired ``docs/coreos/design.md`` with [the CoreOS introduction](docs/coreos/README.md). The labels are unchanged.

- Keep the proposed storage checks and failure matrix together and use the migration guide for both destination orders (`proposal:persistentstorage:persistent-node-storage`).

- Start first-node setup with rescue and storage planning. Keep service acceptance separate from the evidence that each probe supplies (`guide:rootserver:root-full-server-setup`).

### Added

- Add a [remote node recovery card](docs/README.md) (`sec:docnav:remote-node`) and a guide to moving work with a spare destination or by splitting a mirror (`guide:nodemove:moving-an-occupied-node`).

## [0.10.2] - 2026-12-23

### Changed

- Assert imported owner identities with explicit renames in the root and fictional instance linter registrations. Compatibility: superloop-lint accepts `renames` from 0.31.0 on; 0.33.0 refuses import rows that name their owner directly, so instances move each import in their own `.linter/owners.toml` to an identity rename before checking with 0.33.0.
- State the host-session namespace crossing to every loop, preserve the reason for private custody, and bound the first loop's move-only Claude rollback until a private rollback is installed (`rule:environment:private-credential-custody`); restored sign-ins serve only that loop's workers through their prior launch route, as the sole exception to (`def:lanes:host-worker`). Track retirement in (`prob:docs:retire-first-loop-credential-rollback-exception`).
- Create the registered keyring directory before configuring its gpg wrapper (`alg:signing:establish-a-loop-signing-key`).
- Allow a face to track documents about its loop for its session or owner (`rule:oper:face-history`).
- Assign a gate beside any review round to the same lane watcher, which holds both waits (`sec:dispatch:supervision`), (`rule:lanes:log-eater-replacement`).

## [0.10.1] - 2026-12-21

### Changed

- Name the watcher role rather than the Sonnet model in (`inv:dispatch:callbacks-before-watchdog`) and its assembly summary; the callback and heartbeat property is unchanged.
- Assign operations the runs and node session and worker SSH keys of a loop with a row in the loops file and no top-level session, through that loop's entry under its uid; before its instance activates signed letters, operations ends its runs and asks the person to remove its row, and no face history or signing identity is made (`rule:oper:loop-owner-inputs`), (`rule:oper:owner-and-operations`). Fresh launch puts exactly the loop public key in the worker key home when signing is active for that worker; otherwise that home holds no key other than the loop public key (`proto:lanes:fresh-launch`). Compatibility: operations provisions these inputs for such loops; any loop's launcher may omit the loop key for a worker whose signing is inactive. Nothing is owed by installers.

### Added

- Keep one reviewer with a producing lane through corrections where available, permit an earlier reviewer on a new lane when the review letter names its relevant context, and carry findings to an unavailable reviewer's replacement (`rule:dispatch:reviewer-continuity-per-lane`).

## [0.10.0] - 2026-12-21

### Changed

- Add an Antigravity profile overlay slot to the global Antigravity environment shape, with a matching fictional profile, render map, inventory, install row and instance contract (`spec:environment:antigravity-environment`). Compatibility: instances rendering the Antigravity part must add its overlay and profile; a map without an `overlay` key is refused. Every rendered Antigravity rulebook now carries the profile pointer sentence. Instances that do not render the Antigravity part need no action. The 0.10.0 minor bump reflects this new requirement on instances that render the Antigravity part.

## [0.9.1] - 2026-12-21

### Changed

- Admit a measured `workspace-write` deviation when a backend's file tools refuse every write inside the working root and each declared writable root and outside all declared roots, while commands meet the grant (`def:lanes:sandbox-modes`), (`proto:lanes:fresh-launch`). Require successful command writes in the working root and every declared writable root, a refused command write outside all roots, file-tool refusals inside and outside all roots, and the resulting state of every attempted target (`req:lanes:sandbox-mode-mapping-evidence`); the mapping names the unmet inside-root file-tool clause and tells the caller that writes use commands (`def:lanes:sandbox-modes`), without claiming conformance. Compatibility: no instance action is required; tools mappings may cite this admission.

## [0.9.0] - 2026-12-21

### Changed

- Define the watcher as a read-only in-harness role on a model lighter than the workers, with lane, inbox and forge kinds; it is not a dispatch, its model is selected explicitly at spawn, and it receives a duty message (`term:dispatch:follower-task`), (`rule:dispatch:follower-exception`), (`proto:mail:watch`). Assign one lane watcher to each lane for its whole life and never reuse it for another lane (`sec:dispatch:supervision`), (`rule:lanes:log-eater-replacement`). The name "Sonnet watcher" in existing statements denotes this role on every harness (`term:dispatch:follower-task`). Compatibility: no instance action is required; an instance whose own rules name the Sonnet watcher reads it as this role, and the watcher's model is the instance roster's choice. The 0.9.0 minor bump reflects new requirements on watcher spawn.

## [0.8.1] - 2026-12-20

### Added

- Define backend-independent lane sandbox grants and require mappings to include settings dependencies and measured evidence (`def:lanes:sandbox-modes`), (`req:lanes:sandbox-mode-mapping-evidence`). Bind fresh launch and resume to the applicable mapping (`proto:lanes:fresh-launch`), (`proto:lanes:read-back-resume`). Compatibility: no instance action is required to install this release, and published shape behavior is unchanged. The tools’ driver mappings are read against these statements from tools 0.27.1 onward. Existing driver flags alone do not establish conformance; mappings need attempted-action evidence for their version and execution form, and unsupported modes refuse before launch. Codex `read-only` steps remain admitted and run with inspection commands; their mapping states this deviation from the no-command generic grant and records its evidence rather than claiming conformance. Pure text-only execution is distinct, with evidence of available tools or their exclusion. Workspace-write evidence probes both file-tool and command writes outside declared roots.

## [0.8.0] - 2026-12-20

### Changed

- Place face instructions in AGENTS.md and memory and notes in the loop home (`rule:environment:face-instructions-agents-md`), (`rule:environment:loop-memory-home`), (`rule:environment:loop-notes-home`), (`rule:oper:face-history`). Common instance values use one profile slot; the Claude profile owns exact setting forms.

- Publish common, Claude and Antigravity environment shapes with accurate session audiences, harness-specific custody and presentation statements, and unchanged common Git identity. Kinds may repeat according to meaning (`conv:rulebooks:kinds-follow-meaning`). Compatibility: install tools 0.27.0 or later first for ordered parts, then publish these shapes together with the instance map switch. Use ``superloop-install retire`` for the old published ``~/.local/share/orchestration/CLAUDE.md`` and its ``.pre-deploy`` copy; removing its copy target alone does not remove either file. Drop the estate copies of the three common face, memory and notes rules at that switch to avoid duplicate headings, refresh the ORCHESTRATION import snapshot and change plain citations to imported citations such as ``[ORCHESTRATION-rule:environment:loop-memory-home]`` under (`inf:labels:same-owner-citation`); worker instructions and the orchestration hook cap are unchanged.

- Admit hyphen-joined uppercase owner segments in the label calculus and define their unambiguous boundary with a label kind, retaining complete-token validation and displayed-material exclusion (`lang:labels:label-language`), (`gram:labels:well-formed`), (`sig:labels:owners`). Existing single-segment owners remain valid; this language amendment does not implement export-prefix or import-rename configuration.

## [0.7.4] - 2026-12-15

### Changed

- Have the loop inbox watcher notice aged outbox submissions, so a sender checks for delivery or refusal; the watcher gives a refusal hint without reading letters or reasons, while the hook notice remains inbox-only (`proto:mail:watch`), (`proto:dispatch:inbox-watcher`).

## [0.7.3] - 2026-12-14

### Added

- Show a separate SSH service for outside contributors, with static port policy and a guarded one-time denial on the ordinary entrance; align the external-admission guide with that service and its admission checks (`sec:rootserver:external-ssh-admission`).

## [0.7.2] - 2026-12-14

### Added

- State how committed prose, commands and files that programs read write paths under the host account's home, another account's home and outside every home, with placeholders for private account names (`rule:environment:home-paths-from-tilde`).

### Fixed

- Make the fictional permission-triage instance file parseable and give its program-read paths and the example shape-root option absolute fictional values (`rule:environment:home-paths-from-tilde`).

## [0.7.1] - 2026-12-10

### Changed

- Assign durable-directory contents and off-node-copy duties to the recorded owning authority for accounts without an owning loop, extend proposed default admission coverage to other accounts with declared durable directories, extend the management account's reconciliation duty to compute accounts and their allocation records, and clarify rootful-engine payload identity (`req:server:durable-data-in-declared-directory`), (`rule:server:persistent-node-storage-classes`), (`sec:persistentstorage:admission`), (`rule:server:management-account-boundary`).

- Propose node-local admission coverage independent of installed records, require denial in the omitted-account rehearsal, and distinguish that missing-record bypass from the remaining stale-record interval (`sec:persistentstorage:admission`), (`sec:persistentstorage:failure-rehearsal`).

- Require durable-directory declarations for compute accounts on persistent nodes, include durable directories the registry declares the same way for other accounts, and retain owning-loop deletion authority while identifying the recorded authority for accounts without an owning loop (`rule:server:persistent-node-storage-classes`). Clarify that administrative identity alone does not exempt a declared durable directory from admission and define the narrower recovery-administration exception (`def:server:recovery-administration`).

- Prohibit admitted workloads under root, administration or recovery identities; assign subordinate-id processes to their owning compute account, clarify that a rootful engine does not preserve that classification when the account can direct it beyond the payload, and clarify the interface scope of privacy evidence (`rule:server:management-account-boundary`), (`def:server:compute-account`), (`inv:server:compute-account-process-privacy`).

- Record ratification and adoption of mandatory recorded-admission coverage for every account with a declared durable directory (`inv:server:storage-admission-coverage`). Name the covered account class, state the home and mounted-directory provisioning cost for identities newly used for admitted work, and add the omitted-account failure case while keeping implementation and rehearsal separate from adoption (`def:server:storage-admission-account`), (`sec:persistentstorage:failure-rehearsal`).

- Scope the memory recipe to compute workloads within the login-account hierarchy, requiring a separate ceiling for work outside it to claim containment, while retaining account-level group kill, aggregate capacity limits and the distinction between reclaim protection and OOM-victim protection (`sec:rootserver:mechanical-services`).

- Define the allocation record by its installation from host-held registry selections and its node-local admission use, including that it can lag a later registry change; distinguish host-side registry reads from node-local admission (`def:server:allocation-record`), (`def:server:server-registry`). Propose publication readback and comparison at audit, retaining the stale-record interval as a limit rather than introducing an agreement invariant (`alg:persistentstorage:allocation-record-publication`).

- Define compute accounts by their provisioning and use, distinguish the platform's trusted service identities and explain the privacy boundary for non-loop admitted work (`def:server:compute-account`). Clarify conformance evidence and profile selection without changing the adopted privacy statement (`sec:rootserver:process-visibility`), (`sec:serveraccounts:external-admission`).

## [0.7.0] - 2026-12-10

### Changed

- Document the generic release order, including coordinated version identities, the Compatibility account, stamp, checked pins, signature verification and atomic forge transport (`alg:contributing:release`). Require generic installation from the signed public tag by the recorded publishing key and refresh the share and documentation root only at releases (`rule:deployment:generic-install-from-verified-tag`). Correct the Meson label export identity (`sec:publicorchestration:build-identity`). Compatibility: generic installation now owes a verified signed tag reachable from the forge's `main`, and the share and documentation root no longer refresh from a development tip between releases; the label export's record, which declared 0.1.3 through v0.6.0, now declares the release version, while the version change alone alters neither the export's bytes nor its format.

- Adopt recorded storage admission across its declared entry paths, with mounted-identity matching, denial on absent or mismatched records, explicit recovery exemption and no claim of live revocation (`inv:server:recorded-storage-admission`). Keep enforcement, physical layout and migration proposed until implemented and rehearsed; route the invariant from the contributing guide (`sec:persistentstorage:adoption`).

- Adopt the compute-account process-privacy boundary, making the existing per-loop process boundary explicit while retaining its stated visibility exclusions (`inv:server:compute-account-process-privacy`). Describe conformance checks separately from implementation evidence; adoption does not demonstrate that an installation keeps the invariant (`sec:rootserver:process-visibility`), (`sec:serveraccounts:process-privacy`).

- Add a bounded storage-layout and admission proposal with mount-identity, entry-path, quota, recovery-boot and migration acceptance cases, explicitly separate from demonstrated practice and from invariant ratification (`proposal:persistentstorage:persistent-node-storage`). Declare it in the document inventory, public set and proposal reading route.

- Explain shared floating toolchains, account-owned pins, complete gate environments, staged package limits and update/recovery evidence (`rem:deployment:shared-default-and-account-pin`), (`alg:coreos:prepare-update`), (`alg:coreos:staged-package-view`). Clarify registered execution/report boundaries without changing tools-owned report bytes (`spec:server:run-wrapper`). Replace unavailable service-kit links and deployment anecdotes with implementation responsibilities and timeless acceptance limits (`reg:rootserver:recorded-fcos-probe-basis`).

- Separate host ingress, peer-account reachability, egress and container networking; explain why loopback and allocated listener ranges do not establish account isolation (`sec:rootserver:account-networking`). Document external SSH admission with unchanged compute profiles and selective container device grants with effective-ACL replay checks (`sec:rootserver:external-ssh-admission`), (`verif:coreos:container-device-access`).

- Replace the fixed earlyoom floor prescription with account and aggregate kernel memory ceilings and an explicit recovery-capacity boundary; explain unannounced group termination, inherited limits and the no-throttle no-swap selection without claiming a kill experiment (`sec:rootserver:mechanical-services`), (`rem:coreos:compute-memory-scope`). Add account temporary-storage and confinement checks and distinguish proposed process privacy from implemented isolation (`sec:rootserver:account-temporary-storage`), (`sec:rootserver:process-visibility`), (`sec:serveraccounts:process-privacy`).

- State durable-directory retention across reinstall and relayout, the synchronized mirror's limited reach and the off-node copy required by loss tolerance (`rule:server:persistent-node-storage-classes`). Explain storage classes, mounted-identity evidence and independent data recovery in the setup and operations guides (`sec:rootserver:storage-layout`), (`verif:coreos:durable-restore`); carrying declared durable data does not make it a bootstrap authority.

- Require a loop's own session to establish its face repository and bare, exclude harness state, configure local identity and signing, and sign the prepared face as its first commit before changing any prepared file (`rule:oper:face-history`), (`rule:signing:repository-local-configuration`). Compatibility: a face whose history already began under another identity keeps that history; this rule governs a loop's birth, since re-rooting an existing face would rewrite the history it protects.

- Require every written time to be in UTC with the time itself ending in `Z`: the full form where an instant stands as data, and in a sentence a time of day ending in `Z` with its date beside it or in its heading; documented machine epoch fields and unit-bearing durations retain their separate forms (`rule:environment:utc-civil-time`), (`rule:dispatch:timing-led-decisions`). Compatibility: a time without its `Z`, including one followed only by the word UTC, no longer satisfies the time-writing rule and is corrected where found; a time of day such as 09:53:17Z with its date beside it remains valid, and epoch fields retain their documented unit and origin.

- Distinguish the corpus owner's ratification authority from the route by which an operations loop brings matters for approval (`tab:architecture:actor-responsibilities`), (`rule:oper:owner-and-operations`). Compatibility: this clarification changes no authority, approval boundary or gate, and does not extend the operations profile's boundary to other loops.

- Bound what an operations loop brings from product and design work to the ratification of new or changed Invariant-kind statements, presented once as their labelled sentences (`rule:oper:owner-and-operations`). Keep engineering questions and other text changes with workers and reviewers, and distinguish findings and scoped reply interpretations from gates. Require the session to read this boundary before approaching the person. Compatibility: the owner's desk list, policy set by word included, and acts explicitly reserved to a person remain unchanged; other text changes no longer acquire an approval gate merely from their name or a reviewer's remark.

## [0.6.0] - 2026-11-30

### Changed

- Require an authorization to name the latest read-back occurrence within its dispatch (`rule:dispatch:authorization-names-latest-read-back`); apply that relation in (`proto:dispatch:read-back-gate`) and (`listing:dispatch:brief-opener`) without a message layout or receipt field. Compatibility: this gate rule binds immediately under the installed and replacement mail transports, independently of conversion, and also for a reply delivered as the worker's next step or through its declared channel; audit, sender authority and active signature checks still apply.

- Replace host sending with delivery before sender completion, duplicate-tolerant restart and plain best-effort refusals (`def:mail:letter`), (`def:mail:folder`), (`def:mail:service`), (`rule:mail:delivery-order`), (`proto:mail:deliver`), (`rule:mail:refusal`), (`rule:mail:notice`), (`proto:mail:watch`), (`rule:hooks:letters-context`).

- Bound ownership and filesystem-identity powers by the complete service view; preserve routing, lifetime custody and the separate read-only receipt view (`def:mail:loop-configuration`), (`proto:mail:resolve`), (`rule:mail:ownership`), (`rule:mail:worker-uid-lifetime`), (`rule:mail:box-mount`), (`ansatz:mail:discretionary-modes`), (`reg:mail:identity-names`), (`lang:mail:names`).

- Replace general journal evidence with own-loop receipts and selected brief bindings (`def:mail:records`), (`proto:mail:round-transport`), (`req:mail:round-transport`), (`req:mail:records-recovery-retention`), (`def:lanes:run-directory`), (`req:lanes:worker-arrival-instructions`), (`proto:lanes:fresh-launch`), (`req:lanes:read-back-evidence`), (`inv:signing:lane-key-enrollment`), (`def:lanes:host-worker`), (`rule:lanes:worker-arrival-activation`), (`proto:lanes:read-back-resume`), (`verif:lanes:lifecycle-replay`) and (`scenario:dispatch:read-back-correction`).

- Require one coordinated host conversion and evidence for its implementation, without claiming a built replacement (`proto:mail:migration`), (`req:mail:service-and-unit`), (`req:mail:worker-birth`), (`req:mail:box-mount`), (`req:mail:migration-command`), (`req:mail:name-alignment`), (`req:mail:inbox-publication`), (`reg:mail:tools-conformance`), (`prob:mail:host-mail-build-and-conversion`).

- Record accepted losses as decisions: (`dec:mail:duplicate-delivery-accepted`), (`dec:mail:workspace-loss-accepted`), (`dec:mail:ordinary-delivery-history-not-kept`), (`dec:mail:history-compaction-not-required`), (`dec:mail:delivery-capacity-best-effort`), (`dec:mail:sender-fairness-not-promised`), (`dec:mail:delivery-names-without-global-order`), (`dec:mail:completed-files-are-actor-owned`), (`dec:mail:unfinished-delivery-names-visible`), (`dec:mail:receipts-bind-words-not-carriers`), (`dec:mail:receipt-metadata-visible-to-shared-identity`), (`dec:mail:refusal-reasons-best-effort`), (`dec:mail:bounded-service-powers-accepted`). Withdraw ``inv:mail:delivery-recovery``, ``def:mail:retention-constants`` and ``rule:mail:retention`` from the converted contract. Host delivery cites the existing (`inv:nodemail:sent-follows-delivery`); no duplicate guarantee is minted.

Compatibility: the installed transport and its transport-dependent launch, gate and signing provisions remain governed by release v0.5.0 until the coordinated conversion (`spec:mail:superloop-mail-system`). Conversion requires resolved old transactions and ready receipt, provisioning and launch support; it permits no mixed producer or compatibility reader. Exactly-once delivery, removal-surviving payload recovery, general delivery history and compaction, aggregate capacity reservations, sender fairness, global time uniqueness, immutable completed files and guaranteed refusal sidecars no longer bind the converted service. Identity retirement, protected credentials and retained execution evidence remain; the authorization relation above binds immediately under either transport. Adoption installs nothing.

- Keep a refused node letter available to its sender and refusal distinct from delivery while making the reason beside it best effort (`inv:nodemail:opaque-delivery`). A full disk or broken reason location cannot prevent the letter's return. Compatibility: a sender may no longer rely on a reason being present beside a refused letter.

## [0.5.0] - 2026-11-29

### Changed

- Narrow node-mail provenance, refusal, locality and account-name addressing to (`inv:nodemail:account-provenance`), (`inv:nodemail:opaque-delivery`), (`inv:nodemail:node-local`) and (`def:nodemail:address`), and simplify the recipient setting and sending-error rule (`rule:nodemail:recipient-policy`). Withdraw ``inv:nodemail:resource-fairness`` and mint (`inv:nodemail:sent-follows-delivery`): sent publication is at or after delivery; other delivery, capacity and fairness are best effort. Compatibility: recipient-checkable delivery evidence, altered-entry verification, uid-reuse provenance, a prescribed lifetime binding, node-owned records, service-attributable refusal reasons, an endpoint-failure reporting route, per-account consumption bounds, unread-mail protection, fair admission and the additional explicit-policy clauses no longer bind through this part. The proposal's pointers distinguish retained candidates from adopted text (`sec:nodemail:candidates`). The trusted final gate and permanent-deletion authority remain governed by their existing rules (`inv:architecture:trusted-final-gate`), (`rule:dispatch:host-removal-authority`), (`rule:dispatch:owner-desk-boundary`).

## [0.4.0] - 2026-11-29

### Added

- Require explicit owner selection of node-mail recipient policy, comparing all-to-all registered correspondence with directed grants and keeping each node's value in instance records (`rule:nodemail:recipient-policy`). Compatibility: no silent recipient-policy default is introduced; the recommendation carries no deployment or deletion permission. The retained proposal routes its remaining design questions to their owners (`sec:nodemail:open-decisions`).

- Define the conditional node-mail service contract and account-name addresses (`spec:nodemail:node-mail-system`), (`def:nodemail:address`), adopting local delivery, account-bound provenance, receipt without authority, private correspondence, opaque bounded letters with visible refusal, and bounded account consumption with fair admission (`inv:nodemail:node-local`), (`inv:nodemail:account-provenance`), (`inv:nodemail:data-only`), (`inv:nodemail:private-correspondence`), (`inv:nodemail:opaque-delivery`), ``inv:nodemail:resource-fairness``. Compatibility: these properties govern a node providing the service; they require no installation, approve no deployment and do not extend host-mail steering or framing to nodes.

### Changed

- Clarify that the owner performs or explicitly authorizes each signing-subkey carry into a separate keyring, without granting a loop standing authority over another loop's private material (`rule:signing:repository-local-configuration`). Compatibility: a loop's own permission gate still refuses private-key export by default; an explicit word authorizes only the carry it names.

## [0.3.0] - 2026-11-28

### Added

- Limit a worker session to its launch-supplied sign-in, instruction file and built-in tools, keeping account extensions out of its instruction and tool surface and recording what the session reports loading (`rule:lanes:worker-session-loads-only-its-launch`).

- Bind what a loop publishes to a public package registry to the package content of its signed tag, with comparison before publication for packages assembled on a compute server (`inv:architecture:published-package-content-is-signed`).

- An operations loop begins a matter with its users, the few properties that must hold and the simplest options, and builds tools last, after the problem domain and its minimal invariants, whose ratification is the most important matter to bring to an owner (`prin:oper:concept-before-constraints`), (`prin:oper:tools-come-last`). Compatibility: these principles belong to the operations profile, without waiving adopted rules or making invariant ratification the owner's only concern.

- Let a review letter choose reading only or grant specified preparation and correction powers, with mandatory bounds on changes and gate evidence for the tree that lands (`rule:dispatch:review-preparation-and-correction-are-granted`); requirements enter only through adopted labels (`rule:dispatch:briefs-cite-the-rules-they-state`). The review-branch protocol describes both forms, the loop staging for a reading review and the reviewer preparing under a grant (`proto:dispatch:review-branch-landing`), and the role roster takes review's model from the normal roster instead of the producing default (`tab:dispatch:role-roster`). Compatibility: a review letter that grants nothing is a reading review on the loop's staged branch, as the review branch was before; every review letter now names its source commits by full hash and its destination base.

- Keep the working process's own names out of product repositories' tracked files, commit messages and forge posts; name a change by what it does, a commit id or a label, and keep measured results as evidence (`rule:environment:process-names-stay-in-process-records`). Compatibility: process correspondence and records whose subject is the process keep their identifiers, and a product's own names, such as a program's diagnostic code, are unaffected.

### Changed

- Admit unsigned binary OpenPGP worker failure reports as data only and clarify that retained-letter reading inside the estate is not export (`inv:signing:lane-letters-signed-not-encrypted`), (`rule:signing:loop-letters-signed-at-entry`), (`inv:signing:worker-identity-stays-internal`). Supply explicit active or inactive signing status to the worker and record the host-worker identity through the existing registry's own writer rules (`listing:dispatch:brief-opener`), (`proto:dispatch:read-back-gate`), (`proto:lanes:fresh-launch`), (`def:lanes:host-worker`). Compatibility: the preactivation brief states signing status without waiting for arrival activation, and activated arrival supplies it in bootstrap facts; missing status starts no enrollment wait and grants no task authority. The failure report grants no authority, retained-record reading grants no access, and identity recording selects neither a registry representation nor a new writer.

- Deliver the activated worker's first brief through its mailbox, with common arrival instructions available beforehand and retained delivery evidence through the read-back exchange (`req:lanes:worker-arrival-instructions`), (`proto:lanes:fresh-launch`), (`proto:mail:round-transport`), (`proto:dispatch:read-back-gate`), (`listing:dispatch:brief-opener`). Compatibility: activated arrival supplies bootstrap bindings rather than a second task prompt; unsupported pinned instructions block launch, and the brief opener's standing procedure moves to the charter. The mailbox properties are adopted with engineering work and activation still outstanding.

- Adopt the one-home worker-key lifecycle, brief-bound identity, particular-loop-key verification, corrected and later enrollment, normal-end retirement and old-key-signed loop rotation (`inv:signing:lane-key-custody`), (`inv:signing:lane-key-enrollment`), (`inv:signing:worker-verifier-holds-only-its-loops-public-key`), (`rule:signing:worker-key-home-explicit`), (`rule:signing:one-year-then-a-new-key`). Compatibility: activated arrival replaces the separate public-only verifier with an instruction selecting the bound loop key; host wrappers refuse unset or empty home selection, and rejected deliveries do not consume enrollment by position. The rotation route neither authenticates an exclusive holder of a compromised key nor supplies a route without the old signing key.

- Preserve atomic delivery and recoverable bytes across permitted worker-workspace removal, contain unavailable endpoints and resolve accepted transactions before deregistration releases their pins ``inv:mail:delivery-recovery``, (`req:mail:inbox-publication`), (`req:mail:service-and-unit`), ``rule:mail:retention``. Compatibility: activated removable workspaces cannot use disappearance of a removable temporary as proof of publication; unavailable sender restoration stays pending rather than discarding bytes to free capacity.

- Define the host-worker form and coordinated worker-arrival activation, extending prepared birth and registration while retaining the in-harness exception (`def:lanes:host-worker`), (`rule:lanes:worker-arrival-activation`), (`req:mail:worker-birth`), (`rule:mail:ownership`), (`rule:dispatch:host-removal-authority`). Compatibility: activated host workers share a loop-specific subordinate identity and lack box isolation and door effect records; their loop may remove their workspace with loss of unshipped work. Existing mailbox and read-back obligations are not excused, and the new form requires activation.

- Treat a connected tool that a session offers and its worker does not use as an offered tool, which the worker reports before carrying on, rather than instruction-surface contamination; the exception reaches neither a used tool nor an extension that acts without use (`scenario:architecture:instruction-surface-contamination`). Compatibility: a session offered a connected tool that its worker does not use is no longer treated as contaminated.

- Adopt signed, unencrypted lane correspondence, lane-key custody and enrollment, and signature-independent transport (`inv:signing:lane-letters-signed-not-encrypted`), (`inv:signing:lane-key-custody`), (`inv:signing:lane-key-enrollment`), (`inv:signing:transport-judges-no-signature`); keep worker signing identities internal and re-create outward material under the loop's identity (`inv:signing:worker-identity-stays-internal`). Compatibility: activation requires enrolled lane keys and ready verifiers; enrollment precedes read-back, retirement deletes private material before custody transfer, and an optional installation-period framing check is intended to be disabled after instructions settle. Worker signing with an own key is permitted internally; unsigned provisioning and reviewed loop import remain. The rule formerly labelled ``rule:signing:only-the-superloop-signs`` is (`rule:signing:superloop-signs-at-import`); importing repositories move their citations at their next snapshot refresh.

- Gate every lane worker on a read-back letter and its own loop's authorization by mail, with the worker waiting on its own inbox within the running round (`rule:dispatch:explicit-read-back`), (`proto:dispatch:read-back-gate`). Compatibility: lane workers no longer use audit-first or exit for a separate proceed launch, and instances must provide mail and the worker's wait; a dispatch that is not a lane worker, such as a Sonnet watcher or an in-harness subagent, keeps its explicit gated or audit-first policy.

- Record priorities-register holdings by their item extents without holder names, keeping the lane-to-items association in process records and the same column form in public and instance repositories (`def:dispatch:priorities-register`). Compatibility: the backlog manager rewrites earlier holding cells at the next intake; nothing reads the column by program.

## [0.2.2] - 2026-11-21

### Added

- Classify persistent-node storage as mirrored core, mirrored durable data and single-copy working data (`rule:server:persistent-node-storage-classes`), with all and only irreplaceable account data in the declared durable directory (`req:server:durable-data-in-declared-directory`). Compatibility: a loop with a node account moves its durable data into that directory; where it is initially an ordinary directory on the same filesystem, the move is a rename.

### Changed

- Separate host-held bootstrap authority from recovery of durable server data, permitting local preservation without trusting it as host input (`rule:server:host-is-restore-source`).

### Fixed

- Allow a face to keep notes for its session or owner without a tracked-file count limit, while product sources, builds, tests and linter configuration stay in their own repositories and generated state stays out of its tracked history (`rule:oper:face-history`); a note removed to meet the earlier limit may be restored.

## [0.2.1] - 2026-11-19

### Added

- State why superloop letters are binary OpenPGP signed messages produced inside the loop entry (`rule:signing:loop-letters-signed-at-entry`) and why each worker verifier holds only its loop's public key through rotation (`inv:signing:worker-verifier-holds-only-its-loops-public-key`); retain clear worker mail and the permitted shared key's attribution limit.

### Changed

- Every repository of the estate, a loop's face included, carries its own CONTRIBUTING document as the first reading for contributors, workers and reviewers (`req:dispatch:contributing-guide`). The owner-desk list is the operations profile's own focus, naming the matters of estate operations that come to the person who owns the estate; it does not bound what a loop brings to its owner about its own work, its product and its decisions (`reg:oper:owner-desk-list`), (`rule:dispatch:owner-desk-boundary`).

## [0.2.0] - 2026-11-19

### Added

- Publish (`spec:oper:estate-operations`) with the complete owner-desk list and face-history standard; move (`rule:oper:owner-and-operations`) out of the session rulebook, which carries (`rule:orch:invariants-precede-assertions`). Distinguish concept decisions from uncited constraints in briefs and reviews. Reserve rewriting published history to the person (`rule:dispatch:published-history-rewrite-authority`); make CONTRIBUTING the route to a repository's Invariant-kind statements and its citation form.

## [0.1.6] - 2026-11-17

### Added

- State the priority of sound architecture and good, refactored code over a full test bed, and have designs name focused tests, their commands and claims, deferred testing and continuing obligations (`prin:environment:testing-serves-the-product`), (`req:dispatch:design-names-focused-tests`). Review treats additional testing beyond the design's selection as backlog work without waiving product defects or adopted gates (`rule:conformance:review-beside-gates`), (`proto:conformance:server-verification-loop`).

## [0.1.5] - 2026-11-16

### Added

- The server part refuses exclusive access to a shared instance: no loop, gate, round or measurement holds the instance or a part of it while others wait, and an allocation that gives every loop the same standing is named as fairness (`rule:server:no-exclusive-access-to-a-shared-instance`). A gate queue is admitted only when it is not exclusive, with its wait counted in the gate's wall (`rule:server:a-gate-queue-is-not-exclusive-and-its-wait-is-in-the-gate-wall`), and fairness is an allocation that is declared, rehearsed and measured before any loop adopts it (`req:server:fairness-is-a-declared-rehearsed-and-measured-allocation`).

- The server part rejects a test whose verdict depends on wall time and repairs a red at a wall guard in the test, keeping a hang deadline far beyond any loaded run as the one exception (`rule:server:verdicts-do-not-rest-on-wall-time`). A time is a measurement read with the load beside it (`req:server:a-time-is-a-measurement-read-with-its-load`), two versions are compared in the order A, B, B, A in a focused analysis and never in a general gate (`rule:server:an-abba-comparison-is-a-focused-analysis`), and a gate is sized to the class of its change (`prin:server:proportion-comes-before-capacity`).

- Dispatch requires every requirement of a brief or a review brief to cite its governing label and treats one without a label as a proposal; a brief tightens a rule only explicitly, and a review judges against the governing rules and names uncited requirements (`rule:dispatch:briefs-cite-the-rules-they-state`).

### Changed

- The mail part retries a refused letter after a restart, an observed configuration change or a notification overflow, when its transient retry falls due, when a scan of its sender finds its source changed, and about hourly, in bounded batches; an unchanged refusal triggers no scan of its own (`rule:mail:refusal`).

- The gateway outage recovery proposal has one table separator row sized to its whole header cell, as the linter's formatter writes it; no cell, word or label changed (`proposal:gatewayrecovery:lane-gateway-outage-recovery`).

### Fixed

- The ownership declaration and the publication manifest own and classify the pack's generated provenance, `docs/public-pack-provenance.toml`, as an optional exact member, so a built pack's linter verdict passes; the manifest declares the existing unpublished-label register through `public.unpublished`, so cuts keep its audited generation route, and manifest readers built before that field refuse the tree (``prob:pack:pack-verify-burn-evidence-rule``).

## [0.1.4] - 2026-11-12

### Added

- Dispatch requires tree claims in briefs to be checked before sending and letters about worker files to state the governing boundary rather than a record shape (`rule:dispatch:brief-and-letter-claims`).

- Dispatch limits file confinement to existing mutations, keeps mechanism placement with the loop and requires workers to report duplication as a brief defect (`rule:dispatch:confinement-governs-mutations`).

- The architecture requires documentation reachability and parent return paths; generic directory indexes and upward references provide the authored navigation (`req:architecture:reachable-documentation`).

- The contributing guide gives slice workers the repository workflow, declaration rules, node verification forms and working-step report contract (`guide:contributing:orchestration`).

### Changed

- Configure reports whether it selected ordinary or public-pack lint mode, and the README states that a public consumer configures without a burn input (`sec:publicorchestration:checking-the-documents`).

- Dispatch names zero-offset civil timestamps among those refused by name, matching the hooks fixture boundary, and the hooks fixture matrix spells malformed-delay as one token (`rule:dispatch:timing-led-decisions`).

- The rulebook roadmap gives a topic hint for each of the eight specification parts and cites the architecture, dispatch, hooks and lanes part heads, within the hook's bound as the production renderer measures it (`preview:orch:which-part-to-read`).

- A template-suite test renders the rulebook through the production renderer over the fictional instance, or over an instance checkout named by `rulebook_instance_root`, under the hook's 9,500-byte bound and asserts the named refusal below it; the roadmap names its documentation folders in pointer form (`sec:contributing:verification`).

- The to-do profile admits authored To-do heads on explicitly declared backlog surfaces, with disjoint source and authored censuses, collision refusals and permanent existing Problem identities (`conv:todos:authored-backlog`).

- Mail distinguishes permanent worker birth names from reusable numeric uids, releasing a uid only after durable retirement and custody transfer (`rule:mail:worker-uid-lifetime`).

- Mail defines the per-record serialized journal limit and distinguishes unavailable endpoints from unsafe storage, preserving pending accepted transactions ``def:mail:retention-constants``, (`rule:mail:refusal`).

- The generic build uses deployed command names and an explicit private helper directory, restores the label export's ledger-backed build record and installation, and tests record identity and named refusals (`sec:publicorchestration:build-identity`).

- The CoreOS recipe and root-full requirements share one confined administering login, home-local loop work and explicit route and firmware choices; first-boot policy, deployment probes and recovery distinguish recorded results from unperformed acceptance (`sec:rootserver:the-account-model`), (`reg:rootserver:recorded-fcos-probe-basis`).

- Root-full servers use the latest Fedora CoreOS stable release on the stable stream with confined logins, declarative installation and a declared update window; dated Silverblue measurements retain their historical scope (`sec:rootserver:platform-baseline`).

- The priorities register defines its holdings column: each holding lane with the whole row, an item range or labels, the unheld rest of a row held in part and none for an unheld row, reported by the loop and recorded by the backlog manager; slice selection takes unheld items (`def:dispatch:priorities-register`).

- Producing workers run in boxes; work requiring an exception uses an in-harness subagent of the loop's session and records the friction (`rule:dispatch:producing-workers-run-in-boxes`).

## [0.1.3] - 2026-11-05

### Added

- The superloop mail system replaces letters with opaque file delivery for loops and stably named workers, loop-owned routing and whitelists, notice-only hooks, a one-time migration and a tools conformance register (`spec:mail:superloop-mail-system`).

### Changed

- The rulebook's tone, manners and attention paragraphs and its roadmap are tightened so the instance render stays within its size bound (`preview:orch:which-part-to-read`).

## [0.1.2] - 2026-11-02

### Changed

- Citations to retired tools documents now use public contracts or self-contained historical descriptions, and the TOOLS snapshot is refreshed to the imported public-contract export.

- The public introduction is now the root README, with rulebook and instance-template orientation and the release cadence; every repository file is included in the public source set.

- The generic label export now locates the public introduction's labels at the root README and drops the replaced overview's labels; the declared empty unpublished-label register keeps source checks and public cuts on the same label surface.

## [0.1.1] - 2026-11-01

### Added

- The instance templates under `docs/examples/` are declared as a nested corpus in `.linter/owners.toml`, so the linter checks them as their own repository and reports their evidence instead of dropping it.

### Changed

- `public-set.toml` names the repository in its `[public]` table, which the publishing tool uses as the public tag title.

## [0.1.0] - 2026-11-01

### Added

- First public source cut from a cleaned tip, with independent Git history and a declared publication set.
- Generic rulebooks and the orchestration specification for running software loops with agent workers.
- Environment kinds, label discipline, architecture decision records and operational guides.
- Installation maps and fictional instance templates under `docs/examples/`.
- GPL-3.0-or-later code and configuration and CC0-1.0 documents, with no backwards compatibility before 1.0.

[Unreleased]: https://github.com/coraxloop/orchestration/compare/v0.13.0...HEAD
[0.13.0]: https://github.com/coraxloop/orchestration/compare/v0.12.0...v0.13.0
[0.12.0]: https://github.com/coraxloop/orchestration/compare/v0.11.2...v0.12.0
[0.11.2]: https://github.com/coraxloop/orchestration/compare/v0.11.1...v0.11.2
[0.11.1]: https://github.com/coraxloop/orchestration/compare/v0.11.0...v0.11.1
[0.11.0]: https://github.com/coraxloop/orchestration/compare/v0.10.2...v0.11.0
[0.10.2]: https://github.com/coraxloop/orchestration/compare/v0.10.1...v0.10.2
[0.10.1]: https://github.com/coraxloop/orchestration/compare/v0.10.0...v0.10.1
[0.10.0]: https://github.com/coraxloop/orchestration/compare/v0.9.1...v0.10.0
[0.9.1]: https://github.com/coraxloop/orchestration/compare/v0.9.0...v0.9.1
[0.9.0]: https://github.com/coraxloop/orchestration/compare/v0.8.1...v0.9.0
[0.8.1]: https://github.com/coraxloop/orchestration/compare/v0.8.0...v0.8.1
[0.8.0]: https://github.com/coraxloop/orchestration/compare/v0.7.4...v0.8.0
[0.7.4]: https://github.com/coraxloop/orchestration/compare/v0.7.3...v0.7.4
[0.7.3]: https://github.com/coraxloop/orchestration/compare/v0.7.2...v0.7.3
[0.7.2]: https://github.com/coraxloop/orchestration/compare/v0.7.1...v0.7.2
[0.7.1]: https://github.com/coraxloop/orchestration/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/coraxloop/orchestration/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/coraxloop/orchestration/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/coraxloop/orchestration/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/coraxloop/orchestration/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/coraxloop/orchestration/compare/v0.2.2...v0.3.0
[0.2.2]: https://github.com/coraxloop/orchestration/compare/v0.2.1...v0.2.2
[0.2.1]: https://github.com/coraxloop/orchestration/compare/v0.2.0...v0.2.1
[0.2.0]: https://github.com/coraxloop/orchestration/compare/v0.1.6...v0.2.0
[0.1.6]: https://github.com/coraxloop/orchestration/compare/v0.1.5...v0.1.6
[0.1.5]: https://github.com/coraxloop/orchestration/compare/v0.1.4...v0.1.5
[0.1.4]: https://github.com/coraxloop/orchestration/compare/v0.1.3...v0.1.4
[0.1.3]: https://github.com/coraxloop/orchestration/compare/v0.1.2...v0.1.3
[0.1.2]: https://github.com/coraxloop/orchestration/compare/v0.1.1...v0.1.2
[0.1.1]: https://github.com/coraxloop/orchestration/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/coraxloop/orchestration/releases/tag/v0.1.0
