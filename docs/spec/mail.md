# Superloop mail system · `spec:mail:superloop-mail-system`

Reading order and parent: (`reg:assembly:specification-assembly`).

The superloop mail system is the single correspondence system for every loop and every separate worker on a host; an in-harness subagent acts as its loop (`def:lanes:host-worker`). It replaces the letters system, including its separate worker transport. This part owns mail identity, storage, delivery and notification; dispatch and instruction authority remain with (`rule:architecture:charter-plus-brief`) and (`rule:architecture:audience-separation`). Every label minted here has area `mail`.

The sending and receipt form in this part governs a host after its coordinated conversion under (`proto:mail:migration`). Until conversion, the installed transport remains governed by the pre-conversion contract in release v0.5.0: ``docs/spec/mail.md`` and its transport-dependent provisions in ``docs/spec/lanes.md``, ``docs/spec/dispatch.md``, ``docs/spec/hooks.md`` and ``docs/commit-signing.md``, with their existing activation conditions. That release is identified by commit ``9e083d2a5e28baf6b8594411bc686b44b6eb5679``. Adoption installs nothing and releases no unresolved old transaction; it does not certify compliance of an installed implementation. The authorization rule (`rule:dispatch:authorization-names-latest-read-back`) applies under either transport. The decisions below accept losses for the converted form, not permission to weaken the pre-conversion service early.

## Domain and names · `sec:mail:domain-and-names`

**Definition (Letter)** · `def:mail:letter`

A letter is an uninterpreted finite byte string, including an empty string. Text encoding, headers, subject, line count, syntax and meaning impose no admission constraint except while an instance enables the temporary installation-period binary OpenPGP framing check (`rule:mail:refusal`); disabling that check restores this uninterpreted admission contract without changing letter bytes. All metadata lives outside those bytes, in filenames and, for authority-bearing exchanges, the receipts under (`def:mail:records`). Delivery preserves every byte; it neither decodes a body nor prepends an envelope. A regular file carries the letter; file-kind and publication checks protect transport, not content.

**Definition (Letter size constant)** · `def:mail:maximum-letter-bytes`

`MAX_LETTER_BYTES = 1048576` is the inclusive byte-size bound on one submitted letter. The service bounds its read to this value plus one byte and refuses overflow, including growth after a size observation. One MiB permits substantial correspondence while bounding a delivery's buffering and copy cost; larger artifacts travel by reference in a letter, without giving that reference authority. Apart from the temporary framing check (`rule:mail:refusal`), this is the only content limit.

**Definition (Address)** · `def:mail:address`

A loop address is its exact registered name, `LOOP`. A worker address is `LOOP+WORKER`, qualified by the loop that gave it birth. These names are case-sensitive ASCII tokens under (`lang:mail:names`); there are no aliases, implicit current-loop recipients, external addresses or path-valued recipients. Qualification separates loop names from worker names and lets different loops choose the same worker name without ambiguity. The sender address is derived from the registered outbox being serviced, never supplied by the body or an outgoing filename.

**Register (Identity name grammar)** · `reg:mail:identity-names`

This is the single normative name register cited by both the host loop registry validator and the mail grammar. Loop names and worker birth names use the same production: a nonempty sequence of lowercase ASCII letters, digits or hyphens whose first byte is a letter or digit, with no lexical length bound. A leading hyphen is excluded because every inbox and sent filename begins with an address, and ordinary `ls`, `cat` and `mv` would read such a name as an option. A loop name does not begin with `sending-` or `receiving-`; a worker birth name has no such restriction because its address begins with its loop name. The registry, launcher and mail parser apply this register without independent identity restrictions.

```abnf
name = (%x61-7A / %x30-39) *(%x61-7A / %x30-39 / %x2D)
```

|Identity|Production|Consumer|
|--------|----------|--------|
|Loop name|`name`|Host loop registry and mail address resolver.|
|Worker birth name|`name`|Loop worker directory, birth launcher and mail address resolver.|

**Language (Mail names)** · `lang:mail:names`

The ABNF below fixes ASCII bytes, using numeric terminals for case-sensitive literals. `name` is imported exactly from (`reg:mail:identity-names`); `DIGIT` is defined here, and repetition and alternation have their ordinary ABNF meanings. `RECIPIENT` and `SENDER` both use `address`. A final-name instant has exactly the form `YYYY-MM-DDTHH:MM:SS.mmmZ`, with three fractional digits, uppercase `T` and trailing uppercase `Z`.

```abnf
DIGIT = %x30-39
lower = %x61-7A
loop = name
worker = name
address = loop [ %x2B worker ]
slug = 1*64(lower / DIGIT / %x2D)
letter-suffix = %x2E.6C.65.74.74.65.72
outgoing = address %x2E slug letter-suffix
incoming = address %x2E delivery letter-suffix
sent-name = address %x2E delivery letter-suffix
delivery = 4DIGIT %x2D 2DIGIT %x2D 2DIGIT %x54
           2DIGIT %x3A 2DIGIT %x3A 2DIGIT %x2E 3DIGIT %x5A
```

`delivery` additionally denotes a valid Gregorian UTC instant in years 0001 through 9999, hours 00 through 23, minutes and seconds 00 through 59, and milliseconds 000 through 999. Leap-second spelling is not used: delivery waits for a representable instant. Numeric ABNF permits parsing before calendar validation. Slugs sort by unsigned ASCII byte order, independent of locale; a sender uses fixed-width numeric prefixes when it wants numeric order. Names exclude dots, slashes and plus signs so the address and slug boundaries are unambiguous; the timestamp's dot belongs to the timestamp. No normalization or case folding occurs. Filesystem component and path limits are storage constraints, not a second name grammar: provisioning and submission must report an explicit unavailable endpoint or unrepresentable full filename when the backing filesystem cannot store a valid name. They must never truncate, hash, alias or silently reject it as lexically invalid; name alignment does not promise that a finite filesystem stores arbitrarily long components.

Sending work uses `sending-NAME`, where `NAME` is the outgoing basename; receiving work uses `receiving-SENDER.SLUG.letter` within the recipient inbox. These are work names, not incoming or sent letters. The loop-prefix exclusion in (`reg:mail:identity-names`) keeps them separate. Inbox and sent final instants are selected independently under (`rule:mail:delivery-order`); neither filename refers to the other or supplies an authority receipt time.

**Definition (Mail folder)** · `def:mail:folder`

Before worker-arrival activation, all mail resides beneath the host's loops root `~/.var/loops` (`rule:environment:home-paths-from-tilde`). A loop's folder is `~/.var/loops/LOOP/mail`; a worker's is `~/.var/loops/LOOP/workers/WORKER/mail`. Each folder contains exactly the five directories below. Authority receipts and other service state are outside these folders; a worker receives only its own receipt view under (`rule:mail:box-mount`). Under (`rule:lanes:worker-arrival-activation`), a host worker's mailbox is inside its workspace (`def:lanes:host-worker`); its location is a trusted registration binding, not a path supplied by a letter. The loop and boxed-worker locations remain as specified. Every actor has its own mailbox; the service receipt store is not a shared mailbox. `draft` and `read` names have no mail grammar beyond the filesystem's single-component constraints.

