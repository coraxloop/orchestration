# Root-full server setup · `guide:rootserver:root-full-server-setup`

Reading order and parent: (`guide:docnav:documentation`).

This guide turns a fresh machine into a persistent, estate-controlled compute server without importing facts from any existing instance. Replace uppercase words such as `ACCOUNT`, `ALIAS`, `UID`, `TABLE`, and `PACKAGE` with values selected in the private server registry; never substitute endpoint coordinates into a repository document. The guide gives the safe order and acceptance probes, while the linked specifications remain authoritative.

## What a root-full server is · `sec:rootserver:what-a-root-full-server-is`

**What.** A root-full server is an estate-controlled persistent host whose root custody belongs to the owner. It supplies isolated accounts, policy-managed administration, durable local services, and replaceable compute surfaces. It is not a rented ephemeral pod: an ephemeral pod has no estate root custody, holds no on-box provider or owner secrets, and may disappear with all local state. It is also not the workstation: the workstation is the trusted host and source of record, while the server is an execution domain. Source and authority flow from host to server; everything that returns, including source commits, logs, reports, binaries, and suggested commands, is data until quarantined and reviewed. This boundary is defined by [server execution and trust](spec/server.md).

**Why.** Root custody makes operating-system isolation, rollback, kernel networking, and machine-local services possible, but it does not make server-produced material authoritative. Keeping the workstation as restore source makes loss or compromise of the server recoverable without trusting remnants from the failed machine.

**Recipe.** Before installation, create a private registry row with classification `root-full`, an owner, a proposed alias roster, and references to host-held bootstrap inputs. Keep the row private and leave endpoint fields unresolved until the access configuration is built. Accept the machine only if the owner controls the boot path, firmware choices, local console, storage, root-capable rescue path, and operating-system installation.

**Probe.** From a local console, prove that the owner can enter the explicit administrative domain and that a non-owner login cannot:

```bash
id -Z
sudo -n id -Z
```

The registry-selected administering session is confined and the second command reports `sysadm_t`; a loop or human staff account must fail general administrative sudo; a separately declared narrow helper is tested only for its intended action. On the workstation, verify that the complete bootstrap inputs and reviewed source exist independently of the new server. Treat a missing host-held input as a failed root-full acceptance, not as permission to recover it from server state.

## Platform baseline · `sec:rootserver:platform-baseline`

**What.** Install the latest Fedora CoreOS stable release from the stable stream on disk, with SELinux enforcing and every login mapped to `staff_u`. Record the selected release and image identity in the private registry; the baseline names a stream, not a permanently pinned release. A provider pod stays on the provider's image: this baseline applies where the estate holds root. Put `/var`, `/var/home`, account homes, workspaces, caches, Cargo targets, and build temporaries on a disk-backed filesystem with sufficient headroom. A memory-backed temporary filesystem may hold small bounded control files only; builds, downloads, links, test data, and bulk transfers must use an account-owned disk-backed `TMPDIR`. The platform posture and its deliberate delta from defaults are explained in [the security posture](security-posture.md), and storage requirements are normative in [server execution and trust](spec/server.md) and [build and deployment topology](spec/deployment.md).

**Why.** Fedora CoreOS supplies the ostree image and SELinux substrate without a desktop stack, declarative first-boot provisioning through Ignition, a bootable deployment ledger, and automatic updates through Zincati inside a declared window. Keeping the installation file and versioned increments makes a reinstall reproducible. The confinement and rollback posture rests on ostree and SELinux rather than on a desktop image; UEFI installations retain the Secure Boot module gate. Disk-backed work avoids turning build volume into memory pressure, while home placement gives confined accounts the filesystem type they are already allowed to write.

**Recipe.** Prepare the installation through the CoreOS recipe (`guide:coreos:bare-metal-server-guides`), declare the Zincati window, and retain the reviewed Butane source and generated Ignition identity with the host-held bootstrap inputs. During installation, allocate persistent capacity to the filesystem containing `/var/home`; do not point account work at a memory-backed `/tmp`. After first boot, inspect rather than assume the storage class, create a private temporary directory for each working account, and persist its selection in that account's controlled environment:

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

If Secure Boot is enabled and the server needs an out-of-tree kernel module, treat enrollment, signing, SELinux labeling, load ordering, and competing drivers as one gate. Create and enroll the machine-owner key before the first module build; make the enrollment secret console-safe; confirm the built module is signed; keep the exact signed module set under a root-owned `/var/lib/DRIVER-kmod/` path labeled `modules_object_t`; load it from a oneshot unit ordered after `local-fs.target` and, where graphical startup depends on it, before `graphical.target`; and blacklist any in-tree competitor in both kernel arguments and modprobe configuration. Refresh and re-probe the signed set after every kernel update. The measured constraints and failure modes are in [confined administration](confined-admin.md).

**Probe.** `getenforce` prints `Enforcing`; `rpm-ostree status` identifies an immutable deployment and the intended rollback pin; `findmnt` shows that `/var/home` and each working `TMPDIR` are disk-backed; and an intentional file create as `ACCOUNT` succeeds below `/var/home/ACCOUNT` without relabeling a generic `/var` directory. Where the module gauntlet applies, `mokutil --sb-state`, `modinfo -F signer MODULE`, `matchpathcon /var/lib/DRIVER-kmod/MODULE_FILE`, `systemctl is-active DRIVER-kmod-load.service`, and a device-specific smoke test must all agree after reboot.

**Firmware and firewall.** Record whether the installed system boots legacy BIOS or UEFI and whether Secure Boot and a TPM are available; a capable board booted in BIOS mode is not a UEFI acceptance. On UEFI, retain the Secure Boot checks and module gauntlet above. A legacy-BIOS or no-TPM selection records its limits and the owner's encryption disposition without claiming those protections. The CoreOS example deliberately keeps that fictional hardware case (`obs:coreos:hardware`).

Use nftables as the host firewall with an explicit input policy, established traffic, loopback, ICMP, the selected DHCP reply paths and key-only SSH admitted; firewalld is inactive. Merge any selected WireGuard listener and application rules into that reviewed ruleset. Check the persistent configuration as well as the running rules, because a reload beginning with a flush removes undeclared tables (`setup:coreos:butane-firewall`).

