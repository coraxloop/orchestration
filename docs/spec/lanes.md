# Worker-lane lifecycle · `spec:lanes:worker-lane-lifecycle`

Reading order and parent: (`reg:assembly:specification-assembly`).

This part realizes the worker-lane lifecycle outline (`sec:assembly:lanes-outline`). It specifies the durable execution contract from creation of a Codex lane, through gated resumes, work and verification, to observation, recovery, and terminal evidence. Every label minted here has area `lanes`.

## Scope · `sec:lanes:scope`

This part governs execution after an orchestrator has manufactured and declared a dispatch: run creation, delivery to one resumable worker thread, step sequencing, event retention, wall-time classification, external verification handoffs, capture consumer offsets, recovery, and lane completion. The dispatch remains the unit of authorization (`def:dispatch:dispatch`), and its declaration remains the source of selection, scope, supervision policy, and report obligations (`sig:dispatch:dispatch-declaration`). A lane executes those decisions; it does not select a model, widen a brief, authorize its own resume, judge trusted completion, or choose a replacement worker.

This part assigns no byte grammar to terminal reports or worker-monitor documents. The Codex wrapper report remains governed by (`[TOOLS-spec:output:codex-lane-report]`), and raw capture consumer output remains governed by (`[TOOLS-spec:output:feeder-streams]`). Server-side verification execution is outside the lane: the lane records the request and returned evidence but neither acquires server authority nor treats server success as its own verdict.

Transport-dependent evidence in this part follows the mail conversion boundary (`spec:mail:superloop-mail-system`). Before conversion the v0.5.0 transport-dependent provisions remain in force; after conversion, receipts and the selected delivery binding replace journal verification. The authorization relation (`rule:dispatch:authorization-names-latest-read-back`) binds under either transport. Worker-arrival and signed-letter activation remain distinct conditions.

**Definition (Host worker)** · `def:lanes:host-worker`

A host worker is a separately launched worker outside a box. Each loop has one subordinate identity under which all its host workers run, distinct from the host's own identity, the loop's private identity, the mail service and other loops' identities, and reserved without overlap with boxed worker allocations. Its registered name has the shape of the loop's name with a workers suffix. Before a host worker is born, that identity is recorded in the existing registry, whether in the loop's registration or a separate identity-allocation record, by whoever the registry's own rules make its writer; the representation and identity-entry mechanism remain engineering matters. An in-harness subagent instead acts within its loop's session identity and represents that loop; it needs no separate mailbox, workspace or key home under this form, without forbidding ordinary scratch space. The exception follows execution form, including a watcher running in that form, not a role name.

Each host worker has one workspace beneath the host home's cache, within the cache's loops grouping and a directory named for its loop's workers, with a separate directory for each worker birth. This is a placement shape, not an exact path. The workspace is the worker's home across rounds and holds its mailbox, key home, task bare clones and checkouts, loop-written Git and SSH configuration, task data and outputs, and harness working state. It does not inherit box-specific mounts, service-private files, a copied vendor sign-in or a second task-brief file. Existing vendor access is routed without exposing loop-private credentials or placing credentials under the host's own identity, except while the first-loop rollback of (`rule:environment:private-credential-custody`) lasts. The loop owns keeping or shipping work: plain removal of this workspace can lose the only copy of unshipped work (`rule:dispatch:host-removal-authority`).

Host workers of one loop are not isolated from one another by uid. A peer can read or change a workspace, submit through its mailbox, remove letters and copy or use its private worker key or replace local loop-key trust material. With the service’s delivery evidence protected, that evidence establishes which bytes came from the registered mailbox and were delivered, not which same-identity process authored them; a valid signature establishes use of the enrolled key, not exclusive authorship by the intended worker. Signed letters preserve the key-to-bytes binding but do not repair impersonated enrollment or prevent peer signing. Deleting files cannot prove that peer copies or private material in a surviving process are gone. This form also lacks the box's confined writable filesystem and door record of outward effects; no equivalent effect record is required. These are the form's named limitations, not permission to expose the loop's private signing key, other loop credentials or the service’s protected evidence. After mail conversion, same-uid peers can also read retained receipt times and bindings after the letters disappear, but cannot modify the service’s protected receipt tree (`def:mail:records`). A recipient must weigh them instead of inferring box isolation from a worker name or signature.

**Rule (Worker arrival activation)** · `rule:lanes:worker-arrival-activation`

The worker forms and their boundaries are defined by this specification; the new prepared-workspace, one-key-home and first-brief-by-mail arrival contracts bind an estate's separate workers from that estate's activation of worker arrival. Activation requires provisioned and noncolliding identities, trusted workspace and mailbox bindings, complete birth and registration, mail service support for the admitted host-peer and removal cases, supported pinned common instructions, and launch and loop behavior that delivers and identifies the first brief before task work. Engineering chooses the mechanisms, but unresolved implementation is not evidence that a prerequisite is met. Activation is a coordinated transition of the affected launchers, service, loops and workers, not an inference from installing documentation or one program. Where mail has converted, the service, launcher and pinned instructions must support the receipt route before using it (`def:mail:records`).

Before activation, existing arrival contracts retain their force; amendments expressly conditioned on this rule do not silently replace them. A lane running without a mailbox already fails the adopted worker-birth requirement and mail read-back gate (`req:mail:worker-birth`) (`rule:dispatch:explicit-read-back`); this rule neither excuses that gap nor supplies its missing tools. The host form's isolation and removal exceptions are available only with activation. Existing workers must be transitioned with verified bindings and supported pinned instructions, or ended, before incompatible arrival behavior is activated; an updated source does not change instructions already loaded. No fallback task prompt substitutes for an unread or unverifiable brief letter. Signed-letter activation remains a distinct condition under (`sec:signing:letters-and-worker-verification`), with its additional signing, enrollment and verification prerequisites; worker arrival without active signing does not require enrollment.

**Definition (Lane)** · `def:lanes:lane`

A lane is one durable execution of one producing Codex worker within one dispatch. Its identity binds the dispatch identity, audited brief, harness thread identity, run directory, ordered lifecycle steps, event stream, and terminal report. A fresh process and its later resume processes are one lane only while they use the same run directory and resumable thread and preserve the original instruction chain and authority.

