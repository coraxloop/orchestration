# Specification assembly manifest · `reg:assembly:specification-assembly`

Reading order and parent: (`guide:docnav:documentation`). Installed: (`preview:orch:which-part-to-read`).

This manifest declares the generic specification assembly. The original specification programme is recorded in (`proposal:spec:assembly-and-benchmarks`); command and output contracts belong to the tools specification (`[TOOLS-spec:outputspec:command-and-output-contracts]`). The displayed-head vocabulary follows (`conv:spec:area-vocabulary`) and (`conv:spec:mint-families`), while conformance measures the authored corpus. Every internal participating label minted by this manifest has area `assembly`; the title mint names the register as a document.

## Assembly and outline conventions · `sec:assembly:conventions`

**Convention (Assembly)** · `conv:assembly:assembly`

The following one-column table is the exact membership and owner-approved order of the authored parts. Each part appears exactly once and stands beside this manifest. `docs/spec.md` is the committed generated publication; it is not a part and does not participate in the label calculus.

|Part|
|----|
|`architecture.md`|
|`dispatch.md`|
|`mail.md`|
|`node-mail.md`|
|`hooks.md`|
|`lanes.md`|
|`server.md`|
|`deployment.md`|
|`conformance.md`|

**Convention (Displayed outline)** · `conv:assembly:displayed-outline`

Each labelled head of an authored part, including the part’s title, has one row in that part’s outline table. Head gives the full label, whose first field names the kind. Document gives the part’s path from the repository root. Double backticks around each of these two values keep the label and path from minting or citing while the outline check compares each label and path with the authored parts in both directions. Title gives the head’s wording and Scope describes the statement in one line. Both are ordinary table text. Use double backticks for any label displayed there. Each label occurs once in the outlines and uses the conceptual-home area of its part. Shape measurement covers the whole subscribed corpus.

## Architecture and authority outline · `sec:assembly:architecture-outline`

Part: `docs/spec/architecture.md`. It fixes the system boundary, actors, authority layers, instruction audiences, harness boundaries, trust domains, mutable-state ownership, and host/server direction without freezing registry facts that the accepted concept leaves mutable.