## Storage layout and retention · `sec:rootserver:storage-layout`

**What.** Classify data before allocating disks: mirrored recovery core, mirrored durable account data and single-copy working data (`rule:server:persistent-node-storage-classes`). The core is what brings up the recovery path; the durable directory holds what cannot be rebuilt or fetched elsewhere; working storage holds replaceable checkouts, targets, caches and temporary data. A mounted directory's name is not evidence of its backing class. Record the filesystem identity and source root, mountpoint, account owner, capacity, inode headroom and recovery role in the private registry, then compare that declaration with the mounted system.

```text
mirrored recovery core -> installed system and recovery administration
mirrored durable pool -> each compute account's declared durable directory
single-copy working pool -> remaining home, caches, targets and temporary data
off-node copy -> data whose loss with the whole node is unacceptable
```

**Why.** Mirroring all build output consumes capacity and write throughput without making it irreplaceable. Conversely, rebuilding an account cannot recreate node-only evidence, references or application state. Place all and only irreplaceable account data in its declared durable directory (`req:server:durable-data-in-declared-directory`). A container store may mix reproducible layers with irreplaceable volumes and metadata: classify it before moving anything, and preserve the store's filesystem and ownership requirements rather than moving a few apparent data files and assuming recovery is complete.

**Recipe.** Size the boot filesystems for the selected retained deployments and update staging as well as the first installation. Size durable and working pools from measured contents, growth, metadata and migration overhead; quota limits are not reservations of free capacity. Declare each compute account's durable path, its backup selection and who can request deletion. Operations carries durable contents across replacement or relayout and does not reset them as an incidental account repair. Keep any off-node copy and its recovery credentials independently reachable. A synchronized mirror handles a member failure; it is not a backup against deletion, administrative compromise or loss of the entire node.

Bring the declared durable mount into place before enabling account entry or autostart. Check the actual filesystem and source root, not merely that the pathname exists: an unmounted directory can silently accept writes on working storage. Retain recovery administration when a working device is absent. Every account with a declared durable directory is covered by (`inv:server:storage-admission-coverage`); (`inv:server:recorded-storage-admission`) states its mounted-identity and entry-path obligations. A complete enforcement mechanism across SSH, user managers and system units is not supplied or shown installed by this guide; do not claim that a session-only check covers every writer.

The [persistent-storage proposal](proposals/persistent-node-storage.md) describes physical separation, cooperative budgets versus hard bounds, protected mount anchors, recorded admission and a migration acceptance sequence. The admission boundary is adopted in (`inv:server:recorded-storage-admission`), but the proposal is not an implemented mechanism, a completed relayout or an installer. Its failure matrix makes clear which conformance claims still require implementation and rehearsal (`sec:persistentstorage:failure-rehearsal`).

**Probe.** Read mount identities and options with ``findmnt`` and filesystem-specific tools; compare them with the declaration, including bind sources or subvolume roots. Test private ownership from fresh account sessions. Measure free bytes and inodes before a bounded write in each selected class. Restore selected durable data from the off-node copy into separate storage and verify content, metadata and application usability (`verif:coreos:durable-restore`). Record which loss cases were exercised. An unperformed missing-device or absent-mount test remains unproven, even when normal boot succeeds.

## The account model · `sec:rootserver:the-account-model`

**What.** Establish one confined administering login, named by the private registry, before enabling remote entry. It holds the approved administrative group and elevates explicitly to `sysadm_r:sysadm_t`; there is no separate `owner` login and no unconfined administrator login. Its SSH admission is key-only. If console recovery needs a password, only this administering account holds one, kept in external owner custody and never admitted over SSH. Human staff and loop accounts are key-only, password-locked, non-administrative identities with separate homes, processes, credentials, caches and evidence. A headless compute node has no showcase account. The account and recovery roles are defined in (`proposal:serveraccounts:root-server-account-model`).

**Why.** A distinct uid makes each loop's storage, processes, keys, resource use and audit evidence attributable. Every login, including administration and console entry, maps to `staff_u`. Recovery from a policy that prevents the administrative transition uses the provider rescue path (`proto:coreos:rescue`), not a standing unconfined login. Confinement does not protect an account's data from that account or make an authorized administrator unable to change policy.