|Directory|Letter name|Use and transition|
|---------|-----------|------------------|
|`draft`|Unstructured|The actor composes bytes here, then closes the file and atomically renames it into its own `outbox` with a valid outgoing name.|
|`outbox`|`RECIPIENT.SLUG.letter`|Submission to the service; the actor does not modify a published letter while it is queued. The source stays at this name under service ownership while sending, then moves through its `sending-` marker to its final sent name after delivery.|
|`sent`|`RECIPIENT.DELIVERY.letter`|Completed sender-owned bytes; service-owned `sending-` entries are distinct unfinished work, not sent letters.|
|`inbox`|`SENDER.DELIVERY.letter`|Recipient-owned incoming bytes; ignore unfinished `receiving-` names. Read completed letters or move them into `read`.|
|`read`|Unstructured|The recipient chooses a noncolliding name when moving a letter from `inbox`; this is the durable read history and the destination for migrated letters.|

A sender uses an exact registered recipient address (`def:mail:address`) and confirms that a submission reached `sent` or was refused; queueing in `outbox` is not delivery.

**Decision (Unfinished delivery names are visible)** · `dec:mail:unfinished-delivery-names-visible`

Hidden sending work and final naming at delivery are not promised. Reserved work prefixes are visible and naming can follow giving (`def:mail:folder`), (`proto:mail:deliver`). This tradeoff is accepted: readers ignore those prefixes, and an empty marker is not a sent letter.

**Invariant (Authority follows sender role)** · `inv:mail:data-not-authority`

Authority follows the sender's role, not the mail transport. A letter from a worker's own loop steers that worker at any moment of the run: it redirects, narrows, widens or corrects the task as the next step's brief, within (`rule:architecture:charter-plus-brief`). The sender must be established as that worker's principal through service delivery evidence, not merely claimed in a filename or body. Every other letter, including another loop's letter to the worker, another worker's letter and all loop-to-loop correspondence, is data, never authority. Neither kind bypasses a hard charter rule, grants a trusted verdict or automatically resumes a paused lane. Returned server material remains data under (`rule:architecture:server-results-are-data`).

For an activated host worker, mutable endpoint and local loop-key bindings have the limitation in (`def:lanes:host-worker`). The role rule does not turn that evidence into proof of exclusive authorship or make a signature a grant of authority. A filename, matching key name or good signature alone is not a substitute for the required principal and delivery checks.

**Protocol (Briefing and steering over mail)** · `proto:mail:round-transport`

Under (`rule:lanes:worker-arrival-activation`), the first brief is delivered before launch. Trusted launch bindings and standing instructions select one receipt-verified letter for this worker and dispatch (`req:lanes:worker-arrival-instructions`). A unique selection is required, not a promise that transport produced no duplicate. Neither a first inbox entry nor a body claim selects a brief. The incoming first brief precedes key creation and enrollment; exact bytes and their binding are retained as evidence, not a second instruction source. Missing or unverifiable initial delivery follows (`proto:lanes:fresh-launch`) without task work or an indefinite wait.

The loop sends steering through its own outbox. Before resume, the launcher checks the protected receipt, the principal and lifetime pair, and the exact bytes it selects under (`def:mail:records`). It binds the receipt reference and service time, sender, recipient, selected inbox name, step, length and digest to the reservation and retains `step-<step>.txt` beside the round brief. It supplies that bound name on resume. A missing, moved or mismatched selected letter blocks resume until reconciled with the worker or replaced by a new instruction; matching text alone is not a selection rule.

The launcher's ordinary resume authorization remains required. A running worker reads its inbox between commands and checks its own protected receipts locally; its read-back wait is an in-round wait, not an automatic launcher resume. It establishes enrollment delivery from the matching worker-to-loop receipt, not a sent-looking file. Where signing is active, the endpoint signature check is additional. The gate retains its audit, order and explicit authorization (`proto:dispatch:read-back-gate`). A copied genuine instruction retains its authenticated words but is not a new proceed or permission to repeat a step.

Notices grant no authority. A delivered instruction is corrected by a new steering letter, not erased. Legacy `send-letter`, `withdraw-letter` and `launch --round` letter-file selection remain retired; the old reservation `letters` schema is replaced by the mail binding with no compatibility reader. Driver brief and step copies remain evidence. Provisioning and migration are not alternative instruction transports.

## Identity and directories · `sec:mail:identity-and-directories`

**Rule (Worker birth name)** · `rule:mail:worker-birth-name`

The creating loop assigns a worker name under (`lang:mail:names`) when it creates the worker's home, before the first harness process starts. It binds every separate worker, boxed and, under (`rule:lanes:worker-arrival-activation`), host; an in-harness subagent acts as its loop and needs no separate birth (`def:lanes:host-worker`). The name is unique within that loop and stable for the worker's whole life across process exits, rounds, provider resumes and box replacement that preserve worker identity. A replacement dispatch with a new worker gets a new name. Names are never reused: the loop retains retired entries, so delayed mail cannot reach a different worker. A name identifies a mailbox, not standing authority or a permanent agent role (`def:architecture:worker`).

**Rule (Worker uid lifetime)** · `rule:mail:worker-uid-lifetime`

A boxed worker's uid is reserved exclusively for its lifetime; before worker-arrival activation this exclusive reservation applies to every separate worker. Under (`rule:lanes:worker-arrival-activation`), host workers share their loop's reserved workers uid (`def:lanes:host-worker`), and ending one birth does not release that identity while another birth or surviving process still uses it. Resume preserves the lifetime binding. Retirement reconciles worker processes, private-key deletion before any home files pass into retained custody (`inv:signing:lane-key-custody`), custody of surviving retained files, actor access, configuration and protected lifetime evidence. Plain workspace removal needs no prior retirement procedure: removed mail and files are recorded as lost rather than claimed transferred, and surviving processes, private material and surviving sending work must still be reconciled without claiming exactly-once recovery. An interrupted retirement keeps the relevant reservation until reconciliation is durable; process exit or pathname absence alone releases nothing. For an exclusive boxed uid, release additionally requires drained processes, transferred retained custody and revoked reusable access; a shared host uid is released only after all its uses meet the corresponding conditions.

Under activated worker arrival and signing, normal worker end also requires the loop to apply the supplied key-no-longer-used certificate to the public key in its own key home and retain that public key retired (`inv:signing:lane-key-enrollment`). The certificate arrives with enrollment rather than becoming a last-minute prerequisite to workspace removal.

A later worker may reuse the numeric uid after that completed retirement, but receives a fresh birth name and reservation identity. It inherits neither the old address nor authority over retained files or protected receipts. Birth names and retired entries remain permanent under (`rule:mail:worker-birth-name`); numeric uid equality is never evidence that two worker lifetimes are the same. Allocation and recovery reconcile protected lifetime receipts with configuration before making a uid available again (`req:mail:worker-birth`).

