# Changelog

Reading order and parent: (`guide:publicorchestration:orchestration`).

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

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

[Unreleased]: https://github.com/coraxloop/orchestration/compare/v0.11.0...HEAD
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