**Recipe.** Declare the administering and loop accounts from the registry in Ignition, with public-key placeholders filled only in the staging copy. Declare the default and explicit login mappings, the sudo transition and the reviewed container-role authorization in the same installation input. Activate them in a system-context identity unit ordered before sshd; validate sudoers and rebuild the login store before the first SSH session (`setup:coreos:first-boot-identity`). After policy utilities are available, inspect the effective mappings rather than assuming the default overrides an existing explicit entry:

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
sudo restorecon -RF /var/home/ACCOUNT
```

A superloop's existence is prior authorization for the standard loop-class account on each server. The loop supplies public keys from its own custody; operations performs privileged creation and admission under (`rule:oper:owner-and-operations`) without seeking a new policy decision. GPU grants, extra identities, wheel, human onboarding, or any surface beyond the standard class still needs separate authority. Reconciliation must be idempotent: inspect the effective SELinux mapping, uid ownership, group membership, key fingerprints, modes, and home labels before changing them, and refuse a collision instead of reallocating silently.

Allocate disjoint subordinate uid/gid ranges for rootless containers and record the selected range lengths rather than assuming host and node numeric identities match. Before enabling lingering, provision the account's temporary namespace, resource controls and user-unit directories. Persist file-context selections and restore labels on ``~/.config/systemd/user``; inspect generated and transient runtime units after manager reload too (`alg:coreos:user-unit-labels`). A fresh login, not an administrative switched-user command, is the acceptance view for PAM, groups and the lingering manager.

Auxiliary identities have explicit purposes. A second account for untrusted tests gets disjoint keys, groups, home and subordinate ids; test read denial in both directions. A non-login data store has no interactive shell or worker key: grant only the needed traversal/read group or a narrowly scoped, root-owned helper, and test that the helper cannot run arbitrary commands or select arbitrary paths. These are auxiliary roles, not a second primary loop account or a way to share private caches (`sec:serveraccounts:auxiliary-identities`).

A graphical showcase is a separately selected role, not a prerequisite for this headless baseline. If that role is selected, install the key-only SSH guard, PAM block against `su` and `sudo -u`, console auto-login, and network-management polkit denial before deleting its password for physical-console entry. Aggregate loop public keys into its `authorized_keys`; never create a showcase-wide private key. [The security posture](security-posture.md) explains why a connection-add action, rather than enabling an already enabled connection, is the valid NetworkManager authorization probe.

**Probe.** Open a fresh PAM session for every account and run `id -Z`; every login reports `staff_t`, including the administering account; no login reports `unconfined_t`. `getent group wheel` lists only the approved administrative classes, `passwd -S ACCOUNT` shows loop and staff passwords locked, and one loop account cannot list another loop's home. For the showcase, remote password authentication and switched-user entry fail, physical-console entry works as designed, and a NetworkManager connection-add attempt is denied.

## Process visibility and effective confinement · `sec:rootserver:process-visibility`

Private home modes do not hide another account's process names, arguments or environment through every kernel and service-manager interface. The adopted boundary is (`inv:server:compute-account-process-privacy`), with conformance checks discussed in (`sec:serveraccounts:process-privacy`); this guide supplies no proven complete implementation of it. The class is defined by the account’s role and use (`def:server:compute-account`), including admitted work run under an identity otherwise used by the platform. Adoption is not evidence that an installation keeps the boundary. Record observed exposure rather than reporting process privacy from a directory-permission test.

Use consenting test accounts with harmless marker strings. From the peer account, try process listings, direct process-filesystem reads and service-manager queries, including per-process properties. Separately record aggregate counters, process existence and unit/container identifiers, login/session lists and listening endpoints that the adopted boundary does not hide (`inv:server:compute-account-process-privacy`). A process-filesystem restriction alone is not a pass if manager queries disclose the same content. Administrative access is outside this peer-privacy claim. Identify platform identities authorized to inspect the test accounts’ process state and test that their interfaces do not relay protected contents obtained through process-filesystem or service-manager interfaces to peer compute accounts.

Read the domains actually used for login, user managers, containers and helper execution, together with the permissive-type list and AVC records. Global ``Enforcing`` is necessary but does not prove that the working path is enforced. Diagnose the source domain, target type, object class and denied permission before changing policy; never treat every denial as a reason to add an allow rule. Distinguish an expected negative probe from a broken required operation (`alg:coreos:user-unit-labels`).

## Account temporary storage · `sec:rootserver:account-temporary-storage`

**What.** Keep bulk work on the account's private disk-backed ``TMPDIR`` and also bound programs that ignore it and use literal ``/tmp``. A demonstrated arrangement uses a fixed-capacity disk-backed XFS filesystem with project quotas, one root-owned sticky directory per account, and a PAM namespace mapping that presents that directory as ``/tmp``. This is separate from the proposed durable-storage admission mechanism. The pool bounds aggregate consumption; each project bounds bytes and inodes, not a reservation of that capacity.

**Recipe.** The implementing administrator must supply the filesystem mount, project assignments, limits, persistent labels, explicit account list, PAM configuration and cleanup rules; no installer for this arrangement is included in this repository. A fixed-size filesystem image can bound the initial pool without repartitioning; a dedicated device is a separate layout choice. Mount with project quotas, ``nosuid`` and ``nodev``. Do not select ``noexec`` blindly: test and build fixtures may legitimately execute temporary files. Label the account directories for temporary use, keep their ownership root-controlled with mode ``1777``, and assign inherited project ids and both quota limits before admitting the accounts.

Use a bounded catch-all project for the filesystem's root, and a separate filesystem from homes so same-filesystem renames cannot carry uncharged files into the account project. Provision the project, directory, namespace mapping and cleanup entry together for every account. Include the user-manager PAM entry path and any required namespace policy boolean. Test the effective mount view instead of treating ``su`` or ``runuser`` as equivalent to an SSH login. Keep administrative recovery outside the account mapping; record that this selection does not also privatize ``/var/tmp``. Account sessions share that account's selected temporary directory, not other accounts' directories.

For conversion, announce the interruption, retain an administrative session and a bounded rollback path, stop the selected account's sessions, containers and lingering manager, then recreate the namespace through fresh entry. Enabled user units may restart with the manager; transient work is not thereby recovered. Reconcile the complete account inventory before reopening work. Cleanup has an explicit age and ownership policy and must not remove live work simply because a name looks temporary.

**Probe.** In fresh SSH and user-manager contexts, compare the effective filesystem, project id, block/inode limits, labels and namespace view. Exercise byte and inode exhaustion with small disposable limits, cross-account read denial, manager restart and reboot, and verify that a missing inventory entry fails the installation check. Inspect mount-propagation warnings rather than suppressing them. A root-owned, non-writable or immutable underlying mountpoint is defensive preparation, not proof of failure-closed entry: separately rehearse missing mount and namespace-setup failure. Do not claim those failure cases from a successful normal reboot.

## Administering under confinement · `sec:rootserver:administering-under-confinement`

**What.** Give the registry-selected administering account a sudo rule that changes both role and type; do not mistake uid zero inside `staff_t` for administration. Route rpm-ostree through a system-context transient unit, put loop data in policy-typed homes, explicitly authorize the confined role for the privileged container type when Toolbx is required, and keep the rollback deployment pinned through the observation window. These are measured recipes from [confined administration](confined-admin.md); the container failure evidence is preserved in [the confined-container bug report](reference/bugreport-staff_t-container_t.md).

**Why.** SELinux makes administrative capability a domain transition rather than a uid property. The separation prevents a seized confined session from acquiring ambient write access to system configuration and turns every privileged crossing into a narrow, journaled event.

**Recipe.** Install the mode `0440` sudoers drop-in through Ignition and the identity unit before sshd starts; validate it there and verify it from a fresh administering login. The rule names the approved administrative group, which only the administering login holds:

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

Exclude a package already supplied by the base image or deliberately use `--allow-inactive`; one inactive package can otherwise fail the batch. Keep account data under `/var/home/ACCOUNT`, where it inherits `user_home_t`, rather than relabeling an arbitrary `/var` workspace. For Toolbx and privileged rootless containers, install the narrow `staff_r` authorization for `spc_t`, then verify both ordinary and privileged cases; do not broaden it into an unrelated allow policy:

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

**What.** Permit SSH by public key only. Give every account on every server its own client alias, and keep addresses, transport ports, proxy details, and roaming endpoints exclusively in the access-controlled client SSH configuration. The public [fictional server registry](examples/servers.md) illustrates the naming discipline; the durable alias-only rule is in [server execution and trust](spec/server.md).

**Why.** Account-scoped aliases prevent command lines and retained evidence from leaking endpoint facts, while separate keys make every admission and revocation attributable. Key-only SSH also keeps the rescue password a console property instead of an internet-facing credential.

**Recipe.** After fresh-session key tests succeed for all required accounts, set `PasswordAuthentication no` and `KbdInteractiveAuthentication no` in a reviewed sshd drop-in, validate with `sshd -t`, reload rather than restart, and retain the tested console rescue path. Populate client configuration outside the pack. A template may use fictional aliases while the endpoint placeholders are filled only in the private client file:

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

**Probe.** `ssh -G ALIAS >/dev/null` exits zero without retaining its expanded output, then `ssh -F CLIENT_HOME/ssh_config ALIAS 'id -un; id -Z'` lands in the intended account and `staff_t`. A key admitted to one account cannot enter another account, removing the worker key leaves the master key usable, and `sshd -T` reports both password mechanisms disabled.

## Account networking · `sec:rootserver:account-networking`

Host ingress, peer-account communication, account egress and container networking are separate selections. Record each one's mechanism and tested scope. The host input firewall admits only selected services, but loopback is shared: another local account can connect to an unauthenticated listener bound there unless a separate control denies it. A loopback bind is therefore not account authentication. Use application authentication or a tested account-aware filter for a private local API, and test from a second ordinary account as well as from its owner.

Read the live nftables rules and persistent source through a verified administrative capture route (`alg:coreos:administrative-evidence`). An empty read is not proof of an empty ruleset. Check IPv4 and IPv6, established traffic, loopback and selected interface paths. A service bound beyond loopback is externally reachable only if routing and filtering allow it; neither its bind address nor a listening socket alone proves external reachability. Retain only aliases and verdicts in ordinary reports, keeping endpoint literals at the access-configuration boundary (`rule:server:alias-only-addressing`).

A routed listener range can make application admission explicit without giving an account host networking privilege. Record allocation ownership and reconciliation privately, but do not claim that assigning the range prevents another local account binding a free socket in it. Test bind authority separately from packet routing and firewall admission; a numeric-identity-to-range convention is an allocation choice, not a universal algorithm. Any required exclusive binding needs its own demonstrated enforcement.

For jobs that require no network, use a mechanism whose isolation has been exercised in that execution domain. A container with ``--network=none`` is a useful tested starting shape, but also inspect its mounted sockets and other inherited access. User-service ``PrivateNetwork=`` can fail at startup, and ``IPAddressDeny=any`` can be accepted without effective enforcement in a restricted user-manager environment. A private network namespace alone does not remove a reachable Unix socket to a resolver or proxy. Probe actual IPv4, IPv6 and relevant Unix-socket access with harmless controls; record a failed setup as failure, not isolation.

For selectively tunneled accounts, verify uid policy routing and a failure-closed filter independently of the host's input rules. Bringing a tunnel down must not silently restore direct egress, and recovery administration must retain its selected independent path. The WireGuard routing document is a proposal for that selected role (`proposal:wireguard:per-account-wireguard-routing`), not a claim that every compute account has a tunnel or that container namespaces inherit the host account's exact routing policy. Test the actual payload path.

## External SSH admission · `sec:rootserver:external-ssh-admission`

An external contributor can receive an ordinary compute account through a separate SSH listener while the normal listener refuses that external admission. This separates who may enter through each listener; it does not by itself change the account's compute profile. Do not silently add forced commands or alter forwarding, TTY or file-transfer capabilities while implementing the listener boundary (`sec:serveraccounts:external-admission`).

The implementing administrator supplies the selected listener/drop-in, firewall rule and SELinux port labeling; this repository supplies the procedure, not an external-door installer. Establish the account and its declared keys separately: reconstructing the listener is not account recovery and should not produce an accepted login before account provisioning completes. Reconcile existing configuration under a bounded, appropriately owned lock and refuse ambiguous prior state instead of overwriting unrelated listener policy.

Before reload, validate syntax and compare the complete effective ``sshd -T -C`` profiles for each combination of account class and listener, including accepted and rejected cases. Retain the expected profile privately. Differences should be the declared admission selection, not an accidental capability change. Keep a working administrative session and independent recovery route, and arm a bounded rollback using reviewed previous inputs. Test the rollback as its actual service identity, with executable labels and timeout behaviour, before depending on it; an interactive success does not prove a system service can execute the same helper.

Reload only after those checks. From fresh sessions, prove the intended external admission, its refusal on the ordinary listener, the retained internal admission and refusal of unrelated accounts. Confirm the full profile after reload, then disarm the rollback only after successful readback. A listening socket, successful syntax check or existing session is not fresh-login acceptance. Repeat configuration and reboot tests to prove persistence and idempotence; name any unperformed rollback case.

## Selective container device access · `sec:rootserver:container-device-access`

Device access combines discretionary permissions, SELinux type enforcement, container device admission and capabilities. For a selected networking device, keep the ordinary host node usable by its legitimate host helpers and expose a separate device node with the same device identity, a narrow policy type and ACLs for selected account uids. Keep broad ``container_use_devices`` access disabled. The administrator supplies and reviews the local type, allow rules, device creation and ACL persistence; granting the capability alone is not the complete recipe.

For a rootless container, root inside ordinarily maps to the owning account uid; a payload running as a subordinate uid does not inherit that account's ACL grant. Pass the selected node with ``--device`` and only the required capability, such as ``NET_ADMIN`` for the selected network operation. Do not grant the host account ambient network administration. Namespace-local nftables operation and host module loading are different authorities: an absent legacy module path is not a reason to grant unrestricted host control.

Persist creation with restrictive base permissions and the selected ACL, including an explicit effective mask. Replaying a device-creation rule can reset the ACL mask even while named entries remain visible. Inspect effective permissions and repeat creation before the positive and negative probes (`verif:coreos:container-device-access`). A wider multi-account grant or a different SELinux-user design needs its own rehearsal rather than inheriting the result of a single-account case.

## The door · `sec:rootserver:the-door`

**What.** Select administration, application publication and recovery routes by the machine's role and record each disposition. A compute-only node may use its alias-scoped key-only SSH route and provider rescue without a local site tunnel or public application tunnel; that is an explicit role selection, not proof of either tunnel. An outbound application tunnel (`sec:coreos:tunnel`) publishes selected services and does not replace administrative access, per-account egress isolation or rescue. Where a site door is required, build it from two WireGuard layers: a root-owned provider uplink with a provider-side port forward, and the server's inbound site WireGuard listener reached through that forward. Give each tunneled loop account its own provider tunnel and route its uid through that tunnel; keep owner and rescue maintenance independent of loop egress. Produce a separately delivered roaming-client pack containing the client key, tunnel configuration, and the private endpoint coordinates. The proposed network model is described in [per-account WireGuard routing](proposals/per-user-wireguard-routing.md). The following tunnel procedure is conditional on selecting and implementing that role; it is not a prerequisite for compute-only SSH admission.

**Why.** The provider forward gives inbound reachability without publishing the site's own address, and uid-based policy routing makes egress attributable without giving staff `NET_ADMIN`. Fail-closed routing prevents a tunnel outage from silently becoming direct egress.

**Recipe.** As owner, mint server tunnel keys on the server, store uplink configuration and provider credentials root-only, set `Table = off` in account tunnel configurations, and create explicit policy rules and tables. Keep loopback and approved site-local traffic on the main table, then add a default route for each account table and an nftables kill switch that rejects that uid's internet traffic unless it exits its assigned interface:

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

**What.** Provide the registered routine Rust toolchain, nightly unless the project documents another routine designation, as management-owned tools read-only to loops or as an account-owned installation; reserve additional stable and minimum-supported-version sweeps for the release moments governed by (`conv:deployment:routine-toolchain`). Give every purpose a target directory under the loop's home, keep `TMPDIR` on disk, run all builds and rebuilding gates at the minimum scheduling priority, and maintain a per-loop bare Git hub plus disposable project and lane checkouts. These constraints come from [server execution and trust](spec/server.md) and [build and deployment topology](spec/deployment.md).

**Why.** Root-owned shared tools avoid duplicating a common compiler while private account state prevents caches and credentials from crossing boundaries (`rule:server:shared-toolchains-private-caches`). Purpose-specific targets preserve useful cache intelligence without mixing toolchains or profiles, and minimum priority keeps batch compilation from starving control and recovery services.

**Recipe.** On a compute node that supplies common C and Rust tools, declare the required development packages in the image layer and publish the system Rust installation under a root-owned prefix such as ``/usr/local/rustup``, with read-only wrappers under ``/usr/local/bin``. Keep the declared update unit and timer in the installation input; record each selected toolchain and its update provenance. A floating shared nightly can change under a running account when the selected update timer fires; an update can temporarily make component resolution fail. It supplies no per-lane hold or advance-notice guarantee. Record the resolved versions and update result, retry a transient component failure only after identifying the update, and do not call a toolchain change a source regression. Update failure also needs an actionable notification, not merely a timer that remains enabled.

Each account retains its private Cargo home and may install the project's registered pinned toolchain and other pinned build tools below its home. Select that environment explicitly before the first tool invocation. A system wrapper may force its own ``RUSTUP_HOME``: setting the variable while still resolving that wrapper is not an account override. Inspect the resolved executable, rustup home, compiler, formatter and components in the actual gate environment. Keep pinned toolchains and their caches separate from the shared installation; no loop updates a root-owned tool set. The home-local commands below illustrate a nightly selection, not an instruction to replace a project's documented designation. As the loop account, the home-local installation alternative and private work surfaces are:

```bash
rustup set profile minimal
rustup toolchain install nightly --component rustfmt --component clippy
rustup default nightly
install -d -m 700 "$HOME/.cache/tmp" "$HOME/.cache/cargo-target/DEVELOPMENT" "$HOME/.cache/cargo-target/GATES"
findmnt -T "$HOME/.cache/tmp"
```

Select any project-specific routine designation before work and use additional stable or MSRV toolchains only at their declared verification moments; do not alternate the routine toolchain to make a run pass. Create one bare transport hub and one disposable checkout per project or lane, all beneath the owning home:

```bash
git init --bare "$HOME/git/PROJECT.git"
git clone "$HOME/git/PROJECT.git" "$HOME/loops/PROJECT"
git clone "$HOME/git/PROJECT.git" "$HOME/loops/lanes/LANE"
install -d -m 700 "$HOME/.cache/cargo-target/LANE"
```

Keep each checkout's build directory and target selection distinct from other checkouts, and reuse that checkout's selected targets across its own rounds. A Cargo lock does not make one mutable target safe for unrelated trees; a purpose split stays within its owning checkout. The package cache remains account-private. Establish the selected environment before a gate, including non-Rust build tools, external programs and filesystem prerequisites required by that gate. An operating-system interpreter update can invalidate an otherwise unchanged virtual environment: probe imports and executable resolution, rebuild with the same selected package versions, and verify the replacement before retiring the prior environment.

Provision each lane checkout with repository-local Git identity and a writable `.git` metadata path inside that lane's sandbox allowance. Push reviewed host source to a named disposable input ref, force the lane checkout to that exact object, remove residual state, and prove it clean before execution. Returned commits go only to a dedicated server ref that the workstation fetches into quarantine; neither the hub nor the checkout has integration authority.

Use the declared execution/report chain (`spec:server:run-wrapper`). An ordinary server command goes through the installed wrapper; a registered gate that already owns its execution and terminal evidence runs in its exact registered form, without an extra wrapper or invented trailing report. Set priority, temporary storage and target before the first expensive child. At a wrapper boundary, require the tools-owned status, wall and space report; at a gate boundary, retain that gate's declared result and measurement evidence. An ordinary wrapped invocation is:

```bash
env TMPDIR="$HOME/.cache/tmp" CARGO_TARGET_DIR="$HOME/.cache/cargo-target/LANE" nice -n 19 RUN_WRAPPER COMMAND ARGUMENT
```

For a long job, allocate a unique run id, private append-only log and completion marker, and launch once through the declared execution chain. Put a bounded workload's termination on the node so loss of its submitting connection cannot leave an unbounded load behind. Synthetic contention belongs only in an authorized bounded rehearsal, not an attempt to reserve the shared node. Assign the result, its evidence location and deadline to the lane's Sonnet watcher through (`proto:server:remote-callback`). It owns waiting, reports completion or silence and over-budget movement by hand-back, and retains the observation basis across duties. The session decides; it runs no workstation-side watching script. Resume a live watcher by message and replace only a dead one after its surviving tool process is stopped, never by relaunching the server job merely because its watcher died.

A worker responsible for a remote round retains the detached process identity, log and terminal marker and blocks in a foreground PID-bound log reader until that marker arrives (`[TOOLS-rule:workercontracts:run-observation]`). After interruption it reconnects to the same run and resumes the same wait; transport loss is not completion and is not permission to relaunch. This completion evidence complements the assigned callback duty; it does not turn a backgrounded local wait into a surviving remote job. Report both the launch and wait forms, actual wall and final status, distinguishing the run's own resource use from a shared cgroup's totals.

Teardown is part of the lane contract. At completion or abandonment, reconcile the Sonnet watcher's hand-back with the final marker and report, return selected source only through quarantine, remove the lane's disposable checkout and target directory under explicit lane-scoped cleanup authority, and leave the hub, credentials, other lanes, and retained evidence untouched.

**Probe.** As the loop account in its actual gate environment, `rustup show active-toolchain` agrees with the project designation, and compiler, formatter, linter and non-Rust tool probes resolve the intended installations; additional stable or MSRV sweeps appear only at their declared verification moments. `findmnt -T "$TMPDIR"` identifies disk-backed storage, `ps -o ni= -p PROCESS_ID` reports the minimum selected nice value for the build and its descendants, each target resolves below the same loop home, and another loop cannot read it. From the workstation, a pushed input object matches the clean lane checkout; the wrapper emits one correct terminal report on success and failure; the Sonnet watcher detects both completion and induced silence without duplicate execution; and a cleanup drill removes only the named lane surfaces.

## Mechanical services · `sec:rootserver:mechanical-services`

The server baseline uses timers for fixed observations and fixed actions. A timer must fail loudly when blind, remain bounded and non-overlapping, report elapsed work, and never ask an agent to reinterpret a deterministic condition.

**Selected observation services.** Fixed observations can run as bounded, non-overlapping services with explicit inputs, output and failure notification. This repository does not supply a correspondence scanner executable or its units. An account's ``correspondence`` directory alone is not a working mail transport. If a separate scanner is selected, obtain or implement and review its executable and units in the tools owner, declare ownership and event classification, and test unchanged scans, administrative output, errors and delivery before enabling it. Follow the actual mail specification for mail service provisioning rather than treating an optional directory scanner as its implementation (`spec:mail:superloop-mail-system`).

**Memory containment. What.** Use kernel cgroup limits for compute workloads in the login-account hierarchy so one account cannot consume all node memory and administration stays usable when accounts reach their ceilings, with capacity kept outside the aggregate login-account ceiling for the node’s own recovery path. Give compute accounts within that hierarchy hard memory ceilings and set the aggregate ceiling below whole-machine memory. Compute work outside the login-account hierarchy needs its own memory ceiling or falls outside this containment guarantee. Arrange recovery services and administrative protection explicitly in the hierarchy; an exemption from an account ceiling is not an exemption from its parent's aggregate ceiling. Choose limits from the workload and recovery needs, not a universal percentage.

**Memory containment. Why.** Hard limits and a protected recovery path act without waiting for a userspace out-of-memory daemon. At an account's own ceiling, an unsatisfied allocation can invoke cgroup OOM; group kill treats the selected workload as one unit and can terminate its work without warning. These consequences follow the kernel's documented ``memory.max`` and ``memory.oom.group`` semantics, including their scope and exclusions, not a demonstrated production kill experiment. An OOM at the aggregate ancestor is a separate case; do not promise that it always selects the largest account or preserves every administration task. See the [cgroup v2 memory-controller documentation](https://docs.kernel.org/admin-guide/cgroup-v2.html#memory).

**Memory containment. Recipe.** Supply reviewed systemd drop-ins for the aggregate user slice and the compute-account slices within it, with ``MemoryMax=`` at both levels and ``MemoryOOMGroup=yes`` on those account slices, not on the aggregate. The kernel selects the highest-level cgroup flagged with ``memory.oom.group`` between the OOM victim and the cgroup whose limit was reached; flagging the aggregate can therefore kill every account beneath it during an aggregate or system-wide OOM. Read where sessions, the lingering manager and container payloads actually reside; setting the flag only on a user manager does not group unrelated sessions. Give recovery a usable path outside the aggregate and, where protection relies on ``MemoryMin=`` or ``MemoryLow=``, maintain the complete ancestor chain and measure effective protection rather than adding child promises that the parent cannot satisfy. Those settings protect memory against reclaim, not a process against selection as an OOM victim. See the [cgroup v2 memory-controller documentation](https://docs.kernel.org/admin-guide/cgroup-v2.html#memory) for group-kill scope and reclaim protection. Keep the aggregate below physical capacity to leave room for the rest of the system, while monitoring memory used outside that subtree too.

Do not install a pressure throttle as part of this no-swap recipe: ``MemoryHigh=`` can keep accounts and administration stalled in reclaim rather than reaching a useful terminal result. Inspect and remove an inherited finite throttle from the selected hierarchy when adopting this arrangement; inspect swap separately. The demonstrated root-full mechanism uses neither earlyoom nor systemd-oomd. A userspace available-memory floor is a named alternative, not a demonstrated root-full recipe here, and would need its own interaction and recovery rehearsal. The fictional CoreOS application example's pressure limits are not measurements of this compute-account arrangement (`rem:coreos:compute-memory-scope`).

**Memory containment. Probe.** Read the effective systemd properties and the underlying ``memory.max``, ``memory.high``, ``memory.oom.group``, ``memory.current``, ``memory.events`` and protection settings at the aggregate, account and relevant descendant cgroups. Resolve unit ``ControlGroup`` paths instead of assuming placement. Confirm which services are outside the aggregate and that the administrative account's exceptions and protection chain match the declaration. Record kernel and controller support, swap state and the absence of competing OOM daemons. This proves configuration, not survival under every exhaustion case. Rehearse containment and recovery in a bounded disposable environment before relying on kill behaviour; never exhaust production memory to turn a configuration read into a purported acceptance result.

**Container bounds.** A ``systemd-run`` memory limit around a container launcher may bound only that launcher. Use the container engine's payload memory limit, or a service arrangement whose payload cgroup actually remains inside the bounded service, such as a verified ``--cgroups=split`` arrangement. Trace the payload's ancestry and read peak usage while its cgroup still exists; if the service owns the aggregate measurement, retain it until collection. An unknown job needs a real bound on its work, not just on the client that starts it.

**Scoped disposable cleanup.** Select cleanup from measured storage consumption, not a mandatory timer interval. This repository supplies no Cargo-clean executable or units. A separately implemented service needs an explicit account and artifact class, symlink and containment checks, a live-work exclusion and reported status, duration and space before/after. It must leave source, durable data, hubs, credentials and retained evidence intact (`rule:server:disposable-build-artifacts`). Reclaimed targets make later builds cold; choose cache retention deliberately and reuse a checkout's target until that policy authorizes removal.

Measure filesystem free space as well as attributed directory usage: logical ``du`` totals on reflinked or snapshotted data do not establish physically freed bytes, and concurrent writers can change ``df`` while cleanup runs. If a run's required margin is still missing, report and stop new heavy work instead of broadening the deletion scope. A continuous storage observer is a separate optional implementation, not a service proved present by this guide.

A resident steward remains [a proposal](proposals/resident-steward.md). No steward deployment kit is supplied in this repository. Choosing a service requires its reviewed implementation, declared inputs, installation and live verification; staging files alone does not activate it. The [bootstrap example](examples/infra/root-bootstrap/README.md) lists the implementation work left to the administrator.

## Verification checklist · `sec:rootserver:verification-checklist`

Run these probes in order after setup and after any bootstrap replay. Stop at the first mismatch.

1. **Staff confinement.** `ssh -F CLIENT_HOME/ssh_config STAFF_ALIAS 'id -Z'` reports `staff_t`, and the account is absent from wheel. Any unconfined login fails acceptance.

2. **Administrative transition.** From a fresh administering login, `id -Z` reports `staff_t` and `sudo -n id -Z` reports `sysadm_t`; a controlled plain sudo path that stays in `staff_t` cannot write `/etc`. The administering console login is also confined; there is no unconfined login exception. Verify provider rescue separately from the installed policy.

3. **Alias resolution without endpoint exposure.** `ssh -G ALIAS >/dev/null` and a harmless `ssh ALIAS true` both exit zero. Store neither expanded configuration nor verbose transport output in the report; retained evidence contains only `ALIAS` and status.

4. **Selected door.** For a selected site WireGuard door, from a network outside the site, the roaming pack records a fresh WireGuard handshake and completes a key-only SSH login. A local provider listing or listener socket alone is not an end-to-end result. For a compute-only SSH route, prove the registered key login and independent rescue disposition instead; record an omitted application tunnel as not selected. Where an external SSH listener is selected, check the complete account/listener admission matrix and unchanged compute profiles (`sec:rootserver:external-ssh-admission`).

5. **Loop isolation.** As `LOOP_A`, attempts to list or read `/var/home/LOOP_B`, its `.ssh`, cache, target, hub, and workspace fail. Ownership and SELinux agree; a discretionary-permission failure alone is not used to excuse a wrong label. Test fresh SSH and lingering-manager temporary views, quota limits and inventory coverage (`sec:rootserver:account-temporary-storage`). Record process visibility separately through both kernel and manager interfaces; home privacy does not establish process privacy (`sec:rootserver:process-visibility`).

6. **Toolchain and hub reachability.** As each loop, the designated compiler, formatter, lint tools and gate dependencies resolve from the declared shared or account-owned environment; the loop can fetch its bare hub and force a clean disposable checkout to the declared object; other loops cannot write that hub or checkout; and the workstation can reach it by alias without exposing coordinates.

7. **Selected services.** Compare installed and enabled units with the declared inventory, then test their actual work and failure notification. A timer being active does not prove its service succeeds. Optional scanners, cleanup, observers, door self-checks and beacons are named as absent until implemented, selected and verified; no missing kit is reported green.

8. **Memory-containment evidence.** Read account and aggregate hard ceilings, group-kill scope, the unthrottled no-swap selection and the recovery path outside the aggregate. Check effective cgroup placement and inherited settings, including container payloads. Record configuration evidence separately from any bounded exhaustion rehearsal; no production kill experiment is implied.

9. **CoreOS deployment and packages.** `rpm-ostree status` names the selected stable deployment and requested layered packages; distinguish the booted image from a staged layered image and an apply-live filesystem. `ostree admin status` identifies the actual booted index before pinning it; never assume index zero is booted. Probe the required programs with `rpm -q PACKAGE` and their harmless version commands. Before staging, check boot-filesystem space for retained and new deployments. After a controlled reboot, verify that the intended layered deployment is booted and the known-good rollback remains pinned; then repeat toolchain, interpreter-environment and rootless-container smoke tests (`alg:coreos:prepare-update`).

10. **First boot and updates.** Ignition runs in the initramfs of the first boot, so read its records there with `journalctl -b BOOT --identifier=ignition --all`, where `BOOT` is the first boot listed by `journalctl --list-boots`; then read `systemctl status identity-increment.service` and the identity unit journal. Require completed provisioning and successful policy activation; classify warnings from their effect rather than accepting every log error or rejecting a known benign partition re-read alone. `systemctl is-active zincati.service` must succeed after layering; read its journal and the declared periodic strategy/window under ``/etc/zincati/config.d``. An active unit alone does not prove the intended window or a successful scheduled update.

11. **Firewall, firmware and boot time.** `systemctl is-active nftables.service sshd.service`, `sudo nft list ruleset`, `getenforce` and `systemctl --failed --no-legend` must agree with the selected configuration. Record ``/sys/firmware/efi`` presence, the selected Secure Boot probes where applicable, and TPM availability without treating an absent device as a passing security feature. Test peer-account loopback access, selected external listeners and network-denied workloads separately (`sec:rootserver:account-networking`). Measure reboot command, observed down, ping and verified installed-system SSH separately; distinguish rescue SSH by host key. Set the alarm from that board's recorded wall and margin (`obs:coreos:reboot-alarm`).

12. **Node gate and confinement frictions.** Run the repository's complete gate on the node with its declared tools and record the terminal result and resource deltas. From an unprivileged confined login, test ordinary rootless Podman, a label-disabled or privileged container, and Toolbx creation, execution and a home write. Read both AVC and SELinux error records with `ausearch --input-logs -m AVC,USER_AVC,SELINUX_ERR -ts boot </dev/null`; retain a denial as a finding before deciding whether it is an expected probe effect or a missing authorization.

Record each expected result, exit status and wall duration in the private acceptance record. An omitted role-specific service is named with its disposition; a skipped applicable probe is a blocking finding, never an implicit pass. These are deployment instructions, not a fresh live acceptance; the register below states what each kind of evidence establishes and what remains to be proved separately.

**Register (Acceptance evidence and its limits)** · `reg:rootserver:recorded-fcos-probe-basis`

The guide specifies what an installation must check; it supplies no live acceptance for a reader's machine. Keep results in the private acceptance record, with source identity, actual execution context, status and wall. A successful narrow probe does not discharge a different recovery or isolation claim.

|Evidence|What it establishes|What remains separate|
|--------|-------------------|---------------------|
|Fresh key login and explicit administrative transition|The tested admission and domain transition|Independent rescue and all other account/listener combinations|
|Mounted identities and private directory probes|The observed placement and ownership|Missing-device admission, quota exhaustion and data restoration|
|Effective cgroup settings|The configured hierarchy and bounds|Exhaustion outcomes and continued recovery access under pressure|
|Rootless and selected privileged-container tests|The exercised execution path|Every other label, device grant and payload identity|
|Complete output with successful status|The observed command result|An empty output path or unobserved background completion|
|Staged packages, apply-live result and booted identity|Each distinct deployment state|A completed scheduled update and recovery of all services|
|Pinned image and free boot capacity|An available image rollback candidate|Restoration of mutable configuration and durable data|
|Bootstrap replay with no selected-state change|Convergence of the exercised input set|Missing mechanisms, roles or failure cases|
|Gate result over an exact source object|That gate's result for its tools and environment|Unselected services, another tree or a later toolchain update|

## Recovery · `sec:rootserver:recovery`

**What.** Keep one private registry row for the new server. It records the owner and classification; alias roster; current capability and restriction audit with freshness; account classes, uid allocations, and key-reference custody; storage, temporary, toolchain, target, hub, and wrapper selections; door and routing inventory including private endpoint and grant state; enabled mechanical services; rollback-pin status; bootstrap source identity; and replacement notes. The row references secret material but never embeds it, and it never ships in the public pack. Registry scope and failure-closed behavior are defined in [server execution and trust](spec/server.md).

**Why.** Recovery needs current selections but must not turn a public guide into an instance inventory. The server is replaceable; the trusted host holds bootstrap logic, reviewed source, account declarations, public keys, secret references, client packs, and the evidence needed to reproduce it.

**Recipe.** Keep the known-good ostree deployment pinned through every lock-out-class change and a deliberate observation window. If routine SSH fails, try the same confined administering identity at the console. If policy prevents its transition, use the provider rescue protocol (`proto:coreos:rescue`) and inspect the installed system through the console or a bounded replica. Verify the rescue host key independently; a one-boot activation is consumed when rescue boots and must be renewed for another rescue boot. Repair only the reviewed configuration or select the pinned deployment. Remember that `/etc` and `/var` persist across deployment changes, so restore reviewed configuration bytes explicitly rather than assuming an image rollback reverses them.

For replacement, start with an empty host and the private registry row, validate ownership and freshness, install the platform baseline, restore the confined administering login and the independent provider rescue path, transfer the reviewed bootstrap program and declared inputs from the workstation, and reconcile accounts, access, storage, toolchains, hubs, doors, and services in this guide's order. Repopulate hubs only from reviewed workstation source, force disposable checkouts to declared objects, and run the complete verification checklist. Surviving bytes do not replace host-held bootstrap inputs. Declared durable data may be carried directly to the replacement as server data (`rule:server:host-is-restore-source`); preserve node-only references and evidence without promoting them to host authority. Material outside that class that must be kept returns through quarantine and review, as does any material returned to the trusted host. Report bootstrap completion separately from durable-data recovery or loss.

**Probe.** Perform a dry-run bootstrap against the converged machine and require no duplicate account, key, hub, route, timer, or permission broadening. Exercise the provider rescue path and confirm the rollback entry is selectable before unpinning it. Finally, prove from a clean staging environment that host-held inputs alone can recreate a loop account, its alias-scoped access, disk-backed surfaces, exact hub input object, wrapper report, and selected services without reading the predecessor server for bootstrap inputs. Separately prove recovery of declared durable data and the off-node copy, including ownership and application consistency; successful account reconstruction alone is not data recovery.