**Definition (Loop configuration)** · `def:mail:loop-configuration`

The loop uid owns `ENTERED_HOME/.config/mail/loop.toml`, where `ENTERED_HOME` is the loop's private entered home, `~/.var/loops/LOOP/private` on the host. Thus its host path is `~/.var/loops/LOOP/private/.config/mail/loop.toml`, not a file beside host-owned box settings. This one TOML file declares its worker directory and the directed worker-to-worker whitelist. It is loop configuration, maintained by that loop and its trusted birth launcher, not a user-maintained or operations-maintained roster. Before worker-arrival activation its mail schema is `mail.version = 1`; `workers` is an array of tables with exactly `name` and `state`, where state is `active` or `retired`; `mail.allow` is an array of tables with exactly `from` and `to`, each a worker birth name in this file. Other loop configuration may coexist outside these reserved keys. Empty arrays are explicit, duplicate worker names or duplicate edges are invalid, and unknown mail fields, dangling edges or nonconforming names invalidate the mail configuration. The following fictional shape permits one direction only under that schema:

```toml
workers = [
  { name = "producer-01", state = "active" },
  { name = "reviewer-01", state = "active" },
]

[mail]
version = 1
allow = [
  { from = "producer-01", to = "reviewer-01" },
]
```

After (`rule:lanes:worker-arrival-activation`), the loop-owned configuration carries or authoritatively derives each worker's execution form, exclusive or shared identity and trusted workspace/mailbox bindings. Their representation is an engineering decision; no additional keys or schema are selected here. Complete validated publication and fresh snapshots remain required, so the one-command birth interface does not waive serialization.

The file and its configuration directory are owned by the loop uid; only that uid writes them, with the birth launcher operating through the loop entry. A named POSIX ACL grants the mail service's mapped uid read access on this one file and search-only access on the required ancestors, with no directory-list permission or access to sibling private files. The ACL mask must preserve those effective permissions. A per-file ACL is chosen over a shared group or default directory ACL because it does not expose other private material or grant access to future files. Before atomically replacing the configuration, the loop validates the full contents, sets the replacement inode's loop ownership and service read ACL, and verifies ancestor traversal; replacement must neither lose service access nor widen it. The service reads a fresh complete snapshot at each delivery decision without relying on a cached grant after replacement. Missing, unreadable, invalid or untrusted configuration refuses the affected worker delivery. Retirement is an atomic state change; birth names and retired entries are retained for the loop's lifetime. Recovery restores the loop-owned configuration from its backup and reconciles it with provisioned homes before delivery resumes; absence never means an empty permissive whitelist (`rule:architecture:stable-constraints-govern-registries`).

The bounded service view must observe complete replacements without exposing private siblings. A pinned old configuration inode is not a fresh snapshot. Trusted provisioning refreshes the allowed view before a newly registered endpoint becomes usable; it does not create a second registration authority. Selected registry values remain captured in execution evidence under (`rule:architecture:stable-constraints-govern-registries`); dropping transaction records does not waive that rule.

**Protocol (Recipient resolution)** · `proto:mail:resolve`

1. Parse the exact address under (`lang:mail:names`). Resolve its loop only in the existing host superloop directory, `~/.config/loops/registry.toml`, whose registration authority and loop identities remain unchanged.
2. Derive `ENTERED_HOME/.config/mail/loop.toml` solely from the loop registry row's registered loop home and uid: the entered home is that loop home's `private` tier. Verify the file's loop ownership and service ACL through opened descriptors, never search host configuration directories or accept a worker-supplied path. For a qualified address, resolve its worker only in this file, requiring an active entry. A loop address needs no worker lookup. Resolve the mail path from the registered names or the activated host form's trusted location binding under (`def:mail:folder`), never from a body, symlink, search path, run directory or another address book.
3. Establish sender identity from the opened, provisioned outbox. For a worker sender, require its active birth entry and require that the recipient loop is its own superloop. A worker may send to that loop itself without a whitelist edge; any worker recipient additionally requires the exact directed `from`/`to` edge, including self-mail. A loop sender may address any registered loop or active worker.
4. Recheck that the selected registry snapshots and endpoint identities remain current at source takeover; serialize configuration updates against that decision or retry on replacement. A running attempt keeps its validated bindings; a later change does not undo delivery. An open source merely waiting for a lease is not a running attempt.

These two directories are the only recipient resolution sources. Receipts cannot register an address or supply a missing grant. Missing, ambiguous or invalid global registration fails closed for the affected resolution. No worker can relay outside its estate by naming another loop; a receiving loop's later decision to send new mail remains its own act.

**Rule (Ownership and confinement)** · `rule:mail:ownership`

The service runs as a dedicated subordinate uid in the host session's user namespace, distinct from every loop and worker uid, with its uid and mapped groups reserved without overlap. No host system account or host-root daemon is required. Unreserved identity collisions and prohibited peer access block activation; the same-loop host-peer exception applies only under (`rule:lanes:worker-arrival-activation`).

The service retains `CAP_CHOWN` and `CAP_SETUID` in the host session’s user namespace. Sending uses the sender’s filesystem identity to obtain the exclusive lease, then restores the service’s filesystem identity. The filter admits the identity-changing call, not its target: within the view the service can take any mapped actor’s filesystem identity and change ownership of writable files. Its real, effective and saved process identities and groups remain fixed. Its view contains each registered mailbox’s outbox, inbox and sent; service receipts, lock and operational files; registration, allocation and configuration inputs read-only; and required runtime support read-only. Nothing else is admitted. Draft and read contents, private credentials, unrelated workspaces, other actors’ processes and external communication routes remain outside its reach (`rule:environment:private-credential-custody`). Paths and inherited handles must preserve that boundary. Failure to establish it refuses activation.

For isolated mailboxes, protected roots and ancestors cannot be replaced by the actor. The service owns sticky outbox, inbox and sent directories; actor-specific mapped groups or narrow ACLs allow their intended use without peer membership. The actor owns draft, read and completed letter files. Taken sources, markers and unfinished receiving files remain service-owned and actor-inaccessible. Opened-object checks and the held exclusive lease protect sending work (`rule:architecture:opened-object-identity`). No overwrite is permitted except moving the checked source over its own marker after delivery.

Receipt directories and files are service-owned, without actor write permission. Provisioning binds one directory to each worker lifetime. A box can read only its own; a host worker can read the path supplied by trusted provisioning. Shared-uid host siblings can also read that group's receipt metadata. They cannot alter it, create a service-owned receipt there or establish a different lifetime merely by substituting a pathname. Verification checks the protected directory binding, opened objects, principals, lifetimes and exact bytes under (`def:mail:records`). It returns no authority from an unrecorded local insertion and never generates a receipt to repair one.

