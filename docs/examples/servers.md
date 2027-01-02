# Example server registry · `reg:exampleservers:fictional-server-registry`

Reading order and parent: (`guide:examples:instance`).

This is a complete example of the instance repository's `servers.md` document. Every server and fact below is fictional; no endpoint, port, credential, or expiry value describes a live system.

## Alias discipline · `sec:exampleservers:alias-discipline`

Server names are locally meaningful bird names represented in ASCII. Repository prose uses `<bird>-<account>` aliases and `<bird>-root` for management, while addresses and transport details live only in the operator's SSH configuration.

## Server registry · `sec:exampleservers:server-registry`

|Name|Location|Specs|Restrictions|
|----|--------|-----|------------|
|`sagofink`|fictional island laboratory|fictional four-core host, ample memory, solid-state storage, immutable operating system|Persistent build host. Aliases include `sagofink-root`, `sagofink-orchestration`, and `sagofink-public`; all access is key-only and account-scoped.|
|`mondreiher`|fictional mountain observatory|fictional twelve-core host, accelerator, redundant storage, enforcing mandatory access control|Persistent accelerator host. Aliases include `mondreiher-root`, `mondreiher-analysis`, and `mondreiher-public`; the showcase account has no administrative authority.|

In a fictional check on 2099-02-01 on `sagofink`, ordinary loop accounts could read no process names, command lines, environments or other per-process contents of other ordinary loop accounts through the process filesystem or the service manager. The laboratory's job display, a platform service that reads the process filesystem with its own authority, showed them the process names of those peers' running jobs because it listed all loops' jobs together. It withheld command lines, environments and all other per-process contents.

## Storage selections · `sec:exampleservers:storage-selections`

The following fictional selections illustrate the fields to complete privately; they do not assert that a target layout has been installed. Record design status and observed mount identities separately. Transport coordinates remain in client configuration, never in this table.

|Class|Example selection|Evidence to retain privately|
|-----|-----------------|----------------------------|
|Recovery core|Mirrored system with independently reachable rescue|Mounted identities, mirror state, retained deployment capacity and rescue result|
|Durable account data|``/var/home/analysis/.var`` on a mirrored durable filesystem|Filesystem identity and source root, ownership, retention authority, off-node copy and restore result|
|Working data|Remaining account home on single-copy storage|Backing filesystem, free bytes and inodes, account budget and disposable classes|
|Temporary data|Private disk-backed ``TMPDIR``; literal ``/tmp`` handled separately|Session mount view, quota evidence and cleanup policy|
|Accounting|User quotas on shared root. Separate XFS projects for each account's trees on the shared pool. Boot and firmware assigned to the system alone. The system's runtime filesystem ``/run`` is shared and excepted because no setting open to the installation enables quotas. Session and container memory filesystems each assigned to the one account they serve, measured by their own usage.|Identifiers, methods and current usage. For boot and firmware the date, coverage, method and result of the search for paths open to compute accounts. For ``/run`` its type, path, what mounts it, ground and mount size. For sessions the size per instance and for containers the effective memory ceiling per account.|

Record failure cases as untested until exercised. A planned mount is not a mounted filesystem; a quota is not reserved space; a mirror is not an off-node copy.

## Network and admission selections · `sec:exampleservers:network-selections`

|Policy surface|Fictional selection|Acceptance evidence|
|--------------|-------------------|-------------------|
|Administration|Key-only account-scoped alias and independent rescue|Fresh administrative login, confined transition and rescue check|
|External compute admission|Separate listener for the selected contributor class|Full effective-profile comparison and positive/negative account/listener matrix|
|Local service|Loopback plus application authentication or account-aware filtering|Owner access and peer-account rejection; loopback alone is insufficient|
|Application publication|Declared allocation and firewall admission|External application probe; binding authority checked separately|
|Egress|Declared direct or selectively tunneled path|IPv4/IPv6 payload probes and tunnel-loss disposition where selected|
|Network-denied work|Verified container namespace and inherited-socket selection|Connection failures plus successful isolation setup, not merely accepted unit properties|

The private access configuration holds concrete listener coordinates and routes. The registry records policy ownership, configuration references, current verification and unresolved cases without exporting endpoint values. A listener allocation is not exclusive bind authority.