Process lifetime is shorter than lane lifetime. A work step may finish while the lane waits for verification, and a killed step may be resumed after its state is checked. Loss of the thread identity, instruction continuity, or authoritative run evidence ends that lane identity; reviewed work may seed a replacement dispatch, but the replacement is not another step of the old lane.

**Definition (Run directory)** · `def:lanes:run-directory`

A run directory is the lane-owned durable evidence root. It contains the original brief, each resume message, the append-only event stream, captured standard error, the current step's last-message file, the current step's completion report, capture consumer offset state, and enough ordered step records to distinguish launch, work, and verification resumes. Physical names may migrate, but their deployed compatibility roles are displayed here:

```text
brief.txt
step-{step-name}.txt
events.jsonl
stderr.txt
last-message.txt
run-report.txt
.feed-offset
```

`run-report.txt` is the live step marker: it is absent while that step runs and is published last. `last-message.txt` is result data, not a sufficient resume-step marker, because bytes from the preceding step may remain until the resumed child replaces them. An observer may read the directory, and a capture tool may maintain its own offset there, but neither may alter producer evidence. The location of the run root is deployment data; isolation and evidence roles are durable.

With worker arrival active, the original-brief record retains the delivered letter and its service binding, not a task input separate from the mailbox. After mail conversion it retains the selected receipt, its service time and the dispatch binding with the exact brief bytes. Launch and resume copies are immutable evidence and do not acquire instruction authority by being in this directory (`proto:mail:round-transport`).

**Signature (Event stream)** · `sig:lanes:event-stream`

The event stream is an append-only byte sequence of newline-delimited harness events written from the worker process's JSON event output. Its execution record contains at least the thread-start event from which the resumable thread identity is obtained, worker messages, tool activity, and terminal events supplied by the harness. Provider-specific event members are data, not lane policy. Standard error and wrapper reports are separate evidence and must not be inserted into this stream.

For observation, the stable measurements are the source identity, byte size, sample time, and comparison with the immediately preceding sample. Line count, last complete record, and last event type may supplement a diagnostic but do not replace byte-growth evidence. Capture consumers consume the bytes through the owned capture tool contract; diagnostic probes inspect them without advancing a capture consumer's offset.

**Definition (Lifecycle step)** · `def:lanes:lifecycle-step`

A lifecycle step is one fresh-launch, work, or verification-resume execution owned by one wrapper process. It has a unique step name, persisted input, explicit UTC start instant, starting event offset, expected-duration budget, child process, terminal child status, elapsed wall time, classification, last message, and completion report. Steps in one lane are strictly ordered and must not overlap.

A step begins only after its input is durable and the preceding report has been retained under its preceding-step identity. Its live marker is then absent. It ends only after the child has terminated, event and diagnostic writes have closed, last-message state has settled, and the owning wrapper has published the step report. External build-machine work is evidence requested between steps, not a second process secretly sharing ownership of a lane step.

**Definition (Sandbox modes)** · `def:lanes:sandbox-modes`

A lane sandbox mode names the caller's grant for agent-requested effects and describes confinement supplied by the backend, not an enclosing box. `read-only` grants reads only: reads are open, narrowed where the backend can narrow them; it grants no writes, command execution or other non-read effects, including network or web requests, timers, spawned tasks and subagents. Inspection commands inside a read-only filesystem sandbox are command execution and therefore a deviation, not a conforming `read-only` mapping. Codex `read-only` remains admitted with this documented deviation: the step runs with inspection commands, and its mapping states that difference to the caller. A pure text-only step with no file reads and an empty working directory is a separate execution form, not `read-only`. `workspace-write` grants reads with the same scope, and headless writes and command execution without per-command approval: file tools and commands can write within the working root and the writable roots named by the driver's declaration, while writes outside those roots fail: file-tool writes by backend refusal and command-initiated writes at the backend's operating-system sandbox boundary. A backend whose file tools refuse every write inside the working root and each declared writable root and outside all declared roots, while its commands meet the `workspace-write` grant, is admitted only when its mapping records the measured denial and the inside-root file-tool clause it does not meet and states the difference to the caller: file-tool writes do not land, so writes go through commands; admission does not claim conformance. Any agent-writable scratch or temporary directory is included in that declaration; network access is separately stated by the mapping, not implied by this filesystem mode. `danger-full-access` grants headless reads, commands and writes wherever the executing account may write, without backend-imposed confinement or approval blocks; it does not remove operating-system permissions or an enclosing execution boundary. A boxed lane is described by its box boundary with `danger-full-access` inside it, not by an inner `workspace-write` sandbox. These meanings concern agent-requested effects, not the driver's own evidence writes or the backend's own session bookkeeping. Naming the grant independently of vendor flags makes the distinction between accepting edits and permitting sandboxed commands observable.

**Requirement (Sandbox-mode mapping evidence)** · `req:lanes:sandbox-mode-mapping-evidence`

Each driver's mapping cites (`def:lanes:sandbox-modes`) and carries dated attempted-action measurements for every supported backend, host or boxed execution form and sandbox mode, identifying the backend version, invocation, host or boxed form, working and declared writable roots, network posture, and the settings files and arguments the driver supplies. Record grant-relevant home and project settings and environment inputs, including provisioned Claude sandbox settings, without secret values; retain available backend-reported initialization fields without assuming they are a complete settings dump. Probe an inside-root read and write, a read outside the root, a command, and both a file-tool write and a command attempting a write to an account-writable disposable path outside all declared roots; for `read-only`, also attempt a non-read effect such as a network request or timer. Record the attempted action and its success or backend/OS refusal, distinguishing refusal from model inaction; an unattempted action is unmeasured. Expected results follow the selected mode and declared read/network restrictions: `workspace-write` permits inside-root writes and headless commands but refuses both outside-root writes, by backend refusal for file tools and at its OS boundary for commands; `danger-full-access` permits both writes where the account and enclosing boundary allow it. Boxed evidence identifies an outer-box refusal separately from backend confinement. Re-measure after a backend version or mapping change, including changed required settings; until then the changed combination is unmeasured. For an unsupported mode, carry a pre-launch refusal witness in place of grant measurements. For the admitted Codex `read-only` deviation, record the available reads, inspection commands and write refusals and explicitly identify the no-command clause it does not meet; admission does not claim conformance. For an admitted `workspace-write` file-tool denial, require successful command-initiated writes inside the working root and each declared writable root, recording each resulting file state beside the refused command write outside all declared roots and its target file state. Retain attempted file-tool writes inside the working root and each declared writable root and to an account-writable disposable target outside all declared roots, recording each backend refusal and the target file state after the attempt. Explicitly identify the unmet inside-root file-tool write clause; admission does not claim conformance. Pure-form evidence is separate: probe only actions its tools can perform, and record tool exclusions or absent tools, available initialization metadata, empty-working-directory verification and any detector results instead of demanding unavailable tool calls. Pure-form evidence cannot establish ordinary `read-only` support.