The shared-identity and plain-removal limitations remain (`def:lanes:host-worker`): endpoint evidence identifies a registered mailbox, not an exclusive authoring process. They grant no access to other loops or their private credentials. The required confinement of the now-capable service is distinct from optional mandatory-policy hardening of actors' mailboxes; any privileged setup is declared and tested explicitly.

**Decision (Completed files are actor-owned)** · `dec:mail:completed-files-are-actor-owned`

Protection of completed files against their holder’s edits is not promised. Actors own those files; receipts check authenticated bytes (`rule:mail:ownership`), (`def:mail:records`). This tradeoff is accepted: ordinary history may be changed or removed, while changed instruction bytes fail receipt checking.

**Decision (Bounded service powers are accepted)** · `dec:mail:bounded-service-powers-accepted`

A capability-free service is not promised. Ownership and filesystem-identity powers operate only inside the complete boundary of (`rule:mail:ownership`). This tradeoff is accepted: the filter admits any mapped filesystem identity, so the view bounds its reach; the powers without that boundary are unacceptable.

**Rule (Worker box mount)** · `rule:mail:box-mount`

The launcher mounts that worker's mail folder read-write at `/mail` and separately mounts only that worker lifetime's service-owned receipt directory read-only. Trusted launch context identifies both bindings before the first brief is read. Read-write describes mount capability, not permission to write every directory: (`rule:mail:ownership`) still governs every operation. The box receives no ancestor bind, peer mailbox, loop mailbox, service state beyond that receipt view, configuration file, inherited descriptor or host escape that reaches another mail folder. Its namespace privileges cannot remount or bypass the host enforcement. The same worker gets the same folder on resume; a new worker receives a distinct folder and isolated identity. Ordinary `ls`, `cat` and `mv` operate on `/mail`; no mail-reading API or custom mailbox shell is required.

The receipt view supplies only metadata for the worker's exchanges with its own loop, never a peer receipt tree or payload-reading API. Provisioning and the launcher validate the opened mount sources and their custody. A worker-supplied path cannot establish the receipt binding.

**Ansatz (Filesystem-only provenance)** · `ansatz:mail:discretionary-modes`

Rejected: treating an ordinary inbox or sent filename, owner or mode alone as proof of the principal's words. Directory access permits local insertion and completed letters can be copied or changed. Separate identities protect isolated actors, sticky directories protect sending work, and protected receipts establish principal, lifetime, bytes and service time. Checking a receipt's trusted placement and ownership is not treating an ordinary service-owned source as a receipt. The bounded service view is required because of its retained capabilities, not because mandatory policy by itself supplies provenance.

## Delivery service · `sec:mail:delivery-service`

**Definition (Service responsibility)** · `def:mail:service`

`superloop-mail` and its host-session user unit deliver registered outbox bytes with sender copies and receipts for exchanges between a worker and its own loop. They do not interpret letters beyond the optional framing check, select tasks, resume workers, synthesize replies or judge signatures. One service-owned exclusive lock admits one writer for the whole host mail estate; provisioning and migration do not become alternative correspondence transports.

Host delivery obeys (`inv:nodemail:sent-follows-delivery`), without importing node addresses, recipient policy or its data-only role rule. Host resolution supplies its own grants, endpoints and lease entry to the common sending sequence. Receipts preserve the authority evidence required by (`inv:mail:data-not-authority`); they are not a transaction journal or a general delivery history.

**Rule (Delivery order and clock)** · `rule:mail:delivery-order`

Within each finite observed sender queue, eligible submissions are attempted in `(SLUG, RECIPIENT)` byte order. New submissions join a later queue. A refused or blocked candidate does not indefinitely block later eligible mail. There is no promised order across senders or interrupted attempts and no mandatory round-robin schedule.

Final names use the actual UTC millisecond form in (`lang:mail:names`). Inbox and sent names are selected separately. A taken name waits for another representable clock millisecond; nothing is replaced. There is no global persisted watermark or promise that times remain unique after old names leave a directory. A rollback, unavailable clock or exhausted representable year is a logged service condition; a name requiring unavailable or unrepresentable time waits.

Authority receipt time has a different purpose. Within each worker lifetime, in both directions, the service chooses the greater of current UTC and one millisecond after the newest committed receipt. That receipt is the retained memory; no separate watermark is needed. It is an ordering time and can lead physical UTC after rollback. Allocation and commit are serialized by the single writer. Unavailable UTC or an unrepresentable next time blocks receipt publication and is logged. Missing or damaged required receipt history blocks the affected authority exchange; it is not permission to restart the order. Receipt retention and restore preserve this memory under (`def:mail:records`).

**Decision (Sender fairness is not promised)** · `dec:mail:sender-fairness-not-promised`

Round-robin service and fairness between senders are not promised. Sender-local slug order remains (`rule:mail:delivery-order`). This tradeoff is accepted: a busy account may delay another; fairness scheduling is deliberately not required by the delivery guarantee.

**Decision (Delivery names have no global order)** · `dec:mail:delivery-names-without-global-order`

A never-reused global instant and a timestamp shared by both copies are not promised. Final names are independent, and receipt times order one worker lifetime (`rule:mail:delivery-order`). This tradeoff is accepted: neither name identifies the other copy, and logical receipt time is not independent proof of a physical delivery instant.

**Protocol (Delivery and sender completion)** · `proto:mail:deliver`

Resolve and authorize under (`proto:mail:resolve`). Inspect the source through opened directories: valid name, regular file, correct owner, one link, readable bounded bytes and trusted endpoints. Refuse symlinks, source substitution and prohibited cross-actor access; the declared same-loop host-peer exception remains. Apply the optional framing check without judging a signature. Outbox and sent must support the source's atomic rename, and the receiving file must be on the inbox filesystem. Crash-consistent atomic rename and durable file and directory sync are activation prerequisites; unsupported storage refuses activation.

1. Open the source and obtain an exclusive lease. A held-open file waits, without a refusal; close hints and bounded retries wake another attempt.
2. Take ownership, remove actor access and check the lease and source identity. Sync the source file and outbox directory. The directory sync prevents power loss leaving the source back in draft while a sent marker survives without it.
3. Exclusively create empty `outbox/sending-NAME`.
4. Exclusively create `receiving-SENDER.SLUG.letter` in the recipient inbox, reserve its full payload size and sync the inbox directory.
5. Move the marker to `sent/sending-NAME` without replacement. Sync sent, then outbox.
6. Copy the exact bytes and sync the receiving file. Recheck the still-held lease before giving; if it is no longer exclusive, roll back.
7. Give the receiving file to the recipient and sync that file. Rename it to a fresh final inbox name without replacement, then sync inbox before step 8. If the recipient has taken it, sync inbox and continue. For an own-loop/worker exchange, publish and sync the receipt and its directory under (`def:mail:records`) after giving and before step 8.
8. Move the source over its own sent marker. Sync sent, then outbox.
9. Rename it to its independently chosen final sent name without replacement and sync sent.
10. Give the sent letter to the sender, sync that file, release the lease and close the descriptor.

