# Persistent node storage and admission · `proposal:persistentstorage:persistent-node-storage`

Reading order and parent: (`guide:docnav:proposals`).

Status: proposed implementation and failure tests. The [setup guide](../root-full-server-setup.md) covers storage obligations (`sec:rootserver:storage-layout`). The proposal supplies no installer, record format or deployment evidence.

## Purpose and limits · `sec:persistentstorage:purpose`

Keep recovery usable when working storage fails. Deny a writer the chance to use an empty directory under a missing mount. Keep capacities, identities and physical layout in the private registry. Secret custody, snapshot reset, software identity and network policy remain separate decisions.

## Proposed layout · `sec:persistentstorage:layout`

Follow (`rule:server:persistent-node-storage-classes`), (`req:server:durable-data-in-declared-directory`) and (`rule:server:host-is-restore-source`). Size mirrored boot for retained and staged deployments. Keep bulk output on working filesystems. Leave maintenance and rollback room after metadata, growth and copy expansion. Rehearse mount, quota and namespace failures before replacing an image-backed temporary pool with a direct allocation.

For cooperative Btrfs homes, reserve snapshot and subvolume administration to root. Audit actual trees and budget for retained snapshots. A writer can escape home quotas through uncharged children or consume the reserve between audits. For foreign code or uncontrolled churn choose physically bounded filesystems. Bound every writable allocation separately. Check inode and block limits independently. A quota promises no free space.

A container store may mix layers, identities and volumes. Preserve ownership mappings, hard links and same-filesystem relationships. Demonstrate application recovery before splitting the store. Account for the capacity and classification of reproducible layers before proposing to carry it whole.

## Proposed allocation record and entry checks · `sec:persistentstorage:admission`

Authorized management installs a root-owned allocation record from host selections (`def:server:allocation-record`). Keep serialization and enforcement with the bootstrap and admission tools owner. Include dependent units and entry paths. Check the actual path, filesystem identity, type and source root at entry. Two subvolumes can share a UUID. Mount ordering alone proves no identity.

Determine coverage from provisioning, actual use and durable declarations before enabling work or changing a role. Never infer it from existing records. An omitted record must deny entry. Include non-login stores and administrators with declared durable directories. Only explicit recovery administration is exempt (`def:server:recovery-administration`).

Check SSH through PAM, lingering user managers and system units acting as or for the account. Inspect enabled and installed units for privileged writers such as root timers. Checking only `User=` misses them. Derive mount dependencies from the allocation. Exercise helper execution contexts and persistent SELinux labels under the actual manager.

An entry check cannot revoke open handles. Stop or reconcile existing writers before replacing a mount.

**Procedure (Publish and audit allocation records)** · `alg:persistentstorage:allocation-record-publication`

Hold affected admissions before changing selections. Install the record from the selected registry revision. Read back ownership, account and all mount fields. Compare with the authoritative selections. Reconcile mounts and test fresh entry before reopening. After interruption repeat the read-back and resolve discrepancies first.

A local check can accept matching but stale records and mounts. Audit installed records against the host registry to catch missed publication or local changes. Hold affected admissions on disagreement until management reconciles them. Never resolve a disagreement by copying node state into the registry. Retain the compared identities and result. This detects drift at publication or audit only.

## Mount anchors and recovery boot · `sec:persistentstorage:mount-anchors`

Protect top-level and account mount anchors under root control. Test parent substitution and rename because restrictive leaf permissions alone cannot stop either. Validate the chain without following symbolic links. Use immutable placeholders where supported. Never recreate an anchor or relax protection to admit a writer. Test the hidden directory independently of the mounted root.

Let normal boot want working mounts without requiring them for recovery. Require the selected mounts for account services. Rehearse missing working devices with independent rescue available (`proto:coreos:rescue`).

## Proposed failure rehearsal · `sec:persistentstorage:failure-rehearsal`

Run the cases on disposable, bounded, disk-backed rehearsal storage with recovery access retained. They are proposed conformance evidence for (`inv:server:recorded-storage-admission`) and (`inv:server:storage-admission-coverage`) and acceptance conditions for the wider layout and migration implementation, not recorded passes. Use actual login, manager and system-unit contexts; an administrative shell simulating an account is not a substitute for its PAM or manager lifecycle.

|Case|Required observation before claiming acceptance|
|----|-----------------------------------------------|
|Correct record and mounted surfaces|Fresh SSH, lingering manager and declared system units start; writes land on the declared filesystems|
|Missing record or required mount|Every affected ordinary entry path is denied; no fallback directory receives writes|
|Record inventory omits an account with a declared durable directory|The node still treats the account as subject and denies fresh SSH admission, user-manager startup and system-unit startup as or for it when its record is absent. Omission from the record inventory cannot bypass admission.|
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

Use [Moving an occupied node](../moving-an-occupied-node.md) (`guide:nodemove:moving-an-occupied-node`) for either destination order. During the hold publish and read back the records (`alg:persistentstorage:allocation-record-publication`). Check anchors, labels, quotas and unit dependencies against the live inventory. Verify update staging capacity. Before normal entry, confirm that the failure matrix passed on disposable guest storage. Record which enabled services restarted and which transient work needs resumption. An old disk awaiting erasure cannot serve as the independent backup (`verif:coreos:durable-restore`).

## Adoption boundary · `sec:persistentstorage:adoption`

Coverage and admission are adopted (`inv:server:storage-admission-coverage`), (`inv:server:recorded-storage-admission`). Adoption of this layout still requires enforcement by the existing owners, the complete failure and migration tests, and a record of deviations and missing evidence.
