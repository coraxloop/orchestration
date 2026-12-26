# Moving an occupied node · `guide:nodemove:moving-an-occupied-node`

Reading order and parent: (`guide:docnav:documentation`).

**A second machine** is safest because it boots independently. Keep the old system intact and closed to writers after the final copy. Retire it only after reopening and checking the destination.

**A spare drive in the same machine** also lets you retain the source through reopening. The drives share firmware and boot selection. An array name collision can send the old loader to the new system.

**With only the two members of a mirror**, you may have to split it. Install on one drive while the other holds the only old copy. The new system must prove it can start before you erase that copy to rebuild the mirror. Once erasure starts, repair forward. If you cannot accept this exposure, arrange another destination.

This guide provides no evidence of a successful split on a real machine.

If a step goes quiet, use the [recovery card](README.md#if-a-step-goes-quiet--secdocnavremote-node) (`sec:docnav:remote-node`). Write the commands in a private runbook because drive selection and reset behaviour depend on the machine.

## Decide what survives · `sec:nodemove:inventory`

Start from the current host registry (`rule:server:host-is-restore-source`). Compare it with the running node. Keep intended changes separate from observations so a local repair cannot silently become the next installation’s policy.

Make one inventory supply the installation definition, the copy instructions and the list of exclusions. Trace every account to its holder, including stores with no login. Record numeric owners, subordinate ID ranges, mounted source roots and every process that can write for each account. Include privileged timers and container autostart.

For each path, name its destination or explain how it will be rebuilt or why it may be lost. Classify data under (`req:server:durable-data-in-declared-directory`). Ask which paths must stay on one filesystem. A split can break hard links or an application’s atomic rename. A copy that shares extents on one filesystem can fail across filesystems or consume its full size. Treat a container store with mixed layers and state as a recovery problem for its holder. Agree how the holder will verify it before separating any part.

Give each holder two lists. One names what will disappear even if the move succeeds. The other names what would disappear if the node never returned. The holder keeps an independent copy of anything they cannot lose (`rule:server:persistent-node-storage-classes`). Test restoration on separate storage. Another copy on the same node shares its fate.

If a holder is silent, carry the data or preserve it independently through an authorized route. If neither is possible, stop for the recorded authority’s decision. Silence grants no deletion rights. Agreement to downtime cannot replace a request to delete durable data. Where permanent removal belongs to a person, prepare separate check and apply modes for that person to run in order (`rule:dispatch:host-removal-authority`), (`req:dispatch:owner-commands`).

## Write the route and the way out together · `sec:nodemove:route`

Number every action, including file transfers, outside logins and approvals. The new system has none of the route’s files until someone transfers them. Derive the recovery table from the same rows.

|Write in each row|What the operator needs|
|-----------------|-----------------------|
|Before|Name the system, inputs, blocked activities and live checks. Say where the command runs and under which identity.|
|Action|Give one command or human action. State what it can change even if interrupted.|
|Proof|Give the expected reading and how to obtain it. State the resulting system and what earlier evidence expires.|
|Time|Give expected silence, each active deadline and the last safe time to extend a timer or stop.|
|Recovery|For each possible system give the safe next row, how to stop and how to prove recovery. State what a hard reset would do.|

Agree on a loss plan in case the node never answers. Name who decides when no recovery entry fits.

Run long work in named units that survive disconnection. Keep the operator’s machine awake. Save start times and unit names off-node. Read back the effect before writing a completion marker unique to this attempt. Prove a restart or kernel load at the next login.

Look up the last proved row and observed state, including partial writes. Identify the running root and arrays because both systems may share a name and host key. Distinguish starts by boot ID. Repeat only as the table permits (`rule:server:read-back-before-repeat`).

Pause when recovery options change or someone else must act (`rule:server:next-recovery-route`). Have an independent reader check each change and supply expected values. The operator compares and signs the live readings. Those who bear a loss accept it. Save evidence off-node. Stop on disagreement. Replace stale approvals after a reset or changed input.

## Test before setting a date · `sec:nodemove:rehearse`

Walk the route on scaled guests with representative accounts in the intended execution contexts. Check substitutes against real tool output, including device identifiers and the text the journal adds before each message. Test both acceptance and refusal.

Exercise the [admission failure cases](proposals/persistent-node-storage.md) (`sec:persistentstorage:failure-rehearsal`) only on disposable guest storage. Interrupt each stage. Follow the recovery table through restored service. Recover an interrupted loader write with the rescue image and saved boot data. Disconnect during synchronization and find the running job again.

Try the installation definition on full-size sparse drives with the intended geometry. Record any trial-only secret substitution. Verify agreement outside that field. Seal the reviewed deployment by recording its digest alongside the signed image, inventory and route identities. Verify digests and executable modes after each transfer. Withdraw superseded files and seals. Review changes and repeat affected trials.

Date the evidence. Separate guest results, board observations, code reading and open questions.

**Prove rescue before setting the date.** Test the machine whose boot will change. Testing a second machine need not interrupt the source.

Rescue and watchdog trials can hard-reset an occupied node. Announce both tests while the mirror is whole. Close ordinary entry across restarts. Stop all writers. Record and remove any staged deployment. Verify its absence. Sync the disks before each reset.

Prove rescue activation, hardware reset and any provider console path (`pre:coreos:out-of-band`). If rescue is unavailable, stop. Wait for the mirror to synchronize between tests.

**When both systems live in one machine**, on a spare drive or a split mirror, plan to load the new kernel directly from the running old system. This bypasses firmware so a watchdog reset can still return to the old drive. Test the watchdog on the intact board. Identify every timer because another can reset the machine early. Verify firmware choice on restart and watchdog reset. Prove that expiry resets the board, the timer survives a kernel load and disarming lasts past expiry. Record the tested kernel and timeout. Other combinations remain unproved. After the trials, verify synchronization and restore normal service.

Before each load, identify where a reset will land. Set the hardware timeout and read back the remaining time. Keep a driver that stops the timer on initialization out of the incoming kernel until the recovery checks pass. Verify its absence at first login. Disarm only after confirming the expected system within the deadline. If that fails, let the planned reset act. A software restart timer can protect a login change only while the system can still restart itself.

**Measure the selected copy on the live source.** Use the actual filters. Count hard links once within a transfer that preserves them and again across transfers. Allow for lost extent sharing, sparse files, metadata and file counts. Check peak demand against formatted space including updates. On a split, data destined for the old drive waits on the new one until the join.

Explain each limit. Is it a share of the pool or a ceiling against a runaway writer? A project may charge a shared extent in full to every file that references it. In that case the charge cannot tell you the physical share. Check account limits and pool capacity separately. Allow room for growth through the notice period. Resolve every overrun, narrow margin and unlisted exclusion before setting a date.

For a split, plan one deliberate return to the old system on the real machine. Taking the way back proves it works. Starting the old system writes to the source, so allow time to repeat every comparison. Omit the live return only by prior decision after proving it on the guest. Rehearse the final route with erasure checks that enforce that choice.

Estimate the staffed window from measured transfer rates, comparisons, synchronization and recovery time. Set the latest safe start for erasure. Avoid scheduled and overdue maintenance. Send holders the date, losses, single-copy periods, stop time and reopening range in time to act. Measure again the day before and at the window, before anyone stops work.

Call off the window if any tree exceeds its limit. Near a limit, proceed only if the space left exceeds the growth since the previous day. Never raise a limit by hand at the window because it belongs to the sealed definition.

## Close entry and prove the copy · `sec:nodemove:copy`

Record how to restore services and access. Block updates and ordinary entry on the old system. Make these holds survive restart so writers cannot return after a reset. Keep recovery access open. Hold the mirror’s periodic check by its recorded unit name because it can occupy both drives for hours. Save the list of staged deployments. A staged release can start at the next boot even with updates blocked. Remove pending deployments. Verify none remains. Stop sessions, managers, containers and service writers. Check private mount namespaces for mounts left after unmounting.

Before destructive work, verify stable device paths, serials, geometry, array membership and live mounts. Kernel drive names can change across starts. On a running mirror check member agreement, health and synchronization. Investigate unexpected changes in event counts. A clean transition can lower a counter, so yesterday’s value is no floor.

Prepare the [installation](root-full-server-setup.md) with the same persistent holds and ordinary entry closed. Use the setup guide from Recovery onward. Before first start, place the retained host keys or independently record the new fingerprints. When both systems occupy one machine, verify distinct boot array names. Preserve firmware selection until the signed switch.

For an independent destination, install without touching the old drive. On a spare drive, use the rehearsed kernel load to avoid switching firmware selection early.

For a split, sign before breaking the mirror. Tell holders when the single-copy interval starts. Keep the old system on the firmware-selected drive for automatic fallback. Install on the isolated member. Load its kernel from the old system under the tested watchdog.

Verify the host key on a fresh recovery login. Check each destination mount’s filesystem, type and source root. Before copying, verify that no reset or restart timer is armed.

Prove the source has no writers. Protect the underlying array against writes. Check for a clean filesystem log after orderly shutdown. If replay is necessary, perform it on a disposable overlay, never on the only copy. Use the consistent view as the read-only source. Stop if consistency is uncertain. Record its event counts.

Copy each selection to its checked destination. Exclude nested mount destinations from the parent transfer so data cannot land underneath a mount. Preserve numeric ownership, modes, ACLs, extended attributes, sparse files and required hard links. Check security labels against destination policy without stripping deliberate custom labels.

Compare every tree against the protected source. Read contents from storage again without relying on cached pages. Check metadata and unexpected entries with the same exclusions. Keep a receipt per tree. After interruption check partial files by content and repeat the full comparison. Size and time alone can match a partial file.

Once every receipt is present, compare metadata across all destinations again to catch later changes and removals. Sign one acceptance naming the receipts, loss list and source event counts. Any subsequent start of the old system voids it.

## Change boot and release the old drive · `sec:nodemove:boot`

**On a second machine**, prove normal firmware startup and recovery access while the source stays closed. Go to reopening.

**When both systems occupy one machine**, follow the boot checks below for both a spare drive and a split mirror. Only the split requires erasure before reopening.

Before changing boot selection, require exact agreement between protected source counters and signed acceptance. A difference invalidates the comparisons. Save loader bytes, partition layout and array identities off-node. Verify the saved bytes against the drive.

Confirm the rescue contact is reachable now. Keep both operator and rescue contact available through the write and first firmware start.

Sign before switching boot selection, including any array rename. A loader that follows the boot array’s name can switch to the new system before any code changes. A reset now may start the new system. Restoring bytes alone can still select the wrong root. Follow the tested order for restoring names and code.

Before writing the loader, verify that no reset or restart timer is armed. A reset during an in-place write can leave neither system bootable. Use the rehearsed rescue procedure if that happens.

Read back the installed code and boot entry. Verify the first-boot marker is gone so setup cannot run again over copied data. Verify no replacement kernel remains loaded so the restart goes through firmware. Sign for the attended restart. Verify a fresh login on the expected root.

With a spare drive, keep the old drive intact and go to reopening.

**For a split**, make the planned return while the old data is intact. Record the old root and boot ID. Come forward again and verify the new root and boot ID. After any return, protect the source anew. Repeat every comparison and sign fresh acceptance. If the route requires a live return, refuse erasure without its record and renewed acceptance.

**Before erasure**, verify that no reset or restart timer is armed. Match protected source counters exactly to the current signed acceptance. Verify losses, target identity, absent source mounts and remaining staffed time. Stop on any mismatch. Sign for loss of the old system. Persist the point of no return before the first destructive write. After that mark, repair forward only.

Preserve the boot code during repartitioning. Read the partition verifier’s diagnostics before joining the drive because a successful exit can accompany a damaged table. Wait for every mirror to finish synchronization. Verify any staged copies at their final destinations.

Never start each member alone in turn as an acceptance test. Each start can create a different history. Treat a single-drive start as recovery. Identify the authoritative running copy before bringing the returning member into sync from it.

## Reopen and account for the result · `sec:nodemove:reopen`

Remove test arguments and timer settings. Make an attended restart so the final boot arguments take effect. Prove a fresh recovery login on that configuration. Check the running root and every array member again. Compare installed allocation records with the registry and mounts. Verify coverage and admission (`inv:server:storage-admission-coverage`), (`inv:server:recorded-storage-admission`). Check labels, quotas and services. Confirm a held account is refused while recovery administration still enters.

Sign before opening because a return could lose new writes. Keep a recovery session open. Arm a timed undo. Open entry. Test fresh outside logins. Cancel the undo only after success. After a reset check whether entry stayed open without its undo. Restore persistent holds before retrying an incomplete opening.

Restore the mirror’s periodic check to its recorded state. Report the actual opening and outstanding holds. Ask holders to verify carried files and start their own stateful services. If the old source survived, retire it only after acceptance and authorized removal. Record actual timings, failed checks, repairs, losses and untested cases in the private runbook. Update the registry from verified results.
