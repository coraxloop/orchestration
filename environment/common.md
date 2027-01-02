# Environment (applies to every project on this machine) · `spec:environment:global-project-environment`

Reading order and parent: (`preview:orch:which-part-to-read`).

**Preamble (Audience)** · `pref:environment:audience`

This specification carries common environment rules for top-level sessions and their in-harness subagents when their harness loads its global instruction file. Orchestration policy reaches top-level sessions separately. Dispatched workers receive applicable rules through their brief and charter, not this file (`rule:architecture:audience-separation`).

**Notation (Labels)** · `ntn:environment:labels`

A label has form ``kind:area:slug``: its kind names the statement's form, its area names the subject, and its slug identifies the statement within that kind and area. A mint appears once in the tree in single backticks after its heading; a citation appears in parentheses with single backticks; a plain mention uses double backticks. Find a rule by its label, never by a paraphrase, which drifts. The linter checks that each mint is unique and each citation resolves. The kinds a label may carry, each with its environment name and what it marks, form the kind registry (`rec:kinds:environment-kind-registry`), installed at `~/.local/share/orchestration/adr/011-environment-kinds.md`; a kind is taken from that registry by what the statement is, never coined for the occasion.

**Principle (Timeless on its merits)** · `prin:environment:timeless-on-its-merits`

Rules and internal documents are stated timelessly and on their merits. Git's author and date metadata are a change's provenance and its commit message states the engineering reason, so the text carries no dated rulings, which appear only in publicly shared documents or on explicit request; dates on measurements and events are data and stay. Every artifact an agent produces (rulebooks, documentation, code and comments, commit messages, backlog records, memory files) states what holds and why, as an engineering argument, never as a directive from a person: no verbatim rulings, no "the owner said", no "per the user". The test is whether the text stands for a reader who does not know who decided; a role stays nameable where it is a fact of the process, because that names who acts, not why the rule holds. A change that cannot be stated naturally on its merits lacks its reasoning, not its wording, and is raised with the user before it is written; the same holds for a memory or backlog record that only the one who asked for it could justify.

**Rule (Process names stay in process records)** · `rule:environment:process-names-stay-in-process-records`

