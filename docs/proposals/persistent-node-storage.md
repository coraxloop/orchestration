# Persistent node storage and admission · `proposal:persistentstorage:persistent-node-storage`

Reading order and parent: (`guide:docnav:proposals`).

Status: proposed implementation and rehearsal plan. The adopted storage classes, retention conduct and host authority are (`rule:server:persistent-node-storage-classes`), (`req:server:durable-data-in-declared-directory`) and (`rule:server:host-is-restore-source`). The admission boundary and its required coverage are adopted in (`inv:server:recorded-storage-admission`) and (`inv:server:storage-admission-coverage`). This document proposes how a persistent node could realize those obligations with separated filesystems and recorded account admission. It supplies no installer, admission helper, record schema or completed deployment evidence; the mechanism is not shown installed here. Adoption of the boundary does not adopt this implementation or demonstrate conformance. The setup guide distinguishes normal-operation practice from these unperformed failure cases (`sec:rootserver:storage-layout`).

## Purpose and limits · `sec:persistentstorage:purpose`

Protect the small recovery system and irreplaceable account data without mirroring bulk output that can be rebuilt. Preserve an administrative recovery path when working storage is absent. Prevent a missing or wrong mount from silently accepting account writes on the directory beneath it. Give the administrator enough declared identity to reject the wrong filesystem, not merely enough path information to create a directory with the expected name.

Physical layout, capacities, account inventory, device identities, temporary-pool sizing and retention selections belong to the private registry. A selected layout is not evidence that it is mounted or that its admission checks work. This proposal is bounded to storage and its entry paths; it does not adopt service-secret custody, software-backed identity, account snapshot reset or a new network policy.

## Proposed layout · `sec:persistentstorage:layout`

|Surface|Proposed backing|Reason and limit|
|-------|----------------|----------------|
|Boot and recovery core|Mirrored system storage with enough boot capacity for selected retained and staged deployments|A working-device failure should not remove the means of repair; boot filesystems still require capacity monitoring|
|Durable account directories|Mirrored durable storage mounted into each declared account path|Only irreplaceable data belongs here; synchronized redundancy is not an off-node backup|
|Cooperative account homes|Shared single-copy filesystem with declared account budgets and administrator-controlled snapshots|Efficient capacity sharing, not containment against an account able to escape a quota through filesystem features|
|Accounts running foreign code or uncontrolled filesystem churn|Separate physically bounded filesystem allocations|A hard device boundary does not depend on cooperation with shared-pool subvolume and snapshot rules|
|Large regenerable working sets|Single-copy working filesystems|Failure costs recomputation, not the only copy of evidence or application state|
|Literal account temporary data|A bounded disk-backed quota pool, separate from homes|A direct allocation can replace a fixed-size image only after its mount, quota and namespace failure cases are rehearsed|

Size from measured contents, growth, filesystem metadata, update staging and copy expansion. Do not copy a demonstrated temporary-pool size or a planned disk split into a universal requirement. A shared filesystem's account budget, a project quota, aggregate free space and a physically separate allocation answer different questions. Verify block and inode limits separately and retain space for administrative maintenance and rollback.

For cooperative Btrfs homes, the proposed policy reserves subvolume and snapshot administration to root, audits the actual tree and accounts for retained snapshots. A quota group on a home is not a hard boundary if the account can create uncharged child subvolumes or snapshots. Snapshot reserve and an audit interval do not stop a fast writer. Use a separate bounded filesystem where cooperation cannot be assumed; do not describe an untested quota combination as equivalent containment.

Classify container storage as a whole before moving it. Some stores mix rebuildable image layers, volume data, metadata and identity-bearing state. Preserve required same-filesystem relationships, hard links and ownership mappings. A plan that moves only apparent volume files must first demonstrate application recovery; moving an entire store into durable storage also needs an explicit account of its reproducible contents and capacity cost.

## Proposed allocation record and entry checks · `sec:persistentstorage:admission`

The allocation record represents the registry’s authoritative selections as defined by (`def:server:allocation-record`); its required mount fields are fixed by (`inv:server:recorded-storage-admission`). The encoding and enforcement implementation remain proposed. It also names the entry paths and system units whose operation depends on those surfaces. A UUID alone does not distinguish two subvolumes of one filesystem, and a directory's ownership does not prove which device is below it. The implementation and serialization belong with the bootstrap/admission tools owner; this proposal creates no competing parser or schema.

**Procedure (Publish and audit allocation records)** · `alg:persistentstorage:allocation-record-publication`

