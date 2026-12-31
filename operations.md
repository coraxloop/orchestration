# Estate operations · `spec:oper:estate-operations`

Reading order and parent: (`guide:publicorchestration:orchestration`). Installed reading order: (`preview:orch:which-part-to-read`).

This document states the operations profile's work, the matters of estate operations that come to a person and each loop's own custody. It also lists the purposes by which files are placed (`reg:oper:placement-purposes`). Its policy belongs to the orchestration corpus (`rule:architecture:orchestration-policy-owner`); dispatch reaches it through (`rule:dispatch:owner-desk-boundary`). An instance places its paths and the profile holder's instructions in that loop's face (the directory where its top-level session starts), so the general contract carries no machine-specific locations.

**Definition (Face)** · `def:oper:face`

A loop's face is the registered directory where its top-level session starts. A process may change its working directory. A hook may select a project root above that directory.

**Definition (Loop home)** · `def:oper:loop-home`

The loop home holds the loop's lasting records under a common parent. Its private tier is the home the loop enters.

**Definition (Worker tree)** · `def:oper:worker-tree`

The worker tree is the directory and contents prepared for one separate worker across rounds, in a box or on the host. A worker tree is not a Git worktree. It can contain several checkouts. Its boundary follows the worker's execution form (`def:lanes:host-worker`).

**Definition (Lane bare)** · `def:oper:lane-bare`

A lane bare is the bare clone through which a loop and a worker exchange named branches for one repository. The loop supplies it to a separate worker in the worker tree, and it goes when that tree is removed. The loop retains its own bare of record.

**Definition (Node work area)** · `def:oper:node-work-area`

The node work area is the working storage assigned to a loop account for computation: its checkouts, temporary files, caches and build targets. A persistent node's declared durable directory is not part of it (`rule:server:persistent-node-storage-classes`). The registry identifies the backing storage.

**Register (Placement purposes)** · `reg:oper:placement-purposes`

Choose a place for each copy by its purpose and the properties below (`rule:environment:standard-locations`). Files in one directory can serve different purposes.

An installer or refresh job supplies these files for one account or the machine. Ordinary use leaves the supplied copy unchanged. An update or repair replaces it from the release or from the inputs kept for it.

|Purpose|What it is|Processor|Who finds it|
|-------|----------|---------|------------|
|Command|A program invoked by name|Native builds depend on the target|People and scripts through the command search path|
|Helper|A program invoked privately|Native builds depend on the target|Its product|
|Library|Code loaded by programs|Native builds depend on the target|Its product alone unless published for other products|
|Resource|An input needed for work, such as a specification, template or index|Independent in this repository|Programs or sessions at a documented location|
|Documentation|Reading for people that no program or session needs|Independent|People|
|Licence|Terms supplied with the product|Independent|Recipients|
|Source|An unchanged copy fetched from where it is maintained for study, building or reinstallation|Independent of the machine storing it|People and builds|

The following files belong to whoever makes or receives them. An update keeps them, though it may convert a setting or state. It may clear caches and retire scratch and runtime files after their operation, session or service ends.

|Purpose|What it is|Written by|Scope and movement|If lost|
|-------|----------|----------|------------------|-------|
|Setting|A file choosing behaviour or access|Person or administrator|One account or the machine. A machine's setting stays on its machine, and so does one that names a host, account or path. Any other may follow the person|Choose again or restore|
|Credential|A secret granting access or proving identity|Custodian|One account or the machine. Stays on its machine unless the issuer allows movement. Private signing material stays on its machine (`rule:signing:private-keys-never-migrate`)|Recover access or replace|
|Record|Original work or evidence|Person, session or service|A personal document follows its owner. An internal record belongs to the account or service that keeps it and does not roam automatically|Original work or proof may be lost|
|Recovery copy|A second copy kept for restoration|Owner or backup service|At least one stays apart from the original's failure risks. A local copy may also be kept for quick rollback|Less protection|
|State|Progress across starts or a diagnostic log|Program|One account or the machine. Stays on its machine. Some systems keep logs apart from progress|Less history or lost progress|
|Cache|A reusable result safe to discard|Program|One account or the machine. Stays on its machine|Time to rebuild or fetch|
|Scratch|Temporary material needed during an operation|Operation|One operation. Stays on its machine|Work may need repeating|
|Runtime|A live socket, lock or similar control file|Session or service|One session or service. Stays on its machine|Recreate on restart|
|Delivery|Output ready for collection|Producer|Recipient's chosen destination|Produce again if possible|