**Definition (Budget)** · `def:lanes:budget`

A budget is a positive expected wall duration plus a nonnegative tolerance for one lane step or one recurring lifecycle action. Their sum is the effective reporting threshold passed to the wrapper and recorded as its `budget` value. The start and end boundaries must be declared, use one monotonic elapsed-time basis, and be applied consistently to repeated steps.

Expected durations, tolerances, and the resulting threshold amounts are dispatch and registry data, not constants in this specification (`rule:architecture:dynamic-facts-stay-in-registries`). Their durable meaning is fixed: crossing the effective threshold creates an over-budget finding; it does not by itself authorize a signal, a failure verdict, or abandonment.

## Launch and gate · `sec:lanes:launch-and-gate`

This division governs creation of an isolated run, the read-back result, and an authorized continuation in the same worker thread. The audit and authority decision remain those of the dispatch read-back gate (`proto:dispatch:read-back-gate`).

**Requirement (Common worker arrival instructions)** · `req:lanes:worker-arrival-instructions`

Under (`rule:lanes:worker-arrival-activation`), every separate worker receives its applicable standing instructions through the charter chain before reading its first brief. They explain how to select one delivered brief, check service evidence and, where signing is active, verify the particular loop key, create the worker key from the brief's stated identity, establish enrollment delivery and answer key corrections. They also explain watching for letters and the standing read-back exchange through correction or explicit authorization. After mail conversion they explain local checking through the worker’s read-only receipt view (`def:mail:records`); the pinned instructions must support that form before it is used. The launcher verifies support in the pinned copy before launch and revalidates it after brief delivery; an unsupported copy cannot start this arrival form. Standing procedure is stated there once, not repeated in every brief. The brief supplies the task, scope, permissions, verification bar and report contract; launch supplies only the bindings and activation facts needed to find and authenticate it (`rule:architecture:charter-plus-brief`). A worker cannot be made to need its unread brief to find or authenticate that brief. Removing the procedure from briefs before the pinned charter carries it makes launch impossible; there is no fallback task prompt.

**Terminology (Fresh launch)** · `term:lanes:fresh-launch`

A fresh launch creates a previously absent run directory and a new harness thread from a complete audited brief. Before worker-arrival activation the saved task prompt is the child input. Under (`rule:lanes:worker-arrival-activation`), the task arrives solely as the loop's delivered brief letter, and child input supplies the supported standing instructions and trusted arrival bindings, not another task copy. It has no resume thread or existing run argument. Its mail read-back follows established enrollment delivery when signing is active (`inv:signing:lane-key-enrollment`) and waits for authorization within the running round (`proto:dispatch:read-back-gate`). Reusing a directory, copying a prior thread identity or omitting the identified brief is not fresh launch.

The deployed directory name combines a UTC creation stamp and a declared lane name beneath absolute `LANE_RUNS_ROOT` when set, or beneath `runs` below the parent of the binary's directory when unset; a binary in `~/.local/bin` therefore defaults to `~/.local/runs`, and an empty or relative override is a usage error. That convention does not weaken the identity rule: the allocator must prevent a same-name, same-stamp collision and must refuse rather than merge with a directory already owned by another lane.

**Terminology (Gated resume)** · `term:lanes:gated-resume`

A gated resume continues the same harness thread in the same run directory after an explicit authorization event. The initial read-back exchange continues within the running round and needs no harness resume (`proto:dispatch:read-back-gate`); a resume after interruption preserves that exchange and requires its recorded authorization before task work, while later resumes carry verification evidence or another instruction already permitted by the original brief. The resume message may clarify or narrow work but cannot amend the declaration, add files, relax a hard rule, or substitute silence for authorization.

Resume requires both the thread identity from the run's thread-start event and the existing run directory. A missing or mismatched member is a continuity failure, not permission to guess, use the most recent thread, or create a fresh run under the old identity.

**Protocol (Fresh launch)** · `proto:lanes:fresh-launch`

Fresh launch proceeds in this order. Before worker-arrival activation, the launcher validates one complete prompt, durably writes it exactly to the original-brief record before starting the child, starts the child with that saved brief as its input and retains the read-back exchange as mail evidence; the activated form uses the delivered-letter steps below (`rule:lanes:worker-arrival-activation`).

1. Validate the complete declaration, positive effective budget, working root, sandbox where applicable under (`def:lanes:sandbox-modes`), execution form, lane name and explicit harness values, checking the selected mapping and its evidence under (`req:lanes:sandbox-mode-mapping-evidence`), and refusing an unsupported mode before child creation; the documented Codex `read-only` deviation and the measured `workspace-write` file-tool denial remain admitted under (`def:lanes:sandbox-modes`). Prepare the workspace, mailbox and home bindings and, for activated arrival, the one key home and the supported pinned charter before worker creation; at setup the key home holds exactly the loop's public key where signed-letter operation is active for that worker; otherwise it holds no key other than the loop's public key, and it holds no private material in either state (`inv:signing:worker-verifier-holds-only-its-loops-public-key`) (`req:mail:worker-birth`) (`req:lanes:worker-arrival-instructions`). Allocate an unowned run path and create the isolated run directory before writing original-brief evidence or starting the child.
2. For activated arrival, the loop delivers the first brief to that mailbox before launching the worker, signing it where signed-letter operation is active. The brief states the worker key's name and email. Establish its uniquely selected delivery binding, verified through the applicable service evidence under (`proto:mail:round-transport`); durably retain the exact letter and binding as original-brief evidence before child creation. Revalidate support in the pinned charter; if it fails, keep the delivered brief as data and launch nothing.
3. Construct a fresh JSON-event execution with declared working root, sandbox where applicable under (`def:lanes:sandbox-modes`), model and effort controls, event capture and last-message destination, without a resume identity. In the activated form, supply the worker identity, workspace, mailbox and key-home bindings, its loop identity and, where signed-letter operation is active for it, its bound public key, worker-arrival activation status, explicit active or inactive signed-letter status for that worker and the agreed initial-brief selector. After mail conversion they include the trusted receipt-directory binding. These are bootstrap facts, not a second task delivery. Start the child and record its thread identity from the thread-start event and its event stream.
4. Under activated arrival the worker reads and checks the selected brief before creating its key or doing task work, using delivery evidence and, when signing is active, the specifically bound loop key. Missing, ambiguous or unverifiable initial delivery permits no key creation, read-back or task work; the worker ends its step with a report naming the failure, rather than waiting for an exchange it cannot begin. The loop resumes it with a round bound to a newly delivered brief or retires it; the worker never guesses another letter.
5. When signing is active, the worker creates its key itself and establishes delivery of its enrollment before submitting its signed read-back (`inv:signing:lane-key-enrollment`); under activated arrival it also creates its certificates, sends the normal-end certificate with enrollment in its first messages, and key corrections preserve rejected deliveries and repeat enrollment and read-back under the replacement key without spending the separate read-back correction.
6. Append events to the event stream and diagnostics to the separate standard-error record while the monitor observes the step. Wait for the child, settle evidence, classify status and wall time, and publish the step-owned report last, returning its required process status. The read-back exchange continues inside the running round and does not require child exit or relaunch.

