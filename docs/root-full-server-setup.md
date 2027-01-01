# Root-full server setup · `guide:rootserver:root-full-server-setup`

Reading order and parent: (`guide:docnav:documentation`).

Start here for a fresh machine. For existing work use [Moving an occupied node](moving-an-occupied-node.md). Fill in the [recovery card](README.md#if-a-step-goes-quiet--secdocnavremote-node) before the first reboot. Plan storage, identity and access together before writing the image. Resolve uppercase placeholders from the private registry. Keep endpoint coordinates out of public documents.

## What a root-full server is · `sec:rootserver:what-a-root-full-server-is`

Accept a persistent root-full server only if the owner controls installation, firmware, boot, local console, root rescue and storage. A rented ephemeral pod lacks this custody. Keep provider and owner secrets off pods. Even with root custody, the server remains an execution domain. Rebuild from reviewed workstation inputs. Quarantine and review everything returned before any use on the trusted host, including commands and logs. A backup may rest there unopened and go back unopened to its account under (`rule:server:host-is-restore-source`) ([server execution and trust](spec/server.md)).

## Recovery · `sec:rootserver:recovery`

Create a private registry row before installation. Record the owner, root-full classification, aliases, current capability and restriction audit, account classes, uids and key references. Add selections for storage, temporary directories, tools, targets, hubs, wrappers, routes, grants and services. Keep endpoints private until access is configured. Record bootstrap identity, rollback pin and replacement procedure. Reference secrets without embedding them.

Prove provider rescue independently before relying on a reboot (`proto:coreos:rescue`). Verify the rescue host key separately. Renew one-boot activation for each rescue boot. If SSH fails, try the confined administrator at the console. If elevation fails, use rescue to inspect the installed system or a bounded replica. Restore reviewed configuration explicitly because switching deployments preserves `/etc` and `/var`. Keep a known-good deployment pinned through the observation window.

Record which disks, drivers and tools rescue needs to find the root and assemble each array. On disposable storage, test recovery access with either mirror member missing and with working storage absent (`sec:persistentstorage:failure-rehearsal`). On the machine itself, never start each member alone in turn. Each start can create a different history. Linux md RAID1 can start degraded automatically. A two-device btrfs RAID1 normally needs an explicit degraded mount. Check the chosen kernels and boot policy before relying on either behaviour. On an occupied machine follow [Moving an occupied node](moving-an-occupied-node.md) before changing boot selection.

For every rebuild of an occupied system and before repeated setup compare the affected installed and running state with the planned result (`req:server:compare-before-replacing-a-running-system`). Resolve differences before overwriting them. After a failure use surviving evidence and record what you cannot check, even when all homes are intact. Verify access, service responsibilities and recovery before relying on them. Keep affected accounts closed if required data or evidence is missing.

For a change of storage, or a reinstallation that keeps the homes, on the same node or a machine taking over every account that continues, use the eligibility check in [Moving an occupied node](moving-an-occupied-node.md) (`sec:nodemove:inventory`). If you have already made that check, use its recorded result. Carry eligible homes as that guide directs. Apply the exclusion below only to ineligible homes. For a replacement that receives no working homes, repeat this guide on an empty machine. Record the recovery destination, account assignments, owning authorities and root custody in the trusted host’s registry. Check transfer and write authority under (`rule:server:host-is-restore-source`). Exclude working files wherever the restore rule bars them, including on another machine under different or unknown root custody or after suspected unauthorized control, even if the drives are readable. Keep each excluded home unopened under its existing protection, keep its account closed and do not give up the source until the owning loop or recorded owning authority decides (`req:server:compare-before-replacing-a-running-system`). The change of custody alone requires no agreement for direct durable recovery. Recover eligible declared durable data from surviving storage or the independently held copy. Verify the selected restore in isolation (`verif:coreos:durable-restore`). Rebuild hub inputs from reviewed host objects and keep node-only references as server data. Leave other unique material out of recovery unless authorized quarantine and review succeed. Carry out bootstrap by account from trusted host inputs (`proto:server:ephemeral-bootstrap`) and verify its results after copying. Report bootstrap results and holds by account, durable recovery or loss and service readiness separately.

## Storage layout and retention · `sec:rootserver:storage-layout`

Classify data before sizing disks (`rule:server:persistent-node-storage-classes`). Record each mountpoint, filesystem identity, source root, owner, capacity, inode headroom and recovery role.

```text
mirrored recovery core -> installed system and recovery administration
mirrored durable pool -> each compute account's declared durable directory
working pool (may be single-copy) -> remaining home, caches, targets and temporary data
off-node copy -> data whose loss with the whole node is unacceptable
```

Before committing space, record the source of each decision below. Stop if an applicable input is missing.

1. Draw the recovery and durable mirrors first. Reserve compatible free extents on both drives for additions, adjacent where a partition must grow in place. Weigh unused space against the cost of moving data offline.
2. Allow for retained deployments, staging and rollback together. Check formatted capacity and inode counts at peak demand, including temporary copies. Size working pools last. XFS has no general in-place shrink operation. Verify growth and shrink support on your versions.
3. Plan accounting before creating storage (`rule:server:filesystem-quota-accounting`). Identify each individually registered filesystem in the registry by its own identifier, not by a device number or mount path, because either can come to name another filesystem. A memory filesystem has no lasting identifier: record its type, its mount path and what mounts it. Record paths and source roots separately. Record the accounting method, charge units, activation point, checks and selected limits where applicable. Check image and filesystem build options, kernel arguments, configuration files and mount options, including any supported remount, on the versions chosen. A costly setting still counts if it is open to the installation. No source modification is required.
4. Whenever capacity changes, recalculate total exposure at declared limits, expected growth and warning thresholds. Explain any oversubscription and exercise the warnings before use.

**Accounting for every filesystem.** Decide first who can write. The system means everything on the node that is not a compute account. If one compute account or the system has a filesystem to itself, assign it in the registry and read its own usage; boot and firmware filesystems are the usual case. A filesystem assigned to the system is shared if any compute account can write even one directory on it, such as ``/var/tmp``, or one regular file. Use quota accounting there or record a justified exception. At setup, when first recording the assignment and after any change that could grant a compute account write access, search each filesystem assigned to the system for directories and regular files writable by any compute account. With its registry entry keep as evidence the date, search method and result, and the system version, mount options, compute accounts and groups the search covered. Where the installation can enable quota accounting, switch it on at creation even for exclusive storage, because sharing it later can need an outage or a move. For an exception record the identity, ground, use and bound. For example, if several compute accounts can write to a runtime filesystem mounted at startup with fixed options, verify that no setting open to the installation can enable quotas before recording that ground and the mount size as the bound. For storage never mounted in service record the filesystem identifier, purpose, authorized maintenance writers and occasions, and accounting method and charge units or justified exception and bound. Reassess before bringing it into service. When you install the generic rules that first carry this rule, record the entries for every compute node already in your registry. Recording them does not trigger the accounting check; a new node's first setup still does. If a filesystem already in service needs a transition exception at adoption or loses its ground for an exception after an update, record when it entered service and the change it waits for. Verify the ground and bound at every required check. Convert at the first opportunity specified by the rule. A memory filesystem is remade at every start. Where a kernel argument or mount option is enough, the next restart scheduled by the operator is a planned outage that allows the change. A disabled feature alone establishes no ground for an exception.

Enter the kernel's own interfaces as one excepted kind where their types have no quota facility. Some can hold data, such as message queues or pinned objects. Verify on the selected versions which do and record the limit the kernel sets. For a type that stores nothing, record that as its bound. Memory filesystems in sessions and containers can account by their own usage when each is assigned to the account it serves and no other compute account can write there; where the account chooses their size, verify that its memory ceiling bounds all instances serving that account. A login manager may offer a size setting without a quota switch. Check both. Map bind mounts and container layers to their backing storage. Several mounts of one filesystem share its entry; an overlay charges the filesystem that holds its writable layer. Check who can write there, including update services in private namespaces. A read-only view proves nothing about those writers. Verify accounting or a valid exception before enabling writes.

On ext4 check creation features and active quota types. Where activation needs a mounted filesystem, verify it on the first writable mount before use. On XFS check active project accounting, assignments and inheritance if using projects. On Btrfs check quota groups, child subvolumes and snapshots against consistent usage after any rescan. Allow for metadata and for the cost of accounting during writes and snapshot operations. Check the selected kernel and recovery tools before committing to a layout. Review the storage proposal below for ways writes can escape quotas.

The accounting check reads the registry entry and the mount without walking the filesystem. For storage serving one compute account, match the mount root's owner and mode to the assignment and verify on the versions chosen that these permissions, or those of a directory above the mount, keep every other compute account from entering. A root that others can enter proves nothing about the directories below it: close it to them, use quota accounting or record a justified exception. For kinds in private namespaces, a namespace that other compute accounts cannot enter shows the same. For storage assigned to the system, verify that the recorded search found no such directory or regular file and that the version, mount options, accounts and groups it covered are still the current ones. Check other routes to the same filesystem, such as a bind mount of a directory below its root, and, where safe, try a write from another compute account. Read the filesystem's size and current use. To see who fills space that several accounts can write, charge by user there. For user quotas trace each charged user ID, including subordinate ranges, to its account and reconcile the charges for assigned storage. Where quota accounting applies, measure other shared space as a whole. Where writes are unsafe inspect live status and usage. Shared extents can inflate summed charges.

Reserve the durable directory for all and only irreplaceable account data (`req:server:durable-data-in-declared-directory`). Check keys, configuration and small state at the top of the home. Move unique state into the declared directory and point the programs that read it there, even if the whole home is mirrored. Classify mixed container stores before separating layers from volumes. Preserve ownership and filesystem relationships.

Size the boot filesystems for the selected retained deployments and update staging as well as the first installation. Size durable and working pools from measured contents, growth, metadata and migration overhead; quota limits are not reservations of free capacity. Because a quota can charge the full size of a shared extent to each file that references it, size the account’s limit from charged bytes, plan pool space from bytes physically written and keep the warm source and its shared copies on one filesystem. Declare each compute account's durable path, its backup selection and who can request deletion. Operations carries durable contents across reinstallation, relayout or a whole-node move and does not reset them as an incidental account repair. For each replacement plan what can be recovered under (`rule:server:host-is-restore-source`) if the old storage survives and what can be recovered if it does not. Keep any off-node copy and its recovery credentials independently reachable. A synchronized mirror handles a member failure; it is not a backup against deletion, administrative compromise or loss of the entire node.

Bring the declared durable mount into place before enabling account entry or autostart. Check the actual filesystem and source root, not merely that the pathname exists: an unmounted directory can silently accept writes on working storage. Retain recovery administration when a working device is absent. Every account with a declared durable directory is covered by (`inv:server:storage-admission-coverage`); (`inv:server:recorded-storage-admission`) states its mounted-identity and entry-path obligations. A complete enforcement mechanism across SSH, user managers and system units is not supplied or shown installed by this guide; do not claim that a session-only check covers every writer.

Use the [storage proposal](proposals/persistent-node-storage.md) for design options and missing failure evidence (`sec:persistentstorage:failure-rehearsal`). The [CoreOS example](coreos/README.md) illustrates a single disk. Reuse its applicable boot and rescue techniques. Supply independent boot paths, distinct discovery identities, degraded recovery and synchronization checks for the persistent layout. Run the persistent storage probe at the end of (`sec:rootserver:account-temporary-storage`).

## Platform baseline · `sec:rootserver:platform-baseline`

Select the latest Fedora CoreOS stable stream release for this installation (`guide:coreos:bare-metal-server-guides`). Record the release and image identity. Keep reviewed Butane, generated Ignition identity and versioned increments on the workstation. Set the Zincati window. Prepare the account and access declarations below before first boot. See [security posture](security-posture.md) and [deployment topology](spec/deployment.md).

Provide disk space for `/var`, homes, checkouts, caches and targets. Reserve memory-backed temporary storage for small bounded control files. Use private disk-backed `TMPDIR` for builds, downloads, links, tests and bulk transfers.

For a persistent mirror return to (`sec:rootserver:storage-layout`) before writing. Running the single-disk example installer on each drive in turn would erase both without building the mirror.

The installer erases the selected disk (`warn:coreos:destructive-install`). Verify its identity before writing. Follow the [boot guide](coreos/boot.md) through rehearsal, installation and the first boot (`alg:coreos:reboot-rehearsal`). Check first-boot acceptance (`verif:coreos:boot-acceptance`).

After boot check the mounts. Run the account commands once the account exists and persist its selection.

```bash
getenforce
rpm-ostree status
findmnt -T /var/home
findmnt -T /tmp
sudo -u ACCOUNT install -d -m 700 /var/home/ACCOUNT/.cache/tmp
sudo -u ACCOUNT env TMPDIR=/var/home/ACCOUNT/.cache/tmp findmnt -T /var/home/ACCOUNT/.cache/tmp
```

Before changing SELinux policy, PAM, sudoers, login configuration, or any other lock-out-class surface, identify and pin the booted deployment:

```bash
sudo ostree admin status
sudo ostree admin pin DEPLOYMENT_INDEX
sudo ostree admin status
```

For an out-of-tree module under Secure Boot, enroll the machine-owner key before building. Make its secret safe to enter at the console. Check the signature. Keep the exact set under root-owned `/var/lib/DRIVER-kmod/` labelled `modules_object_t`. Load it from a oneshot after `local-fs.target` and before any dependent graphical target. Blacklist competing drivers in kernel arguments and modprobe configuration. Refresh and test after every kernel update ([confined administration](confined-admin.md)).

**Probe.** `getenforce` prints `Enforcing`; `rpm-ostree status` identifies an immutable deployment and the intended rollback pin; `findmnt` shows that `/var/home` and each working `TMPDIR` are disk-backed; and an intentional file create as `ACCOUNT` succeeds below `/var/home/ACCOUNT` without relabeling a generic `/var` directory. For signed modules, `mokutil --sb-state`, `modinfo -F signer MODULE`, `matchpathcon /var/lib/DRIVER-kmod/MODULE_FILE`, `systemctl is-active DRIVER-kmod-load.service`, and a device-specific smoke test must all agree after reboot.

Record the actual firmware mode, Secure Boot and TPM availability and the owner’s encryption decision. BIOS boot on a capable board proves nothing about UEFI (`obs:coreos:hardware`).

Use nftables as the host firewall with an explicit input policy, established traffic, loopback, ICMP, the selected DHCP reply paths and key-only SSH admitted; firewalld is inactive. Merge any selected WireGuard listener and application rules into that reviewed ruleset. Check the persistent configuration as well as the running rules, because a reload beginning with a flush removes undeclared tables (`setup:coreos:butane-firewall`).

## The account model · `sec:rootserver:the-account-model`

Choose one administrator in the registry. Map every login including the console to `staff_u`. Only the administrator holds the approved administrative group. Use key-only SSH throughout. Keep any console password for that account alone in external owner custody. Give staff and loops separate non-administrative uids, homes, keys, caches and evidence for attribution. Lock their passwords. Confinement cannot protect data from its own account or authorized administration (`proposal:serveraccounts:root-server-account-model`).

Declare the administering and loop accounts from the registry in Ignition, with public-key placeholders filled only in the staging copy. Declare the default and explicit login mappings, the sudo transition and the reviewed container-role authorization in the same installation input. Activate them in a system-context identity unit ordered before sshd; validate sudoers and rebuild the login store before the first SSH session (`setup:coreos:first-boot-identity`). After policy utilities are available, inspect the effective mappings rather than assuming the default overrides an existing explicit entry:

```bash
sudo semanage login -l
id -Z
sudo -n id -Z
sudo visudo -cf /etc/sudoers.d/zz-admins
```

The administering login must report `staff_t`, and its sudo command must report `sysadm_t`. A loop login reports `staff_t` and has no general sudo authorization. Refuse an unconfined mapping. Retain the provider recovery route until fresh key sessions prove both identities; do not rename uid 1000 or require a literal `owner` account to satisfy a bootstrap profile from a different platform.

For each human staff or loop account, choose a unique registry uid, create the home on `/var/home`, lock the password, map the login to `staff_u`, create `.ssh` and `correspondence`, and create `git` plus `loops` for loop accounts:

```bash
sudo useradd --uid UID --user-group --create-home --home-dir /var/home/ACCOUNT --shell /bin/bash ACCOUNT
sudo passwd -l ACCOUNT
sudo chmod 700 /var/home/ACCOUNT
sudo semanage login -a -s staff_u ACCOUNT
sudo install -d -m 700 -o ACCOUNT -g ACCOUNT /var/home/ACCOUNT/.ssh
sudo install -d -m 755 -o ACCOUNT -g ACCOUNT /var/home/ACCOUNT/correspondence
sudo install -d -m 750 -o LOOP -g LOOP /var/home/LOOP/git /var/home/LOOP/loops
```

Do not run the recursive relabel below on a kept or carried home because it can reset custom labels. Use it only on a newly provisioned home before placing any saved files.

```bash
sudo restorecon -RF /var/home/ACCOUNT
```

A superloop's existence is prior authorization for the standard loop-class account on each server. The loop supplies public keys from its own custody; operations performs privileged creation and admission under (`rule:oper:owner-and-operations`) without seeking a new policy decision. GPU grants, extra identities, wheel, human onboarding, or any surface beyond the standard class still needs separate authority. Reconciliation must be idempotent: inspect the effective SELinux mapping, uid ownership, group membership, key fingerprints, modes, and home labels before changing them, and refuse a collision instead of reallocating silently.

Allocate disjoint subordinate uid/gid ranges for rootless containers and record the selected range lengths rather than assuming host and node numeric identities match. Before enabling lingering, provision the account's temporary namespace, resource controls and user-unit directories. Persist file-context selections and restore labels on ``~/.config/systemd/user``; inspect generated and transient runtime units after manager reload too (`alg:coreos:user-unit-labels`). A fresh login, not an administrative switched-user command, is the acceptance view for PAM, groups and the lingering manager.

Auxiliary identities have explicit purposes. A second account for untrusted tests gets disjoint keys, groups, home and subordinate ids; test read denial in both directions. A non-login data store has no interactive shell or worker key: grant only the needed traversal/read group or a narrowly scoped, root-owned helper, and test that the helper cannot run arbitrary commands or select arbitrary paths. These are auxiliary roles, not a second primary loop account or a way to share private caches (`sec:serveraccounts:auxiliary-identities`).

A graphical showcase is a separately selected role, not a prerequisite for this headless baseline. If that role is selected, install the key-only SSH guard, PAM block against `su` and `sudo -u`, console auto-login, and network-management polkit denial before deleting its password for physical-console entry. Aggregate loop public keys into its `authorized_keys`; never create a showcase-wide private key. [The security posture](security-posture.md) explains why a connection-add action, rather than enabling an already enabled connection, is the valid NetworkManager authorization probe.

**Probe.** Open a fresh PAM session for each admitted account and run `id -Z` there. Verify refusal for each held account. Check the successful logins; every login reports `staff_t`, including the administering account; no login reports `unconfined_t`. `getent group wheel` lists only the approved administrative classes, `passwd -S ACCOUNT` shows loop and staff passwords locked, and one loop account cannot list another loop's home. For the showcase, remote password authentication and switched-user entry fail, physical-console entry works as designed, and a NetworkManager connection-add attempt is denied.

**Probe.** From a local console, prove that the owner can enter the explicit administrative domain and that a non-owner login cannot:

```bash
id -Z
sudo -n id -Z
```

The registry-selected administering session is confined and the second command reports `sysadm_t`; a loop or human staff account must fail general administrative sudo; a separately declared narrow helper is tested only for its intended action. On the workstation, verify that all shared bootstrap inputs and the inputs and reviewed source for each account to admit exist independently of the new server. Treat an unresolved shared input as a failed root-full acceptance, not as permission to recover it from server state. A missing reviewed hub object or login key selection fails only that account's acceptance (`proto:server:ephemeral-bootstrap`).

## Process visibility and effective confinement · `sec:rootserver:process-visibility`

Check process privacy separately from home permissions (`inv:server:compute-account-process-privacy`), (`sec:serveraccounts:process-privacy`). Include platform identities running admitted work (`def:server:compute-account`). Record in the trusted host’s registry, with the date, which kinds of contents peers could read and which they were denied, by interface and by class of reader and subject, and what allowed access if known. Apply (`proto:server:ephemeral-bootstrap`) before admission. This guide supplies no complete implementation.

Use consenting test accounts with harmless marker strings. From the peer account, try process listings, direct process-filesystem reads and service-manager queries, including per-process properties. Separately record aggregate counters, process existence and unit/container identifiers, login/session lists and listening endpoints that the adopted boundary does not hide (`inv:server:compute-account-process-privacy`). A process-filesystem restriction alone is not a pass if manager queries disclose the same content. Administrative access is outside this peer-privacy claim. Identify platform identities authorized to inspect the test accounts' process state and test that their interfaces do not relay protected contents obtained through process-filesystem or service-manager interfaces to peer compute accounts.

Read the domains actually used for login, user managers, containers and helper execution, together with the permissive-type list and AVC records. Global ``Enforcing`` is necessary but does not prove that the working path is enforced. Diagnose the source domain, target type, object class and denied permission before changing policy; never treat every denial as a reason to add an allow rule. Distinguish an expected negative probe from a broken required operation (`alg:coreos:user-unit-labels`).

## Account temporary storage · `sec:rootserver:account-temporary-storage`

Reserve shared temporary space for small bounded control files whatever its backing (`rule:server:disk-backed-workspace`). Count memory-backed ceilings against recovery headroom (`sec:rootserver:mechanical-services`). Test fallback and cleanup under the account mapping below.

Keep bulk work on the account's private disk-backed ``TMPDIR`` and also bound programs that ignore it and use literal ``/tmp``. A demonstrated arrangement uses a fixed-capacity disk-backed XFS filesystem with project quotas, one root-owned sticky directory per account, and a PAM namespace mapping that presents that directory as ``/tmp``. This is separate from the proposed durable-storage admission mechanism. The pool bounds aggregate consumption; each project bounds bytes and inodes, not a reservation of that capacity.

The implementing administrator must supply the filesystem mount, project assignments, limits, persistent labels, explicit account list, PAM configuration and cleanup rules; no installer for this arrangement is included in this repository. A fixed-size filesystem image can bound the initial pool without repartitioning; a dedicated device is a separate layout choice. Mount with project quotas, ``nosuid`` and ``nodev``. Do not select ``noexec`` blindly: test and build fixtures may legitimately execute temporary files. Label the account directories for temporary use, keep their ownership root-controlled with mode ``1777``, and assign inherited project ids and both quota limits before admitting the accounts.

Use a bounded catch-all project for the filesystem's root, and a separate filesystem from homes so same-filesystem renames cannot carry uncharged files into the account project. Provision the project, directory, namespace mapping and cleanup entry together for every account. Include the user-manager PAM entry path and any required namespace policy boolean. Test the effective mount view instead of treating ``su`` or ``runuser`` as equivalent to an SSH login. Keep administrative recovery outside the account mapping; record that this selection does not also privatize ``/var/tmp``. Account sessions share that account's selected temporary directory, not other accounts' directories.

For conversion, announce the interruption, retain an administrative session and a bounded rollback path, stop the selected account's sessions, containers and lingering manager, then recreate the namespace through fresh entry. Enabled user units may restart with the manager; transient work is not thereby recovered. Reconcile the complete account inventory before reopening work. Cleanup has an explicit age and ownership policy and must not remove live work simply because a name looks temporary.

**Probe.** In each account’s own fresh SSH session, read the owner and mode of the directory mapped over ``/tmp``. Expect root ownership and mode ``1777``. Compare the installation with each construction it implements in this guide. A previous installation’s output can repeat the same mistake. In fresh SSH and user-manager contexts, compare the effective filesystem, project id, block/inode limits, labels and namespace view. Exercise byte and inode exhaustion with small disposable limits, cross-account read denial, manager restart and reboot, and verify that a missing inventory entry fails the installation check. Inspect mount-propagation warnings rather than suppressing them. A root-owned, non-writable or immutable underlying mountpoint is defensive preparation, not proof of failure-closed entry: separately rehearse missing mount and namespace-setup failure. Do not claim those failure cases from a successful normal reboot.

**Check persistent storage separately.** Read mount identities and options with ``findmnt`` and filesystem-specific tools; compare them with the declaration, including bind sources or subvolume roots. Test private ownership from fresh account sessions. Measure free bytes and inodes before a bounded write in each selected class. Restore selected durable data from the off-node copy into separate storage and verify content, metadata and application usability (`verif:coreos:durable-restore`). Record which loss cases were exercised. An unperformed missing-device or absent-mount test remains unproven, even when normal boot succeeds.

## Administering under confinement · `sec:rootserver:administering-under-confinement`

Use the explicit sudo role and type transition. UID zero in `staff_t` cannot substitute for it. Keep privileged crossings narrow and journaled. See [confined administration](confined-admin.md) and the [container failure record](reference/bugreport-staff_t-container_t.md).

Install the mode `0440` sudoers drop-in through Ignition and the identity unit before sshd starts; validate it there and verify it from a fresh administering login. The rule names the approved administrative group, which only the administering login holds:

```text
%sudo ALL=(ALL) ROLE=sysadm_r TYPE=sysadm_t NOPASSWD: ALL
```

```bash
sudo visudo -cf /etc/sudoers.d/zz-admins
sudo -n id -Z
```

If the initial drop-in must be installed from an already confined administering session, request the transition explicitly with `sudo -r sysadm_r -t sysadm_t`; do not use plain sudo as a workaround. Stage image changes and apply them live as separate calls:

```bash
sudo systemd-run --wait --pipe --collect -- rpm-ostree install --idempotent PACKAGE
sudo systemd-run --wait --pipe --collect -- rpm-ostree apply-live
```

Exclude a package already supplied by the base image or deliberately use `--allow-inactive`; one inactive package can otherwise fail the batch. Keep account data under `/var/home/ACCOUNT`, where it inherits `user_home_t`, rather than relabeling an arbitrary `/var` directory. For Toolbx and privileged rootless containers, install the narrow `staff_r` authorization for `spc_t`, then verify both ordinary and privileged cases; do not broaden it into an unrelated allow policy:

```bash
printf '%s\n' '(roletype staff_r spc_t)' | sudo tee /etc/selinux/staff_spc.cil >/dev/null
sudo semodule -i /etc/selinux/staff_spc.cil
podman run --rm CONTAINER true
podman run --rm --privileged CONTAINER true
toolbox create TOOLBOX
toolbox run -c TOOLBOX true
```

Flatpak is not part of this confined posture. Install development and showcase applications in rootless containers or Toolbx; expose a human-facing application only through a reviewed desktop file whose command enters the named toolbox.

**Probe.** In a fresh administering login, `id -Z` reports `staff_t` and `sudo -n id -Z` reports `sysadm_t`. A controlled plain-uid-zero process retained in `staff_t` cannot write `/etc`, while the explicit transition can perform a narrowly scoped administrative write. The rpm-ostree transient unit finishes successfully, home-local writes succeed without custom relabeling, ordinary Podman and Toolbx smoke tests exit zero, and `ostree admin status` still shows the known-good deployment pinned.

## Access · `sec:rootserver:access`

Require key-only SSH so a console recovery password cannot grant remote access. Give each account a separate key and alias per server for independent revocation. Keep addresses, ports, proxies and roaming endpoints in the private client configuration (`rule:server:alias-only-addressing`). See the [fictional registry](examples/servers.md).

After fresh-session key tests succeed for all required accounts, set `PasswordAuthentication no` and `KbdInteractiveAuthentication no` in a reviewed sshd drop-in, validate with `sshd -t`, reload rather than restart, and retain the tested console rescue path. Populate client configuration outside the pack. A template may use fictional aliases while the endpoint placeholders are filled only in the private client file:

```sshconfig
Host sagofink-root
    HostName ADDRESS
    Port PORT
    User ADMIN_ACCOUNT
    IdentityFile KEY_FILE
    IdentitiesOnly yes

Host mondreiher-analysis
    HostName ADDRESS
    Port PORT
    User ACCOUNT
    IdentityFile KEY_FILE
    IdentitiesOnly yes
```

The owner admits a verified public key without transporting a private key or consulting a forge account. Resolve the target account from the private registry, create its SSH directory with restrictive ownership, append only after fingerprint review, restore labels, and read back the installed public-key fingerprints:

```bash
ssh OWNER_ALIAS 'sudo install -d -m 700 -o ACCOUNT -g ACCOUNT /var/home/ACCOUNT/.ssh'
ssh OWNER_ALIAS 'sudo tee -a /var/home/ACCOUNT/.ssh/authorized_keys >/dev/null' < PUBLIC_KEY_FILE
ssh OWNER_ALIAS 'sudo chown ACCOUNT:ACCOUNT /var/home/ACCOUNT/.ssh/authorized_keys && sudo chmod 600 /var/home/ACCOUNT/.ssh/authorized_keys && sudo restorecon -RF /var/home/ACCOUNT/.ssh'
ssh OWNER_ALIAS 'sudo ssh-keygen -lf /var/home/ACCOUNT/.ssh/authorized_keys'
```

Each superloop also creates a private client home for its workers. That home contains its own worker private key and an alias entry for that loop account on each approved server; the registry determines the roster, not a fixed number of nodes. Do not put a loop's server key in a shared client home. A generic layout is:

```text
CLIENT_HOME/
├── keys/
│   └── worker_ed25519
└── ssh_config
```

```sshconfig
Host ALIAS_ONE
    HostName ADDRESS_ONE
    Port PORT_ONE
    User LOOP
    IdentityFile CLIENT_HOME/keys/worker_ed25519
    IdentitiesOnly yes

Host ALIAS_TWO
    HostName ADDRESS_TWO
    Port PORT_TWO
    User LOOP
    IdentityFile CLIENT_HOME/keys/worker_ed25519
    IdentitiesOnly yes
```

For a worker with an explicitly provisioned client home, select it through its launcher and connect with `ssh -F CLIENT_HOME/ssh_config ALIAS COMMAND`. A boxed worker instead uses its registered door route; the box need not contain a client configuration or private key. Use the launcher's declared interface rather than copying host credentials into a box. The worker key opens only that loop's own server account and is independently revocable from the loop's master key. No step assumes a forge login, credential helper, shared account, or network-access token.

**Probe.** `ssh -G ALIAS >/dev/null` exits zero without retaining its expanded output, then `ssh -F CLIENT_HOME/ssh_config ALIAS 'id -un; id -Z'` lands in the intended account and `staff_t`. Outside the explicitly selected showcase, a key admitted to one account cannot enter another account, removing the worker key leaves the master key usable, and `sshd -T` reports both password mechanisms disabled.

## Account networking · `sec:rootserver:account-networking`

Test host ingress, peer traffic, account egress and container networking separately. Loopback is shared. Protect local APIs with authentication or a tested account-aware filter. Try both owner and peer connections.

Compare persistent and live nftables rules through a verified capture route (`alg:coreos:administrative-evidence`). Investigate empty output. Test IPv4, IPv6, established traffic, loopback and selected interfaces from the relevant networks. Listening alone cannot prove reachability. Retain only aliases and verdicts in ordinary reports (`rule:server:alias-only-addressing`).

Record listener range ownership and reconciliation privately. Test bind authority separately. Assigning ports by uid cannot prevent peers from binding free sockets. Demonstrate any required exclusivity.

For offline jobs probe IPv4, IPv6 and inherited Unix sockets in the payload. Even `--network=none` can leave a resolver or proxy socket accessible. User-service `PrivateNetwork=` may fail to start. Verify that `IPAddressDeny=any` actually takes effect. Failed setup proves no isolation.

For [selected tunnels](proposals/per-user-wireguard-routing.md), test uid routing and the fail-closed filter in the payload. Host routing need not apply inside containers. Prove independent maintenance access during an outage (`proposal:wireguard:per-account-wireguard-routing`).

## External SSH admission · `sec:rootserver:external-ssh-admission`

A separate SSH listener can admit contributors denied on the ordinary listener (`sec:serveraccounts:external-admission`). Preserve the compute profile, including commands, forwarding, TTY and transfers.

Adapt the [second service example](examples/infra/second-ssh-service/README.md). Refuse ambiguous existing policy. Put contributors in the denied group before installing keys. Check ordinary denial first. Supply a static firewall rule and port label.

Keep administration and rescue available. Before reload, validate syntax and compare full `sshd -T -C` profiles including address matches. Arm bounded rollback tested under its service identity. Reload. Verify fresh administrator access and continued denial before disarming.

Before enabling at boot, compare administrator, contributor and peer profiles on both listeners. Test fresh allowed and denied logins. Repeat after replay and reboot. Stop an unconfirmed listener explicitly. Disabling it leaves it running. Stopping it can leave existing sessions alive.

## Selective container device access · `sec:rootserver:container-device-access`

Device access combines discretionary permissions, SELinux type enforcement, container device admission and capabilities. For a selected networking device, keep the ordinary host node usable by its legitimate host helpers and expose a separate device node with the same device identity, a narrow policy type and ACLs for selected account uids. Keep broad ``container_use_devices`` access disabled. The administrator supplies and reviews the local type, allow rules, device creation and ACL persistence; granting the capability alone is not the complete recipe.

For a rootless container, root inside ordinarily maps to the owning account uid; a payload running as a subordinate uid does not inherit that account's ACL grant. Pass the selected node with ``--device`` and only the required capability, such as ``NET_ADMIN`` for the selected network operation. Do not grant the host account ambient network administration. Namespace-local nftables operation and host module loading are different authorities: an absent legacy module path is not a reason to grant unrestricted host control.

Persist creation with restrictive base permissions and the selected ACL, including an explicit effective mask. Replaying a device-creation rule can reset the ACL mask even while named entries remain visible. Inspect effective permissions and repeat creation before the positive and negative probes (`verif:coreos:container-device-access`). A wider multi-account grant or a different SELinux-user design needs its own rehearsal rather than inheriting the result of a single-account case.

## The door · `sec:rootserver:the-door`

Record separate decisions for administration, application publication and rescue. A compute-only node can use alias-scoped SSH and provider rescue alone. An outbound tunnel (`sec:coreos:tunnel`) publishes applications without providing administration, egress isolation or rescue.

For a site door, forward a port through a root-owned provider uplink to an inbound WireGuard listener. This keeps the site address private. Route each selected account’s uid through its own provider tunnel without granting staff `NET_ADMIN`. Deliver the roaming client key, configuration and private coordinates separately. See [per-account routing](proposals/per-user-wireguard-routing.md).

As owner, mint server tunnel keys on the server, store uplink configuration and provider credentials root-only, set `Table = off` in account tunnel configurations, and create explicit policy rules and tables. Keep loopback and approved site-local traffic on the main table, then add a default route for each account table and an nftables kill switch that rejects that uid's internet traffic unless it exits its assigned interface:

```bash
sudo ip rule add uidrange UID-UID lookup TABLE
sudo ip route add default dev WG_ACCOUNT table TABLE
sudo systemctl enable --now wg-quick@WG_ACCOUNT.service
sudo systemctl enable --now wg-quick@WG_SITE.service
sudo wg show
sudo ip rule show
sudo ip route show table TABLE
```

Register the uplink public key with a WireGuard VPN provider that supports port forwards, request the forward through the owning tunnel, validate that the returned allocation belongs to that tunnel, and bind the site listener to the assigned forwarded port in both runtime and persisted configuration. Never put provider tokens, tunnel private keys, endpoint coordinates, assigned ports, allocation identifiers, or expiry data in the pack. Store only references and current state in the private registry, and deliver roaming packs through an owner-controlled channel.

The standing self-heal design, not an assumption about deployment, is [provider-door self-healing](proposals/door-self-heal.md). A root-owned, non-overlapping timer should list the allocation through its own tunnel, distinguish an authenticated empty listing from transport or parsing failure, renew a missing or ageing grant, reconcile provider state with the runtime and persisted listener, and emit durable change notice without exposing its token. An independent external beacon must use ordinary site egress rather than the provider path.

The four failure classes are distinct: provider-side grant loss, scheduled grant expiry, a valid grant with a failed provider tunnel or listener path, and loss of the site's uplink. Diagnose them in evidence-preserving order: check the external beacon first; if the beacon is fresh, inspect the provider listing, self-heal journal, listener reconciliation, and external probe; if every co-sited beacon is silent while the receiver is healthy, investigate the shared site path; if the receiver is unhealthy, call the diagnosis degraded rather than blaming the site. Do not begin by changing the roaming client's routes or endpoint.

One repaired provider path is still one failure domain. Maintain a plurality of doors using different providers or mechanisms, with independently held credentials and documented selection rules, so loss of one provider, server, or route does not remove every recovery path.

**Probe.** For a selected site WireGuard door, from a genuinely roaming vantage bring up the client pack and require a fresh WireGuard handshake plus an application-level key-only SSH login through the site listener. On the server, confirm that traffic from `UID` uses only `WG_ACCOUNT`, that stopping the tunnel blocks external egress rather than sending it directly, and that owner maintenance remains reachable. Exercise each self-heal input as a fixture before activation, but call the live path accepted only after an external handshake. Finally, prove that at least one independent door remains usable while the primary door is deliberately unavailable.

## Toolchains, hubs, and lane surfaces · `sec:rootserver:toolchains-hubs-and-lane-surfaces`

Select the registered routine Rust toolchain, normally nightly (`conv:deployment:routine-toolchain`). Shared tools are management-owned and read-only to loops. Keep caches private (`rule:server:shared-toolchains-private-caches`). Run builds and rebuilding gates at minimum scheduling priority so recovery remains responsive.

Declare shared C and Rust packages in the image. Install shared Rust under a root-owned directory such as `/usr/local/lib/rustup` with read-only wrappers in `/usr/local/bin`. Declare the update unit and timer. Record provenance, versions and result. Alert on failure. A floating nightly may change mid-run without notice or a hold. Identify updates before retrying component failures or attributing a regression to source.

Keep Cargo home and pinned installations private. Never update shared tools as a loop. Select the environment before first use. Check resolved binaries, rustup home, compiler, formatter and components because a wrapper can override `RUSTUP_HOME`. For an account-local nightly installation use the following commands.

```bash
rustup set profile minimal
rustup toolchain install nightly --component rustfmt --component clippy
rustup default nightly
install -d -m 700 "$HOME/.cache/tmp" "$HOME/.cache/cargo-target/DEVELOPMENT" "$HOME/.cache/cargo-target/GATES"
findmnt -T "$HOME/.cache/tmp"
```

Use stable and MSRV sweeps only at the declared release checks. Keep the routine designation fixed. Create a bare transport hub and disposable checkouts under the owning home. These are the account's registered places, which come before the general bases (`rule:environment:standard-locations`).

```bash
git init --bare "$HOME/git/PROJECT.git"
git clone "$HOME/git/PROJECT.git" "$HOME/loops/PROJECT"
git clone "$HOME/git/PROJECT.git" "$HOME/loops/lanes/LANE"
install -d -m 700 "$HOME/.cache/cargo-target/LANE"
```

Reuse targets only within one checkout, separated by purpose. Cargo locking cannot isolate unrelated trees. Check external tools and filesystem prerequisites before a gate. After an interpreter update test imports and executable resolution. Rebuild invalid environments with the same package versions. Verify replacements before retiring old environments.

Provision each lane checkout with repository-local Git identity and a writable `.git` metadata path inside that lane's sandbox allowance. Push reviewed host source to a named disposable input ref, force the lane checkout to that exact object, remove residual state, and prove it clean before execution. Returned commits go only to a dedicated server ref that the workstation fetches into quarantine; neither the hub nor the checkout has integration authority.

Use the declared execution/report chain (`spec:server:run-wrapper`). An ordinary server command goes through the installed wrapper; a registered gate that already owns its execution and terminal evidence runs in its exact registered form, without an extra wrapper or invented trailing report. Set priority, temporary storage and target before the first expensive child. At a wrapper boundary, require the tools-owned status, wall and space report; at a gate boundary, retain that gate's declared result and measurement evidence. An ordinary wrapped invocation is:

```bash
env TMPDIR="$HOME/.cache/tmp" CARGO_TARGET_DIR="$HOME/.cache/cargo-target/LANE" nice -n 19 RUN_WRAPPER COMMAND ARGUMENT
```

Give long work a unique ID, private append-only log and completion marker. Enforce time bounds on the node. Limit synthetic contention to authorized bounded rehearsals. Assign evidence, deadline and result to the lane watcher (`proto:server:remote-callback`). It hands back completion, silence or over-budget movement with retained evidence. The session decides without a workstation watcher script. Resume a live watcher by message. Replace a dead one only after stopping its surviving tool process. Never duplicate the job.

A worker responsible for a remote round retains the detached process identity, log and terminal marker and blocks in a foreground PID-bound log reader until that marker arrives (`[TOOLS-rule:workercontracts:run-observation]`). After interruption it reconnects to the same run and resumes the same wait; transport loss is not completion and is not permission to relaunch. This completion evidence complements the assigned callback duty; it does not turn a backgrounded local wait into a surviving remote job. Report both the launch and wait forms, actual wall and final status, distinguishing the run's own resource use from a shared cgroup's totals.

Teardown is part of the lane contract. At completion or abandonment, reconcile the lane watcher's hand-back with the final marker and report, return selected source only through quarantine, remove the lane's disposable checkout and target directory under explicit lane-scoped cleanup authority, and leave the hub, credentials, other lanes, and retained evidence untouched.

**Probe.** As the loop account in its actual gate environment, `rustup show active-toolchain` agrees with the project designation, and compiler, formatter, linter and non-Rust tool probes resolve the intended installations; additional stable or MSRV sweeps appear only at their declared verification moments. `findmnt -T "$TMPDIR"` identifies disk-backed storage, `ps -o ni= -p PROCESS_ID` reports the minimum selected nice value for the build and its descendants, each target resolves below the same loop account's home, and another loop cannot read it. From the workstation, a pushed input object matches the clean lane checkout; the wrapper emits one correct terminal report on success and failure; the lane watcher detects both completion and induced silence without duplicate execution; and a cleanup drill removes only the named lane surfaces.

## Mechanical services · `sec:rootserver:mechanical-services`

Choose the first service from the registry. Give fixed observations and actions bounded, non-overlapping timers. Report duration and alert on missing inputs. Deterministic conditions need no agent.

A correspondence directory cannot deliver mail (`spec:mail:superloop-mail-system`). No scanner ships here. Have the tools owner review any optional scanner and units. Declare ownership and event classes. Test unchanged scans, administrative output, errors and delivery.

**Memory containment.** Set `MemoryMax=` on compute-account slices and their aggregate user slice. Keep the aggregate below physical memory for recovery. Choose ceilings by workload. Bound work outside that tree separately. Even an exempt administrator inherits its parent’s limit. Provide recovery outside the aggregate.

Set `MemoryOOMGroup=yes` on account slices only. The kernel can kill the entire flagged group without warning. It selects the highest flagged ancestor between victim and limiting cgroup. Flagging the aggregate risks losing every account. An aggregate OOM need not choose the largest account. Check sessions, managers and payload placement separately. Keep `MemoryMin=` or `MemoryLow=` effective through every ancestor. Reclaim protection cannot guarantee survival of OOM selection. See [kernel scope and exclusions](https://docs.kernel.org/admin-guide/cgroup-v2.html#memory).

For this no-swap design remove inherited finite `MemoryHigh=` throttles because reclaim can stall administration. Check swap separately. Use neither earlyoom nor systemd-oomd here. A userspace memory floor needs a separate interaction and recovery rehearsal. The fictional application limits serve another workload (`rem:coreos:compute-memory-scope`).

**Memory containment. Probe.** Read the effective systemd properties and the underlying ``memory.max``, ``memory.high``, ``memory.oom.group``, ``memory.current``, ``memory.events`` and protection settings at the aggregate, account and relevant descendant cgroups. Resolve unit ``ControlGroup`` paths instead of assuming placement. Confirm which services are outside the aggregate and that the administrative account's exceptions and protection chain match the declaration. Record kernel and controller support, swap state and the absence of competing OOM daemons. This proves configuration, not survival under every exhaustion case. Rehearse containment and recovery in a bounded disposable environment before relying on kill behaviour; never exhaust production memory to turn a configuration read into a purported acceptance result.

**Container bounds.** Bound the payload through the engine or a verified service hierarchy such as `--cgroups=split`. A limit around the launcher alone can miss the work. Trace payload ancestry. Keep the measuring cgroup alive until peak usage is recorded.

**Scoped disposable cleanup.** Select cleanup from measured storage consumption, not a mandatory timer interval. This repository supplies no Cargo-clean executable or units. A separately implemented service needs an explicit account and artifact class, symlink and containment checks, a live-work exclusion and reported status, duration and space before/after. It must leave source, durable data, hubs, credentials and retained evidence intact (`rule:server:disposable-build-artifacts`). Reclaimed targets make later builds cold; choose cache retention deliberately and reuse a checkout's target until that policy authorizes removal.

Measure filesystem free space as well as attributed directory usage: logical ``du`` totals on reflinked or snapshotted data do not establish physically freed bytes, and concurrent writers can change ``df`` while cleanup runs. If a run's required margin is still missing, report and stop new heavy work instead of broadening the deletion scope. A continuous storage observer is a separate optional implementation, not a service proved present by this guide.

A resident steward remains [a proposal](proposals/resident-steward.md). No steward deployment kit is supplied in this repository. Choosing a service requires its reviewed implementation, declared inputs, installation and live verification; staging files alone does not activate it. The [bootstrap example](examples/infra/root-bootstrap/README.md) lists the implementation work left to the administrator.

## Verification checklist · `sec:rootserver:verification-checklist`

After installation and each replay, run the section probes in order. Stop on the first mismatch in a shared check. A mismatch confined to one account holds that account, and for a held account refusal is the expected result (`proto:server:ephemeral-bootstrap`). An exposure that step 7 of (`proto:server:ephemeral-bootstrap`) lets stand is a recorded failure and does not stop the run.

Before general access and after each replay, run the persistent storage probe in (`sec:rootserver:account-temporary-storage`). At first setup, at each repeated setup and when the registry's storage selections change, compare the initial mount namespace with the registry (`rule:server:filesystem-quota-accounting`). A restart alone requires no accounting check. This repository ships no program for this check. Verify current usage by the recorded method or the ground and bound of each exception. At first and repeated setup routine work waits until the check passes. When the registry's storage selections change later, only the storage whose selection changed waits, until its own comparison passes. For kinds mounted in other namespaces verify the setting or kernel restriction that bounds each instance or all instances serving one account, even when none is mounted. Review entries for storage never mounted in service. Where safe, test attribution by disposable writes and test selected limits separately. Reconcile all covered identities and routes under (`inv:server:recorded-storage-admission`). Stop the affected admission on disagreement or a missing applicable result.

1. **Staff confinement.** `ssh -F CLIENT_HOME/ssh_config STAFF_ALIAS 'id -Z'` reports `staff_t`, and the account is absent from wheel. Any unconfined login fails acceptance.

2. Verify fresh administrator elevation and console confinement. Test provider rescue separately.

3. Repeat the alias checks without retaining expanded configuration or verbose transport logs.

4. Test the selected door from outside. Repeat the listener matrix for external accounts. Record unselected routes.

5. **Loop isolation.** As `LOOP_A`, attempts to list or read `/var/home/LOOP_B`, its `.ssh`, cache, target, hub, and checkouts fail. Ownership and SELinux agree; a discretionary-permission failure alone is not used to excuse a wrong label. Test fresh SSH and lingering-manager temporary views, any selected quota limits and inventory coverage (`sec:rootserver:account-temporary-storage`). Record process visibility separately through both kernel and manager interfaces; home privacy does not establish process privacy (`sec:rootserver:process-visibility`).

6. Verify tool resolution and hub checkout as each admitted loop. Deny peer writes to the hub. Check workstation access by alias for admitted accounts. Verify refusal for held accounts.

7. **Selected services.** Compare installed and enabled units with the declared inventory, then test their actual work and failure notification. A timer being active does not prove its service succeeds. Optional scanners, cleanup, observers, door self-checks and beacons are named as absent until implemented, selected and verified; no missing kit is reported green.

8. Read back the no-swap hierarchy and actual payload bounds. Keep exhaustion rehearsal separate.

9. **CoreOS deployment and packages.** `rpm-ostree status` names the selected stable deployment and requested layered packages; distinguish the booted image from a staged layered image and an apply-live filesystem. `ostree admin status` identifies the actual booted index before pinning it; never assume index zero is booted. Probe the required programs with `rpm -q PACKAGE` and their harmless version commands. Before staging, check boot-filesystem space for retained and new deployments. After a controlled reboot, verify that the intended layered deployment is booted and the known-good rollback remains pinned; then repeat toolchain, interpreter-environment and rootless-container smoke tests (`alg:coreos:prepare-update`).

10. **First boot and updates.** Ignition runs in the initramfs of the first boot, so read its records there with `journalctl -b BOOT --identifier=ignition --all`, where `BOOT` is the first boot listed by `journalctl --list-boots`; then read `systemctl status identity-increment.service` and the identity unit journal. Require completed provisioning and successful policy activation; classify warnings from their effect rather than accepting every log error or rejecting a known benign partition re-read alone. `systemctl is-active zincati.service` must succeed after layering; read its journal and the declared periodic strategy/window under ``/etc/zincati/config.d``. An active unit alone does not prove the intended window or a successful scheduled update.

11. **Firewall, firmware and boot time.** `systemctl is-active nftables.service sshd.service`, `sudo nft list ruleset`, `getenforce` and `systemctl --failed --no-legend` must agree with the selected configuration. Record ``/sys/firmware/efi`` presence, the selected Secure Boot probes where applicable, and TPM availability without treating an absent device as a passing security feature. Test peer-account loopback access, selected external listeners and network-denied workloads separately (`sec:rootserver:account-networking`). Measure reboot command, observed down, ping and verified installed-system SSH separately; distinguish rescue SSH by host key. Set the alarm from that board's recorded wall and margin (`obs:coreos:reboot-alarm`).

12. **Node gate and confinement frictions.** Run the repository's complete gate on the node with its declared tools and record the terminal result and resource deltas. From an unprivileged confined login, test ordinary rootless Podman, a label-disabled or privileged container, and Toolbx creation, execution and a home write. Read both AVC and SELinux error records with `ausearch --input-logs -m AVC,USER_AVC,SELINUX_ERR -ts boot </dev/null`; retain a denial as a finding before deciding whether it is an expected probe effect or a missing authorization.

Record each expected result, exit status and wall duration in the private acceptance record. An omitted role-specific service is named with its disposition; a skipped applicable probe is a blocking finding, never an implicit pass. These are deployment instructions, not a fresh live acceptance; the register below states what each kind of evidence establishes and what remains to be proved separately.

Repeat bootstrap in dry-run mode. Expect no duplicate account, key, hub, route, timer or wider permission. From clean staging recreate an admitted loop account, alias access, storage, exact hub input and wrapper report from host inputs alone. Prove a separate application-consistent durable restore. Exercise rescue and check rollback selection before unpinning.

**Register (Acceptance evidence and its limits)** · `reg:rootserver:recorded-fcos-probe-basis`

|Evidence|What it establishes|What remains separate|
|--------|-------------------|---------------------|
|Fresh key login and explicit administrative transition|The tested admission and domain transition|Independent rescue and all other account/listener combinations|
|Mounted identities and private directory probes|The observed placement and ownership|Missing-device admission, quota exhaustion and data restoration|
|Live usage or a bounded exception in the initial namespace, and effective bounds for private kinds|Coverage of the mounts and settings checked|Usage inside unseen instances or enforcement of quota limits|
|Disposable byte and inode exhaustion|Enforcement of the tested limits|Pool headroom|
|Mirror member loss|The exercised degraded recovery route|Whole-node loss|
|Independent application restore|Usability of the restored selection|Other data and later changes|
|Effective cgroup settings|The configured hierarchy and bounds|Exhaustion outcomes and continued recovery access under pressure|
|Rootless and selected privileged-container tests|The exercised execution path|Every other label, device grant and payload identity|
|Complete output with successful status|The observed command result|An empty output path or unobserved background completion|
|Staged packages, apply-live result and booted identity|Each distinct deployment state|A completed scheduled update and recovery of all services|
|Pinned image and free boot capacity|An available image rollback candidate|Restoration of mutable configuration and durable data|
|Bootstrap replay with no selected-state change|Convergence of the exercised input set|Missing mechanisms, roles or failure cases|
|Gate result over an exact source object|That gate's result for its tools and environment|Unselected services, another tree or a later toolchain update|