Every required sync succeeds before the following transition. Giving is delivery. The syncs in steps 5, 8 and 9 preserve completion progress rather than establish the delivery-before-sent boundary. Before giving, failure removes the attempt’s marker and unfinished receiving work and syncs their directories before returning and syncing source ownership. Cleanup failure retains the protected source for repair. After giving, failure is completion pending, never an unsent refusal. In particular, failure to publish the receipt prevents step 8 and is retried from the live attempt; restart may instead deliver again.

Restart uses names, owners and surviving sources, not a general journal. A protected source with a marker in sent is retried and may duplicate delivery; it is not finished from a receipt alone. A marker in outbox is cleaned with matching unfinished receiving work before retry. A protected source without a marker is returned after matching unfinished work is removed. Removal is synced before source ownership returns. An orphan service-owned receiving file stays inaccessible and is logged. A recipient-owned receiving file is named without replacement, whether encountered during retry or alone, but is not proof that the waiting source was delivered.

A service-owned sent marker without its service-owned source is the moved letter: finish its name and ownership. A new actor-owned submission of the same name waits. A service-owned final sent letter needs ownership completion; an actor-owned final sent letter needs none. Conflicting markers, foreign owners or unexplained combinations require reconciliation, not inference. Completed own-loop/worker sender work relies on the durable receipt boundary before step 8; damaged receipt state is not repaired by trusting sent bytes.

The lease remains held through sender completion. Lease-break handling prevents unchecked source bytes being moved into sent: before giving, roll back; after giving, retain completion pending and reconcile rather than claim an unsent refusal. A recipient's immediate move does not prevent completion. No final file is overwritten. An obstruction at a receiving name is moved to a fresh final name only if recipient-owned; it supplies no evidence of this attempt. Withdrawal or loss of an endpoint affects its work: return surviving undelivered sources where possible, leave withdrawn senders’ sources unsent, retain uncertain work for reconciliation and never manufacture successful delivery. Plain workspace removal requires no prior pin-release or recovery procedure; removed bytes can be lost.

For own-loop exchanges, an actor-owned sent file alone does not prove delivery; incomplete receipt writes, receipts kept from earlier attempts and damaged receipt history follow (`def:mail:records`). Other correspondence requires no receipt.

**Decision (Duplicate delivery is accepted)** · `dec:mail:duplicate-delivery-accepted`

Delivery exactly once is not promised. Retries may duplicate a letter; sent still follows delivery (`inv:nodemail:sent-follows-delivery`). This tradeoff is accepted because the sender must not be told an undelivered letter was sent; authorization names its read-back independently (`rule:dispatch:authorization-names-latest-read-back`).

The former ``inv:mail:delivery-recovery`` is withdrawn from the converted contract. The single delivery guarantee does not withdraw identity retirement, credential protection or retained execution evidence owned elsewhere.

**Decision (Workspace loss is accepted)** · `dec:mail:workspace-loss-accepted`

Recovery of bytes removed with a workspace is not promised. Surviving sources may be returned or retried; removed bytes may be lost (`proto:mail:deliver`). This tradeoff is accepted without a new pre-removal procedure; keeping irreplaceable work remains the loop’s responsibility (`rule:dispatch:host-removal-authority`).

**Definition (Service records)** · `def:mail:records`

**Design choice:** The service keeps one protected receipt directory per worker lifetime in its own tree, outside removable workspaces; a private verification service was the alternative. Only exchanges between that worker and its own loop receive receipts, in both directions. A receipt contains sender and recipient identities with their lifetime bindings, the exact bytes' SHA-256 digest and service time. It contains no payload, letter filename, alias or filesystem identity. A protected receipt is addressed by its lifetime directory and time; it is never overwritten or reconstructed from an actor's assertion.

The service creates the receipt only after giving and syncing the receiving file. It writes the complete receipt privately, syncs it, publishes it atomically without replacement and syncs its directory before step 8 of (`proto:mail:deliver`). Its values come from the checked live attempt. A failed write leaves completion pending and is retried; no durable prepared receipt exists before giving. Restart ignores and safely removes incomplete receipt-file writes as unpublished metadata, not evidence. It retries a surviving source and marker rather than inferring completion from a receipt. An earlier delivered duplicate can lack a receipt; a completed sender side cannot cross step 8 without one durably published.

Receipt directory ownership, effective permissions and lifetime binding come from trusted provisioning. The worker and its own loop may read that directory without write access, through protected paths or the worker's read-only mount. A launcher uses its trusted provisioning and reservation anchors; a worker-controlled path is no authority. The reader opens and checks the directory and regular receipt file, rejects unsafe substitution or links, verifies expected principals and lifetimes, and compares the digest with the exact letter bytes it reads. A receipt authenticates those delivered words, not a particular carrier. A copied genuine letter can match; a local insertion alone, a taken service-owned source or a forged receipt-shaped file cannot. A match is not a new dispatch or a new authorization.

The service time follows (`rule:mail:delivery-order`) in both directions. Receipt time does not identify the read-back an authorization answers; the authorization relation belongs to (`rule:dispatch:authorization-names-latest-read-back`). A worker establishes its own enrollment delivery from its matching worker-to-loop receipt. The owning loop retains all enrollment attempts, ordered corrections and times under (`inv:signing:lane-key-enrollment`). The launcher retains the selected receipt with the exact brief bytes and dispatch binding; duplicates do not create additional execution steps.

The service alone removes receipts. It retains the newest committed receipt while the lifetime can send or be steered, and all receipts still needed for execution or enrollment evidence. After durable retirement, it may remove them only when those evidence obligations are satisfied by retained protected copies or released references. Numeric uid reuse revokes old access without transferring old receipt authority (`rule:mail:worker-uid-lifetime`). No age-only expiry applies. Same-uid host siblings can read that group's receipt metadata; no other loop's receipts or general service state are exposed.

Backups preserve mail, receipts, lifetime bindings and referenced execution evidence as a coordinated set. Restore preserves receipt order and dispatch history, checks their consistency before use and does not turn an old proceed into a new one. Missing or inconsistent evidence blocks its authority decision. Receipt copies can survive a byte-preserving restore because no inode is part of their meaning. Administration may inspect retained evidence without becoming its writer (`rule:architecture:mutable-state-ownership`).

**Decision (Ordinary delivery history is not kept)** · `dec:mail:ordinary-delivery-history-not-kept`

A general delivery journal and thirty-day terminal history are not promised. Only own-loop exchanges retain receipts (`def:mail:records`). This tradeoff is accepted: ordinary delivery disputes may have no answer, and a second history store is deliberately not required for the single delivery guarantee.

**Decision (Receipts bind words, not carriers)** · `dec:mail:receipts-bind-words-not-carriers`

Proof that a particular file was the delivered inode is not promised. Receipts bind bytes, principals, lifetimes and time; the launcher separately binds its selected brief (`def:mail:records`), (`proto:mail:round-transport`). This tradeoff is accepted: copied genuine words can verify but do not create a new authorization.