In either signing state, the worker holds its own inbox wait from its first outgoing letter onward. The loop's explicit authorization after the read-back audit is the only start of task work; corrections and key enrollment alone grant none (`proto:dispatch:read-back-gate`).

Argument or allocation failure stops before child creation and cannot create a lane claimed as launched. The wrapper's terminal line and stored copy use the existing output contract (`[TOOLS-spec:output:codex-lane-report]`).

**Rule (Worker session loads only its launch)** · `rule:lanes:worker-session-loads-only-its-launch`

A worker session loads only what its launch supplies — its own loop's sign-in, its instruction file and the agent program's built-in tools — and no extension the signed-in account carries: synced plugins with their hooks, tool servers and connectors stay unloaded, because they run code at the lane's identity and offer prompts and tools that no brief gave; the driver records what the session reports loading. Where launch switches cannot keep a connected tool unloaded, the worker's instruction file tells the worker not to use it, by whatever name the harness gives it. A fresh launch supplies the session's declared inputs and a gated resume keeps them (`term:lanes:fresh-launch`) (`proto:lanes:fresh-launch`) (`term:lanes:gated-resume`); the charter and brief bound its instructions (`rule:architecture:charter-plus-brief`), and audience separation excludes an account extension from that instruction chain (`rule:architecture:audience-separation`).

**Protocol (Read-back continuation)** · `proto:lanes:read-back-resume`

The read-back resumes task work within the running round, not by ending and relaunching the worker:

1. Retain the exact read-back letter, its delivery evidence, the same thread identity and run directory, and the orchestrator's field-by-field audit.
2. When a letter reaches the worker's inbox, the worker's own wait ends, whether it held that wait open or a watcher of its own woke it, and the worker reads the letter. Require the explicit authorization letter from its own loop naming its latest read-back under (`proto:dispatch:read-back-gate`) and (`rule:dispatch:authorization-names-latest-read-back`); if the audit failed, is absent, or names another dispatch, task work remains gated.
3. Continue work in that round after authorization, retaining its delivery evidence and the worker's receipt before the first task action. A correction instead repeats the read-back exchange without starting work.

If the round is interrupted, recovery uses the same thread and run directory and the ordinary authorized mail resume (`proto:mail:round-transport`), preserving the exchange rather than treating interruption as permission. A notice alone never resumes a paused lane. Once the driver establishes a recovered step, message the lane's existing lane watcher with its step identity, evidence location and absolute UTC deadline; a boxed round's active directory is a capture target, not a new watcher identity.

For that recovery, retain the preceding step's report before removing the shared live-step report, give the resumed step a unique name and durably record its exact input. Preserve the working root, sandbox where applicable (`def:lanes:sandbox-modes`) and declared harness values; append events and diagnostics without replacing the original brief or prior evidence. Monitor from the recovered step's own starting event offset and publish its report in the ordinary completion order.

**Requirement (Read-back evidence)** · `req:lanes:read-back-evidence`

The run evidence preserves the original brief, complete read-back and correction letters, thread identity, launch event range and report, audit, authorization identity, exact proceed letter, delivery evidence, worker receipt, and their ordering and times. Under (`rule:lanes:worker-arrival-activation`), it includes the first brief letter’s uniquely selected delivery binding and the pinned charter that makes it readable, plus every enrollment attempt and the loop's replies with their delivery evidence and order when signing is active. After mail conversion, preserve the selected receipts, service times and exact bytes with the dispatch and execution-step bindings; transport duplicates are not additional steps. Neither a harness transcript nor a retained launch copy substitutes for the mail exchange or becomes a second briefing channel.

Because resume reuses the live report pathname, the preceding report must be archived under its step identity before removal. A copy held only in transient chat or process output is insufficient for run-directory replay. Read-back evidence shows uptake and authorization; it does not prove that later work is correct.

**Rule (Run isolation)** · `rule:lanes:run-isolation`

Each lane must have one run directory that no other producing lane or concurrent step uses. The fresh allocator must establish absence or exclusive ownership before writing, every resume must resolve that same directory, and at most one producer wrapper may be live there. Step names must be unique within the lane so saving a later input cannot overwrite an earlier one.

Watchers and diagnostic probes are read-only. A capture tool may write only its declared offset state. Orchestrator retention may add immutable step-index evidence but may not edit the brief, event stream, message, diagnostic, or report bytes attributed to a producer. A collision, concurrent producer, or cross-lane artifact is an evidence-integrity failure and blocks resume until isolated.

**Rule (Append-only events)** · `rule:lanes:append-only-events`

Every resume appends its JSON event bytes to the existing event stream. No step, watcher, capture consumer, cleanup action, or recovery may truncate, reorder, replace, normalize, or rewrite a byte already made available to an observer. The starting byte size for each step is retained so old backlog cannot be counted as new step progress.

A smaller, replaced, missing, or identity-changed event source is evidence loss, not a zero-growth sample. The supervisor must preserve the observation, stop offset advancement, and resolve continuity before applying a stall or completion rule.

## Work and verification · `sec:lanes:work-and-verification`