Keep required evidence as a record even when it takes the form of a log. A repository that holds work or a ref found nowhere else is a record. When only a recovery copy survives, it becomes the record.

A shipped template is a resource. Local choices are settings. Rendered instructions the installer can reproduce from both are resources. Preserve the choices separately.

Some storage is assigned as a whole. Provisioning assigns an account home, a face (`def:oper:face`), a loop home (`def:oper:loop-home`), a worker tree (`def:oper:worker-tree`), a node work area (`def:oper:node-work-area`) or a declared durable directory (`req:server:durable-data-in-declared-directory`). The assignment says who uses the storage and when it goes. The package creates none of these. Each file within them still has a purpose.

This repository's generic install supplies text resources for direct use without an application bundle. They include the specification and its installed parts, the kind registry, operating instructions, examples and label index. A package also supplies `LICENSE-CODE` and `LICENSE-DOCS` and may add optional documentation. Meson places the operating copies under ``datadir/orchestration`` relative to the configured prefix with the default relative data directory. Start with the guide and file index there. Optional reading defaults to ``datadir/doc/orchestration``. Both licences follow the documentation directory unless the package selects a separate licence directory. A staged path loses its staging root before registration. The generic package installs no executable, helper, library or source checkout.

**Table (Locations on systems that follow XDG)** · `tab:oper:unix-locations`

These are the defaults for (`reg:oper:placement-purposes`) on systems that follow the XDG Base Directory Specification. Elsewhere, as on macOS, use the system's own place or ask the person if there is none. PRODUCT stands for the product name. The account column shows the host account's defaults. Use each account's own bases. The machine column is for a product installed under `/usr/local`. A service set up through the system's service manager keeps its files where that system expects them, such as `/etc` and `/var/lib`. A distribution package uses its distribution's directories and service conventions in place of the machine column. An account's own files stay in the account column.

|Purpose|One account|The machine, installed locally|
|-------|-----------|------------------------------|
|Command|`~/.local/bin`|`/usr/local/bin`|
|Helper|Build's helper directory, otherwise `~/.local/lib/PRODUCT`|Build's helper directory, otherwise `/usr/local/lib/PRODUCT`|
|Library|`~/.local/lib/PRODUCT`, or `~/.local/lib` when published for other products|`/usr/local/lib/PRODUCT`, or `/usr/local/lib` when published for other products|
|Resource|`~/.local/share/PRODUCT`|`/usr/local/share/PRODUCT`|
|Documentation|`~/.local/share/doc/PRODUCT`|`/usr/local/share/doc/PRODUCT`|
|Licence|`~/.local/share/doc/PRODUCT`|`/usr/local/share/doc/PRODUCT`|
|Source|`~/.local/src/PRODUCT`|`/usr/local/src/PRODUCT`|
|Setting|`~/.config/PRODUCT`|`/usr/local/etc/PRODUCT`|
|Credential|Registered private store|Registered private store|
|Record|`~/.local/share/PRODUCT` for internal records, `~/.var` for lasting collections owned in parts by several accounts|`/var/local/lib/PRODUCT`|
|Recovery copy|Independent storage the owner registers|Independent storage the owner registers|
|State|`~/.local/state/PRODUCT`|`/var/local/lib/PRODUCT` for progress, `/var/local/log/PRODUCT` for logs|
|Cache|`~/.cache/PRODUCT`|`/var/local/cache/PRODUCT`|
|Scratch|Assigned temporary directory|Assigned temporary directory|
|Runtime|`XDG_RUNTIME_DIR` for login-lived files, otherwise the service's runtime directory|`/run/PRODUCT` for the service lifetime|
|Delivery|Recipient's chosen place|Recipient's chosen place|

The XDG Base Directory Specification 0.8 describes account bases, runtime storage and local commands. This repository chooses `~/.local/lib`, `~/.local/share/doc` and `~/.local/src` by analogy with their machine counterparts. The subdivisions of `/var/local` and the placement of licences with documentation are this repository's own choices. Use the build's configured directories where supplied. Keep personal documents where their owner chooses.