Proposed procedure, not implemented acceptance: management selects the authoritative registry inputs and identifies the affected accounts before changing their storage selections or allocation records. Hold affected new admissions during the change, install the record from those inputs, read back the installed ownership, account identity and complete mount selections, and compare them with the selected registry inputs. Reconcile the mounted state and exercise the node-local admission checks before reopening admission; the node checks its installed record and mounts without requiring the host-held registry. An interrupted or failed publication remains incomplete until management has repeated the readback and resolved the discrepancy.

At audit, obtain both the authoritative registry selections and the installed allocation record and compare the account and complete mount selections. A discrepancy fails the audit, identifies the affected accounts and calls for holding their new admissions while authorized management reconciles the state. Do not repair disagreement by promoting observed node state into registry authority. Retain the compared input identities and result; this verifies agreement at publication or audit, not continuous agreement between them.

Management can change the host-held selections without completing publication, while the old record and old mounts still agree. Local admission can then succeed until management or audit detects the stale record. The same holds for a record changed on the node outside publication. Coverage has a matching interval: an account newly given a declared durable directory is denied on the node before its record is installed only if the node's check treats it as subject without a record; a check that covers only accounts with an installed record admits it unchecked, a nonconformance that only publication or audit finds. The proposed change procedure addresses coordinated updates; audit detects bypassed or failed updates later. It does not promise immediate detection or revocation of an unseen host-side change. Closing that interval absolutely would require another propagation or freshness mechanism and an additional property; this proposal introduces neither.

Every account with a declared durable directory is covered by (`inv:server:storage-admission-coverage`); its denial and entry-path obligations are adopted in (`inv:server:recorded-storage-admission`). The proposed enforcement mechanism covers SSH's PAM path, lingering user-manager startup and system units acting as or for that account, including root-run timers that write account data. A session check alone misses autostart, and a unit's ``User=`` field alone misses privileged writers. Inventory both. Derive mount ordering and requirements from the same declared allocation, then verify mounted identity at the point of admission: ordering alone does not establish identity.

Exclusion from the compute-account class grants no blanket exemption from admission: an administering account deliberately given a durable directory declared under (`rule:server:persistent-node-storage-classes`) is covered by (`inv:server:storage-admission-coverage`). Explicit recovery administration remains exempt under (`inv:server:recorded-storage-admission`); a storage-admission account (`def:server:storage-admission-account`) does not gain that exemption merely by using a different entry path. Validate the inventory against actual enabled and installed units and test fresh entry after changes. Persistent SELinux labels and helper execution contexts are part of the implementation, including service-manager invocation, not only an interactive administrative test.

This is admission, not continuous revocation. A mount lost after admission can leave open handles and running work alive; denying a new login does not terminate them. Recovery procedure must identify and stop or reconcile existing writers before replacing the filesystem. The proposal does not claim that polling mount state revokes access or that a successful startup check protects arbitrary subsequent remounts.

## Mount anchors and recovery boot · `sec:persistentstorage:mount-anchors`

Prepare root-controlled anchors for top-level mounts and account mountpoints. Ordinary accounts must not be able to rename or substitute an unmounted anchor through write access to its parent. Restrictive leaf permissions alone do not prevent that substitution. The proposed implementation uses protected, where appropriate immutable, underlying directories and no-follow validation of the anchor chain, and checks their actual behaviour with the selected filesystem and mount mechanism. It must not clear protection or recreate a missing directory as a successful account-entry fallback.

Treat the underlying unmounted directory and the mounted filesystem root as different objects. A writable mounted root does not authorize writes to the hidden placeholder. Reboot and failure tests must prove that a missing mount leaves the account denied without leaving a writable fallback on recovery-core or working storage.

Working-device mounts should be wanted by the normal boot target rather than making recovery boot depend on every working disk. Account services still require their own selected mounts and identity checks. Rehearse this ordering explicitly: a node reaching a recovery console while denying affected accounts is a different result from one stuck waiting for missing working storage. Retain the independently verified rescue route throughout surgery (`proto:coreos:rescue`).

## Proposed failure rehearsal · `sec:persistentstorage:failure-rehearsal`

Run the cases on disposable, bounded, disk-backed rehearsal storage with recovery access retained. They are proposed conformance evidence for (`inv:server:recorded-storage-admission`) and acceptance conditions for the wider layout and migration implementation, not recorded passes. Use actual login, manager and system-unit contexts; an administrative shell simulating an account is not a substitute for its PAM or manager lifecycle.