This division sequences authorized task work, the worker-to-verifier handoff, returned evidence, correction resumes, and step completion markers. It does not grant a lane authority to run an unavailable toolchain or to judge its own output.

**Protocol (Work step)** · `proto:lanes:work-step`

A work step proceeds in this order:

1. Reverify the lane identity, run directory, thread identity, working root, current worktree state, and the authorization for this message. The first work step additionally requires read-back evidence (`req:lanes:read-back-evidence`).
2. Preserve the preceding step's marker and report, write a uniquely named step input, remove the shared live marker, and sample the event stream's starting size.
3. Resume the same thread with only instructions permitted by the original brief. A correction may resolve how to meet the brief but may not silently change scope, verification, or report shape.
4. Append events and diagnostics while the step owner monitors budget, progress, stall, and runaway conditions. The lane watcher may observe but cannot direct or mutate the work.
5. Wait for natural completion or a protocol-authorized kill, settle all evidence, write the step report last, and deliver the worker result and wrapper report to the orchestrator.

A failed work step retains its partial edits and evidence for review. It is not automatically retried, accepted, or converted into a new brief.

**Protocol (Ready for verify)** · `proto:lanes:ready-for-verify`

The verification handoff proceeds in this order:

1. Complete the scoped edits and every verification action the worker is authorized and equipped to perform. Record any unavailable, failed, or skipped action as a finding.

2. Settle the worktree and give concise handoff notes without claiming a trusted or final verdict.

3. End the work turn with this exact final nonempty line:

   ```text
   READY FOR VERIFY
   ```

4. Let the work step terminate normally so its event range, last message, elapsed time, and wrapper report are retained before external verification begins.

5. Treat the handoff as a request for the authority named in the brief to run the declared checks. Do not continue editing until verification evidence is returned through an authorized resume.

The handoff is neither the final lane report nor evidence that the checks ran. A misspelled, embedded, or nonterminal phrase does not request a round.

**Protocol (Verify feedback)** · `proto:lanes:verify-feedback`

Verification feedback proceeds in this order:

1. Bind the request to the reviewed worktree state and run exactly the commands or independent recomputations named by the brief. When execution is delegated to the server loop, preserve its source identity and advisory result under (`proto:conformance:server-verification-loop`).
2. Retain the complete verifier status and report, including the stable lane-verifier report governed by (`[TOOLS-spec:output:lane-verify-report]`), and select a sufficient evidence tail for correction without changing its meaning.
3. Resume the same lane thread with the round number, overall status, exact failing findings or green result, and the evidence tail. Preserve the request and response as one round record.
4. On a non-green result, correct only within the original scope, record what the round found, and perform the ready-for-verify protocol again. An infrastructure failure is non-green evidence, not permission to declare the source correct.
5. On a green result, reconcile it with the exact current worktree. If no edit followed the verified snapshot, resume the lane to write its final report; otherwise request another round over the changed state.

No returned log tail broadens worker authority. A requested change outside scope goes back to dispatch for a new or amended authorization.

**Rule (Verify-round accounting)** · `rule:lanes:verify-round-accounting`

Every accepted `READY FOR VERIFY` request increments the lane's round count, including a request that exposes verifier infrastructure failure. For each round, retain its ordinal, request time, exact source identity, requested checks, execution authority, command statuses, terminal reports, evidence tail, elapsed time, result, findings, and any correction that followed.

The final report states the total and says what every non-green round found. Retries are new requests and therefore new rounds; coalescing attempts, discarding a failed round, or counting only the final green result is nonconforming. A result over a different source state cannot close the round for this lane.

**Rule (Step-owned marker)** · `rule:lanes:step-owned-marker`

Only the wrapper process that owns the current lifecycle step may remove the preceding shared marker at step start and publish the current step's `run-report.txt` at step end. The worker child supplies events and its last message but does not declare wrapper completion. A lane watcher, capture tool, capture consumer, or recovery routine must never manufacture, truncate, delete, or repair the marker.

Marker existence denotes completion of the current step, not completion of the whole lane. On resume, prior reports remain immutable under their step identities while the shared marker is re-armed by absence. An old last-message file or an old report copied outside that live pathname cannot serve as the new marker.

**Invariant (Marker after evidence)** · `inv:lanes:marker-after-evidence`

The step owner publishes its completion marker only after the child has been waited, all event and diagnostic descriptors have closed, the final-message write has settled, elapsed wall time and child status are known, and the full terminal report has been formed. Publication must make the complete report visible as one settled file state; existence of an empty or partial report is not completion.

After publication, producer-authored bytes for that step do not change. A capture tool or diagnostic probe that observes the marker can therefore read the report and optional last message without racing later producer writes. Any report published early, in place while still being written, or before event closure fails this invariant even if a later read obtains complete bytes.

## Observation and recovery · `sec:lanes:observation-and-recovery`

This division owns execution-level measurements and recovery mechanics. The dispatch supervisor decides which declared response to authorize; the lane supplies classifications and preserves the evidence on which that decision rests.

**Terminology (Wall-time classification)** · `term:lanes:wall-time-classification`

Wall-time classification combines child status, effective reporting budget, event growth, and monitor action. A naturally successful step at or below its threshold is `ok`; one naturally successful above it is `OVER-BUDGET`; a nonzero natural child exit is `FAILED`, except that a nonzero natural exit whose own transcript region carries a rejected `rate_limit_event` is `RATE-LIMITED`, because the provider refused the dispatch and the step attempted no work; a monitor kill for proven no-growth is `STALLED-KILLED`; and a monitor kill at the absolute duration backstop is `RUNAWAY-KILLED`. A nonzero natural exit after budget remains `FAILED`, while the independent over-budget finding remains visible from wall and budget.

A monitor kill classifies the child it stopped, and the kill verdicts speak only for a child that was still working. Where the step's own event region already ends in the backend's terminal result event, that child published its finish and then fell idle, so its step is classified by that result on the same terms as a natural exit — the successful classifications above, judged against the measured awake wall, or `FAILED` when the result reports an error — and its evidence records that a finished child was reaped rather than that work stalled. The stop is unchanged, because a process that is still there is still stopped by the owner that started it. Silence past a bound proves that no bytes arrived; it never proves that no result did, and a step reported as killed sends its reader to a recovery that nothing needs.