Lasting records whose parts belong to several accounts have no single base. On XDG systems this layout groups them under `~/.var`, the home's counterpart of `/var`. A loop home, `~/.var/loops/LOOP`, keeps its loop's lasting records, whoever owns each part. The home the loop enters has its own bases. Outside such a record, a collection one account owns whole stays out of `~/.var`, however many accounts read it.

On a persistent node, data that cannot be rebuilt or fetched again goes in the durable directory the registry declares, whatever its name (`req:server:durable-data-in-declared-directory`).

A more specific rule or a registered place, such as a runs root, comes first. So does a place that a person chooses for their own work, a harness keeps for itself or a program fixes for a file it reads.

With the same directory choices installed files have the same relative names below `~/.local` and `/usr/local`. Changing scope also requires matching installation destinations, ownership and reader paths.

**Table (Instructions and state by harness)** · `tab:oper:session-places`

|Harness|Instructions and state beyond the face’s ``AGENTS.md``|
|-------|----------------------------------------------------|
|Claude|Global instructions live by default in ``~/.claude/CLAUDE.md``. The project setting in ``.claude/settings.local.json`` points to loop memory (`rule:environment:claude-memory-setting`).|
|Codex|A worker has its own instruction chain and working root (`spec:architecture:codex-harness-boundary`). A private ``CODEX_HOME`` can hold keys and SSH configuration (`sec:confinedadmin:codex-workers-reach-the-server-through-a-per-superloop-codex-home`). No project memory setting is established here.|
|Antigravity|Global instructions live by default in ``~/.gemini/AGENTS.md``. Reports and small notes can live under ``~/.gemini/antigravity/brain/``. No project memory setting is established here (`rule:environment:antigravity-memory-configuration`).|

**Principle (Concept before constraints)** · `prin:oper:concept-before-constraints`

An operations loop makes things for the loops and workers of its estate, so a matter begins with its concept: who uses it, what they need to do, the few properties that must hold and why, and the simplest options that keep them. Design for the user's comfort and efficiency when things go wrong as well as when they go right (the tools' principle ``prin:publictools:well-made-and-good-to-use``). Forms, guards and tools follow that understanding; starting from inherited constraints can make a complicated solution answer the wrong question. Read a rule that appears to exclude a simple option for what it protects, and raise any needed change with that rule's owner, along the route of (`rule:oper:owner-and-operations`), rather than silently working around it, since an owner ratifies exceptions and no implementation silently amends policy (`tab:architecture:actor-responsibilities`).

**Principle (Tools come last)** · `prin:oper:tools-come-last`

For an operations loop, building tools is the last step: first define the problem domain and the minimal set of invariants needed for tools that are good to use. Ask of each invariant whether it has a well-defined, labelled statement and argument, or something made up from old notes; repetition does not confer authority (`rule:orch:invariants-precede-assertions`), (`rule:dispatch:briefs-cite-the-rules-they-state`). Of the matters that could go to an owner, ratification or re-ratification of the invariants guiding a tool matters most, because those choices constrain every later design and determine whether the tool serves its users (`rule:oper:owner-and-operations`).

**Rule (Owner and operations)** · `rule:oper:owner-and-operations`

The matters of estate operations that come to the owner are enumerated in (`reg:oper:owner-desk-list`); each loop asks directly for its own login, registration and identity. From an operations loop's product and design work, only the ratification of a new statement of kind ``inv``, or of a change to or withdrawal of one, reaches the person, presented as the statement's sentence with its label. Engineering questions, such as the order of work under an approved design, and every other text change, whatever it is called (a design decision, a record's or a page's wording, a rule of procedure, a brief or a changelog entry), are settled with workers and reviewers and reported in one line, not shown for approval, and no step waits on a person for them. This division moves no matter off the desk list, so a text change that alters policy set by word stays the person's, and it grants no act that a labelled rule reserves to a person. The operations profile holds estate operations: compute nodes with root, accounts, units, kernel settings of record and cleanup, deploys and their holds, the door's host steps, and the loops' frictions and findings. It announces a first-time change before acting and reports after. Server freshness, data-removal authority, review and the adopted deployment gates still apply (`rule:server:fresh-server-root-handover`), (`rule:dispatch:host-removal-authority`), (`inv:architecture:trusted-final-gate`). A loop's own keys, records, letters and requests remain that loop's work except for the duty for a loop without a top-level session assigned to operations (`rule:oper:loop-owner-inputs`).