|Case|Required observation before claiming acceptance|
|----|-----------------------------------------------|
|Correct record and mounted surfaces|Fresh SSH, lingering manager and declared system units start; writes land on the declared filesystems|
|Missing record or required mount|Every affected ordinary entry path is denied; no fallback directory receives writes|
|Coverage inventory omits an account with a declared durable directory|The coverage check fails; absence from the enforcement roster does not exempt the account.|
|Record publication is interrupted, readback differs, or an audit finds registry/record disagreement|Publication or audit reports failure and identifies affected accounts; their new admissions remain held, or are placed on hold when the discrepancy is discovered, until authorized reconciliation and readback succeed. Node-local admission is not credited with detecting a registry change it cannot observe.|
|Wrong filesystem, type, subvolume or bind source|A plausible pathname and ownership do not bypass identity rejection|
|Symlink, renamed anchor or substituted parent|The check rejects substitution without following an account-controlled path or repairing it into admission|
|Working device absent at boot|Recovery core and independent administrative access remain usable; affected account sessions and autostart stay denied|
|Root-run writer or newly enabled unit|Inventory detects the entry path and its storage dependency; account data cannot be written through an unguarded timer|
|Full block quota and full inode quota|Bounded fixture writes fail in the expected account/pool; recovery operations still have their declared capacity|
|Cooperative subvolume/snapshot policy violated|The audit detects divergence; the result does not claim that an audit is a hard containment boundary|
|Mount removed after entry|The record states which existing work and handles survive; recovery reconciles them before replacement without claiming automatic revocation|
|Manager reload, restart and reboot|Identity, labels, unit dependencies, quota assignments and namespace views remain correct|
|Interrupted setup and second application|Replay converges without duplicate allocations, permission broadening or loss of durable data|
|Mirror member loss and resynchronization|Recovery and data checks identify the degraded interval and verify synchronization before redundancy is claimed again|
|Whole-node loss|Off-node copies and independently held recovery inputs restore selected durable data without trusting the failed node as bootstrap authority|

Keep evidence for each case, including expected outcome, actual context, status, wall and the exact configuration identity. Missing cases remain open. A small image trial can establish a mechanism's behaviour but not capacity, update staging, copy duration or recovery access on the intended real-size layout.

## Proposed migration sequence · `sec:persistentstorage:migration`

1. Inventory source filesystems, mount roots, account and subordinate identities, enabled writers and durable directories. Classify data with the account's owning loop or, for an account without one, the owning authority the registry records for it; only explicitly authorized replaceable output is eligible for cleanup. Measure source contents and destination requirements, including reflink expansion, metadata and retained snapshots. Resolve any target too small for the classified data before disruption.
2. Verify independent rescue and a bounded rollback route. Retain the source storage intact until the destination has passed its full comparison and boot acceptance. An old disk that will be erased is not the independent off-node copy required by the loss policy.
3. Announce and stop affected sessions, managers, containers, system-unit writers and update staging. Prove that the source has no remaining writer and has a clean filesystem/log state before mounting it read-only for the copy. A nominally read-only mount that needs log replay is not evidence that the source remained unchanged; resolve that condition before the comparison basis is fixed.
4. Create only the selected destination filesystems and protected anchors. Restore numeric ownership, subordinate-id mappings, modes, ACLs, extended attributes, sparse extents and hard links with a copy method verified for those properties. Reflinks may become full copies across filesystem boundaries; budget that cost rather than treating logical size as required physical capacity.
5. Compare complete trees, including unexpected destination entries and metadata, not just copied-file counts. Retain checksums and a no-change comparison after the copy. After interruption or a resumed copy, repeat the complete final comparison against the same quiescent source; partial prior success is not a final verdict.
6. Publish and read back the allocation records through (`alg:persistentstorage:allocation-record-publication`), install unit dependencies, persist labels and quota assignments, and exercise the admission failure matrix before normal entry. Validate the real account inventory rather than copying an earlier manifest's roster. Keep the source and recovery route while testing a destination boot and the next update's staging capacity.
7. Reopen accounts only with the declared mounts, accepted application checks and synchronized mirrors. Enabled user services and transient work have different restart semantics; record what returned and what must be explicitly resumed. Report bootstrap reconstruction separately from carried or restored durable data (`verif:coreos:durable-restore`).
8. Retire the old source only after the comparison, boot, recovery and data-restore conditions are met and the owning authority grants the destructive action. Retain acceptance evidence and the off-node copy. A failed gate returns to the preserved source or the independent recovery route; it does not justify deleting unclassified data to force convergence.

## Adoption boundary · `sec:persistentstorage:adoption`

The admission boundary and its required coverage are settled by (`inv:server:recorded-storage-admission`) and (`inv:server:storage-admission-coverage`). Before adopting this implementation and physical layout, implement enforcement under the existing bootstrap/tool owners and run the complete failure and migration acceptance conditions. Record deviations and incomplete coverage as such. Adoption of the invariant does not adopt the proposed physical layout or migration, or demonstrate that planned mount ordering, quota policy or custody already stands. Its purpose is to make the remaining engineering and evidence concrete without publishing any instance's allocations or operating history.