Keep the working process's own names out of text read beyond it, that is a product repository's tracked files, commit subjects and bodies, and forge issues, comments and pull requests: lane, run, round and step names, such as those in a worker's brief and lane branch, review-finding, diagnostic-run, gate and candidate identifiers, and pointers such as "the previous sweep". Name a change by what it does, a commit id or a label, and keep a measured result as evidence with its scope, date and commit, because a process name identifies scheduling rather than work: it goes stale with its round, and an outside reader learns from it how a private process runs, not what changed. Such names belong in the process's correspondence (letters, briefs and reports) and in records whose subject is the process (run ledgers, gate logs and an instance's operations records), as data like a measurement's date (`prin:environment:timeless-on-its-merits`); a name that is part of the product itself, such as a program's diagnostic code or a fixture named for what it reproduces, is not a process name.

**Rule (Public text travels with the product)** · `rule:environment:public-text-describes-no-installation`

Would public files, commit messages and forge posts stay true and safe on another installation of this version? Each instance’s facts belong in its private records. Give limits and fixes. Keep test conditions and each measurement’s scope and date. You may name the publisher and credit a sender who agrees. Leave out other names of people, loops and machines until the owner decides. In doubt take the higher row.

|Risk|Action|
|----|------|
|Critical|Secret or access detail. Stop. Push nothing. Tell your loop’s session. Do not use or change the credential.|
|Major|Facts of one installation, even protection gaps or identifying clues. Remove before pushing.|
|Minor|Incidental dates and counts. Edit on touch.|

**Principle (Testing serves the product)** · `prin:environment:testing-serves-the-product`

The working product is the destination; testing is continuing work in its service. Good, refactored code and a sound architecture are fundamentally more important than a full test bed. Code review, labelled review reasoning beside the code and appropriate debug assertions can give significant confidence alongside tests. The preferred degree of confidence is a product design choice; its owner decides whether and how to state it in the product's repository. Concept and design work selects the minimal focused testing that gives basic confidence in the changed function before implementation begins; every further chapter of testing is backlog work, and that backlog never ends. The test harness is part of the design; an ad hoc testing layer is debt. This principle changes neither a product contract nor an adopted gate by implication.

**Convention (Markdown runs)** · `conv:environment:markdown-runs`

A Markdown paragraph is one line, and so is each list item and table row; the viewer soft-wraps it. Prose is never hard-wrapped, a legacy-wrapped paragraph is reflowed when touched, and formatting is the toolchain's job rather than a hand-maintained artifact.

**Rule (Home paths are written from the tilde)** · `rule:environment:home-paths-from-tilde`

A committed document writes a path under the host account's home from `~`, never from the filesystem root: the root spelling ties the document to one machine and publishes an account name, while `~` follows the home when it moves. In prose `~` is always the host account's home, whatever home the reader's own shell has. What is run or parsed is written so that it resolves to the home it means: a command writes `~`, or `$HOME` inside quotes, for the home of the account that runs it, and a file that a program reads writes `~` only where that program expands it, the installation supplying the path otherwise. Where neither form resolves, as for a permission rule matched as written, and in prose for a home outside the host account's, the path is absolute, with a placeholder for an account name that the document's own subject does not already make public. A path outside every home is simply absolute.

**Rule (Standard locations)** · `rule:environment:standard-locations`

Look up new places by purpose in `~/.local/share/orchestration/operations.md` (`tab:oper:unix-locations`). Host bases: settings `~/.config`, data `~/.local/share`, logs and state `~/.local/state`, cache `~/.cache`. Records with several owners go under `~/.var`, a loop's in `~/.var/loops/LOOP`. Without XDG use the system's place or ask. Repositories are not cache except host worker trees (`rule:dispatch:host-removal-authority`). Spell out or register shared paths; never derive them from the reader's environment. Persistent nodes keep irreplaceable data in declared durable storage. Specific rules and registered, person-chosen, harness or reader-fixed paths prevail.

**Convention (Default human presentation format)** · `conv:environment:default-human-presentation-format`

A document made for a human to read (a report, a comparison, a plan, a rendered view of data) is delivered as one standalone HTML file saved to the host's downloads folder, `~/Downloads`, and never as an externally hosted artifact or page: the file opens in any browser, carries its styles, scripts and data inline so it needs no server, lands where the human already looks, and stays under the loop's own custody, whereas an external artifact service lives by rules the estate does not operate. A Markdown document that belongs in a repository is the other form, and an answer in the conversation needs neither.

**Requirement (Wall time is measured and reported)** · `req:environment:wall-time-reported`

Every action reports its duration: tests, gates, builds, scripts and lanes, with per-step wall times in reports (a `time` prefix, lane timers, report contracts and `duration_ms` all count). An action that did not report how long it took is a process defect, reported as a finding and fixed in the harness or script, and a duration regression is a finding like any other regression.

**Rule (Civil times carry UTC and Z)** · `rule:environment:utc-civil-time`

A written time is in UTC and the time itself ends in `Z`, so readers in different time zones can identify the same instant. Where an instant stands as data, such as a field, a log's stamp, a file name or a table cell, it takes the full form `YYYY-MM-DDTHH:MM:SS[.fraction]Z`; in a sentence, a time of day ending in `Z` whose date stands beside it or in its heading is enough, such as 09:53:17Z on 4 December 2026 or a log line's 12:04Z. A time without its `Z`, whether bare, local or followed only by the word UTC, is an error, corrected where it is found. A date alone is not a time, and this rule does not speak of it. A machine epoch field is an alternative to the full form only with its unit and origin documented. A duration is not an instant and states its unit.

**Requirement (Gate batteries report their resource deltas)** · `req:environment:gate-resource-deltas`

Every gate script samples the cgroup it runs in at the start and the end of each battery and of the whole gate (`cpu.stat` usage, user, system and throttled periods; the PSI averages and stall totals of `cpu.pressure`, `memory.pressure` and `io.pressure`; `memory.current` and `memory.peak` where present), prints the start sample, the end sample and the deltas beside the battery's wall time in the gate log and in its report, and prints the battery's own user and system CPU from process accounting on the same line, because a wall without its resource deltas cannot tell a slow candidate from a loaded node, and a duration regression needs its cause on the same line (`req:environment:wall-time-reported`). The samples name the cgroup's scope: on a cgroup shared by every session of a node the usage deltas are the node's load and the stall totals over the wall are the pressure figure, only a cgroup the gate entered for itself makes the cgroup deltas the gate's own, and the process-accounting figures are the gate's own in either case. A gate that prints a wall without its deltas, or cgroup figures without their scope, is a process defect, reported as a finding and fixed in the gate form.

**Invariant (Git identity is per repository)** · `inv:environment:git-identity-per-repository`

The machine carries no global git `user.name`, `user.email` or `user.signingkey`: every repository, and every lane clone at provisioning, sets its own local identity, and a commit that fails for a missing identity means that setup step was skipped, fixed by local configuration and never by a global. Forge credentials (`gh` state, tokens, deploy keys) are per-loop facts verified before use, never inherited from the environment, and no loop assumes it shares a forge account with another loop or with the owner. Signing keys are per loop, and each repository names its loop's signing subkey locally (`spec:signing:gpg-keys-and-commit-signing`).

**Rule (Private credential custody)** · `rule:environment:private-credential-custody`

The host's own uid owns no private credential: no gpg private key, ssh private key, forge token or harness sign-in. The exceptions are the public half of the server-provisioning key in the host's ssh directory, the owner's own desktop applications (including browsers and editors), and the rollback below. Every loop's private credential lives in that loop's private tier under the loop's uid and is reached through the loop entry in normal operation, because a host-owned credential is readable by every session and toolbox of the host. An unsandboxed host process can enter the host session's user namespace as root and reach every loop's private tier, since that one namespace maps every loop uid; this is a stated residual. A credential found at the host's uid outside those exceptions is a finding naming its migration to the owning loop's private tier. Until a rollback that keeps sign-ins in the private tier is installed on the host, the first loop on that host to move its Claude sign-ins into its private tier may roll back by moving only its own Claude sign-ins that the host held before the move, as they stand at rollback, back to their prior host home, never copying or reissuing them. This admits no other credential; the restored sign-ins serve only that loop's own workers through the launch route they used before the move, and while the exception lasts that route is the one exception to the routing sentence of (`def:lanes:host-worker`). This use bound does not limit who can read the restored sign-ins: every session and toolbox of the host can read them. When that private rollback is installed, any sign-ins still at the host's uid are a finding like any other; the exception is then over for every loop.

**Rule (AI attribution trailers)** · `rule:environment:ai-attribution-trailers`

An artifact an agent produces (a commit message, a letter, a post or a record) carries no AI attribution trailer by default: no `Co-Authored-By` naming a model and no "generated with" line. Its provenance is the repository's identity and the message's stated reason; a trailer names a tool rather than a fact of the change. A loop's explicitly stated policy in the loop's own documents may require or permit such a trailer, and only then does one appear.

**Warning (The angle-bracket c-h-a-r token)** · `warn:environment:five-character-token`

The token spelled angle bracket, the word c-h-a-r, angle bracket is kept out of every file saved to git, in code and prose alike, because chat transports substitute it with a role or account name: a pasted file containing it reads as code that cannot compile, and a reviewer correctly flags the artifact as self-refuting. In Rust, type inference (`let cs: Vec<_> = s.chars().collect()`) or a local `type` alias replaces the explicit generic; third-party text that contains it is quoted split or aliased.

**Procedure (Host tools build in the build toolbox)** · `alg:environment:host-tools-build-in-the-build-toolbox`

A tool is first looked for on the `PATH` of an existing toolbox and used directly when present. The host has no build route of its own: the SDK extensions its code editor's runtime carries serve the editor and are never used to build. A tool that executes on the host is built in the registered build toolbox on the distribution's packaged toolchain, package-scoped and `--release --locked`, at minimum priority, from the imported commit and on its lock, or on one resolved for this build where the commit carries none, with a provenance record naming the commit and the wall, because a binary cannot be reviewed as a text diff; every other tool the host lacks runs in a registered dedicated toolbox. Workers call a repository's registered prebuilt linter for its subcommands and never build it; rebuilding it after an import that touches it is the orchestrator's step.

**Rule (Face instructions)** · `rule:environment:face-instructions-agents-md`

A loop's face, the directory where its top-level session starts, carries its instructions in ``AGENTS.md``, which Codex, Claude and Antigravity read, with no vendor-named instruction file beside it. One source prevents divergent instructions between harnesses. Dispatched workers receive their own brief and charter rather than the face's instructions (`pref:environment:audience`).

**Rule (Loop memory home)** · `rule:environment:loop-memory-home`

A loop's automatic session memory lives in ``memory/`` in its loop home, beside ``private/`` rather than inside it, owned by the session account at mode 0700. This keeps memory with the loop while allowing its session to reach it without exposing the private tier. The loop home itself is not writable by the loop uid, so the loop cannot replace this directory. Where the harness offers a project setting for its memory directory, that setting names this directory; each harness specification states its setting or whether one is established. Worker homes disable automatic memory so that a worker does not inherit or write the session's accumulated instructions.

**Rule (Loop notes home)** · `rule:environment:loop-notes-home`

A loop keeps session-owned notes at mode 0700 in ``notes/`` in its loop home; notes owned by the loop uid belong in its private tier, in ``private/notes/`` or its private repository. Placement follows the reader's access and keeps durable notes with the loop instead of mixing them into its face. The face’s tracked files are specified by (`rule:oper:face-history`). Workers keep their task evidence in their assigned worker tree or, for an in-harness subagent, the place its brief allows, not in the session's memory or face.

{{overlay:sec:environment:instance-profile}}