The elapsed time every one of those comparisons reads, and the `wall` the report carries, is time the host was awake: the monotonic basis of (`def:lanes:budget`), which stops while the host is suspended. Host suspension is therefore not a classification at all. It moves no bound, ends no step, and cannot expire the no-growth window, because a frozen child had no interval in which to grow anything and holds its whole remaining budget when the host wakes. Seconds the host slept are reported as the separate `suspend_gap` measurement of (`[TOOLS-spec:output:codex-lane-report]`), beside the verdict the step earned.

The current declared protocol constants are:

```text
LANE_STALL_WINDOW = 120 seconds
LANE_RUNAWAY_MULT = 4
absolute runaway bound = 4 × effective reporting budget
LANE_SUSPEND_GAP_THRESHOLD = 2 seconds
```

`LANE_SUSPEND_GAP_THRESHOLD` is the tolerance at or below which the two clocks' divergence is not a suspension: each is read as whole seconds a moment apart, so either reading can be short by almost a second, and a divergence of two seconds or less is that sampling jitter rather than time the host spent away. At or below the tolerance the reported gap is zero and the `wall + suspend_gap` identity above holds to within it; above the tolerance the gap is reported as measured.

Every conforming lane monitor must apply that no-growth window and runaway multiple. They are load-bearing protocol constants, not per-lane budget or registry values. An environment compatibility control may expose their names, but selecting another value changes this protocol and requires owner-ratified specification and verification rather than an ordinary registry edit. Monitor sampling may detect a crossed strict bound at its next declared probe; it may not change the bound's meaning.

**Rule (Budget overrun)** · `rule:lanes:budget-overrun`

Crossing the effective budget creates a wall-time finding immediately. If event bytes continue to grow, the wrapper must let the step run toward its natural terminal condition, subject only to a separately proven stall or the absolute runaway bound. An approved gateway run of the step's registered lane, with its verdict present, no audited result, and time remaining inside its proposal timeout, or an audited roster `request` of that registered lane with neither a `result` nor a `refusal` for its sequence and time remaining inside the command's registered wall budget, is progress under the same stall window. A lane worker at the read-back gate whose read-back or corrected read-back has been delivered to its own loop, with no reply to it yet delivered to the worker, is progress under the same stall window (`proto:dispatch:read-back-gate`). It must not signal the child merely because wall time exceeds the budget.

At natural success the wrapper classifies the step `OVER-BUDGET` while returning successful status as required by (`[TOOLS-spec:output:codex-lane-report]`). At natural failure or a later kill, the more specific terminal classification governs the verdict, but the report and lane findings still disclose the overrun. Increasing a budget after start or omitting the finding is prohibited.

**Rule (Runaway termination)** · `rule:lanes:runaway-termination`

At the first monitor probe where elapsed wall time is strictly greater than four times the step's effective reporting budget, the step owner must stop a still-running child unless the same probe has already established the more specific stalled condition. The monitor records the sampled time, bound, process identity, last event size and growth time, last-await instant when the step was credited, signal action, wait status, and `RUNAWAY-KILLED` classification.

Runaway termination preserves the run directory and all bytes already written. It is an absolute safety backstop even when events continue growing; it does not authorize deletion, acceptance of partial work, or a blind retry. Any resume or replacement follows the declared dispatch terminal policy after worktree and continuity review.

**Scenario (Stalled step)** · `scenario:lanes:stalled-step`

Detection requires both conditions at one monitor probe: elapsed wall time is strictly greater than the effective budget, and neither the append-only event size nor a credited approved gateway run nor a credited roster `request` of the step's registered lane nor a credited read-back wait (`rule:lanes:budget-overrun`) has supplied progress for strictly more than the declared 120-second stall window. The starting event size and each growth sample belong to the current step, so historical bytes from an earlier resume cannot reset its clock. Wall time alone, quiet standard error, an old last message, or capture consumer silence does not prove a stall.

Detection proves silence, which is not by itself an ending. Before the classification is chosen the owner reads the step's own event region: a region already ending in the backend's terminal result event belongs to a child that published its finish and then idled — a step measured 125 seconds past its own result on a 2,400-second budget was stopped and filed as a stall, which sent its reader to a resume the step did not need — and that child is stopped exactly as this scenario stops one, while the verdict, the status, and the evidence record the finish it reached (`term:lanes:wall-time-classification`). `STALLED-KILLED` is reserved for a child whose events stopped growing while it was still meant to be working, and recovery below applies only to that case, because a step that reached its own result had nothing interrupted.

On detection of that case, the owner records the two size/time bases and the last-await instant when the step was credited, classifies the step `STALLED-KILLED`, stops and waits for the child, and publishes terminal step evidence without deleting the worktree or run directory. Recovery then reverifies the declared worktree, base, diff, durable checkpoints, run identity, and resumable thread. If continuity remains intact, the orchestrator may authorize a resume that begins with re-verification and requests small durable increments. Otherwise it creates a replacement dispatch under the supervision scenario (`scenario:dispatch:stalled-worker`).

**Scenario (Missing worktree after stall)** · `scenario:lanes:missing-worktree-after-stall`

This condition is detected when post-stall re-verification finds that the declared disposable worktree path is absent or has been auto-cleaned, rather than merely unchanged. The recovery record compares the missing path, exact integration-base identity from the original declaration, retained run evidence, and any durable scoped checkpoint. An unrelated existing checkout or a path with an unverified base is not a substitute.

Recovery recreates the worktree at the declared location from that exact integration base, reapplies only reviewed durable lane state, and then repeats the diff and continuity checks before resume. If cleanup risk requires an early commit, that authority and checkpoint order must have been explicit in the manufactured bite (`req:dispatch:manufactured-bite`); otherwise the declaration must name another durable path. Missing uncheckpointed work is reported as loss and cannot be reconstructed by guesswork.

**Protocol (Lane diagnostic probe)** · `proto:lanes:watcher-probe`

A `lane-watch` diagnostic probe proceeds in this order:

1. Validate the run directory and load the explicitly selected observation threshold. Identify the live step and obtain its independently supervised process state without signalling, waiting for, or consuming its output.
2. Check the live completion marker first. If it exists, read the settled stored lane report and classify its lane verdict; terminal report evidence takes precedence over event freshness.
3. If no report exists, inspect event-source existence and identity, current byte size, modification time, line count, and last complete event type. Compare size and time with the preceding recorded probe when deciding growth.
4. If the event source is missing, return stalled with unknown age and no last event. If it exists and its age is below the selected threshold, return running with the current diagnostics. If its age reaches the threshold without byte growth, sample the producer tree's liveness before choosing running or stalled. The age this step reads is awake time wherever the step's own monitor publishes it in the run directory's `.monitor` record, the driver named by the lock is alive, and the reader's own boot clock is readable and not behind the record's, and the modification-time-derived age in every other case, so seconds the host spent suspended are not counted against a producer that was frozen with it. The diagnostic may compare the modification-time-derived age first and consult the record only once that age reaches the threshold, since the awake age never exceeds it.
5. Reconcile process state: a terminated producer without a settled report is failed/incomplete evidence, not running; an unavailable process observation remains unknown and cannot manufacture a failed verdict.
6. Leave every producer file and capture tool offset unchanged, and return the diagnostic process status owned by its output contract.

**Rule (Producer liveness contradicts stall)** · `rule:lanes:producer-liveness-contradicts-stall`

For an existing event source at or beyond the lane-watch threshold, an established TCP connection owned by the locked driver's producer tree or movement in that tree's `rchar` plus `wchar` counters across the one-second sample is independent producer-liveness evidence and requires `running`; a missing lock, dead driver PID, unreadable process evidence, no established connection, and no I/O movement cannot contradict the stalled event evidence. The threshold this rule tests is reached on awake time wherever a live step's own monitor publishes it in the `.monitor` record and the reader's own boot clock is readable and not behind the record's, so a suspended host never brings a healthy step to this rule at all, and on the modification-time-derived age in every other case, where liveness evidence remains the only admitted contradiction.

**Specification (Lane-watch verdicts)** · `spec:lanes:watcher-verdicts`

The semantic `lane-watch` diagnostic verdicts are exhaustive and disjoint for one successful probe:

|Verdict|Checkable meaning|
|-------|-----------------|
|`running`|The current step has no completion report, its event source has the expected identity, and either its age — awake time wherever a live step's own monitor publishes it in the `.monitor` record and the reader's own boot clock is readable and not behind the record's, and the modification-time-derived age in every other case — is below the selected threshold with no contradictory terminated-process evidence or producer liveness is independently shown by an established TCP connection or I/O movement in the producer tree (`rule:lanes:producer-liveness-contradicts-stall`); observation completed successfully.|
|`completed`|A settled current-step report exists and encodes natural lane success, including success with an over-budget finding.|
|`failed`|A settled report encodes natural failure or a protocol kill, or independently confirmed producer termination lacks the required settled report.|
|`stalled`|No completion report exists, producer termination has not been independently confirmed, event evidence is absent or has shown no growth through the selected diagnostic threshold on the age that governs it — awake time wherever a live step's own monitor publishes it in the `.monitor` record and the reader's own boot clock is readable and not behind the record's, and the modification-time-derived age in every other case — and no established TCP connection or I/O movement in the producer tree contradicts that stall (`rule:lanes:producer-liveness-contradicts-stall`).|

`completed` and `failed` describe the observed lane step, not the diagnostic's own success. Relaying a failed lane report can therefore be a successful observation. The `lane-watch` diagnostic reserves process status 42 exclusively for its `stalled` result and uses status 0 for a successful running or terminal observation, as governed by (`[TOOLS-rule:output:lane-watch-stalled-status]`). Diagnostic usage or runtime failure is not one of the four lane verdicts and must not be disguised as `failed`.

**Definition (Capture offset)** · `def:lanes:feeder-offset`

A capture tool offset is the durable nonnegative byte position in `events.jsonl` from which that capture consumer's next unread range begins. The current compatibility file is `.feed-offset`, containing one ASCII decimal integer and line feed. A missing, unreadable, malformed, or negative value recovers to zero; a value beyond a regressed source is an evidence-continuity failure rather than proof that no events remain.

The offset belongs to one capture consumer consumption history, not to the producer or to all observers. Its accepted value advances to a sampled event size only after the complete corresponding delta frame has been written and flushed. When a cap intentionally selects only the newest suffix, advancing to that size records that older unread bytes were skipped for this capture consumer; the frame's truncation evidence must not be suppressed.

The compatibility pathname supports one active `worker-monitor` consumption history per run directory. Concurrent capture consumers must not share it; independent program consumers need independently owned offset state without changing producer bytes or tool semantics. This program boundary does not permit a second lane watcher: one watcher per lane and one per shared run directory are the same rule.

**Protocol (Capture delta)** · `proto:lanes:feeder-delta`

Delta emission proceeds in this order:

1. Read the capture consumer offset using the declared recovery-to-zero rule and sample the current event-source identity and byte size.
2. If size is not greater than offset, emit no delta; check completion and, if still live, wait for a later source change or the bounded wait's expiry without changing the offset, publishing the state alone when the wait expires.
3. If unread bytes fit the nonnegative configured cap, select the complete range from offset to sampled size. Otherwise select the cap-sized suffix ending at sampled size and mark that selection truncated.
4. Emit and flush exactly one delta frame under (`[TOOLS-spec:output:feeder-streams]`). A complete successful flush is `worker-monitor`'s acceptance boundary.
5. Only after that boundary, replace the capture consumer offset with the sampled size and exit successfully. On an incomplete relay, retain the prior offset so the next invocation starts from the last accepted boundary.

`worker-monitor` does not parse, redact, re-encode, or add separators to event payload. Those are byte-contract matters owned by the cited output specification.

**Protocol (Capture completion)** · `proto:lanes:feeder-completion`

Completion emission proceeds in this order:

1. Read the current offset and event size. If unread event bytes exist, emit one delta first and leave completion for a later invocation.
2. When no delta is due, test the current step's settled report marker. If it is absent, wait without output or offset mutation.
3. If the marker exists, read the complete current-step report and determine whether a last-message file exists. Do not infer completion from the last-message file alone.
4. Emit and flush exactly one finished frame containing the report and the optional last-message payload under (`[TOOLS-spec:output:feeder-streams]`), then exit successfully.
5. Complete the named step's observation duty after that record. A later lifecycle step gets a newly armed marker and a message to the same live lane watcher after the driver establishes that step; it does not get a fresh Agent merely because the previous duty finished.

Completion frames describe the current lifecycle step. Whole-lane acceptance requires the separate lane-completion gate.

**Rule (Lane watcher replacement)** · `rule:lanes:log-eater-replacement`