|Head|Document|Title|Scope|
|----|--------|-----|-----|
|``spec:architecture:architecture-and-authority``|``docs/spec/architecture.md``|Architecture and authority|Define the system boundary, the actors who make decisions and the evidence they can trust.|
|``sec:architecture:purpose-and-boundary``|``docs/spec/architecture.md``|Purpose and boundary|Delimit the orchestration system from lane application work and model-provider internals.|
|``sec:architecture:actors-and-roles``|``docs/spec/architecture.md``|Actors and roles|Organize the actors, their responsibilities, and their owned decisions.|
|``sec:architecture:authority-layers``|``docs/spec/architecture.md``|Authority layers|Organize precedence across machine rules, orchestration policy, charters, briefs, runbooks, and executables.|
|``sec:architecture:harness-boundaries``|``docs/spec/architecture.md``|Harness boundaries|Organize the distinct Claude and Codex instruction and launch surfaces.|
|``sec:architecture:trust-and-state``|``docs/spec/architecture.md``|Trust and state|Organize trust domains, information flow, and mutable-state ownership.|
|``sec:architecture:architecture-evidence``|``docs/spec/architecture.md``|Architecture evidence|Organize the architecture-specific acceptance evidence.|
|``def:architecture:system-subject``|``docs/spec/architecture.md``|Definition (System subject)|Define the orchestration system whose behavior the specification governs.|
|``def:architecture:orchestrator``|``docs/spec/architecture.md``|Definition (Orchestrator)|Define the top-level coordinator that dispatches, reviews, integrates, and gates work.|
|``def:architecture:worker``|``docs/spec/architecture.md``|Definition (Worker)|Define a dispatched execution context governed by a harness charter and a brief.|
|``def:architecture:harness``|``docs/spec/architecture.md``|Definition (Harness)|Define the provider-specific surface that launches and resumes a worker.|
|``def:architecture:compute-server``|``docs/spec/architecture.md``|Definition (Compute server)|Define the untrusted shared execution domain used for routine computation.|
|``def:architecture:trusted-host``|``docs/spec/architecture.md``|Definition (Trusted host)|Define the authoritative domain that reviews returned material and records final verdicts.|
|``term:architecture:authority``|``docs/spec/architecture.md``|Terminology (Authority)|Fix authority as the right to decide a class of facts rather than mere access to them.|
|``term:architecture:evidence``|``docs/spec/architecture.md``|Terminology (Evidence)|Fix evidence as reviewable output that supports but does not itself issue a trusted verdict.|
|``sig:architecture:actor-roles``|``docs/spec/architecture.md``|Signature (Actor roles)|Name the role relation between orchestrator, worker, harness, server, and corpus owner.|
|``sig:architecture:instruction-surfaces``|``docs/spec/architecture.md``|Signature (Instruction surfaces)|Name the rule-bearing surfaces and the audiences to which each is delivered.|
|``tab:architecture:actor-responsibilities``|``docs/spec/architecture.md``|Table (Actor responsibilities)|Map each actor to its duties, prohibited duties, and authoritative outputs.|
|``diag:architecture:trust-domains``|``docs/spec/architecture.md``|Diagram (Trust domains)|Show the trusted host, harness contexts, shared server, and one-way review boundary.|
|``inv:architecture:layered-authority``|``docs/spec/architecture.md``|Invariant (Layered authority)|Preserve the deployed split among machine facts, orchestration policy, charters, briefs, runbooks, and code.|
|``rule:architecture:machine-facts-precede``|``docs/spec/architecture.md``|Rule (Machine facts precede)|Give universal machine constraints precedence within every instruction audience they govern.|
|``rule:architecture:orchestration-policy-owner``|``docs/spec/architecture.md``|Rule (Orchestration policy owner)|Assign dispatch and supervision policy to the specification parts and deliver their location through the orchestrator-only rulebook.|
|``rule:architecture:charter-plus-brief``|``docs/spec/architecture.md``|Rule (Charter plus brief)|Limit a worker's standing authority to its harness charter plus its dispatched brief.|
|``rule:architecture:audience-separation``|``docs/spec/architecture.md``|Rule (Audience separation)|Prevent an instruction surface from being discovered or injected into an unintended audience.|
|``req:architecture:reachable-documentation``|``docs/spec/architecture.md``|Requirement (Documentation is reachable with a way back)|Require forward reachability and explicit parent return paths without widening instruction audiences.|
|``inv:architecture:two-harnesses-one-evidence-path``|``docs/spec/architecture.md``|Invariant (Two harnesses, one evidence path)|Require both harnesses to return evidence to the same reviewing orchestrator.|
|``spec:architecture:claude-harness-boundary``|``docs/spec/architecture.md``|Specification (Claude harness boundary)|Specify the Claude worker's launch, instruction, callback, and transcript boundary at system level.|
|``spec:architecture:codex-harness-boundary``|``docs/spec/architecture.md``|Specification (Codex harness boundary)|Specify the Codex lane's launch, resume, charter, run-directory, and report boundary at system level.|
|``req:architecture:harness-equivalent-outcomes``|``docs/spec/architecture.md``|Requirement (Harness-equivalent outcomes)|Require equivalent review evidence despite provider-specific execution mechanics.|
|``prin:architecture:separation-inside-an-installation``|``docs/spec/architecture.md``|Principle (Separation inside an installation)|State what separation between accounts guards against, what it does not promise, and when parties need separate installations.|
|``rule:architecture:mutable-state-ownership``|``docs/spec/architecture.md``|Rule (Mutable-state ownership)|Assign every mutable state file or registry to exactly one maintaining authority.|
|``req:architecture:no-change-claim-scope``|``docs/spec/architecture.md``|Requirement (No-change claims name the state preserved)|Name the entries and metadata a command preserves and report unavoidable access-time changes.|
|``rule:architecture:opened-object-identity``|``docs/spec/architecture.md``|Rule (Act on the opened object)|Use the opened directory descriptor for subsequent checks and operations.|
|``rule:architecture:shared-judgement-keeps-walk``|``docs/spec/architecture.md``|Rule (Shared judgement keeps each command's walk)|Share the decision about observed facts while each command retains its own traversal.|
|``req:architecture:executable-settings-trust``|``docs/spec/architecture.md``|Requirement (Executable settings have trusted writers)|Check the owners and modes of executable settings and their directory through opened descriptors.|
|``rule:architecture:value-shape-and-origin``|``docs/spec/architecture.md``|Rule (Value shape and origin are separate)|Validate both the form and the source of values received through channels others can write.|
|``rule:architecture:inspection-does-not-run-subject-programs``|``docs/spec/architecture.md``|Rule (Inspection does not run subject-named programs)|Prevent inspected material from selecting programs that run during inspection.|
|``req:architecture:bounded-child-result``|``docs/spec/architecture.md``|Requirement (Child output and lifetime are bounded)|Cap each output stream and stop and reap the child when a limit expires or a cap is crossed.|
|``rule:architecture:fixed-loop-report-helpers``|``docs/spec/architecture.md``|Rule (Inspecting commands fix helpers and child environments)|Fix helper paths and pass each child only the environment it needs.|
|``req:architecture:system-program-chain-trust``|``docs/spec/architecture.md``|Requirement (System-program links have trusted writers)|Bound link resolution and check who can change each link and the final program.|
|``rule:architecture:host-to-server-direction``|``docs/spec/architecture.md``|Rule (Host-to-server direction)|Permit authoritative source to flow from the trusted host into the compute domain only.|
|``rule:architecture:server-results-are-data``|``docs/spec/architecture.md``|Rule (Server results are data)|Treat every artifact returning from the server as untrusted data pending review.|
|``inv:architecture:published-package-content-is-signed``|``docs/spec/architecture.md``|Invariant (Published package content is signed)|Bind public registry package content to the loop's signed tag, comparing server-assembled packages before publication.|
|``proto:architecture:returned-evidence-review``|``docs/spec/architecture.md``|Protocol (Returned evidence review)|Sequence quarantine, textual inspection, local integration, and trusted verification.|
|``req:architecture:quarantined-import``|``docs/spec/architecture.md``|Requirement (Quarantined import)|Require returned source history to land in isolated references before integration.|
|``inv:architecture:trusted-final-gate``|``docs/spec/architecture.md``|Invariant (Trusted final gate)|Keep the verdict of record on reviewed host state regardless of server-green evidence.|
|``rule:architecture:dynamic-facts-stay-in-registries``|``docs/spec/architecture.md``|Rule (Dynamic facts stay in registries)|Keep rosters, budgets, identities, and toolchain versions out of normative specification prose.|
|``rule:architecture:stable-constraints-govern-registries``|``docs/spec/architecture.md``|Rule (Stable constraints govern registries)|State the durable requirements that mutable registries and runbooks must satisfy.|
|``rule:architecture:external-contract-stability``|``docs/spec/architecture.md``|Rule (External contract stability)|Hold streams, exit meanings, and final report lines stable across implementation changes.|
|``proto:architecture:internal-state-migration``|``docs/spec/architecture.md``|Protocol (Internal state migration)|Permit internal state-shape change only through an explicit declared migration path.|
|``req:architecture:migration-declaration``|``docs/spec/architecture.md``|Requirement (Migration declaration)|Require compatibility scope, conversion, rollback, and evidence for every internal-state migration.|
|``scenario:architecture:instruction-surface-contamination``|``docs/spec/architecture.md``|Scenario (Instruction-surface contamination)|Specify detection and recovery when a rulebook reaches a worker or the wrong harness.|
|``scenario:architecture:stale-machine-fact``|``docs/spec/architecture.md``|Scenario (Stale machine fact)|Specify reconciliation when a charter or runbook drifts from governing machine facts.|
|``verif:architecture:authority-matrix``|``docs/spec/architecture.md``|Verification (Authority matrix)|Recompute every governed fact against its owner, audience, and precedence layer.|
|``gate:architecture:architecture-conformance``|``docs/spec/architecture.md``|Gate (Architecture conformance)|Block publication until every part respects the actor, authority, audience, and trust partition.|

## Dispatch and supervision outline · `sec:assembly:dispatch-outline`

Part: `docs/spec/dispatch.md`. It owns worker selection, explicit dispatch declarations, read-back gating, callback-led supervision, degraded operation, recovery, and terminal dispatch outcomes.

|Head|Document|Title|Scope|
|----|--------|-----|-----|
|``spec:dispatch:dispatch-and-supervision``|``docs/spec/dispatch.md``|Dispatch and supervision|Describe how the system selects, authorizes, supervises and closes worker assignments.|
|``sec:dispatch:scope``|``docs/spec/dispatch.md``|Scope|Delimit dispatch and supervision from worker execution and hook implementation.|
|``sec:dispatch:selection``|``docs/spec/dispatch.md``|Worker selection|Organize task weight, rosters, and lane watcher exceptions.|
|``sec:dispatch:gated-dispatch``|``docs/spec/dispatch.md``|Gated dispatch|Organize declarations, read-back, correction, and proceed authorization.|
|``sec:dispatch:supervision``|``docs/spec/dispatch.md``|Supervision|Cover outstanding duties, recover observation and respond to stalls.|
|``sec:dispatch:owner-interface``|``docs/spec/dispatch.md``|Owner interface|Organize questions, commands, presentations, and transcript extraction addressed to the owner.|
|``rule:dispatch:owner-desk-boundary``|``docs/spec/dispatch.md``|Rule (The owner's desk receives visible choices)|Limit referrals to the owner and make the available choices visible.|
|``sec:dispatch:degraded-operation``|``docs/spec/dispatch.md``|Degraded operation|Organize deliberate degradation, probing, recovery, and terminal failure.|
|``def:dispatch:dispatch``|``docs/spec/dispatch.md``|Definition (Dispatch)|Define one bounded assignment of work to one selected worker context.|
|``def:dispatch:worker-tier``|``docs/spec/dispatch.md``|Definition (Worker tier)|Define a roster position by capability and operating mode rather than by mutable model value.|
|``term:dispatch:normal-mode``|``docs/spec/dispatch.md``|Terminology (Normal mode)|Name operation using the owner-approved primary capability roster.|
|``term:dispatch:degraded-mode``|``docs/spec/dispatch.md``|Terminology (Degraded mode)|Name the recorded impairment state whose degraded roster names no producing tier; observation stays with the watcher role.|
|``term:dispatch:follower-task``|``docs/spec/dispatch.md``|Terminology (Watcher role)|Name the lighter in-harness observation role, its kinds and read-only boundary, without owning a producer's deliverable.|
|``sig:dispatch:dispatch-declaration``|``docs/spec/dispatch.md``|Signature (Dispatch declaration)|Fix the required model, reasoning depth, read-back policy, scope, and report fields of a brief.|
|``tab:dispatch:role-roster``|``docs/spec/dispatch.md``|Table (Role roster)|Map task classes to normal-tier and watcher roles without embedding current model names.|
|``rule:dispatch:explicit-model``|``docs/spec/dispatch.md``|Rule (Explicit model)|Require every dispatch to state its selected model rather than inherit one.|
|``rule:dispatch:explicit-reasoning``|``docs/spec/dispatch.md``|Rule (Explicit reasoning depth)|Require every dispatch to state its intended reasoning depth.|
|``rule:dispatch:explicit-read-back``|``docs/spec/dispatch.md``|Rule (Explicit read-back policy)|Gate every lane worker by a read-back and authorization exchanged with its own loop by mail.|
|``rule:dispatch:authorization-names-latest-read-back``|``docs/spec/dispatch.md``|Rule (Authorization names the latest read-back)|Require authorization to identify the latest read-back occurrence under either transport.|
|``rule:dispatch:task-weight-selection``|``docs/spec/dispatch.md``|Rule (Task-weight selection)|Select worker capability from the bounded bite's judgment and verification burden.|
|``rule:dispatch:follower-exception``|``docs/spec/dispatch.md``|Rule (Watcher exception)|Permit the watcher role in normal operation only for non-deliverable observation work.|
|``req:dispatch:manufactured-bite``|``docs/spec/dispatch.md``|Requirement (Manufactured bite)|Require exact scope, files, constraints, verification, and report shape before launch.|
|``req:dispatch:design-names-focused-tests``|``docs/spec/dispatch.md``|Requirement (Design names its focused tests)|Name focused tests, their commands and claims, deferred testing and continuing obligations before implementation.|
|``req:dispatch:public-constructor-scope``|``docs/spec/dispatch.md``|Requirement (Public constructors enter the brief and gate)|Identify affected constructors and compile and lint the workspace when extending a public structure.|
|``proto:dispatch:read-back-gate``|``docs/spec/dispatch.md``|Protocol (Read-back gate)|Sequence enrollment where signed letters are active, read-back mail, the worker's inbox wait, audit, correction if needed, and authorization by mail.|
|``scenario:dispatch:read-back-correction``|``docs/spec/dispatch.md``|Scenario (Read-back correction)|Split or promote a bite after the permitted correction still misses its contract.|
|``rule:dispatch:gated-tier-audit``|``docs/spec/dispatch.md``|Rule (Gated-tier audit)|Require diff review and independent claim recomputation for gated workers.|
|``rule:dispatch:brief-design-review``|``docs/spec/dispatch.md``|Rule (Review the brief's design)|Report faults in a prescribed design as part of the review.|
|``rule:dispatch:brief-and-letter-claims``|``docs/spec/dispatch.md``|Rule (Check brief and letter claims before sending)|Verify claims about the tree and command behavior before sending them.|
|``rule:dispatch:briefs-cite-the-rules-they-state``|``docs/spec/dispatch.md``|Rule (Briefs cite the rules they state)|Cite the governing decision, rule or requirement for each obligation in a brief.|
|``rule:dispatch:letters-carry-communication``|``docs/spec/dispatch.md``|Rule (Letters carry communication; data travels by ref)|Use letters to communicate decisions and verified references to transfer data.|
|``rule:dispatch:briefs-bound-shared-implementation``|``docs/spec/dispatch.md``|Rule (Briefs bound shared implementation)|Identify the component to share and the behavior each caller retains.|
|``rule:dispatch:confinement-governs-mutations``|``docs/spec/dispatch.md``|Rule (Confinement governs mutations, not placement)|Distinguish permission to edit files from authority to introduce a mechanism.|
|``rule:dispatch:no-background-task-chips``|``docs/spec/dispatch.md``|Rule (No background-task chips)|Route follow-up work into the project backlog instead of spawning untracked task chips.|
|``listing:dispatch:brief-opener``|``docs/spec/dispatch.md``|Listing (Brief opener)|Fix the brief opener, including enrollment before read-back where signed letters are active.|
|``conv:dispatch:two-commit-tracks``|``docs/spec/dispatch.md``|Convention (Two commit tracks)|Separate ungated squash commits from a budget of named commits that pass the cheap checks.|
|``sec:dispatch:slice-work``|``docs/spec/dispatch.md``|Slice work|Organize backlog selection, branch ownership, review and landing.|
|``def:dispatch:slice-worker``|``docs/spec/dispatch.md``|Definition (Slice worker)|Define the producer who selects and delivers a slice of the backlog.|
|``rule:dispatch:producing-workers-run-in-boxes``|``docs/spec/dispatch.md``|Rule (Producing workers run in boxes)|Describe the box boundary and the host form available after worker arrival activation.|
|``def:dispatch:backlog-manager``|``docs/spec/dispatch.md``|Definition (Backlog manager)|Identify the worker who classifies and maintains a loop’s backlog.|
|``def:dispatch:priorities-register``|``docs/spec/dispatch.md``|Definition (Priorities register)|Order open work by group and explain priorities, dependencies and holdings.|
|``rule:dispatch:workers-clone-from-bare-repositories``|``docs/spec/dispatch.md``|Rule (Workers clone from bare repositories)|Supply lane bare repositories from which workers make their own checkouts.|
|``proto:dispatch:slice-dispatch``|``docs/spec/dispatch.md``|Protocol (Slice dispatch)|Trace selection, authorization, production and review of a backlog slice.|
|``rule:dispatch:lane-branch-merge-in``|``docs/spec/dispatch.md``|Rule (Lane branches merge in, never rewrite)|Merge a moved base into the published branch and append corrections.|
|``rule:dispatch:review-preparation-and-correction-are-granted``|``docs/spec/dispatch.md``|Rule (Review preparation and correction are granted)|Specify which review actions need an explicit grant in the review letter.|
|``rule:dispatch:reviewer-continuity-per-lane``|``docs/spec/dispatch.md``|Rule (Reviewer continuity for a lane)|Keep the same reviewer through corrections where possible.|
|``proto:dispatch:review-branch-landing``|``docs/spec/dispatch.md``|Protocol (Review-branch staging and landing)|Describe how a review branch is prepared, checked and landed.|
|``req:dispatch:contributing-guide``|``docs/spec/dispatch.md``|Requirement (Contributing guide)|Give contributors, workers and reviewers a first reading in each repository.|
|``inv:dispatch:silence-settles-nothing``|``docs/spec/dispatch.md``|Invariant (Silence settles nothing)|Inspect effects and liveness before repeating unseen work.|
|``rule:dispatch:inspect-before-repeating``|``docs/spec/dispatch.md``|Rule (Inspect before repeating)|Reconcile uncertain work and protect against a late finish.|
|``inv:dispatch:callbacks-before-watchdog``|``docs/spec/dispatch.md``|Invariant (Written down before launch)|Preserve the duty, evidence location and deadline across sessions.|
|``rule:dispatch:lane-callback-coverage``|``docs/spec/dispatch.md``|Rule (Lane callback coverage)|Keep the session free through one loop wait or a watcher per lane.|
|``def:dispatch:letters``|``docs/spec/dispatch.md``|Definition (Superloop mail)|Define mail between loops and workers, in which only a letter from a worker's own loop steers it.|
|``proto:dispatch:inbox-watcher``|``docs/spec/dispatch.md``|Protocol (Loop inbox watcher)|Keep an inbox watcher active independently of heartbeat, with bounded blocking calls, held metadata and once-only hand-backs.|
|``proto:dispatch:heartbeat-supervision``|``docs/spec/dispatch.md``|Protocol (Heartbeat supervision)|Check observer life, deadlines and duty coverage only.|
|``req:dispatch:progress-measurement``|``docs/spec/dispatch.md``|Requirement (Progress measurement)|Record source, size, time, and comparison basis for every liveness judgment.|
|``scenario:dispatch:stalled-worker``|``docs/spec/dispatch.md``|Scenario (Stalled worker)|Reverify the worktree, resume promptly, and request small durable increments after no growth.|
|``proto:dispatch:external-interruption-resume``|``docs/spec/dispatch.md``|Protocol (External interruption resumes one thread)|Resume interrupted work in the same thread while its identity and evidence survive.|
|``scenario:dispatch:log-eater-loss``|``docs/spec/dispatch.md``|Scenario (Lane watcher loss)|Restore observation from retained evidence without restarting work.|
|``proto:dispatch:log-eater-callback``|``docs/spec/dispatch.md``|Protocol (Lane watcher callback)|Record duties before launch and keep duties recorded until the session takes each result once.|
|``rule:dispatch:timing-led-decisions``|``docs/spec/dispatch.md``|Rule (Timing-led decisions)|Decide with measured durations, report civil instants as explicit UTC, and treat overruns or missing timings as findings.|
|``rule:dispatch:turn-end``|``docs/spec/dispatch.md``|Rule (Turn end)|End an orchestrator turn only at task completion or when blocked on the user.|
|``proto:dispatch:owner-questions``|``docs/spec/dispatch.md``|Protocol (Questions to the owner)|Shape an owner question in four parts so it is answered at a glance or safely left.|
|``req:dispatch:owner-commands``|``docs/spec/dispatch.md``|Requirement (Reported commands and owner deletion)|Retain self-verifying command output in the report and leave irreversible deletion outside reproducible places to the owner.|
|``rule:dispatch:host-removal-authority``|``docs/spec/dispatch.md``|Rule (Removal authority follows the place)|Let the place decide who may delete for good: the loop in its account's cache and as an unprivileged account on transient compute servers, a person everywhere else.|
|``rule:dispatch:published-history-rewrite-authority``|``docs/spec/dispatch.md``|Rule (Published history is a person's own act)|Reserve rewriting fetched history to the person because its distribution cannot be recalled.|
|``rule:dispatch:user-presentations``|``docs/spec/dispatch.md``|Rule (User presentations)|Present to the user as a standalone HTML file rather than a harness artifact.|
|``req:dispatch:local-file-reading-aid``|``docs/spec/dispatch.md``|Requirement (Local files remain readable presentations)|Keep exported pages readable from disk when a browser blocks access across frames.|
|``rule:dispatch:transcript-extraction``|``docs/spec/dispatch.md``|Rule (Transcript extraction)|Extract pasted chat bytes from the session transcript rather than retyping them.|
|``proto:dispatch:degraded-mode-entry``|``docs/spec/dispatch.md``|Protocol (Degraded-mode entry)|Record the failure, stamp degraded state, and choose a healthy disposition deliberately.|
|``rule:dispatch:within-vendor-degradation``|``docs/spec/dispatch.md``|Rule (Within-vendor degradation)|The impaired vendor's degraded roster names no producing tier; observation stays with the watcher role.|
|``rule:dispatch:cross-vendor-normal``|``docs/spec/dispatch.md``|Rule (Cross-vendor normal tier)|Answer isolated impairment with the other vendor's normal tier rather than a smaller producer.|
|``proto:dispatch:normal-tier-probe``|``docs/spec/dispatch.md``|Protocol (Normal-tier probe)|Periodically retry the normal tier and clear degraded state on demonstrated recovery.|
|``scenario:dispatch:terminal-worker-failure``|``docs/spec/dispatch.md``|Scenario (Terminal worker failure)|Stop retrying only at a defined terminal condition and preserve the evidence gathered.|
|``verif:dispatch:dispatch-record``|``docs/spec/dispatch.md``|Verification (Dispatch record)|Check that declarations, gate events, timings, callbacks, and terminal status agree.|
|``gate:dispatch:dispatch-completion``|``docs/spec/dispatch.md``|Gate (Dispatch completion)|Accept a dispatch only when its scoped deliverable and report contract are both satisfied.|

## Superloop mail outline · `sec:assembly:mail-outline`

Part: `docs/spec/mail.md`. It owns the common loop and worker mail model, stable addresses, filesystem permissions, service delivery, notification and replacement of legacy correspondence.

|Head|Document|Title|Scope|
|----|--------|-----|-----|
|``spec:mail:superloop-mail-system``|``docs/spec/mail.md``|Superloop mail system|Define how loops and workers address, deliver and receive letters.|
|``sec:mail:domain-and-names``|``docs/spec/mail.md``|Domain and names|Define letters, names, folders and the authority boundary.|
|``def:mail:letter``|``docs/spec/mail.md``|Definition (Letter)|Admit opaque bytes without an embedded envelope.|
|``def:mail:maximum-letter-bytes``|``docs/spec/mail.md``|Definition (Letter size constant)|Declare the inclusive one-MiB content bound.|
|``def:mail:address``|``docs/spec/mail.md``|Definition (Address)|Qualify worker names within their creating loops.|
|``reg:mail:identity-names``|``docs/spec/mail.md``|Register (Identity name grammar)|Give registry and mail consumers one name language.|
|``lang:mail:names``|``docs/spec/mail.md``|Language (Mail names)|Fix the ABNF of addresses, slugs and UTC millisecond delivery names.|
|``def:mail:folder``|``docs/spec/mail.md``|Definition (Mail folder)|Place the five directories and define their names and moves.|
|``dec:mail:unfinished-delivery-names-visible``|``docs/spec/mail.md``|Decision (Unfinished delivery names are visible)|Hidden sending work and final naming at delivery are not promised.|
|``inv:mail:data-not-authority``|``docs/spec/mail.md``|Invariant (Authority follows sender role)|Preserve principal steering and treat every other sender as data.|
|``proto:mail:round-transport``|``docs/spec/mail.md``|Protocol (Briefing and steering over mail)|Bind first and resumed briefs and watcher evidence to verified mail deliveries.|
|``sec:mail:identity-and-directories``|``docs/spec/mail.md``|Identity and directories|Bind birth identity, configuration, routing and filesystem access.|
|``rule:mail:worker-birth-name``|``docs/spec/mail.md``|Rule (Worker birth name)|Keep worker birth names stable and never reuse them.|
|``rule:mail:worker-uid-lifetime``|``docs/spec/mail.md``|Rule (Worker uid lifetime)|Reconcile retirement, shared identities and retained receipts before uid reuse.|
|``def:mail:loop-configuration``|``docs/spec/mail.md``|Definition (Loop configuration)|Define the loop-owned worker directory and directed whitelist in one TOML file.|
|``proto:mail:resolve``|``docs/spec/mail.md``|Protocol (Recipient resolution)|Resolve through the two directories and enforce the worker estate boundary.|
|``rule:mail:ownership``|``docs/spec/mail.md``|Rule (Ownership and confinement)|Bound the two service powers by the complete view and preserve actor isolation.|
|``dec:mail:completed-files-are-actor-owned``|``docs/spec/mail.md``|Decision (Completed files are actor-owned)|Protection of completed files against their holder’s edits is not promised.|
|``dec:mail:bounded-service-powers-accepted``|``docs/spec/mail.md``|Decision (Bounded service powers are accepted)|A capability-free service is not promised.|
|``rule:mail:box-mount``|``docs/spec/mail.md``|Rule (Worker box mount)|Expose the worker mailbox and its separate read-only lifetime receipts.|
|``ansatz:mail:discretionary-modes``|``docs/spec/mail.md``|Ansatz (Filesystem-only provenance)|Separate actor-owned completed files from protected authority receipts.|
|``sec:mail:delivery-service``|``docs/spec/mail.md``|Delivery service|Specify the sending sequence, authority receipts and accepted losses.|
|``def:mail:service``|``docs/spec/mail.md``|Definition (Service responsibility)|Assign delivery to one host service and unit.|
|``rule:mail:delivery-order``|``docs/spec/mail.md``|Rule (Delivery order and clock)|Preserve sender-local slug order and worker-lifetime receipt time without a global watermark.|
|``dec:mail:sender-fairness-not-promised``|``docs/spec/mail.md``|Decision (Sender fairness is not promised)|Round-robin service and fairness between senders are not promised.|
|``dec:mail:delivery-names-without-global-order``|``docs/spec/mail.md``|Decision (Delivery names have no global order)|A never-reused global instant and a timestamp shared by both copies are not promised.|
|``proto:mail:deliver``|``docs/spec/mail.md``|Protocol (Delivery and sender completion)|Give before sender completion, with named syncs and duplicate-tolerant restart.|
|``dec:mail:duplicate-delivery-accepted``|``docs/spec/mail.md``|Decision (Duplicate delivery is accepted)|Delivery exactly once is not promised.|
|``dec:mail:workspace-loss-accepted``|``docs/spec/mail.md``|Decision (Loss of a worker tree is accepted)|Recovery of bytes removed with a worker tree is not promised.|
|``def:mail:records``|``docs/spec/mail.md``|Definition (Service records)|Keep protected own-loop receipts, time order and retained execution evidence.|
|``dec:mail:ordinary-delivery-history-not-kept``|``docs/spec/mail.md``|Decision (Ordinary delivery history is not kept)|A general delivery journal and thirty-day terminal history are not promised.|
|``dec:mail:receipts-bind-words-not-carriers``|``docs/spec/mail.md``|Decision (Receipts bind words, not carriers)|Proof that a particular file was the delivered inode is not promised.|
|``dec:mail:receipt-metadata-visible-to-shared-identity``|``docs/spec/mail.md``|Decision (Shared identity exposes receipt metadata)|Caller-private verification answers are not promised.|
|``dec:mail:delivery-capacity-best-effort``|``docs/spec/mail.md``|Decision (Delivery capacity is best effort)|Aggregate journal and staging reservations and capacity caps are not promised.|
|``dec:mail:history-compaction-not-required``|``docs/spec/mail.md``|Decision (History compaction is not required)|An aggregate history commitment, transaction compaction and its cleanup schedule are not promised.|
|``rule:mail:refusal``|``docs/spec/mail.md``|Rule (Visible refusal)|Return pre-delivery failures with best-effort plain reasons and bounded retries.|
|``dec:mail:refusal-reasons-best-effort``|``docs/spec/mail.md``|Decision (Refusal reasons are best effort)|A reason beside every refusal and a stable code-and-digest sidecar are not promised.|
|``sec:mail:notice-and-cutover``|``docs/spec/mail.md``|Notice, waiting and cutover|Specify observation and the one-time replacement of old correspondence.|
|``rule:mail:notice``|``docs/spec/mail.md``|Rule (Loop notice)|Emit only the fixed one-line arrival notice.|
|``proto:mail:watch``|``docs/spec/mail.md``|Protocol (Inbox watcher)|Wait on ordinary filesystem events and reconcile by listing.|
|``proto:mail:migration``|``docs/spec/mail.md``|Protocol (One-time migration)|Convert the whole host once without unresolved old work or a compatibility reader.|
|``sec:mail:implementation-contract``|``docs/spec/mail.md``|Implementation contract|Collect tools obligations and their evidence.|
|``req:mail:service-and-unit``|``docs/spec/mail.md``|Requirement (Delivery core and user unit)|Require the complete bounded service and shared sending implementation.|
|``req:mail:loop-birth``|``docs/spec/mail.md``|Requirement (Loop mail at birth)|Require mail folders and initial configuration at loop birth.|
|``req:mail:worker-birth``|``docs/spec/mail.md``|Requirement (Worker birth in the lane launcher)|Require names and folders before worker launch, preserving lifecycle identity.|
|``req:mail:box-mount``|``docs/spec/mail.md``|Requirement (Confined box mount)|Verify mailbox isolation and the separate read-only receipt view.|
|``req:mail:notice-and-wait``|``docs/spec/mail.md``|Requirement (Notice and ordinary waiting)|Require notice-only hooks and ordinary inbox observation.|
|``req:mail:migration-command``|``docs/spec/mail.md``|Requirement (Migration command)|Require verifiable conversion, rollback and transport retirement.|
|``req:mail:round-transport``|``docs/spec/mail.md``|Requirement (Round transport over mail)|Require resumed and in-round steering with retained driver evidence.|
|``req:mail:name-alignment``|``docs/spec/mail.md``|Requirement (Registry and mail name alignment)|Require one shared validator contract without narrower mail names.|
|``req:mail:records-recovery-retention``|``docs/spec/mail.md``|Requirement (Receipts and retained evidence)|Verify protected receipts, retirement, restore and retained authority evidence.|
|``req:mail:inbox-publication``|``docs/spec/mail.md``|Requirement (Delivery before sender completion)|Verify delivery-before-sent syncs, rollback and restart without a journal.|
|``req:mail:legacy-entry-retirement``|``docs/spec/mail.md``|Requirement (Legacy loop entry retirement)|Remove obsolete loop entry handlers and reserved words.|
|``reg:mail:tools-conformance``|``docs/spec/mail.md``|Register (Tools conformance)|Index the labelled requirements for implementation consumers.|

## Compute-node mail outline · `sec:assembly:node-mail-outline`

Part: `docs/spec/node-mail.md`. It owns the conditional service contract for correspondence among accounts of one node, separate from host mail and without requiring deployment.

|Head|Document|Title|Scope|
|----|--------|-----|-----|
|``spec:nodemail:node-mail-system``|``docs/spec/node-mail.md``|Mail among compute-node accounts|Describe correspondence between accounts on a compute node that offers mail.|
|``sec:nodemail:service-scope``|``docs/spec/node-mail.md``|Scope and account names|Bind nodes providing the service without requiring an estate to install it.|
|``sec:nodemail:service-properties``|``docs/spec/node-mail.md``|Service properties|State the local correspondence guarantees and their limits.|
|``sec:nodemail:service-recipient-policy``|``docs/spec/node-mail.md``|Recipient policy|State the recipient setting and sending-error treatment.|
|``def:nodemail:address``|``docs/spec/node-mail.md``|Definition (Node address)|Use the registered system account name as its node-local mailbox address.|
|``inv:nodemail:node-local``|``docs/spec/node-mail.md``|Invariant (Node-local correspondence)|Keep endpoints, resolution and delivery within one node.|
|``inv:nodemail:account-provenance``|``docs/spec/node-mail.md``|Invariant (Account-bound provenance)|Attribute accepted bytes to the registered source account and keep a locally inserted entry from counting as service delivery.|
|``inv:nodemail:data-only``|``docs/spec/node-mail.md``|Invariant (Receipt supplies no authority)|Keep receipt and signatures from granting task authority to any recipient.|
|``inv:nodemail:private-correspondence``|``docs/spec/node-mail.md``|Invariant (Private correspondence between accounts)|Protect correspondence from unrelated accounts while naming the trusted service and administrator.|
|``inv:nodemail:opaque-delivery``|``docs/spec/node-mail.md``|Invariant (Opaque bounded letters and visible refusal)|Preserve bounded uninterpreted bytes and distinguish visible refusal from delivery.|
|``inv:nodemail:sent-follows-delivery``|``docs/spec/node-mail.md``|Invariant (Sent follows delivery)|Keep sent publication at or after delivery; other delivery, capacity and fairness are best effort.|
|``rule:nodemail:recipient-policy``|``docs/spec/node-mail.md``|Rule (Recipient policy)|Use open correspondence or listed pairs as one setting, return sending errors unsent, check syntax strictly and give ergonomic errors.|

## Hook state-machines outline · `sec:assembly:hooks-outline`

Part: `docs/spec/hooks.md`. It models both deployed hook machines as states, inputs, transitions, outputs, persistence, timing bounds, deduplication, exceptional paths, and fail-open behavior.

|Head|Document|Title|Scope|
|----|--------|-----|-----|
|``spec:hooks:hook-state-machines``|``docs/spec/hooks.md``|Hook state machines|Describe how injection and heartbeat hooks respond to events and recover from failures.|
|``rule:hooks:letters-context``|``docs/spec/hooks.md``|Rule (Mail notice)|Emit only the one-line arrival notice at the existing hook positions.|
|``sec:hooks:scope``|``docs/spec/hooks.md``|Scope|Delimit hook behavior from orchestration policy and worker lifecycle.|
|``sec:hooks:shared-machine-contract``|``docs/spec/hooks.md``|Shared machine contract|Organize graph representation, inputs, persistence, outputs, and safety posture.|
|``sec:hooks:orchestration-injection``|``docs/spec/hooks.md``|Orchestration injection|Organize the top-level rulebook injection state machine.|
|``sec:hooks:heartbeat-guard``|``docs/spec/hooks.md``|Heartbeat guard|Organize the stop-hook heartbeat state machine.|
|``sec:hooks:hook-evidence``|``docs/spec/hooks.md``|Hook evidence|Organize transition, subprocess, persistence, and timing verification.|
|``def:hooks:hook-machine``|``docs/spec/hooks.md``|Definition (Hook machine)|Define a harness callback as a total state transition with a protocol-owned verdict.|
|``sig:hooks:hook-event``|``docs/spec/hooks.md``|Signature (Hook event)|Name the common event payload, persisted state, emitted output, and elapsed-time fields.|
|``def:hooks:hook-state-store``|``docs/spec/hooks.md``|Definition (Hook state store)|Define per-session and per-project state whose ownership belongs to the hook implementation.|
|``rule:hooks:direct-state-graph``|``docs/spec/hooks.md``|Rule (Direct state graph)|Require each hook machine to be represented directly as explicit graph nodes and edges.|
|``inv:hooks:fail-open-safety``|``docs/spec/hooks.md``|Invariant (Fail-open safety)|Prevent malformed input, unreadable state, or internal failure from wedging the harness.|
|``req:hooks:redacted-diagnostics``|``docs/spec/hooks.md``|Requirement (Redacted diagnostics)|Keep persisted and emitted operational errors structured and free of classified values.|
|``sig:hooks:injection-input``|``docs/spec/hooks.md``|Signature (Injection input)|Define accepted hook events, source classes, session identity, prompt identity, cwd, and transcript path.|
|``sig:hooks:scope-marker``|``docs/spec/hooks.md``|Signature (Scope marker)|Define the digest and modification stamp that identify an injected rulebook edition.|
|``diag:hooks:injection-state-machine``|``docs/spec/hooks.md``|Diagram (Injection state machine)|Display fresh, resumed, present, changed, disabled, refused, and fail-open transitions.|
|``rule:hooks:top-level-only``|``docs/spec/hooks.md``|Rule (Top-level only)|Refuse injection into subagents or sidechain transcripts.|
|``rule:hooks:disable-precedence``|``docs/spec/hooks.md``|Rule (Disable precedence)|Honor global and project disable state before reading or injecting the rulebook.|
|``rule:hooks:rulebook-size-bound``|``docs/spec/hooks.md``|Rule (Rulebook size bound)|Refuse a rulebook exceeding the stable maximum before reading it into context.|
|``inv:hooks:exactly-once-in-context``|``docs/spec/hooks.md``|Invariant (Exactly once in context)|Keep one current scope marker in a top-level session without repeat injection.|
|``proto:hooks:fresh-session-injection``|``docs/spec/hooks.md``|Protocol (Fresh-session injection)|Read, snapshot, mark, persist, log, and emit the full rulebook on a fresh source.|
|``proto:hooks:resumed-session-reconciliation``|``docs/spec/hooks.md``|Protocol (Resumed-session reconciliation)|Reinject only when state or the transcript lacks the current marker.|
|``proto:hooks:prompt-deduplication``|``docs/spec/hooks.md``|Protocol (Prompt deduplication)|Bound remembered prompt identifiers and suppress repeat output for one prompt.|
|``proto:hooks:rulebook-change-notice``|``docs/spec/hooks.md``|Protocol (Rulebook change notice)|Rotate snapshots and emit a diff instruction when content changes after injection.|
|``req:hooks:atomic-state-write``|``docs/spec/hooks.md``|Requirement (Atomic state write)|Replace complete temporary state so crashes cannot leave a torn session record.|
|``req:hooks:snapshot-rotation``|``docs/spec/hooks.md``|Requirement (Snapshot rotation)|Retain current and previous bytes needed for a named rulebook diff.|
|``scenario:hooks:rulebook-refusal``|``docs/spec/hooks.md``|Scenario (Rulebook refusal)|Log and allow when the rulebook is missing, unreadable, undecodable, or oversized.|
|``scenario:hooks:injection-internal-error``|``docs/spec/hooks.md``|Scenario (Injection internal error)|Log a redacted internal-error class, emit no protocol corruption, and allow.|
|``verif:hooks:injection-transitions``|``docs/spec/hooks.md``|Verification (Injection transitions)|Exercise every event, source, marker, state, deduplication, change, and refusal edge.|
|``sig:hooks:stop-input``|``docs/spec/hooks.md``|Signature (Stop input)|Define toggle state, transcript, session, stop-active flag, and evaluation time.|
|``def:hooks:pending-wakeup``|``docs/spec/hooks.md``|Definition (Pending wakeup)|Define pending status from the latest successfully completed structural scheduling call.|
|``diag:hooks:heartbeat-state-machine``|``docs/spec/hooks.md``|Diagram (Heartbeat state machine)|Display off, fail-open, armed, prompt, and the complete exception family.|
|``rule:hooks:structural-wakeup-detection``|``docs/spec/hooks.md``|Rule (Structural wakeup detection)|Derive armedness from call input, result success, transcript time, clamp, slack, and horizon.|
|``rule:hooks:per-project-heartbeat-toggle``|``docs/spec/hooks.md``|Rule (Per-project heartbeat toggle)|Apply guard enforcement only while the current project's flag is present.|
|``proto:hooks:heartbeat-state-resolution``|``docs/spec/hooks.md``|Protocol (Heartbeat state resolution)|Resolve violation status, armedness, and turn-local block count into exactly one state.|
|``rule:hooks:prompt-three-exits``|``docs/spec/hooks.md``|Rule (Prompt three exits)|Allow only prompted rearm, explicit heartbeat-off, or bounded lapse from a prompt.|
|``rule:hooks:unprompted-arm-violation``|``docs/spec/hooks.md``|Rule (Unprompted-arm violation)|Deliver one agent-visible correction per user turn for a successful premature arm.|
|``rule:hooks:turn-local-block-cap``|``docs/spec/hooks.md``|Rule (Turn-local block cap)|Bound repeated blocks so the guard cannot trap a session indefinitely.|
|``scenario:hooks:heartbeat-lapse``|``docs/spec/hooks.md``|Scenario (Heartbeat lapse)|Allow after the cap, alarm the user, and reset the exception on the next real user turn.|
|``scenario:hooks:transcript-flush-race``|``docs/spec/hooks.md``|Scenario (Transcript flush race)|Retry once after a post-block stop before concluding that a prompted arm is absent.|
|``scenario:hooks:heartbeat-fail-open``|``docs/spec/hooks.md``|Scenario (Heartbeat fail-open)|Allow malformed stdin or an unreadable transcript without fabricating armed state.|
|``verif:hooks:heartbeat-transitions``|``docs/spec/hooks.md``|Verification (Heartbeat transitions)|Cover every regular and exceptional state, verdict, persistence scope, and resolution path.|
|``gate:hooks:hook-conformance``|``docs/spec/hooks.md``|Gate (Hook conformance)|Block replacement until graph and subprocess evidence match deployed behavior and safety.|

## Worker-lane lifecycle outline · `sec:assembly:lanes-outline`

Part: `docs/spec/lanes.md`. It owns fresh launch, gated resume, work and verification steps, run evidence, budgets, offsets, watchers, stalls, runaways, completion markers, and terminal reports.

|Head|Document|Title|Scope|
|----|--------|-----|-----|
|``spec:lanes:worker-lane-lifecycle``|``docs/spec/lanes.md``|Worker-lane lifecycle|Trace a worker assignment from launch through verification and completion.|
|``sec:lanes:scope``|``docs/spec/lanes.md``|Scope|Delimit lane execution from dispatch selection and server execution.|
|``sec:lanes:launch-and-gate``|``docs/spec/lanes.md``|Launch and gate|Organize fresh creation, first output, proceed, and resume.|
|``sec:lanes:work-and-verification``|``docs/spec/lanes.md``|Work and verification|Organize work steps, verify rounds, corrections, and evidence.|
|``sec:lanes:observation-and-recovery``|``docs/spec/lanes.md``|Observation and recovery|Organize event growth, capture offsets, diagnostic verdicts, stalls, and runaways.|
|``sec:lanes:completion``|``docs/spec/lanes.md``|Completion|Organize step markers, reports, budgets, and terminal acceptance.|
|``def:lanes:host-worker``|``docs/spec/lanes.md``|Definition (Host worker)|Define the shared subordinate identity, worker tree and provenance and outward-effect limitations.|
|``rule:lanes:worker-arrival-activation``|``docs/spec/lanes.md``|Rule (Worker arrival activation)|Bind the prepared arrival form only after coordinated prerequisites, without excusing existing gaps.|
|``def:lanes:lane``|``docs/spec/lanes.md``|Definition (Lane)|Define one durable dispatched Codex execution with a run directory and resumable thread.|
|``def:lanes:run-directory``|``docs/spec/lanes.md``|Definition (Run directory)|Define the durable evidence root for events, reports, messages, offsets, and step state.|
|``sig:lanes:event-stream``|``docs/spec/lanes.md``|Signature (Event stream)|Define the append-only event record consumed by capture tools and lane watchers.|
|``def:lanes:lifecycle-step``|``docs/spec/lanes.md``|Definition (Lifecycle step)|Define a launch, work, or verification step with one owning process and terminal record.|
|``def:lanes:sandbox-modes``|``docs/spec/lanes.md``|Definition (Sandbox modes)|Distinguish the caller’s grant from confinement supplied by the backend.|
|``req:lanes:sandbox-mode-mapping-evidence``|``docs/spec/lanes.md``|Requirement (Sandbox-mode mapping evidence)|Record attempted actions and results for each supported backend, execution form and mode.|
|``def:lanes:budget``|``docs/spec/lanes.md``|Definition (Budget)|Define expected wall time plus tolerance for a lane or recurring step.|
|``req:lanes:worker-arrival-instructions``|``docs/spec/lanes.md``|Requirement (Common worker arrival instructions)|Supply supported pinned standing instructions before the worker reads its delivered brief.|
|``term:lanes:fresh-launch``|``docs/spec/lanes.md``|Terminology (Fresh launch)|Name creation of a new run directory and thread from an audited brief.|
|``term:lanes:gated-resume``|``docs/spec/lanes.md``|Terminology (Gated resume)|Name continuation of the same thread after explicit proceed or verify feedback.|
|``proto:lanes:fresh-launch``|``docs/spec/lanes.md``|Protocol (Fresh launch)|Create the run, record declarations, start the worker, and capture its first output.|
|``rule:lanes:worker-session-loads-only-its-launch``|``docs/spec/lanes.md``|Rule (Worker session loads only its launch)|Exclude account extensions from worker sessions and record an unavoidable load without using it.|
|``proto:lanes:read-back-resume``|``docs/spec/lanes.md``|Protocol (Read-back continuation)|Continue the running worker after authorization by mail, preserving the gate across interruption.|
|``req:lanes:read-back-evidence``|``docs/spec/lanes.md``|Requirement (Read-back evidence)|Preserve the restatement and proceed event in the run evidence.|
|``rule:lanes:run-isolation``|``docs/spec/lanes.md``|Rule (Run isolation)|Keep each lane's mutable evidence and execution state in its own run directory.|
|``rule:lanes:append-only-events``|``docs/spec/lanes.md``|Rule (Append-only events)|Grow event evidence monotonically and never rewrite bytes already offered to capture consumers.|
|``proto:lanes:work-step``|``docs/spec/lanes.md``|Protocol (Work step)|Resume the thread with scoped instructions and collect its report without changing the brief.|
|``proto:lanes:ready-for-verify``|``docs/spec/lanes.md``|Protocol (Ready for verify)|End implementation work with the exact handoff that requests orchestrator-run verification.|
|``proto:lanes:verify-feedback``|``docs/spec/lanes.md``|Protocol (Verify feedback)|Return the build-machine evidence tail to the same thread for bounded correction.|
|``rule:lanes:verify-round-accounting``|``docs/spec/lanes.md``|Rule (Verify-round accounting)|Count every verify request and record what each non-green round found.|
|``rule:lanes:step-owned-marker``|``docs/spec/lanes.md``|Rule (Step-owned marker)|Permit only the process owning a step to create that step's completion marker.|
|``inv:lanes:marker-after-evidence``|``docs/spec/lanes.md``|Invariant (Marker after evidence)|Publish completion only after event, report, and last-message writes have settled.|
|``term:lanes:wall-time-classification``|``docs/spec/lanes.md``|Terminology (Wall-time classification)|Distinguish within-budget, over-budget, stalled, runaway, and terminal durations.|
|``rule:lanes:budget-overrun``|``docs/spec/lanes.md``|Rule (Budget overrun)|Report elapsed time beyond budget as a finding rather than silently accepting it.|
|``rule:lanes:runaway-termination``|``docs/spec/lanes.md``|Rule (Runaway termination)|Stop execution that exceeds its declared runaway bound while preserving evidence.|
|``scenario:lanes:stalled-step``|``docs/spec/lanes.md``|Scenario (Stalled step)|Confirm non-growth, classify the stall, and resume or replace according to step state.|
|``scenario:lanes:missing-worktree-after-stall``|``docs/spec/lanes.md``|Scenario (Missing worktree after stall)|Recreate an auto-cleaned empty worktree from the integration base before resuming.|
|``proto:lanes:watcher-probe``|``docs/spec/lanes.md``|Protocol (Lane diagnostic probe)|Inspect event growth, marker state, process state, and report availability without consuming output.|
|``rule:lanes:producer-liveness-contradicts-stall``|``docs/spec/lanes.md``|Rule (Producer liveness contradicts stall)|Recognize an established producer connection or measured I/O progress when judging a possible stall.|
|``spec:lanes:watcher-verdicts``|``docs/spec/lanes.md``|Specification (Lane-watch verdicts)|Define running, completed, failed, and stalled lane-watch diagnostic verdicts independently of prose.|
|``def:lanes:feeder-offset``|``docs/spec/lanes.md``|Definition (Capture offset)|Define the durable byte position from which the next capture delta begins.|
|``proto:lanes:feeder-delta``|``docs/spec/lanes.md``|Protocol (Capture delta)|Emit bounded new event bytes and advance the offset only for accepted output.|
|``proto:lanes:feeder-completion``|``docs/spec/lanes.md``|Protocol (Capture completion)|Emit terminal report bytes and optional last-message bytes after the lane settles.|
|``rule:lanes:log-eater-replacement``|``docs/spec/lanes.md``|Rule (Lane watcher replacement)|Recover duties and evidence under the selected observation route.|
|``rule:lanes:terminal-condition``|``docs/spec/lanes.md``|Rule (Terminal condition)|End persistence only on verified completion, explicit user block, or defined unrecoverable failure.|
|``spec:lanes:final-lane-report``|``docs/spec/lanes.md``|Specification (Final lane report)|Require scope result, deviations, verification rounds, findings, and per-step timings.|
|``verif:lanes:lifecycle-replay``|``docs/spec/lanes.md``|Verification (Lifecycle replay)|Reconstruct state from one run directory and prove launch, resumes, offsets, and markers agree.|
|``gate:lanes:lane-completion``|``docs/spec/lanes.md``|Gate (Lane completion)|Accept a lane only when the requested outcome and terminal evidence are both present.|

## Server execution and trust outline · `sec:assembly:server-outline`

Part: `docs/spec/server.md`. It owns stable shared-instance constraints, account isolation, ephemeral recovery, toolchain and cache layout, server-first execution, hub transport, advisory evidence, space reporting, and reviewed return flow; mutable registry values remain outside the specification.

|Head|Document|Title|Scope|
|----|--------|-----|-----|
|``spec:server:server-execution-and-trust``|``docs/spec/server.md``|Server execution and trust|Describe shared compute resources, account boundaries and the return of evidence for review.|
|``sec:server:scope``|``docs/spec/server.md``|Scope|Delimit stable server execution rules from mutable registry facts and host deployment.|
|``sec:server:identity-and-isolation``|``docs/spec/server.md``|Identity and isolation|Organize aliases, accounts, credentials, and management boundaries.|
|``sec:server:bootstrap-and-storage``|``docs/spec/server.md``|Bootstrap and storage|Organize ephemeral recovery, toolchains, loop directories, caches, and disk management.|
|``sec:server:execution-and-reporting``|``docs/spec/server.md``|Execution and reporting|Organize server-first runs, wrapper evidence, priority, budgets, and callbacks.|
|``sec:server:hub-and-trust``|``docs/spec/server.md``|Hub and trust|Organize source transfer, returned data, quarantine, review, and trusted verdicts.|
|``def:server:shared-instance``|``docs/spec/server.md``|Definition (Shared instance)|Define a compute host whose resources and lifecycle are shared across isolated loops.|
|``def:server:compute-account``|``docs/spec/server.md``|Definition (Compute account)|Identify accounts that run or hold work on a compute node.|
|``def:server:loop-account``|``docs/spec/server.md``|Definition (Loop account)|Define the Unix identity and private mutable storage assigned to one superloop, including its node work area.|
|``def:server:server-registry``|``docs/spec/server.md``|Definition (Server registry)|Define the mutable runbook that owns aliases, capabilities, restrictions, and current identities.|
|``def:server:git-hub``|``docs/spec/server.md``|Definition (Git hub)|Define the bare server repository used only as a branch transport boundary.|
|``def:server:quarantined-reference``|``docs/spec/server.md``|Definition (Quarantined reference)|Define a host-side ref namespace that cannot become trusted state without review.|
|``sec:server:operations-profile``|``docs/spec/server.md``|Operations profile|Group the duties of the loop that administers shared resources.|
|``def:server:operations-profile``|``docs/spec/server.md``|Definition (Operations profile)|Define the loop responsible for provisioning and administration across loops.|
|``rule:server:operations-arbitration``|``docs/spec/server.md``|Rule (Arbitration gives no holder precedence)|Base arbitration on measured holdings and waits and explain the decision.|
|``req:server:contention-measurement``|``docs/spec/server.md``|Requirement (Measure held resources for arbitration)|Measure resources held or at risk of filling when deciding contention.|
|``req:server:fairness-is-a-declared-rehearsed-and-measured-allocation``|``docs/spec/server.md``|Requirement (Fairness is a declared, rehearsed and measured allocation)|Declare allocations on equal terms for each loop and rehearse and measure their effects.|
|``rule:server:fresh-server-root-handover``|``docs/spec/server.md``|Rule (Fresh-server handover grants root actions)|Describe the root operations authorized by a fresh server handover and the freshness check.|
|``rule:server:hotfix-debt-against-a-held-loop``|``docs/spec/server.md``|Rule (Hotfix debt against a held loop)|Weigh time lost by a blocked loop against the cost of the full engineering process.|
|``req:server:waiting-time-measured``|``docs/spec/server.md``|Requirement (Waiting time is measured and read)|Measure each loop’s wait from the report of a block until its resolution and consult it in arbitration.|
|``rule:server:alias-only-addressing``|``docs/spec/server.md``|Rule (Alias-only addressing)|Keep raw network addresses and ports out of repository prose and command contracts.|
|``rule:server:management-account-boundary``|``docs/spec/server.md``|Rule (Management-account boundary)|Reserve the privileged account for bootstrap and account administration.|
|``inv:server:per-loop-isolation``|``docs/spec/server.md``|Invariant (Per-loop isolation)|Give every superloop its own account, home, work directory, cache, and credentials.|
|``inv:server:compute-account-process-privacy``|``docs/spec/server.md``|Invariant (Compute-account process privacy)|Describe the process information protected from other ordinary compute accounts.|
|``proto:server:ephemeral-bootstrap``|``docs/spec/server.md``|Protocol (Ephemeral bootstrap)|Restore accounts, keys, loop roots, shared tools, and hub state from trusted host inputs.|
|``req:server:idempotent-bootstrap``|``docs/spec/server.md``|Requirement (Idempotent bootstrap)|Permit safe reapplication after restart or partial setup without duplicating state.|
|``req:server:compare-before-replacing-a-running-system``|``docs/spec/server.md``|Requirement (Compare before replacing a running system)|Resolve differences before overwriting an occupied system and protect accounts whose owners have not answered.|
|``rule:server:next-recovery-route``|``docs/spec/server.md``|Rule (Prove the next recovery route)|Show that the next recovery route works, or record that those who bear the uncovered loss accept it, before giving up the current one.|
|``rule:server:cross-loop-probes-only-read``|``docs/spec/server.md``|Rule (Cross-loop probes only read)|Limit probes of another loop to commands that read its state.|
|``rule:server:host-is-restore-source``|``docs/spec/server.md``|Rule (Host is restore source)|Keep host-held bootstrap authority separate from recovery of durable server data.|
|``rule:server:filesystem-quota-accounting``|``docs/spec/server.md``|Rule (Filesystem quota accounting)|Measure each filesystem's use or record a bounded exception and check coverage at first setup, at each repeated setup and when the registry's storage selections change after adoption.|
|``rule:server:persistent-node-storage-classes``|``docs/spec/server.md``|Rule (Persistent node storage classes)|Mirror the recovery core and durable data, with account storage classified by path.|
|``inv:server:storage-admission-coverage``|``docs/spec/server.md``|Invariant (Storage-admission coverage)|Identify accounts whose declared durable directories bring them under storage admission.|
|``def:server:recovery-administration``|``docs/spec/server.md``|Definition (Recovery administration)|Distinguish a recorded entry for node recovery from ordinary account access.|
|``def:server:storage-admission-account``|``docs/spec/server.md``|Definition (Storage-admission account)|Identify accounts subject to recorded storage admission.|
|``def:server:allocation-record``|``docs/spec/server.md``|Definition (Allocation record)|Describe the root-owned record of an account’s storage selections on a node.|
|``inv:server:recorded-storage-admission``|``docs/spec/server.md``|Invariant (Recorded storage admission)|Describe the mount checks for SSH admission and startup of user managers and system units.|
|``req:server:durable-data-in-declared-directory``|``docs/spec/server.md``|Requirement (Durable data in the declared directory)|Keep all and only irreplaceable account data in the declared durable directory.|
|``rule:server:shared-toolchains-private-caches``|``docs/spec/server.md``|Rule (Shared toolchains, private caches)|Share immutable toolchains while keeping package caches and build targets loop-owned.|
|``rule:server:disk-backed-workspace``|``docs/spec/server.md``|Rule (Disk-backed node work area)|Place large work, temporary data, and caches under the assigned persistent-size node work area.|
|``rule:server:disposable-build-artifacts``|``docs/spec/server.md``|Rule (Disposable build artifacts)|Permit removal of loop-owned targets while protecting shared tools and source evidence.|
|``rule:server:server-first-computation``|``docs/spec/server.md``|Rule (Server-first computation)|Send routine builds, tests, and heavy checks to the compute domain.|
|``rule:server:no-exclusive-access-to-a-shared-instance``|``docs/spec/server.md``|Rule (No exclusive access to a shared instance)|Keep shared resources available to concurrent work during gates and measurements.|
|``rule:server:verdicts-do-not-rest-on-wall-time``|``docs/spec/server.md``|Rule (A verdict does not rest on wall time)|Reject a test whose verdict depends on wall time and repair it to assert an order or a count.|
|``req:server:a-time-is-a-measurement-read-with-its-load``|``docs/spec/server.md``|Requirement (A time is a measurement read with its load)|Record pressure and the run’s own load alongside each timing measurement.|
|``rule:server:an-abba-comparison-is-a-focused-analysis``|``docs/spec/server.md``|Rule (An A, B, B, A comparison is a focused analysis)|Limit alternating comparisons to focused analysis of a single difference.|
|``rule:server:a-gate-queue-is-not-exclusive-and-its-wait-is-in-the-gate-wall``|``docs/spec/server.md``|Rule (A gate queue is not exclusive, and its wait is part of the gate's wall)|Include queue time in gate duration and allow ordinary work alongside gates.|
|``prin:server:proportion-comes-before-capacity``|``docs/spec/server.md``|Principle (Proportion comes before capacity)|Size verification to the class of change before considering available capacity.|
|``rule:server:minimum-build-priority``|``docs/spec/server.md``|Rule (Minimum build priority)|Run batch build workloads at the lowest scheduling priority available in the domain.|
|``rule:server:lighter-node-placement``|``docs/spec/server.md``|Rule (Lighter-node placement)|Place each launch on the lighter registered node by current load.|
|``spec:server:run-wrapper``|``docs/spec/server.md``|Specification (Run wrapper)|Require every server command to relay child evidence and append the stable terminal report.|
|``req:server:wall-and-space-reporting``|``docs/spec/server.md``|Requirement (Wall and space reporting)|Record exit, elapsed wall time, temporary-space remainder, and free space in the node work area.|
|``rule:server:gateway-served-iteration``|``docs/spec/server.md``|Rule (Gateway-served iteration)|Run a Rust-iterating lane's server rounds through the registered lane gateway.|
|``rule:server:budgeted-server-run``|``docs/spec/server.md``|Rule (Budgeted server run)|Give every recurring server action an expected duration and tolerance.|
|``proto:server:remote-callback``|``docs/spec/server.md``|Protocol (Remote callback)|Record detached work before submission and report its outcome or missing evidence.|
|``scenario:server:silent-remote-job``|``docs/spec/server.md``|Scenario (Silent remote job)|Classify a job as stalled after the declared interval without log movement and return evidence.|
|``rule:server:read-back-before-repeat``|``docs/spec/server.md``|Rule (Read back before repeating)|Inspect effects and liveness and resolve uncertainty before another write.|
|``proto:server:host-to-hub-flow``|``docs/spec/server.md``|Protocol (Host-to-hub flow)|Push reviewed host source to the loop hub and update the isolated server clone.|
|``proto:server:hub-to-quarantine-flow``|``docs/spec/server.md``|Protocol (Hub-to-quarantine flow)|Fetch server-authored commits into isolated host refs without executing them.|
|``rule:server:returned-material-is-data``|``docs/spec/server.md``|Rule (Returned material is data)|Forbid execution, sourcing, or building of returned material before textual review.|
|``proto:server:return-review``|``docs/spec/server.md``|Protocol (Return review)|Inspect diffs and executable build surfaces before integrating selected commits.|
|``rule:server:server-green-is-advisory``|``docs/spec/server.md``|Rule (Server-green is advisory)|Treat a successful server run as evidence rather than the verdict of record.|
|``verif:server:server-evidence``|``docs/spec/server.md``|Verification (Server evidence)|Check wrapper fields, space values, callback movement, hub refs, and review provenance.|
|``gate:server:trusted-host-verdict``|``docs/spec/server.md``|Gate (Trusted-host verdict)|Require final verification over reviewed host state before release or deployment.|

## Build and deployment topology outline · `sec:assembly:deployment-outline`

Part: `docs/spec/deployment.md`. It owns the agent execution environment, execution-domain selection, the generic installation source, dedicated tool containers, minimum build priority, contention interpretation, routine toolchains and formatter resolution. Tool construction and installation contracts belong to (`[TOOLS-spec:deployment:tool-build-and-install-contracts]`).

|Head|Document|Title|Scope|
|----|--------|-----|-----|
|``spec:deployment:build-and-deployment-topology``|``docs/spec/deployment.md``|Build and deployment topology|Describe where agents and builds run, which source the generic repository is installed from and which toolchain routine work uses.|
|``sec:deployment:scope``|``docs/spec/deployment.md``|Scope|Delimit agent execution environments, the generic install source and orchestrator build conduct from tool construction and installation.|
|``sec:deployment:build-domains``|``docs/spec/deployment.md``|Build domains|Organize execution-domain selection, containers, priority and routine toolchains.|
|``def:deployment:agent-container``|``docs/spec/deployment.md``|Definition (Agent container)|Define the toolbox container in which an agent's shell runs on the trusted host.|
|``rule:deployment:build-where-executed``|``docs/spec/deployment.md``|Rule (Build where executed)|Build server binaries on the server and host binaries in the trusted host domain.|
|``rule:deployment:generic-install-from-verified-tag``|``docs/spec/deployment.md``|Rule (Generic install from a verified tag)|Install the generic repository only from its verified signed public release tag.|
|``rule:deployment:dedicated-tool-containers``|``docs/spec/deployment.md``|Rule (Dedicated tool containers)|Run a tool the host lacks in a registered dedicated toolbox, never on the host.|
|``rule:deployment:minimum-build-priority``|``docs/spec/deployment.md``|Rule (Minimum build priority)|Place every compile and rebuilding gate in the lowest-priority scheduling class.|
|``rem:deployment:contention-slowdown``|``docs/spec/deployment.md``|Remark (Contention slowdown)|Treat a build slowed by interactive contention as the priority rule working.|
|``conv:deployment:routine-toolchain``|``docs/spec/deployment.md``|Convention (Routine toolchain)|Run routine Rust work on one designated toolchain and reserve stable runs for releases.|
|``rem:deployment:shared-default-and-account-pin``|``docs/spec/deployment.md``|Remark (A shared default is not an account pin)|Distinguish updates to the shared toolchain from updates to an account’s project pin.|
|``hint:deployment:formatter-resolution``|``docs/spec/deployment.md``|Hint (Formatter resolution)|Invoke the formatter binary form so the formatter on the path is the one that runs.|

## Conformance and evidence outline · `sec:assembly:conformance-outline`

Part: `docs/spec/conformance.md`. It owns requirement-to-evidence links, label participation and resolution, owner reach, generic assembly freshness, whole-corpus measurement, burn-ratchet principles, server verification and trusted gates. Linter construction and verification contracts, including the historical census and frontier campaign, belong to (`[TOOLS-spec:conformance:linter-conformance]`).

|Head|Document|Title|Scope|
|----|--------|-----|-----|
|``spec:conformance:conformance-and-evidence``|``docs/spec/conformance.md``|Conformance and evidence|Connect specification claims to reproducible evidence and the gates that judge it.|
|``sec:conformance:scope``|``docs/spec/conformance.md``|Scope|Delimit conformance evidence from the operational requirements it evaluates.|
|``sec:conformance:calculus-and-ownership``|``docs/spec/conformance.md``|Calculus and ownership|Organize participation, heads, mints, citations, owners, and reach.|
|``sec:conformance:assembly-and-shape``|``docs/spec/conformance.md``|Assembly and shape|Organize membership, freshness, whole-corpus measurement, and division separation.|
|``sec:conformance:reports-and-ratchets``|``docs/spec/conformance.md``|Reports and ratchets|Organize the burn-ratchet principle and point the report and register checks to the imported contracts.|
|``sec:conformance:trusted-gates``|``docs/spec/conformance.md``|Trusted gates|Organize server verification, the historical frontier inventory, and release evidence.|
|``def:conformance:conformance-claim``|``docs/spec/conformance.md``|Definition (Conformance claim)|Define a normative statement paired with reproducible evidence and an owning gate.|
|``def:conformance:trusted-evidence``|``docs/spec/conformance.md``|Definition (Trusted evidence)|Define evidence produced or recomputed over reviewed authoritative source state.|
|``rule:conformance:unmeasured-claims``|``docs/spec/conformance.md``|Rule (Unmeasured claims identify their limit)|Identify expected results that lack confirming measurements.|
|``rule:conformance:rule-and-inventory-evidence``|``docs/spec/conformance.md``|Rule (Rules beside compliant material; bites prove inventories)|Place rules beside material that obeys them and derive a program's command inventory from source in the bite that renames or merges it.|
|``term:conformance:green-check``|``docs/spec/conformance.md``|Terminology (Green check)|Name a check whose declared contract passes without a failing finding.|
|``req:conformance:failed-test-output-retained``|``docs/spec/conformance.md``|Requirement (Failed-test output remains in the gate log)|Retain diagnostic output from every failed test in the gate log.|
|``rule:conformance:checks-are-predicates``|``docs/spec/conformance.md``|Rule (Checks are predicates)|Signal an unmet requirement through the check’s exit status.|
|``rule:conformance:ordering-and-timing-evidence``|``docs/spec/conformance.md``|Rule (Ordering and timing evidence)|Use program events to establish order and measurements from the gate's node to scale contractual time bounds.|
|``rule:conformance:review-beside-gates``|``docs/spec/conformance.md``|Rule (Green gates answer declared checks)|Limit a passing gate’s claim to its declared assertions and review trust assumptions separately.|
|``req:conformance:browser-path-test``|``docs/spec/conformance.md``|Requirement (Browser changes name a browser-path test)|Identify a test of rendered pages in a browser or state the gap in coverage.|
|``rule:conformance:review-finding-classes``|``docs/spec/conformance.md``|Rule (Review findings converge by reach and fix kind)|Group findings by their effect on readers and identify the kind of correction each needs.|
|``rule:conformance:reproduce-doubtful-finding``|``docs/spec/conformance.md``|Rule (Reproduce a doubtful finding without the candidate)|Reproduce a doubtful fault in a disposable case independent of the candidate.|
|``sig:conformance:requirement-evidence-link``|``docs/spec/conformance.md``|Signature (Requirement-evidence link)|Name requirement, implementation surface, test, execution domain, result, and reviewer.|
|``tab:conformance:conformance-matrix``|``docs/spec/conformance.md``|Table (Conformance matrix)|Map every normative environment to its evidence producer and trusted gate.|
|``inv:conformance:evidence-traceability``|``docs/spec/conformance.md``|Invariant (Evidence traceability)|Require every passing claim to reach current source, test, result, and reviewer identity.|
|``rule:conformance:displayed-material-does-not-participate``|``docs/spec/conformance.md``|Rule (Displayed material does not participate)|Exclude fenced blocks and displayed spans from minting and citation judgments.|
|``req:conformance:head-validation``|``docs/spec/conformance.md``|Requirement (Head validation)|Validate every participating authored head against its kind and exact surface form.|
|``req:conformance:unique-mints``|``docs/spec/conformance.md``|Requirement (Unique mints)|Require every authored label to mint exactly once within its owner.|
|``req:conformance:citation-resolution``|``docs/spec/conformance.md``|Requirement (Citation resolution)|Resolve every participating citation to one live mint in the permitted owner.|
|``req:conformance:owner-reach``|``docs/spec/conformance.md``|Requirement (Owner reach)|Admit cross-owner citations only across registered policy or manifest reach edges.|
|``req:conformance:assembly-exact-membership``|``docs/spec/conformance.md``|Requirement (Assembly exact membership)|List every accepted part exactly once in owner-approved order and no other file.|
|``req:conformance:assembly-live-state``|``docs/spec/conformance.md``|Requirement (Assembly live state)|Require removal of the draft marker only after all accepted parts exist.|
|``req:conformance:assembly-freshness``|``docs/spec/conformance.md``|Requirement (Assembly freshness)|Compare the committed publication to the exact generated concatenation.|
|``rule:conformance:generated-publication-nonparticipation``|``docs/spec/conformance.md``|Rule (Generated publication nonparticipation)|Exclude assembled output so its copied heads do not mint twice.|
|``req:conformance:whole-corpus-shape``|``docs/spec/conformance.md``|Requirement (Whole-corpus shape)|Measure every participating authored document in the subscribed carrier without a benchmark set.|
|``req:conformance:division-separation``|``docs/spec/conformance.md``|Requirement (Division separation)|Measure divisions separately and exclude them from named-environment distributions.|
|``def:conformance:burn-ratchet``|``docs/spec/conformance.md``|Definition (Burn ratchet)|Define an exact legacy census that fails on both growth and stale registered counts.|
|``proto:conformance:server-verification-loop``|``docs/spec/conformance.md``|Protocol (Server verification loop)|Run format, lint, and scoped tests on reviewed source and return the evidence tail for correction.|
|``rule:conformance:server-green-is-advisory``|``docs/spec/conformance.md``|Rule (Server-green is advisory)|Prevent a successful server loop from substituting for the trusted release verdict.|
|``gate:conformance:trusted-release``|``docs/spec/conformance.md``|Gate (Trusted release)|Require reviewed source, all adopted checks, server evidence, and final host verification.|
|``gate:conformance:specification-conformance``|``docs/spec/conformance.md``|Gate (Specification conformance)|Require the generic publication and the applicable imported adoption contracts to satisfy their conformance conditions.|

## Reading order · `sec:assembly:reading-order`

|Read in order|Label|
|-------------|-----|
|[Architecture and authority](architecture.md)|(`spec:architecture:architecture-and-authority`)|
|[Dispatch and supervision](dispatch.md)|(`spec:dispatch:dispatch-and-supervision`)|
|[Superloop mail system](mail.md)|(`spec:mail:superloop-mail-system`)|
|[Mail among compute-node accounts](node-mail.md)|(`spec:nodemail:node-mail-system`)|
|[Hook state machines](hooks.md)|(`spec:hooks:hook-state-machines`)|
|[Worker-lane lifecycle](lanes.md)|(`spec:lanes:worker-lane-lifecycle`)|
|[Server execution and trust](server.md)|(`spec:server:server-execution-and-trust`)|
|[Build and deployment topology](deployment.md)|(`spec:deployment:build-and-deployment-topology`)|
|[Conformance and evidence](conformance.md)|(`spec:conformance:conformance-and-evidence`)|