**Decision (Shared identity exposes receipt metadata)** · `dec:mail:receipt-metadata-visible-to-shared-identity`

Caller-private verification answers are not promised. Workers sharing a host identity may read each other’s retained receipt metadata (`def:mail:records`), (`rule:mail:ownership`). This tradeoff is accepted, including visibility after letters disappear; service custody prevents modification and other loops gain no access.

**Decision (Delivery capacity is best effort)** · `dec:mail:delivery-capacity-best-effort`

Aggregate journal and staging reservations and capacity caps are not promised. The letter-size bound and reservation of the receiving file remain (`def:mail:maximum-letter-bytes`), (`proto:mail:deliver`). This tradeoff is accepted: full storage can stop mail and reasons; aggregate accounting is deliberately not a second admission contract. The former ``def:mail:retention-constants`` is withdrawn from the converted contract.

**Decision (History compaction is not required)** · `dec:mail:history-compaction-not-required`

An aggregate history commitment, transaction compaction and its cleanup schedule are not promised. Receipts retain what authority and execution evidence need (`def:mail:records`). This tradeoff is accepted because no general transaction store remains to compact. The former ``rule:mail:retention`` is withdrawn from the converted contract; obligations owned elsewhere remain.

**Rule (Visible refusal)** · `rule:mail:refusal`

Any sending error before delivery returns the letter to its sender unsent. A returned source remains under its original outbox name with its sender’s ownership. After interruption its explanation says: “An earlier attempt may have delivered”. Syntax is checked strictly. The service tries to place a service-owned plain-text reason beside the source, identifying the problem and remedy without quoting the body or replacing an actor's file. It is for the account holder, not a required machine-code or digest interface. Reason placement is best effort; failure is logged. An unsafe endpoint is not treated as mere unavailability or silently called a successful refusal projection.

A held-open source waits. After giving, errors are completion pending and the source is neither returned as unsent nor moved past a required unfinished receipt. Reasons are distinguished from submissions by their service provenance, not suffix alone. Unrepresentable reason names use a safe noncolliding alternative identifying the source. The service removes its stale reason when the source is withdrawn, changed or taken again. It never edits or removes an actor's conflicting file as its own reason.

An instance may enable an optional binary OpenPGP framing check for its installation period, to expose defects in the instructions that produce letters; it is intended to be switched off once those instructions have settled. While enabled, the check refuses bytes that do not form one well-formed binary OpenPGP message as `not-openpgp`, without checking whether a signature is present or valid and without judging a key or meaning. Its instance-configured notice tells the reader that the letter should never have been produced, that the instructions behind it are at fault and should be made clearer, and whom to report it to. Disabling the check restores syntax-independent admission (`def:mail:letter`); it does not relax endpoint signature verification (`inv:signing:transport-judges-no-signature`).

An actor withdraws a refused letter by moving it to `draft`, corrects its name or bytes, and resubmits by atomic rename. The service removes a stale reason when its bound source is withdrawn or changes. A refused candidate is retried, with fresh directory snapshots, after a restart, an observed configuration change or a notification overflow; when its transient retry falls due, in bounded batches that may delay it; when a scan of its sender finds its source identity, size, link count, ownership, mode or nanosecond modification time changed; or about an hour after its last attempt, in bounded batches. An unchanged refusal triggers no scan of its own. A refused letter whose source and configuration have not changed has nothing new to be judged on, so re-attempting it at every scan would spend work that follows the population of waiting letters and not change. A restart loses the remembered refusals, so each is retried once; a change of link count raises no event on the watched outbox, so it is found when a scan of the sender sees it and not by an event of its own; the hourly retry bounds how long a repair the service cannot observe waits; and bounded batches keep one wake's work from growing with the number of refusals due at once. A repaired whitelist is a configuration change and therefore admits unchanged queued mail. Notifications or logging failures do not turn refusal into success. A reason beside the retained letter avoids a bounce letter, which could itself require delivery or loop forever. The reason's timestamp is not itself a source-version binding.

**Decision (Refusal reasons are best effort)** · `dec:mail:refusal-reasons-best-effort`

A reason beside every refusal and a stable code-and-digest sidecar are not promised. Plain reasons are attempted and failures logged (`rule:mail:refusal`). This tradeoff is accepted: full storage or a broken endpoint may leave only a service diagnostic, and readers of the former sidecar must change.

## Notice, waiting and cutover · `sec:mail:notice-and-cutover`

**Rule (Loop notice)** · `rule:mail:notice`

At the existing SessionStart, UserPromptSubmit and Stop hook positions, a loop inbox containing a completed-name entry produces exactly one line, `You've got mail.`, and an inbox without one produces no mail context. Reserved receiving work is ignored. The hook reads directory presence only, never letter bodies, subjects, sender lists, timestamps, counts or old envelope records. It preserves the five-second entry deadline, fail-open behavior and other hook composition bounds. It keeps no delivery receipt; repeated notice while mail remains is harmless. Read history alone never triggers it (`rule:hooks:letters-context`).

**Protocol (Inbox watcher)** · `proto:mail:watch`

Each loop starts or resumes its in-harness inbox watcher in the lighter, read-only watcher role (`term:dispatch:follower-task`) at session start, independently of heartbeat and lane callbacks. It observes the inbox through the loop entry and never from the session's uid, which cannot stat or list that inbox through the mail directory. It arms inotify on that loop's `inbox` before listing it, then waits for arrival events, ignoring reserved working names; a re-list after wakeup, overflow or watch replacement reconciles the actual directory so events are hints, not delivery records. Where inotify is unavailable, an ordinary listing at the runbook's bounded waiting interval supplies the fallback. Before and after each bounded wait, the loop watcher also lists names and ages in its own `outbox` through the entry, without reading letters or reasons. An outgoing submission still present past an interval the runbook sets long against ordinary delivery warrants a refusal hint; the watcher keys on the submission, never a reason suffix. Worker watchers may use the same filesystem means on their own mailbox, mounted into a box or bound inside an activated host workspace. Listing, `cat` and moving into `read` remain the letter-reading interface; authority checks also read the worker's protected receipts, and no metadata-list or follow command is retained.

The loop watcher hands back `You've got mail.` for inbox arrival or `Mail refused.` for an aged outbox submission, then returns to waiting when resumed by the session; only the watcher gives the latter line, while the hook remains under (`rule:mail:notice`). It may remember observed names in its own context to suppress repeated wakeups, but replacement reconstructs from the directories and may repeat a notice. Either notice is a hint without content or authority: the session lists the outbox, reads a reason through the entry if present, and withdraws the source into `draft` to correct and resend it or removes it. The service removes its stale reason under (`rule:mail:refusal`); the outbox notice ends when the source leaves. A dead watch is stopped before replacement. Watchers do not filter subjects or maintain HOLD/RELEASE queues, and no observation automatically resumes a paused lane (`proto:dispatch:inbox-watcher`).

**Protocol (One-time migration)** · `proto:mail:migration`