Bring the invariant's sentence once, in a report, while work that does not depend on it proceeds. Do not repeat it, or any other matter already brought to the person, in later reports unless a new fact changes it, and keep no standing list of items open with the person. A worker's or reviewer's remark that a matter needs the person's answer is a finding the session classifies under this boundary; the remark creates no gate. Record a reading of a person's reply with the matter it answered as its scope, rather than carrying that reading forward as a standing rule. These limits preserve the person's attention for what only that person decides; repetition and inherited summaries supply no authority.

An operations matter that goes unanswered was not the owner's to answer: the session withdraws the unnecessary question and proceeds under the existing grant; no session adds an owner gate to an operations matter that the list or an existing person's-own rule does not carry. Silence neither expands nor retracts a grant. A missing grant, an unresolved nonfresh-server finding or a real gate failure still stops the affected action; privilege, unfamiliarity and an unanswered unnecessary question do not create another stop.

**Register (The owner's desk)** · `reg:oper:owner-desk-list`

This list is the operations profile's own focus: it names the matters of estate operations that come to the person who owns the estate, so that operations settles every other one itself and keeps its own questions off that person's desk. It does not bound what a loop that does not hold the operations profile brings to its owner about its own work, its product and its decisions. What an operations loop brings from its own product and design work is bounded by (`rule:oper:owner-and-operations`). Each loop asks directly for its own login, registration and identity, never through the operations loop.

1. API logins: new vendor and forge logins, choosing a different account, token refresh that needs the person, and any copy of a sign-in from one loop to another. Fallback among sign-ins already provisioned for a loop needs no action by a person (`rule:oper:loop-owner-inputs`).
2. A loop's registration: its row in the loops file, including its existence, uid, face, runs root and door floor; moving the floor toward less strictness changes that file (`rule:oper:loop-owner-inputs`).
3. A loop's identity: its email address and forge account (`rule:oper:loop-owner-inputs`).
4. The host harness that supervises the sessions: registering a hook for a new concept, its permission and settings files, and the person's own per-harness global instruction files (`rule:oper:host-harness-authority`).
5. Server handover: the person's one-sentence handover of a fresh server grants root operations; a server holding anything the estate did not put there stops operations for the person's answer before it is touched (`rule:server:fresh-server-root-handover`).
6. Policy set by word: what the system is for a person, including the degree of confidence preferred before a product ships (`rule:architecture:orchestration-policy-owner`).

The existing rules that reserve acts to a person remain binding, including permanent deletion of data that may be the only copy (`rule:dispatch:host-removal-authority`); this list does not grant that deletion.

**Rule (A loop's owner-managed inputs)** · `rule:oper:loop-owner-inputs`

The person performs new vendor and forge logins, chooses a different account and performs any transfer of a sign-in between loops, because these acts grant access outside the loop's existing provision. At a usage limit either the affected loop or its instance’s operations loop may select a fallback without asking the person. Only one acts at a time. Whoever acts tells the other first, since refreshing one copy can invalidate another. Probe only sign-ins already provisioned for the affected loop, keeping probe copies inside that loop’s own private tier. Install a usable one as that loop’s canonical sign-in without printing sign-in bytes (`rule:environment:private-credential-custody`). Preparing a home, deriving that loop's worker or door credential, operating an installed renewal protocol and selecting that fallback carry the existing provision; they authorize neither a new login nor a different-account choice nor a copy from another loop. An expired or unusable sign-in that needs the person is requested directly by its loop.

The person maintains the loops file: a row grants the loop's existence, uid, face, runs root and door floor. Provisioning carries out that row without another owner question. A less-strict floor requires the file to change; a conversation cannot substitute for the row. A loop may choose a stricter effective mode and return within its registered floor under the door's existing rules.

The person chooses the loop's email address and forge account. The loop makes its own keys, signing records, letters and requests in its own entry; those records are not the owner-maintained registration row (`alg:signing:establish-a-loop-signing-key`). For a loop with a row in the loops file that has no top-level session, such as an exercise fixture operations keeps, operations dispatches its runs and makes its node session and worker SSH keys through that loop's own entry under its uid; the private halves never leave the entry (`rule:environment:private-credential-custody`). Before the instance activates signed-letter operation, operations ends the loop's runs and asks the person to remove its row from the loops file (`reg:oper:owner-desk-list`); this loop exists only while its instance's signed-letter operation is inactive. Signed-letter operation stays inactive for those runs (`sec:signing:letters-and-worker-verification`), so no signing identity is made; operations delivers each run's first brief (`proto:lanes:fresh-launch`) and makes no face history for the loop (`rule:oper:face-history`). A grant of identity is not custody of the loop's private keys.

**Rule (Host-harness authority)** · `rule:oper:host-harness-authority`

The person controls the host harness that supervises the sessions: a hook for a new concept, its permission and settings files, and the person's own per-harness global instruction files. A new concept grants a new kind of decision or event to the session's tools and therefore needs the person's grant. A reviewed repository text is not permission to install it in that person's instruction files.

Maintaining an already granted host-hook concept is an operations task: adapter renames, corrected paths and reply formats preserve the grant. The superloop announces a first-time change, retains the former settings for rollback, reports the edit and proves the expected event; this delegation does not grant another permission or concept. The holder of each affected session restarts it when required. Worker-harness hooks and derived worker settings belong to the prepared lane home under its loop's registration, not to a new host-session grant (`rule:oper:loop-owner-inputs`).

**Rule (A face keeps its history)** · `rule:oper:face-history`

Every loop's face is a Git repository whose bare of record lies in that loop's own home (`def:oper:loop-home`). The face holds the instruction file and the harness's state (`def:oper:face`). The loop establishes and maintains both; changes to the instruction file have a history and a stated reason because every session reads them. The harness's state directory stays untracked through the repository's local exclude file because its state and settings belong to the harness rather than the loop's instruction history. The face's repository is readable without traversing the private bare; it is not a linked worktree or an object store dependent on that bare, because sharing that dependency would expose private objects or leave the session unable to read its own history.

A face tracks ``AGENTS.md`` and CONTRIBUTING (`req:dispatch:contributing-guide`), (`rule:environment:face-instructions-agents-md`). A face may also track documents that describe the loop itself to its session or owner, such as a README or a description of its character, because they describe the face's own subject and so share its history; the session writes them like any other tracked file, and they restate no policy. Notes, including notes about the loop's work, belong in the loop home under (`rule:environment:loop-notes-home`), where their ownership follows their readers. Generated state stays untracked so that it cannot obscure changes to the instructions every session reads; product sources, builds, tests and linter configuration belong in their product repositories, where their implementation and verification rules are reviewed together. Only the loop's own session changes and signs the face's history under its identity; a worker lane never works there because a brief cannot grant authority to change the orchestration instructions it runs under (`rule:architecture:charter-plus-brief`). Until that session establishes the face repository and its bare of record and makes and signs the first commit, the face holds plain files and the loop's home holds no face bare, with no repository or history made on the loop's behalf: a first commit by another identity would root that history in a key the loop does not hold (`rule:oper:loop-owner-inputs`), (`rule:signing:no-shared-keyring`), and replacing that root would rewrite every later commit. Before staging the first commit, the session enters the existing harness state directory in the new repository's local exclude file, which repository initialization does not populate for it. Before making that commit, the session gives the repository its local identity and the signing configuration of the loop's established key (`rule:signing:repository-local-configuration`), (`alg:signing:establish-a-loop-signing-key`); otherwise an unsigned first commit could be signed only by rewriting the history it begins. The session makes the first commit before changing any prepared file, so it records the face as prepared and every later change has a history and a stated reason. Instruction changes come from reviewed source documents and point to what can be read there rather than restating it, because a delivery copy must not become a second policy owner (`rule:architecture:orchestration-policy-owner`). Their commit bodies state the reason for the change.

The route by which commits reach the bare is the loop's choice. The face repository remains usable and its history stays in the loop's custody; this grants neither publication of private history nor placement of credentials in the face. The instance records its locations.