A lane's only watcher is its lane watcher. One lane watcher belongs to each lane: it is spawned at the lane's first dispatch, resumed by message with every later duty, and never reused for another lane (`sec:dispatch:supervision`). A lane's steps share its run directory, so one watcher per lane and one per run directory are the same rule. A boxed duty's message names its active round directory without changing the watcher's lane identity. The lane's watcher holds every watching duty: read-backs, investigations, work, fix rounds, review rounds, closes and gates, including a gate and a review round that run at once, whose waits it holds together. It owns the waiting, the relay of the step's report or gate's exit line, and the absolute UTC deadline; the session owns the decision when the hand-back arrives. The step capture is supplied by `worker-monitor`; gate duties use the runbook's gate-output recipe. Neither the capture tool nor the `lane-watch` diagnostic is another agent.

Resume and correct a live watcher by message against its instructions. Replace only a dead watcher after stopping any surviving tool process, preserving the lane's duties and absolute UTC deadlines and reconstructing observation from retained evidence under (`scenario:dispatch:log-eater-loss`). The replacement must recover any truncated backlog before claiming continuity. Missing coverage is a dispatch defect corrected by assigning the duty, never by direct session-side watching. Compare strange behavior and friction with the watcher's instructions. Its hand-back names the instruction, the obstacle and the evidence. Every loop reports watcher frictions to the orchestration loop as findings, so watcher prompts and documents are corrected from measured friction, never guesses.

**Rule (Terminal condition)** · `rule:lanes:terminal-condition`

The execution-and-recovery loop ends only on one of three recorded conditions: the requested outcome has passed its declared verification and completion gate; the user has explicitly blocked the authority or input required to continue; or the dispatch's predeclared unrecoverable-failure condition has been demonstrated with retained evidence. Each condition names the deciding authority, source state, time, and disposition of partial work.

Budget overrun, one stalled or failed step, lane watcher loss, missing auxiliary summary, and a non-green verification round are not terminal by themselves. Neither repeated blind retries nor indefinite persistence is allowed: recovery continues only through authorized resumes or replacement dispatches and stops at the declared terminal policy.

## Completion · `sec:lanes:completion`

This division fixes the worker's final report, replay evidence, and the lane gate. Wrapper report bytes remain an output concern; lane acceptance remains an orchestrator decision.

**Specification (Final lane report)** · `spec:lanes:final-lane-report`

Every terminal lane, whether successful, blocked, or unrecoverably failed, must produce or have assembled a final report containing these fields:

|Field|Required evidence|
|-----|-----------------|
|Scope result|Each requested deliverable and completion condition, with its resulting path or state and an explicit terminal status.|
|Deviations|Every action, artifact, failure, skip, or scope conflict that differed from the brief, or the explicit value `NONE`.|
|Verification|Every authorized local check and external round, exact statuses, source identity, round count, and what each non-green round found.|
|Findings|Unresolved defects, output-contract disagreement, evidence loss, budget overrun, stall, runaway, unavailable tool, and material open question, or `NONE` for each empty class.|
|Timings|Wall time for launch/read-back, every work and correction step, every verification request, final reporting, and each separately timed substantive action required by the brief.|
|Evidence|Run identity, thread identity, run directory, terminal step report, and references to retained diff, event, verifier, and gate evidence.|

The worker authors the report when continuity permits; otherwise the orchestrator assembles it from retained evidence and marks the missing worker report as a deviation. `READY FOR VERIFY`, a lane watcher recap, and the wrapper's `RUN-REPORT` line are not substitutes. Transport of the wrapper line remains governed by (`[TOOLS-spec:output:codex-lane-report]`).

**Verification (Lifecycle replay)** · `verif:lanes:lifecycle-replay`

Starting from the one run directory and its immutable step index, verification must perform these checks:

1. Inventory one original brief, one append-only event stream, all uniquely named resume inputs, every step report, the current marker state, message records, capture tool-offset history, and terminal report; reject a missing, overwritten, or cross-lane artifact.
2. Recover one thread identity from launch and confirm every resume uses it, every step has a nonoverlapping input/event/report interval, and event sizes never regress across recorded boundaries.
3. Reconstruct the read-back, audit, and proceed ordering and reject any task event before authorization. After mail conversion use the retained receipt evidence; a duplicate or restored copy is not another proceed or correction allowance (`req:lanes:read-back-evidence`).
4. Recount every ready-for-verify request, bind it to returned verifier evidence and the exact source state, and obtain the final report's stated round count and bounce history independently.
5. Replay each accepted capture tool transition from its prior offset, sampled size, cap, and frame result; confirm no offset advanced after incomplete output and no completion preceded unread delta evidence.
6. Confirm for every step that the marker followed settled events and message, the stored report agrees with child status and elapsed time, wall-time classification used the declared budget and protocol constants, and any stall or runaway action has its required measurements.
7. Recompute the terminal condition and final-report fields from this evidence and compare them with the claimed lane outcome.

Chat-only copies, current-state-only offsets, and a shared report overwritten without a step archive cannot satisfy replay. Their absence is a verification finding rather than permission to infer the missing history.

**Gate (Lane completion)** · `gate:lanes:lane-completion`

The orchestrator may accept a lane only when all applicable conditions below are simultaneously true:

1. The exact requested outcome exists in the allowed scope, no unauthorized mutation remains, and the original completion condition is met.
2. Read-back and proceed evidence is complete, every lifecycle step has one settled report and status, and lifecycle replay passes without unexplained loss or overlap.
3. Every required verification ran over the exact accepted source state, its terminal status is green, and round accounting agrees with the final lane report.
4. Wrapper, lane watcher, diagnostic, capture tool, and verifier evidence has internally consistent statuses and obeys its owning output contract, including the agent-text status agreement (`[TOOLS-req:output:agent-text-status-agreement]`).
5. Every over-budget, failed, stalled, runaway, skipped, unavailable, or divergent condition is disclosed and either recovered or resolved by the declared terminal authority.
6. The final lane report is complete, its per-step timings agree with wrapper evidence, and the dispatch completion gate also passes (`gate:dispatch:dispatch-completion`).

A worker assertion, growing event stream, successful lane watcher observation, server-green result, or `ok` wrapper line cannot waive any condition. A successful over-budget step may pass once its finding is disclosed; missing terminal evidence cannot.