The pre-conversion contract identified by (`spec:mail:superloop-mail-system`) governs existing transactions until they are resolved. Changing the sending protocol requires one maintenance conversion for the entire host mail estate. There is one writer and cross-loop correspondence; no actor continues on the old form while another uses the new one. Stop new submissions and launches, quiesce running rounds at a coordinated boundary or end the affected rounds under their lifecycle rules, and stop readers and watchers for conversion. A running worker is not silently left with a changed mount or verifier. Resume later requires its ordinary authorization and bound instruction.

The old service resolves pending transactions with its old evidence before it stops. An old sent phase alone proves no delivery. An unresolved transaction or missing expected source blocks conversion; its particular case is referred for resolution rather than archived aside to let conversion proceed. No new unresolved-transaction transport or automatic resubmission is introduced.

Take a coordinated recoverable backup and inventory mail, journal and private payloads, old refusal files, pending-delivery projections, receipt candidates, identities and execution bindings. Include any remaining legacy loop `new/` and `cur/` stores and box `.local/inbox` and `.local/outbox`, with their old producers, hooks and watchers. Preserve every letter byte and the original basename in the maintenance manifest. Equal basenames from different sources remain separate; opaque legacy envelopes are not parsed or stripped. Old pending legacy letters remain history rather than automatic submissions. Existing workers have stable names and entries before mapping. Driver `step-<step>.txt` and round briefs stay at their evidence locations and are not moved as mail.

Archive obsolete refusal sidecars and pending projections outside active mail so new startup never treats them as work. Establish new custody for inbox, sent and read-history files. Break shared-inode copy relationships where separate actor custody or independent copies require it, verifying both copies' bytes before releasing the old inode. Convert retained journal evidence for own-loop exchanges into receipts with their original ordering information and preserve selected dispatch bindings. Compacted history supplies no invented individual receipt. Missing required authority evidence blocks that dispatch; any termination follows its existing lifecycle authority.

Provision the complete new boundaries, names, receipt views and instructions while the service is stopped. Verify inventory, bytes, access and authority evidence against the manifest before activation. Conversion is restartable and moves each verified source only once. Before activation, failure restores old producers and state together; after new delivery starts, backups are inert and only the new producer resumes after reconciliation. Retain backup and manifest until inventory verification and rollback review finish. Legacy letter transports, parsers and selection interfaces remain retired (`req:mail:legacy-entry-retirement`) (`proto:mail:round-transport`). Declare the changed contract and internal-state conversion under (`rule:architecture:external-contract-stability`), (`proto:architecture:internal-state-migration`) and (`req:architecture:migration-declaration`).

## Implementation contract · `sec:mail:implementation-contract`

**Requirement (Delivery core and user unit)** · `req:mail:service-and-unit`

The host service owns subordinate entry, its bounded view and identity calls, the exclusive writer lock, opaque bounded submission, two-directory resolution, fresh grants, sender-local slug order, ordinary UTC naming, plain refusal and own-loop receipts. It consumes the shared sending owner rather than duplicating its persistence sequence. Evidence covers the full confinement boundary, reserved identities, checked endpoints, lease entry and restoration, held and competing descriptors, both authority directions and exact empty, binary and size-boundary payloads.

Under (`rule:lanes:worker-arrival-activation`), an absent or broken workspace is local to that endpoint; it does not prevent unrelated startup, inventory, watches or deliveries. Surviving work follows (`proto:mail:deliver`), not journal recovery. An unchanged unavailable registration causes no repeated per-entry scans, watch installation or diagnostics; changed registrations, affected work and bounded retries drive observation. Startup and reconciliation may inspect all endpoints. Recreating a pathname never transfers a retired birth's authority.

Trusted provisioning makes newly registered mail and replacement configuration available inside the bounded view without exposing private ancestors or introducing another registration authority. Evidence covers birth, removal and replacement while the service is live, or a controlled restart that rebuilds the view before use. Plain workspace removal has no prior mail procedure; durable identity retirement and retained evidence remain their own obligations.

**Requirement (Loop mail at birth)** · `req:mail:loop-birth`

Loop-home provisioning must create the five directories at `~/.var/loops/LOOP/mail` and establish (`rule:mail:ownership`) before a registered loop becomes mail-active. Through the loop entry it must create `ENTERED_HOME/.config/mail/loop.toml` with the file-only service read ACL and ancestor search ACLs under (`def:mail:loop-configuration`), using `workers = []` and an empty `mail.allow` array at schema version 1 when no configuration exists, preserve valid existing configuration on retry, and never silently reset workers or grants. Loop-home's root ensure and verification steps must preserve those named ACL entries and an ACL mask that keeps their effective permissions; a mode correction that resets the mask is a provisioning defect. Evidence must show exact paths, identity separation, idempotent creation without loss of queued or read mail, ACL survival across a repeated ensure, and refusal to activate a partial or cross-actor-accessible folder (`def:mail:loop-configuration`).

**Requirement (Worker birth in the lane launcher)** · `req:mail:worker-birth`

An in-harness subagent acts as its loop and needs no separate birth (`def:lanes:host-worker`). The lane launcher, and every other worker-creating harness, reserves the unique birth name, creates the complete mailbox and publishes its active entry before launching the worker. Before worker-arrival activation the mailbox uses the isolated identity and fixed location in (`def:mail:folder`). Under (`rule:lanes:worker-arrival-activation`), every separate boxed or host worker has its own prepared workspace, home and mailbox bindings before its first process; incomplete preparation authorizes no launch. Boxed identity is reserved individually; host birth uses its loop's shared workers identity. These bindings identify one lifetime across rounds rather than borrowing the surrounding session's state. The loop performs registration through one command with ergonomic syntax, within its provisioned authority and without coordinating manual roster edits or involving another loop or person for each birth; tools choose its interface. This promises one registration action, not a latency bound or population-independent work. Birth and retirement serialize with validated configuration replacement; a failed birth reserves its name without exposing an active incomplete endpoint. Resume preserves lifetime bindings; replacement gets a new name, and retirement retains the old entry. Evidence covers concurrent allocation, interrupted preparation, resume, replacement and nonreuse, with whitelist changes solely loop-owned (`rule:mail:worker-birth-name`) (`proto:mail:resolve`).

Before launch, trusted provisioning also establishes the worker lifetime's protected receipt directory and its worker read-only binding under (`def:mail:records`), without granting peer or general service-state access. The bounded service view must see the new mailbox before the first brief is sent; rebuilding it by controlled restart is a permitted design choice.

**Requirement (Confined box mount)** · `req:mail:box-mount`

The launcher establishes the read-write `/mail` mount, the worker's separate read-only receipt view and its subordinate-identity boundary under (`rule:mail:box-mount`) before exposing tools. Evidence covers ordinary binary reading, draft publication and moves into read; denial of changes to service-owned sending work and receipts; protected mount sources and ancestors; peer and service-state exclusion; and no remount escape.

Authority evidence covers local insertion, substituted paths, forged receipt-shaped sources, copied genuine letters, altered bytes, shared-uid host limitations and dispatch replay. A copy can match the same authenticated words, not manufacture a fresh instruction. Failure to establish the applicable boundary blocks launch rather than widening the mount.

**Requirement (Notice and ordinary waiting)** · `req:mail:notice-and-wait`

The hooks must emit exactly the one-line notice at the existing event positions and preserve deadline and fail-open behavior under (`rule:mail:notice`) and (`rule:hooks:letters-context`). The loop watcher must use ordinary inbox observation under (`proto:mail:watch`), including inotify arming before listing, overflow reconciliation, listing fallback and replacement, and check its own outbox for aged submissions around each wait. Evidence must show that neither hook nor watcher parses or relays letter or reason bytes, an empty inbox with nonempty read history yields no arrival notice, arrival between watch arming and listing is found, and neither notice grants resume authority.

**Requirement (Migration command)** · `req:mail:migration-command`

The maintenance converter implements (`proto:mail:migration`) with one inventoried source-to-destination manifest and verified rollback before activation. Evidence covers active and paused workers, unresolved old work blocking conversion, old sent-only phases, obsolete refusals, service-owned read history, shared inodes, existing own-loop evidence, missing compacted evidence and all-host activation. It preserves bytes and basenames without deduplication, leaves driver evidence in place and exposes no partially converted active state or old compatibility reader. Existing workers have stable identities and receipt/launch bindings before conversion completes.

**Requirement (Round transport over mail)** · `req:mail:round-transport`

The lane driver must implement (`proto:mail:round-transport`) for resumed rounds and, under worker-arrival activation, fresh launch: select one letter and its protected receipt, verify its principal, worker lifetime, bytes and ordered service time, name the delivered inbox file in the resume prompt, preserve exact `step-<step>.txt` lane observation evidence and replace the reservation's `letters` records with the `mail` delivery binding. Evidence must cover own-loop steering during a run and on resume, peer mail remaining data, a moved or unverified inbox file blocking resume, and absence of `send-letter`, `withdraw-letter` and legacy `launch --round` letter-file readers after cutover. Activated-arrival evidence additionally covers a delivered first brief before launch, pinned instructions available before reading it, ambiguity refusal, duplicate copies not becoming extra instructions, local in-round receipt checking and the retained original-brief copy remaining evidence rather than child task input.

**Requirement (Registry and mail name alignment)** · `req:mail:name-alignment`

The registry validator, worker allocator and mail parser must cite (`reg:mail:identity-names`) as their shared contract and admit exactly its production for loop and worker names. One alignment lane must demonstrate parity for digit-leading names, the refusal of hyphen-leading names by all three consumers, names longer than 48 bytes, empty names and excluded bytes, with the register's loop-only `sending-` and `receiving-` exclusion and without an independent identity restriction. It must distinguish lexical validity from a reported backing-filesystem failure when a complete path or filename cannot be represented (`lang:mail:names`).

**Requirement (Receipts and retained evidence)** · `req:mail:records-recovery-retention`

The protected receipt owner implements (`def:mail:records`), including both directions, worker-lifetime custody, local read-only checking, service-time ordering and retained execution references. Evidence interrupts giving, receipt write, publication and directory sync before sender completion. A receipt failure leaves completion pending; restart may duplicate delivery without a false receipt or false sent completion.

Evidence covers copied words, forged paths, changed bytes, shared-uid visibility, clock rollback, receipt collisions, missing or corrupt history, restore and retirement without transferring old authority. Gate evidence includes an old refused authorization delivered after a correction and its read-back. No transaction journal, capacity accounting or compaction obligation remains here.

**Requirement (Delivery before sender completion)** · `req:mail:inbox-publication`

The shared sending owner implements (`proto:mail:deliver`) through checked opened endpoints. Evidence covers exclusive takeover, source-name persistence, full receiving-file reservation, exact copy, lease rechecking, give-then-rename, no replacement, every named sync and rollback before source return. Unsupported durability and filesystem boundaries refuse activation or the affected operation rather than substituting copy-and-unlink for a required rename.

Immediate recipient moves permit sender completion. Every startup state distinguishes an empty letter from a marker through the surviving source. Restart may duplicate delivery but cannot make an undelivered source a sent letter. Removal evidence covers missing endpoints and surviving or lost sources without promising removal-surviving private payloads. Host receipt failure is tested before step 8 separately from the common sending sequence.

**Requirement (Legacy loop entry retirement)** · `req:mail:legacy-entry-retirement`

One loop-entry lane removes loop-home's `letters` command family and the `letters`, `letters-private` and `letters-group` reserved-word branches. It removes their metadata-list/follow parsers and compatibility dispatch, then applies the ordinary entry grammar to those tokens with no mail-specific interception. Evidence derives the entry command inventory, proves the removed handlers and reserved-word matches are absent, and verifies unrelated loop entry behavior. Round commands and reservation records belong to (`req:mail:round-transport`); byte migration belongs to (`req:mail:migration-command`).

**Register (Tools conformance)** · `reg:mail:tools-conformance`

Each row is one independently reviewable implementation lane with one owning boundary and its own evidence; dependencies are consumed through their cited contracts, not duplicated. Each row names one requirement the tools repository can cite; its evidence must bind the implementation revision and observed outcome under (`sig:conformance:requirement-evidence-link`). These are implementation obligations, not a claim that the tools already implement them.

|Requirement|Tools surface|Contract and acceptance evidence|
|-----------|-------------|--------------------------------|
|(`req:mail:service-and-unit`)|Delivery core and user unit|Subordinate identity entry, submission, routing, scheduling and refusal.|
|(`req:mail:loop-birth`)|Loop-home provisioner|Five mail directories and initial loop configuration at loop birth.|
|(`req:mail:worker-birth`)|Lane launcher and other worker creators|Stable birth names, worker directories, lifecycle and loop-owned whitelist.|
|(`req:mail:box-mount`)|Box launcher and subordinate identity isolation|Only the worker's read-write mail mount, with its own read-only receipt view, local verification and peer isolation.|
|(`req:mail:notice-and-wait`)|Hooks and inbox watcher|One-line arrival notice and ordinary filesystem waiting and reading.|
|(`req:mail:migration-command`)|Migration command and transport retirement|One-time byte-preserving move to read history, verified cutover and no legacy reader.|
|(`req:mail:round-transport`)|Lane driver and reservation records|Steering over mail with retained step evidence and retired round letter commands.|
|(`req:mail:name-alignment`)|Registry, worker allocator and address parser|One shared name grammar, with storage failures reported separately.|
|(`req:mail:records-recovery-retention`)|Protected receipt owner|Both-direction evidence, time order, local read-only checking, retirement and retained references.|
|(`req:mail:inbox-publication`)|Shared sending owner|Ownership and lease sequence, named syncs, rollback and duplicate-tolerant restart.|
|(`req:mail:legacy-entry-retirement`)|Loop-home entry parser|Retire legacy letters commands, reserved words and metadata interfaces.|
