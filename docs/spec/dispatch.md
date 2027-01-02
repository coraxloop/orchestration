# Dispatch and supervision · `spec:dispatch:dispatch-and-supervision`

Reading order and parent: (`reg:assembly:specification-assembly`).

This part fixes the durable policy by which the orchestration system selects, authorizes, supervises, and closes worker assignments. It realizes the dispatch part accepted by the corpus owner (`dec:decisions:spec-concept-accepted`). Current roster membership, model and reasoning values, cadence intervals, and budget amounts remain owned registry data under (`rule:architecture:dynamic-facts-stay-in-registries`). This part instead fixes the constraints those values must satisfy and the evidence a dispatch must retain. Every label minted here has area `dispatch`.

## Scope · `sec:dispatch:scope`

Dispatch policy governs the decisions before, around, and after a bounded assignment. It does not govern how a worker performs its application work, how a provider reasons internally, or how a hook implements a callback or wakeup. Those boundaries may implement the policy but may not choose it.

**Definition (Dispatch)** · `def:dispatch:dispatch`

A dispatch is one bounded assignment of work to one selected worker context. It begins when the orchestrator (`def:architecture:orchestrator`) binds a unique dispatch identity, a complete brief, a selected harness, resolved capability values, and evidence endpoints to a worker (`def:architecture:worker`). It ends only when that assignment has a recorded terminal outcome. A conversation, provider request, model value, worktree, or resume message alone is not a dispatch.

One dispatch has one scope and one report contract. A resume remains in that dispatch only while the harness (`def:architecture:harness`) preserves the worker identity, instruction chain, working state, and evidence trail. Loss of any required continuity creates a replacement dispatch with a new identity; it may reuse reviewed work but may not inherit authorization implicitly. The worker's authority remains the charter-and-brief intersection fixed by (`rule:architecture:charter-plus-brief`).

## Worker selection · `sec:dispatch:selection`

Selection begins with the bounded task, not with an available model. The orchestrator classifies the task, resolves an approved role through a fresh roster, and records the concrete values chosen for this dispatch.

**Definition (Worker tier)** · `def:dispatch:worker-tier`

A worker tier is a roster position defined by an operating mode, capability envelope, task classes, gate posture, and failover relationship. It is not a model name. A tier may resolve to different provider, harness, model, or reasoning values as its owned roster changes, but every resolved dispatch must remain within the tier's durable capability and audit constraints.

The corpus owner, through orchestration policy, owns the tier meanings (`rule:architecture:orchestration-policy-owner`). The roster owner maintains their current realizations and must satisfy the ownership, freshness, validation, and missing-data requirements of (`rule:architecture:stable-constraints-govern-registries`). An absent, stale, or ambiguous roster entry makes that tier unavailable; it never licenses an inherited default.

**Terminology (Normal mode)** · `term:dispatch:normal-mode`

Normal mode is operation using the owner-approved primary capability roster while the selected provider path is not in recorded impairment. Producing work in normal mode uses the `normal-tier heavy` role. Normal describes the approved selection path, not the eventual quality or success of a worker, and it cannot be inferred from a model identifier alone.

Normal-mode health is scoped to the affected provider path. One provider can remain in normal operation while another is in degraded mode, provided the selection and impairment records identify that distinction.

**Terminology (Degraded mode)** · `term:dispatch:degraded-mode`

Degraded mode is deliberate, recorded operation after failure or overload of a normal-tier provider path. It begins only through the degraded-entry protocol (`proto:dispatch:degraded-mode-entry`). The impaired vendor's degraded roster names no producing tier; observation stays with the watcher role. Producing work moves to an explicitly permitted healthy path, is split to fit one, or pauses. Continuing on a healthy path does not rename it as the impaired path's replacement and does not itself prove recovery.

Degradation is a state with an owner, scope, cause, start time, and most recent normal-tier attempt. Merely observing a difficult task, attaching a lane watcher, or exceeding a task budget does not enter degraded mode.

**Terminology (Watcher role)** · `term:dispatch:follower-task`

A watcher is a read-only background subagent within the orchestrator session's own harness, running on the lighter model named for that harness by the current roster, such as Sonnet on Claude; no other model may stand in for it. Its spawn selects the resolved model explicitly, its instructions state that model and the read-only boundary, and the spawn evidence shows the model. It holds waits, relays results and tracks absolute UTC deadlines. The name Sonnet watcher denotes this role on every harness. Its kinds are a lane watcher, the loop's inbox watcher and, where a loop has one, its forge watcher. The inbox watcher observes the loop's mail inbox (`proto:mail:watch`); the forge watcher observes arrivals at the loop's public forge and hands back a notice only. A worker's own inbox waiter, which wakes it within its round, is not a watcher in this sense. A watcher is not a dispatch or lane worker and has no worker charter, brief, budget or run directory of its own. It does not own a producer's deliverable, mutate its work, accept verification, authorize a resume, or issue a gate verdict. Its concrete model version remains a roster value. A watcher's duty message names its lane and step or gate where applicable, evidence source, reporting channel, replacement behavior and deadline: an absolute UTC deadline for a lane watcher, and the end of the current bounded wait or the session's stated duty deadline where one is set for an inbox or forge watcher. These fields let a replacement reconstruct the observation state.

A lane observer is the command or agent chosen under (`rule:dispatch:lane-callback-coverage`). Either is read-only and supplies evidence only. Losing observation changes no worker’s authority.

**Signature (Dispatch declaration)** · `sig:dispatch:dispatch-declaration`

Before launch, the orchestrator must create a declaration containing every field below. Together these fields specialize one worker's authority and make the result reviewable across either harness, as required by (`req:architecture:harness-equivalent-outcomes`).

|Field|Required content|
|-----|----------------|
|Identity|Unique dispatch identity, producing role, selected harness, and fresh or resumed lifecycle status.|
|Task|One objective, task class, expected deliverable, and completion condition.|
|Scope|Exact allowed files or systems, allowed mutations and commands, excluded surfaces, authoritative starting state, and working root.|
|Selection|Operating mode, worker tier, exact resolved model value, exact reasoning depth, roster edition or observation time, and the evidence used to judge availability.|
|Read-back|Required restatement fields; `gated` for every lane worker, with read-back and authorization exchanged by mail with its own loop, and whether signed-letter operation is active for it; for any other dispatch, `gated` or `audit-first` and, under `gated`, the channel by which explicit proceed authorization will arrive (`rule:dispatch:explicit-read-back`).|
|Arrival|For activated worker arrival: execution form, pinned common instructions, trusted worker tree/mailbox/key-home and loop-key bindings, initial-brief selection, signing status and the worker key name and email explicitly carried by the first brief (`req:lanes:worker-arrival-instructions`). These bootstrap facts do not duplicate task instructions.|
|Constraints|Applicable hard rules, permissions, forbidden actions, ambiguity resolutions, checkpoint policy, and terminal conditions.|
|Supervision|Completion callback, transcript or event source, heartbeat policy, progress basis, budget, tolerance, and stall or runaway response.|
|Verification|Checkable verification bar, execution authority, required commands or recomputations, and treatment of failures or unavailable tooling.|
|Report|Exact report shape, required evidence, per-step wall times, deviations, open questions, verification rounds, and terminal status.|

The declaration must carry the concrete operating values selected for the run without turning them into specification constants. If any required field is unknown, the dispatch is not launchable. Harness-specific terminal report bytes remain governed by their owning output contract, including (`[TOOLS-proto:output:run-report-line]`); the brief fixes the report content it needs, not a competing transport grammar.

**Table (Role roster)** · `tab:dispatch:role-roster`

The following mapping fixes role selection while leaving current model values to the two owned rosters. Producing and design work default to a Codex lane, and producing, design and review work each take the model the normal roster names for that work. A thread already in flight on another backend may continue there, but its continuity does not change the default for new work. A task moved between rows must be reclassified and redeclared before launch.

|Task class|Normal operation|Operation after normal-path impairment|Binding condition|
|----------|----------------|--------------------------------------|-----------------|
|Cross-file judgment, adoption, verification, or deep design|`normal-tier heavy`|A healthy other-provider `normal-tier heavy`, or split or defer|Splitting must produce bites the receiving normal tier carries whole; no producing role below `normal-tier heavy` exists to receive the remainder.|
|Bounded design or implementation bite|`normal-tier heavy`|A healthy other-provider `normal-tier heavy`, or defer|The bite is exact, the receiving provider path is healthy and authorized, and the dispatch is gated.|
|Mechanical exact-shape sweep|`normal-tier heavy`|A healthy other-provider `normal-tier heavy`, or defer|Inputs and output shape are closed, verification is deterministic, the receiving path is healthy, and the dispatch is gated.|
|Auxiliary tracking, backlog consumption, watching, or bounded health observation|Watcher role|Watcher role; missing lane coverage is a dispatch defect|A watcher receives a duty message, not a dispatch or its budget; the duty owns no producing deliverable and cannot substitute for review or verification.|

Both operation columns name roles, not products. At action time the orchestrator resolves the selected role through the current roster; producing values enter the dispatch declaration (`sig:dispatch:dispatch-declaration`), while a watcher receives the duty message defined by (`term:dispatch:follower-task`).

**Rule (Explicit model)** · `rule:dispatch:explicit-model`

Every dispatch must state the exact selected model value in its brief and record the roster edition or observation from which that value was resolved. No command default, configuration default, previous lane, provider default, or resume context may supply it implicitly. Before accepting work, the orchestrator must compare the declared value with launch evidence from the harness.

If the harness cannot select or report the declared value, launch stops. A substitution requires an amended declaration and a new authorization event; silent fallback is a dispatch defect even when its output appears correct.

**Rule (Explicit reasoning depth)** · `rule:dispatch:explicit-reasoning`

Every dispatch must state its intended reasoning depth. Where the harness has an effort control, the brief names the exact resolved setting and launch evidence must agree. Where no such control exists, the brief states the observable reasoning obligation, such as mechanical reproduction, comparison with a named source, or independent recomputation of review claims from the tree. Neither form may be inherited from a prior dispatch or ambient configuration.

A later promotion, correction, or provider change restates the depth and its rationale. Resuming a context cannot silently weaken or strengthen it.

**Rule (Explicit read-back policy)** · `rule:dispatch:explicit-read-back`

Every lane worker is `gated`: it sends a read-back letter to its own loop before any task work and begins work only on that loop's reply letter explicitly authorizing it. Where signed-letter operation is active, key creation and enrollment precede the read-back (`inv:signing:lane-key-enrollment`). The worker arranges its own waking on its own inbox, by a wait it holds open or a watcher of its own that wakes it, and its round keeps running until the reply arrives, so the loop need not launch it again to deliver authorization (`proto:dispatch:read-back-gate`). The exchange lets the loop check understanding before work is spent and lets the worker know that check passed.

Every dispatch declares its read-back policy. A dispatch that is not a lane worker, such as an in-harness producing subagent under (`rule:dispatch:producing-workers-run-in-boxes`), declares `gated` or `audit-first`. Under `gated` it stops until explicit authorization arrives through its declared reporting channel; under `audit-first`, an approved ungated normal role may continue after its restatement while the orchestrator audits that restatement at the first lane hand-back. A watcher receives a duty message rather than a dispatch or read-back policy (`term:dispatch:follower-task`). Producing work dispatched under a recorded impairment and every role declared gated by its roster use `gated`. Silence is not `audit-first`, and silence, roster convention and harness choice grant no exception for a lane worker.

**Rule (Authorization names the latest read-back)** · `rule:dispatch:authorization-names-latest-read-back`

An authorization names the read-back it answers. The worker begins only on one that names its latest read-back. The reference identifies the occurrence within its dispatch and distinguishes corrections; its form belongs to the loop and worker, and the name of the step that produced the read-back suffices, as does a number the worker gives its read-backs and the reply repeats. A reply that reaches the worker as the next step of its session, or through its declared channel, is an authorization like any other. A refused or delayed authorization can arrive after a newer read-back under either transport, so arrival order alone cannot establish which read-back it answers.

This rule binds gated exchanges without waiting for a mail-service conversion. It adds no receipt field or message layout and does not replace the audit, principal or signature checks of (`proto:dispatch:read-back-gate`).

**Rule (Task-weight selection)** · `rule:dispatch:task-weight-selection`

The orchestrator must weight a manufactured bite by ambiguity, breadth of state, number and coupling of files, authority sensitivity, amount of design judgment, adversarial risk, verification burden, and cost of recovery. It then selects a role whose demonstrated capability covers the highest burden, not a role chosen merely because it is idle or inexpensive.

When the available role is too small, the orchestrator must split the bite, promote it, cross to an approved healthy normal tier, or defer it. It may not hide a capability mismatch by loosening verification or leaving design choices open for the worker.

**Rule (Watcher exception)** · `rule:dispatch:follower-exception`

The recorded `follower` role is the watcher role (`term:dispatch:follower-task`). It is the sole normal-mode exception that permits approved lighter observation outside the producing normal-tier roster, including lane, inbox and forge watching. A watcher receives the duty message defined by (`term:dispatch:follower-task`), not a worker brief. Its read-only boundary applies to every watcher kind.

If a task authors a deliverable, edits shared state, decides correctness, or owns a verification result, it is producing work and the exception does not apply. Relabelling such work as summarization is prohibited.

## Gated dispatch · `sec:dispatch:gated-dispatch`

Gating turns a complete declaration into explicit authorization. A worker's confidence, availability, or correct guess does not replace the orchestrator's audit of scope and instruction uptake.

**Requirement (Manufactured bite)** · `req:dispatch:manufactured-bite`

Before launch, every producing assignment must be manufactured into one independently reviewable bite. Its brief names the exact objective, deliverable, files or systems, starting state, allowed and forbidden actions, hard constraints, resolved design choices, verification bar, failure treatment, and final report shape. It also identifies what is deliberately out of scope. A material design question may be delegated only with bounded options and decision criteria; an unbounded question means the bite is not ready.

If the bite cannot be stated that precisely, the orchestrator must split or promote it before launch. When a disposable Git worktree can be reclaimed after a stall, the brief must explicitly grant and order an early first scoped commit before exploratory work and must name the target worktree and base. A non-Git execution context with the same loss risk must name an equivalent durable checkpoint. A worker charter's default prohibition cannot be bypassed by supervision shorthand.

**Requirement (Design names its focused tests)** · `req:dispatch:design-names-focused-tests`

Before implementation, a design names the existing or new tests that give basic confidence in the changed function, the command for each and the claim it shows, what testing is deferred to the backlog, and the specific obligations that still apply (`prin:environment:testing-serves-the-product`). The brief carries this selection without expanding it. An implementation finding that invalidates the selection returns to the design owner for a scoped revision; the worker neither invents a test programme nor drops a required check. A specific repository requirement remains binding unless its owner changes it explicitly (`rule:dispatch:briefs-cite-the-rules-they-state`).

**Requirement (Public constructors enter the brief and gate)** · `req:dispatch:public-constructor-scope`

When a bite extends a public structure, its brief names the constructors of that structure across the workspace, and its verification bar compiles and lints the whole workspace. A package-only gate can pass while a constructor elsewhere no longer builds, so the public shape is part of the change's scope (`req:dispatch:manufactured-bite`).

**Protocol (Read-back gate)** · `proto:dispatch:read-back-gate`

Under (`rule:lanes:worker-arrival-activation`), enrollment and key correction follow (`inv:signing:lane-key-enrollment`) instead of literal first-and-second delivery counts: rejected attempts remain ordered data, and a replacement enrollment is followed by the read-back sent again under its key. Established delivery remains the prerequisite for submission; no separate acceptance letter is required.

If the supplied brief or bootstrap facts state neither active nor inactive signed-letter operation, the worker does not infer either state, attempt enrollment or wait for enrollment delivery. It reports the omission as a brief defect in its read-back when it can select and check the brief; if the missing fact prevents that initial check, the fresh-launch failure path applies (`proto:lanes:fresh-launch`). Reporting the omission does not authorize task work: the loop supplies the missing state, and the worker completes the applicable read-back exchange before proceeding (`rule:dispatch:explicit-read-back`). Silence is not an instruction to enroll or to bypass signature verification.

The lane worker's read-back sequence is:

1. The orchestrator declares `gated` and its own loop as the mail correspondent (`sig:dispatch:dispatch-declaration`). Under worker-arrival activation it delivers the brief before launch, with supported common instructions and trusted selection facts already available (`proto:lanes:fresh-launch`); the worker reads that bound letter before enrollment or read-back.
2. Where signed-letter operation is active (`sec:signing:letters-and-worker-verification`), the worker first creates its own lane key and sends its own loop the signed public-key enrollment letter; it submits the signed read-back only after service evidence establishes delivery of that first letter (`inv:signing:lane-key-enrollment`). Before any task work, the worker sends its own loop a read-back letter containing only its restatement of scope, hard rules, verification bar, report contract, and ambiguities. From its first outgoing letter onward it holds its own inbox wait, either open or woken by its own watcher, within the running round (`proto:mail:watch`), (`proto:mail:round-transport`).
3. The orchestrator compares the restatement field by field with the brief, charter boundary, and manufactured bite (`req:dispatch:manufactured-bite`).
4. If the restatement is faithful and, under active signing, verifies against the key enrolled for that worker, the orchestrator records the audit and sends a reply letter explicitly authorizing work and naming the read-back it answers (`rule:dispatch:authorization-names-latest-read-back`). The worker begins only after receiving and reading that authorization for its latest read-back from its own loop, whose identity is established by service delivery evidence (`inv:mail:data-not-authority`); an arrival notice or another sender's letter is not authorization. Under active signed-letter operation the reply also verifies against the worker's specifically bound loop key; a failed verification authorizes nothing (`inv:signing:lane-letters-signed-not-encrypted`).
5. If the first restatement misses the contract, the orchestrator sends one correction by letter. The worker answers with a corrected read-back by mail and continues waiting; a correction is not authorization to work. No correction may broaden the original authority silently.
6. The orchestrator audits the corrected restatement and either authorizes that latest read-back under (`rule:dispatch:authorization-names-latest-read-back`) or applies the correction-failure scenario (`scenario:dispatch:read-back-correction`). Every restatement, correction, audit, and proceed event is retained with ordering and time evidence.

Any gated task action before the recorded proceed event is unauthorized even if the later result matches the brief.

**Scenario (Read-back correction)** · `scenario:dispatch:read-back-correction`

A read-back miss is detected when the worker omits, alters, or contradicts any scope boundary, hard rule, verification obligation, report field, or material ambiguity, or when it acts before authorization. On the first miss, the orchestrator preserves the transcript, halts further task work, states one precise correction, and requires another restatement. Premature edits are isolated and reviewed as unauthorized evidence; they do not earn proceed.

Exactly one correction is permitted. A transport duplicate neither spends nor replenishes that allowance. If the corrected restatement still misses the contract, the original dispatch terminates without work authority. The orchestrator then splits the bite into simpler declarations or promotes it to a role capable of holding the complete contract. Repeated clarification, silent acceptance of the miss, or continuation in the same misunderstood context is not recovery.

**Rule (Gated-tier audit)** · `rule:dispatch:gated-tier-audit`

Before integrating or accepting gated work, the orchestrator must inspect the actual complete diff or artifact against the declared starting state and must independently recompute at least one substantive worker claim from its primary source. A report summary, lane watcher summary, test tail, or worker assertion cannot substitute for either check. The recomputation must identify its input, method, result, and reviewer.

The audit also reconciles allowed paths, verification scope, deviations, and terminal status with the declaration. A discrepancy returns for scoped correction or rejects the dispatch; it is never absorbed merely because an automated gate is green.

**Rule (Review the brief's design)** · `rule:dispatch:brief-design-review`

A requested design is a claim subject to the same review as a worker's implementation. If the design prescribed by the brief is itself at fault, the review states that fault and returns its correction to the brief's author; passing tests or faithful execution do not transfer the design fault to the worker.

**Rule (Check brief and letter claims before sending)** · `rule:dispatch:brief-and-letter-claims`

Before sending a brief, check its claims about the tree against the tree, including a file's formatting route, a module's declaration, a cited line and a command's behavior. A requested design is itself a claim under review (`rule:dispatch:brief-design-review`), not evidence that those facts hold.

A letter that names what a worker file carries restates the standing boundary that governs it, never the record's shape: a shape restated by hand can drift from the boundary it is meant to express.

**Rule (Briefs cite the rules they state)** · `rule:dispatch:briefs-cite-the-rules-they-state`

Every requirement that a brief or a review brief states cites the label of the governing repository's decision, rule or requirement, or of the instance rule that governs the work; a requirement without a label is a proposal and is written as one. A brief tightens a rule for its dispatch only explicitly, by naming the rule's label, stating that it tightens it and saying how and why. The governing rules are the tightest statement of the work's obligations that anyone has decided on. A requirement stricter than them, such as output preserved byte for byte, a compatibility setting, a frozen interface or a narrowed bound, forces an architectural choice before the design has the evidence to make it; written to make the work better, it is often a regression, because the worker builds it in, the review confirms it, and a decision nobody made becomes part of the architecture, costlier to remove later than the rule would have been to keep.

A review judges the work against the governing rules and not against the brief's restatement of them. It names every uncited requirement of the brief as a finding about the brief, saying whether the rules support it, contradict it or are silent, and treats an implicit tightening as a fault of the brief's design (`rule:dispatch:brief-design-review`). A worker that finds a requirement of its brief in conflict with the governing rules reports the conflict at once and explicitly and follows neither silently. Before sending, the orchestrator reads every obligation a brief states for its label, as it checks the brief's other claims (`rule:dispatch:brief-and-letter-claims`). A review recommendation, a brief's sentence and a lane's own mint are proposals, not adopted requirements; a requirement enters work only through a labelled statement the governing repository has adopted. The loop decides whether to adopt a proposal and says so before a later brief can cite it.

An invariant states what the system is or does and must go on being after a step ends. Before anyone asserts it, its statement is labelled, written down and argued (`rule:orch:invariants-precede-assertions`). The repository's CONTRIBUTING document defines its label and citation forms and either mints each statement of kind `inv` or links the document and place of its mint. For this routing obligation, an invariant means an `inv` statement: one unreachable from that entry is not written down for contributors, workers or reviewers. A property cited under another kind, such as a rule, axiom or requirement, is written authority without an invariant-route entry; its absence from those routes is not a missing route or an unwritten invariant. A brief, review, letter, gate form or script's check cites the governing statement; a proposed invariant is named as a proposal and binds nobody.

An invariant constrains every later design that touches it. Without a decided statement, argument and known route, later workers pay for a restriction whose reason and continued necessity they cannot examine. “The bytes must not change between builds” asserts a preserved property; “regenerate the renders and report the diff” assigns work. What a brief tells a worker to do, touch, produce or report, or which work waits, is an instruction. A property the brief asks the worker to write down, propose or judge, or quotes as a claim, is not asserted to that worker. The distinction is the claim about the system, not the word “must” or the imperative form: disguising a persistent property as “ensure” does not turn it into an ordinary instruction. An explicit tightening of a brief's rule cannot bypass this prior concept decision.

A worker meeting an invariant without a label citation in its brief or a steering letter stops; its report opens with `UNCITED INVARIANT IN BRIEF`. The fixed opening identifies a letter defect for the loop, watcher and later readers. The worker neither follows the uncited invariant nor invents one. A citation names a written, labelled statement in the form defined by the CONTRIBUTING document of the label's repository; if that document defines none, the worker stops the same way and names the missing form. The governing label may have a kind other than `inv`; the kind census is not the authority test. A reviewer reads the cited statement and its argument, checks that they support the asserted property, and reports any missing citation or form, a missing CONTRIBUTING route for an `inv` statement, or unsupported strengthening; another kind of cited authority needs no invariant-route entry, and a citation's spelling alone does not supply authority.

**Rule (Letters carry communication; data travels by ref)** · `rule:dispatch:letters-carry-communication`

A letter says what is wanted and why, what was found and decided, and which commits are meant. Data a worker needs, such as a patch, a diff, a file to apply or copy, generated sources, a fixture, a work list to be processed or a log to analyse, is committed and placed in the worker's bare repository for the repository it belongs to, under a ref of its own, and the letter names the ref, its full object identifier, what it holds and what to do with it; the worker checks the identifier before reading. A commit identifier, a ref name, a path, an exact error line or a short quotation needed to understand a sentence remains communication: the test is whether the reader is meant to understand the text or to apply, copy or process it. The rule reaches data in both directions, while a worker's report stays its letter back. A letter is opaque, unversioned text with no object identifier and no integrity check, exposed to what a text transport does to it, and a letter from a worker's own loop steers with a brief's authority, so data inside it sits in the instruction channel; a ref is content-addressed, reviewable and fetched with tools every worker has, and it leaves the worker's repositories as the single place its inputs come from. Private material goes to a private repository's bare and never onto refs of a public repository, whose object store one broad refspec, bundle, mirror or backup carries out whole.

**Rule (Briefs bound shared implementation)** · `rule:dispatch:briefs-bound-shared-implementation`

A brief that asks two things to share an implementation names the exact judgement or component to share and the behavior each must keep separate. Saying only “one implementation” can make a shared walk alter one command's calls, order or stopping behavior and cost a correction round, even when the common judgement was right (`rule:architecture:shared-judgement-keeps-walk`).

**Rule (Confinement governs mutations, not placement)** · `rule:dispatch:confinement-governs-mutations`

A brief's file confinement governs mutations of what exists and never licenses a worker to introduce a mechanism. A new checker, census, tracker, enforcement list, tool, subcommand or data format that the work seems to need is at most a suggestion in the worker's report, with an argument for its placement against the existing owners. A gate establishes that an implementation meets its checked contract, not that the mechanism belongs with that owner.

The loop places the mechanism as a design row, then dispatches a lane whose brief names the owner it extends. The design step belongs to the loop when it cuts the row and writes the brief; it is never delegated to the worker. The placement is part of the brief's design under review (`rule:dispatch:brief-design-review`), and the brief bounds any shared implementation by the judgement to share and the behavior to keep separate (`rule:dispatch:briefs-bound-shared-implementation`).

A worker that finds itself duplicating similar functionality already in the repository, such as a checker, walker, register or parser, treats that as a sign of a brief defect, stops the duplication and reports it: a correct brief names the owner to extend. The report is the worker's route for placement; a separately placed mechanism follows the owning backlog and dispatch route rather than becoming a detached follow-up (`rule:dispatch:no-background-task-chips`).

**Rule (No background-task chips)** · `rule:dispatch:no-background-task-chips`

The orchestrator and workers must not create detached, untracked task chips for follow-up work. A newly discovered item outside the current bite is recorded in the owning project backlog with its evidence, scope, dependency, and disposition, then considered later as a separately declared dispatch. Workers may not spawn sub-workers to pursue it.

An in-scope correction may remain in the current dispatch, but a distinct deliverable, owner, or authority boundary requires a new one. A stray task chip is dismissed only after the orchestrator confirms that its durable backlog record exists.

**Listing (Brief opener)** · `listing:dispatch:brief-opener`

The opener and the standing instructions apply (`rule:dispatch:authorization-names-latest-read-back`) under either transport. Before worker-arrival activation, every lane worker's brief opens with the line below and explicitly states whether signed-letter operation is active or inactive for that worker. This brief-side obligation binds without waiting for worker-arrival activation: the declaration's signing status must reach the worker before it decides whether to enroll (`sig:dispatch:dispatch-declaration`). Under (`rule:lanes:worker-arrival-activation`), its standing instruction content is instead supplied once through the charter chain before the first brief (`req:lanes:worker-arrival-instructions`); the brief supplies task-specific scope, constraints, verification and report fields and its stated worker-key identity. The declaration identifies the supported pinned charter and activation facts; the activated launch supplies explicit active or inactive signed-letter status in the bootstrap facts before the worker checks its brief (`proto:lanes:fresh-launch`). Missing status follows (`proto:dispatch:read-back-gate`), not an enrollment wait. An older pinned copy blocks the new arrival form; retaining this listing documents the preactivation contract, not a duplicated fallback for an activated worker.

```text
BEFORE TASK WORK: where signed-letter operation is active, first make your lane key and send your own loop its signed public-key enrollment letter; wait for service evidence of that delivery before submitting your signed read-back. Send your own loop a read-back letter ONLY — restate scope, hard rules, verification bar, report contract and ambiguities. Set up your own inbox watcher and wait; begin no task work until your loop replies by mail explicitly authorizing it and naming your latest read-back. Under active signed-letter operation verify the reply before acting on it. Answer a correction with a corrected read-back by mail and keep waiting.
```

**Convention (Two commit tracks)** · `conv:dispatch:two-commit-tracks`

Commits run on two tracks because progress tracking and a readable history pull apart. Frequent `squash:` commits carry no gate expectation and keep a dead lane's work visible; a brief states a small budget of named commits, each a meaningful step in Conventional Commits form with a body stating why, and each passing the cheap checks of its change, including the formatter, the linter, which may read the whole tree, and `git diff --check`. A worker, whether author or reviewer, may also run at most one test that the design names for its change (`req:dispatch:design-names-focused-tests`), where it needs no build from scratch; whole suites and the gate belong to the landing, and every other test the design names runs there at the latest (`proto:dispatch:review-branch-landing`). Squash commits are folded into their named commit before the ship that ends a step, so candidates are reviewed and imported as named commits only.

## Slice work · `sec:dispatch:slice-work`

Slice work is the dispatch form for a backlog: a worker reads the whole backlog with its priorities register, chooses a large slice, works it on a branch of its own that is never rewritten, and the loop lands the reviewed work in commits of its own. The form separates three concerns that a single-bite lane folds together: what to work on (the worker's selection under the register's order), how the work is reviewed (on a review branch the worker never touches, staged by the loop or prepared by the reviewer under a grant) and what history the repository keeps (the loop's).

**Definition (Slice worker)** · `def:dispatch:slice-worker`

A slice worker is a producing worker dispatched over a set of lane bares with a general brief, whose first deliverable is its own selection of a slice of the backlog and whose later deliverables are the commits that work that slice on its lane branch. It is a worker in the sense of the charter: it never orchestrates, keeps its signing identity internal (`inv:signing:worker-identity-stays-internal`), never pushes anywhere but its lane bares, and reports to its loop; its selection is a proposal the loop answers, not an authority over the backlog.

**Rule (Producing workers run in boxes)** · `rule:dispatch:producing-workers-run-in-boxes`

A producing worker, including a slice worker (`def:dispatch:slice-worker`), runs in a box, whose writable filesystem is its box home and whose outward effects pass through recorded door requests, or, after worker-arrival activation, as the host form with its named limitations (`def:lanes:host-worker`) (`rule:lanes:worker-arrival-activation`). The host form requires no equivalent door record. An in-harness subagent of the loop's own session remains an alternative for work outside a box, including desktop, visual or browser work; the loop reports that need as a friction finding. Before activation a loop does not launch a separate host worker under this rule. Execution form changes neither the loop's authority nor its obligation to review work.

**Definition (Backlog manager)** · `def:dispatch:backlog-manager`

The backlog manager is the persistent worker whose one subject is a loop's backlog documents: it receives rows and priorities from the loop by letter, classifies, de-duplicates, sequences and sizes them into labelled records, keeps the priorities register current and folds closed records out into the documentation. The loop alone edits its backlog, and it does so through the manager, so that every item carries the manager's classification and the register stays one argument; a slice worker updates an item's status only in the commit that works it.

**Definition (Priorities register)** · `def:dispatch:priorities-register`

The priorities register is the table at the head of a backlog document that orders the open work as an engineering argument: each row names a group of items, their count, the items in order, the dependencies between them and the items larger than one lane, and the reading and the bar a worker needs. Its last column states the fact and extent of each holding, because a register that several workers read at once otherwise sends every general brief to its first row: the whole row, a range of its items or their labels, with the unheld rest stated for a row held in part; a row nobody holds reads none. Two holdings in one row are separate entries told apart by their extents, and the column names no holder (`rule:environment:process-names-stay-in-process-records`): a worker knows its holding from the proposal its loop accepted, and the loop keeps which lane holds what in its process records. The loop reports a holding by its items to the backlog manager (`def:dispatch:backlog-manager`) when it accepts a worker's proposal and its end by the same items when the lane closes, and the manager records both; the commit that meets a held item removes it from the row and from the holding. The form is the same in public and instance repositories, so readers and the manager keep one convention and a register stays valid when its repository's readership changes. The register is the loop's instrument of steering before a selection: a loop that wants rows first puts them first in the register through the manager, never in a worker's brief.

**Rule (Workers clone from bare repositories)** · `rule:dispatch:workers-clone-from-bare-repositories`

The loop supplies lane bares, bare clones of the repositories the task needs, and nothing else of its repositories (`def:oper:worker-tree`), (`def:oper:lane-bare`). The worker makes its own checkouts beside them, works on a branch named for its lane and pushes that branch into the lane bare of the repository it changes. The loop pushes updated base branches into those bares and fetches the lane branch from them, so a hand-over in either direction is a repository operation with a hash, never a copy of a working tree. A superloop keeps its own bares of record and mirror bares on its compute server, from which a worker's node checkout clones and to which it pushes only its lane branch.

**Protocol (Slice dispatch)** · `proto:dispatch:slice-dispatch`

1. The loop prepares the lane bares (`rule:dispatch:workers-clone-from-bare-repositories`) with the base branches at their current tips and, under worker-arrival activation, delivers the general brief by mail before launch (`proto:lanes:fresh-launch`); before activation the brief is the launch input. Its content is: the lane bares, the instruction to read each repository's contributing guide (`req:dispatch:contributing-guide`), and the request to report back with a significant slice of twenty to thirty rows of the worker's own choosing, or the whole backlog where a repository holds fewer, with a budget for that step. The brief names no row, excludes no group and carries no order of its own: the selection is the worker's, under the register's order.
2. After the general brief passes the read-back gate (`proto:dispatch:read-back-gate`), the worker reads the backlog with its register and the documents the register names, selects among the unheld items (`def:dispatch:priorities-register`), then sends its selection by mail and ends its step: for each row its label and repository, the order it would take them in and why, the commits it intends, the files each touches, the tests each adds or changes, its wall estimate per commit, and every contradiction it found between an item and the code or the documents the item points at. The selection is task work, not the initial read-back; the working letter that answers it authorizes the working step.
3. The loop answers by letter on the same thread: it accepts, reorders or drops rows of the proposal with reasons, states the rules of the repositories the worker touches, the compute node and the bar at each commit's tip, and the budget of the first working step. Steering happens here and in the letters that follow, on the worker's own proposal, never before it.
4. Working steps run on the same thread, each with its budget and its report: one section per named commit with the hash, subject, files and line counts, the check table with walls, the wait form of every server round, the items closed and their status lines, deviations or none, and the ready or blocked word. Each named commit is pushed into the lane bare as it completes, so its review can begin while the worker continues.

**Rule (Lane branches merge in, never rewrite)** · `rule:dispatch:lane-branch-merge-in`

A slice worker never rebases, squashes, amends or force-pushes what it has pushed: when the base branch moves, the worker merges the base into its lane branch; a correction after a review is a fixup commit on top of the lane branch. A rewritten branch destroys the anchors of a review in flight and the worker's own evidence of what changed when; merges and fixups keep the whole trail, and a clean history is made once, on the review branch, and landed by the loop (`proto:dispatch:review-branch-landing`). The two-track convention's fold of squash commits before a ship (`conv:dispatch:two-commit-tracks`) is the single-bite lane's form and does not apply to a slice worker, whose brief says so.

**Rule (Review preparation and correction are granted)** · `rule:dispatch:review-preparation-and-correction-are-granted`

A review letter chooses between a reading review, in which the reviewer reads and reports without changing the work, and a preparing review, in which the loop grants specified preparation or correction powers. Silence grants no power to prepare or correct. Neither form is a lesser review, because independent reading can find a defect that both the author’s tests and the gate miss, and a gate never replaces that reading (`rule:conformance:review-beside-gates`).

Beside the source commits and base that every review letter names (`proto:dispatch:review-branch-landing`), a letter may name base movement, separate the loop's decisions from its guesses, state what blocks in this change, and ask for a fresh reading when its diagnosis changes. It may ask the reviewer to search for callers, readers and other affected places independently, especially for a claim that there are no others; to put a one-line verdict first and classify findings as blocking or backlog against the stated bar; to name each recorded invariant, decision or rule touched by the change or by a mend the reviewer folds or proposes; and to judge the review letter as well as the producer's brief, naming any claim of the loop's that exceeds its rule. A pre-existing hazard the change does not worsen can be reported as a backlog line. The loop gains an independently located, intelligible mend to read against recorded statements before it decides. A letter may also ask for a reading of a question about the code or the documents without a branch, answered from the tree with locators and a small true mend; that mend remains a proposal. The standing rule on uncited requirements still governs review (`rule:dispatch:briefs-cite-the-rules-they-state`), and a finding that widens or narrows a loop decision is always a proposal, never a fold.

In a preparing review, the letter may grant the reviewer preparation on its own branch, including bringing the series onto the named or moved base, folding and ordering commits, rewriting messages for their engineering reason, recomputing index rows and placing entries under their proper heading. It may grant corrections of fact and form, and may separately grant a bounded code correction; a grant of preparation or form correction does not imply a code-correction grant. A code correction is permitted only for a defect the reviewer found, only when the whole correction fits in its report, a test fails without it wherever a test can show the defect, and it changes neither a loop decision nor a recorded statement's substance. A larger or uncertain correction returns to the author by letter as an appended fixup (`rule:dispatch:lane-branch-merge-in`). A loop may grant the bounded powers because making a correction the independent reader can state exactly avoids a full author-and-reviewer round merely to transmit it.

Whenever a preparation or correction power is granted and used, the report lists every line the reviewer changed and every line that differs from the author's tip, including differences from preparation over a moved base. Code the reviewer wrote is unbuilt until a gate reads it, and where the tree carries such code that gate reads it as a candidate before the landing, because a landed tip that then goes red leaves unbuilt code in a base that every producer merges into its lane (`rule:dispatch:lane-branch-merge-in`). The prepared, gated and landed trees must be byte-identical; if preparation changes the tree after a gate, the changed tree needs a gate of its own. Where a change mints a label in one repository and cites it from another, the minting repository lands first and the citing repository's import snapshot is re-exported from the landed commit, so the citing tree that is gated and landed is the one prepared after that export. No letter may grant a reviewer authority to sign or land, push to a base branch, edit the producer's branch or checkout, or decide for the loop, and no grant covers a backlog's text, which the loop edits only through its manager (`def:dispatch:backlog-manager`). The loop stages nothing in a clone the reviewer prepares.

**Rule (Reviewer continuity for a lane)** · `rule:dispatch:reviewer-continuity-per-lane`

A producing lane aims to keep one reviewer throughout its correction cycle. The session resumes that reviewer as it resumes the worker by its harness thread (`term:lanes:gated-resume`), and records the reviewer's session identity with the producing lane in its process records (`rule:environment:process-names-stay-in-process-records`). The reviewer who made the findings can check each correction against them without deriving them again. A new producing lane receives its own reviewer assignment so its work is read without another lane's conclusions. An earlier reviewer may serve a new lane when the session judges its context relevant; the review letter names that context and why it helps. A reviewer's rounds for a producing lane are that lane's review-round duties under its chosen observer, whichever lane the reviewer served before (`sec:dispatch:supervision`), (`rule:lanes:log-eater-replacement`). Continuity is a goal, not a refusal: if the assigned reviewer is unavailable, the session appoints a replacement and tells it what the earlier reviewer found.

**Protocol (Review-branch staging and landing)** · `proto:dispatch:review-branch-landing`

1. The review letter selects the reading or preparing form and states every preparation or correction power it grants (`rule:dispatch:review-preparation-and-correction-are-granted`). It names source commits by full hash and the destination base. An omitted grant leaves the reviewer reading and reporting only.
2. For a reading review, the loop fetches the lane branch from the lane bare and stages the commits on its own review branch, bringing that branch onto a moved base and resolving plain conflicts. The reviewer reads and reports findings without changing the branch. If an advanced rebase needs the reviewer's hand, the loop may grant that specific preparation and any correction the rule allows explicitly; the grant makes that work a preparing review under the same bounds. A larger or uncertain correction returns to the author by letter as an appended fixup (`rule:dispatch:lane-branch-merge-in`).
3. For a preparing review, the reviewer fetches and verifies the named commits in an independent clone and prepares them on its own review branch over the named or moved base. It makes only the corrections the letter grants within (`rule:dispatch:review-preparation-and-correction-are-granted`), and reports the source and prepared identities, trees and every change. A larger or uncertain correction returns to the author as an appended fixup, after which preparation and review resume on the updated series. The loop stages nothing in this reviewer’s clone.
4. A gate follows either review and never substitutes for it (`rule:conformance:review-beside-gates`). The loop runs it once on the tree that lands, before pushing that tree to a forge, with scope proportional to the change (`prin:server:proportion-comes-before-capacity`). Before the run the loop declares the checks that the change, or anything depending on it, can affect, and includes a check where that is in doubt; afterwards it reports what ran and what it left out, with the reason (`inv:conformance:evidence-traceability`). The loop ensures that a gate reads the reviewed tree that lands, as a candidate before the landing or as the landed tip, and as a candidate where the tree carries code or a test the reviewer wrote (`rule:dispatch:review-preparation-and-correction-are-granted`); a change after a gate requires a gate of the new tree.
5. The loop re-commits the reviewed series onto the base under its own identity and signature where required, preserving every reviewed tree byte for byte and auditing the complete diff against its starting state (`rule:dispatch:gated-tier-audit`). The base branch receives only the loop's commits; the reviewer neither signs nor lands.
6. The loop pushes the updated base into the producer's lane bare and reports the landed hashes, so the producer's next merge-in finds its work already in the base.

**Requirement (Contributing guide)** · `req:dispatch:contributing-guide`

Every repository of the estate, including a loop's face, carries its own CONTRIBUTING document as the first reading for contributors, workers and reviewers. It is the repository's most important document for work because its filename is already known to all three: without it, the repository leaves its ways of working, its label and citation form and its statements of kind `inv` to be guessed or carried in from elsewhere.

Where the estate writes a public repository’s guide, the guide opens with answers a visitor can use. Where can I report a fault or suggest a change? What should I include? What if posting it could put someone at risk? What happens next? Do you take code, and on what terms? What can I count on if I use another system? The repository’s owner decides the answers, because they are public promises. Until then “not decided yet” is enough, except where posting could put someone at risk: without a private way, ask visitors to keep the details until the guide names one. State which branches receive changes and whether published commits are signed.

For a repository worked in slices, the guide also states the working paradigm (lane bares, own checkouts, the lane branch and its merge-in rule, the review branch and the loop's landing), the repository's rules of text and declaration, the location of its backlog and register, the shape of a slice report and the report contract of a working step. The general brief points at the guide instead of restating the rules, so that every slice worker of every loop reads the same rules from the repository and a brief stays what it is: the lane bares, the guide and the budget.

A repository's CONTRIBUTING document defines its own label and citation form and mints its statements of kind `inv` or links the document and place where each is minted. The entry gives contributors, workers and reviewers one known starting point; an `inv` statement that cannot be reached from it is not written down for them, while cited authority of another kind needs no invariant-route entry (`rule:orch:invariants-precede-assertions`). Other repositories may define another notation. A contributor adding or moving an `inv` statement keeps its route from CONTRIBUTING current in the same change; a route to a proposed statement does not adopt it.

## Supervision · `sec:dispatch:supervision`

**Invariant (Silence settles nothing)** · `inv:dispatch:silence-settles-nothing`

Work whose end nobody has seen may be finished and may still be running, so nobody starts it again before looking at what it has changed and whether it still runs.

**Rule (Inspect before repeating)** · `rule:dispatch:inspect-before-repeating`

A check that only reads has changed nothing: ask whether it still runs, then repeat it. For any other work look for its end marker, log and process, and at every place it writes to, shared ones included. Use a finished result. Wait for live work, or stop it and confirm the stop. A worker that has seen the end or confirmed the stop goes on within its brief; otherwise it reports, and the loop decides.

Where neither the end nor the stop can be established, because the place does not answer or nobody wrote the process down, silence is still not an end. Check shared places that still answer, including the hub. Ask again until the deadline written down at launch has passed, unless the place is known to be gone. Then the loop, never a worker alone, may start another attempt in a place of its own, with its own names, references, files and machines, so that a late finish of the first harms nothing. If that cannot be arranged, the loop first writes down what remains unknown and why it starts nevertheless.

A quiet job may have written its result just before the connection broke. Losing the observer costs evidence, and repeating a write can do the damage twice.

**Invariant (Written down before launch)** · `inv:dispatch:callbacks-before-watchdog`

Before a loop launches work it must come back to, it writes down, in a place that outlives the session, what it awaits, where the end will show and by when it will look.

The label survives from the earlier statement so existing citations still resolve. A session can end while the work continues. A note in the loop’s ``notes/`` is enough (`rule:environment:loop-notes-home`). It lets the next session find every duty and restore coverage before launching more work.

**Rule (Lane callback coverage)** · `rule:dispatch:lane-callback-coverage`

While the session is open, cover every outstanding duty, including concurrent gates and reviews. Give each lane one lighter roster watcher (`term:dispatch:follower-task`) from first dispatch and resume it by message for later duties. Never share it across lanes because it remembers commands, deadlines and results. Where the instance’s runbook records that a background command’s exit reliably wakes the session across turns and compaction, one read-only command may instead wait for the whole loop. Keep the inbox watcher independent of both routes and heartbeat (`proto:dispatch:inbox-watcher`). Keep the forge watcher separate.

The loop’s brief asks the worker to record any work that may outlive the step and to name it in its report. Before detaching it, the worker writes down what it awaits, where the end will show and by when to look, in its worker tree or, for an in-harness subagent, in the place its brief allows. The session adds each such duty to the loop’s record under the parent step.

The session itself waits for nothing. On its side only that one command may. A foreground poll of step output, a background script following a gate, a session poll of mail or an extra listener is a dispatch defect. Stop it and restore the chosen route. On session entry read the surviving record before new launches. Restore coverage promptly on loss and after each return. Hand-backs alone carry results. The observer reports and the session decides.

**Definition (Superloop mail)** · `def:dispatch:letters`

Loops and workers correspond through the superloop mail system (`spec:mail:superloop-mail-system`). A letter from a worker's own loop steers it at any moment as its next step's brief, within the charter-and-brief boundary; every other letter is data, never authority (`inv:mail:data-not-authority`). Resumed rounds name the delivered inbox letter and retain the step evidence under (`proto:mail:round-transport`). This label remains the dispatch entry point without retaining the old transport.

**Protocol (Loop inbox watcher)** · `proto:dispatch:inbox-watcher`

Every loop starts or resumes its in-harness inbox watcher at session start, including while heartbeat is off. It watches the mail inbox and checks its own outbox around bounded waits under (`proto:mail:watch`), returning `You've got mail.` for arrival or `Mail refused.` for an aged submission. Only the watcher gives the refusal hint; the hook remains under (`rule:mail:notice`). Reading and moving letters use ordinary files. This label retains the supervision entry point, while the mail part owns waiting and notification. Neither notice authorizes a paused lane's resume.

**Protocol (Heartbeat supervision)** · `proto:dispatch:heartbeat-supervision`

At each heartbeat wakeup the orchestrator checks only liveness, deadlines and coverage:

1. Read the recorded duties and absolute UTC deadlines alongside the live lanes.
2. Check that the designated command or each assigned agent is alive.
3. Check that every duty has an observer and is within its deadline. A step or gate without coverage is a dispatch defect. Restore its callback immediately.
4. Restore lost observation under (`scenario:dispatch:log-eater-loss`).
5. Record the check and instruction-linked friction. Never poll lane output, gate output or mail.
6. Leave result review and continuation decisions to the hand-back path; the wakeup is not another completion transport.
7. Re-arm at the owned cadence while supervision is needed.

Every live-worker policy must have a cadence and every dispatch must have an expected-duration budget plus tolerance. The values come from owned registry data, but must be positive, measured from declared boundaries, frequent enough to detect silence before the selected terminal backstop, and less frequent in idle supervision than while workers are live. A budget overrun is a recorded finding, not a kill switch: a worker whose evidence continues to grow runs to its declared terminal condition unless a separate safety or runaway backstop fires.

**Requirement (Progress measurement)** · `req:dispatch:progress-measurement`

Every liveness judgment delivered by the observer must record the dispatch identity, harness, evidence source and source identity, current size or monotonic offset, observation time, prior size or offset, prior time, computed change, callback state, completion state, selected cadence and threshold basis, budget state, resulting classification, and action taken. A statement such as “still working” without that comparison is not a measurement.

A missing, replaced, truncated, or regressed source is a distinct evidence failure and must not be reported as ordinary no-growth. The observer reports the evidence for the orchestrator to resolve whether the worker moved, the worktree vanished, or the harness lost continuity. Measurements and their comparison bases remain attached to the dispatch record through terminal review.

**Scenario (Stalled worker)** · `scenario:dispatch:stalled-worker`

A worker is presumed stalled when a valid observation shows no growth against the immediately prior recorded basis, when the observer returns its stalled outcome, or when a completion callback remains silent past its declared evidence-movement rule. The presumption is recorded with the two measurements; it is not inferred from elapsed wall time alone. Source loss or regression is classified separately under the progress requirement (`req:dispatch:progress-measurement`).

Before resuming or replacing the worker, inspect local and detached work (`rule:dispatch:inspect-before-repeating`). Promptly re-verify the declared worktree, base identity, current diff, and durable checkpoints. If an unchanged disposable worktree was reclaimed, the orchestrator recreates it from the declaration's integration base and never substitutes an unrelated checkout. It then resumes the same worker only if identity and instruction continuity remain intact; otherwise it creates a replacement dispatch.

The resume message opens with worktree re-verification and requests small, durable increments. **Commit-before-explore** applies to every cleanup-prone Git worktree: the brief grants commit authority and the worker records an early scoped commit before further exploration so a later cleanup cannot erase all progress. A context whose higher charter forbids commits must not be put on that lifecycle unless the declaration names another durable persistence path before launch. Repeated stalls follow the predeclared terminal policy, and every recovered diff remains subject to normal review.

**Protocol (External interruption resumes one thread)** · `proto:dispatch:external-interruption-resume`

Resume an interrupted step in the same thread while its identity and evidence survive. Name a confirmed external cause such as provider capacity, sleep or shutdown and explain that the work did not cause it. Otherwise state the last confirmed fact and ask for inspection first (`rule:dispatch:inspect-before-repeating`). Request the unfinished work together with the new instructions in one report to keep the evidence together (`def:dispatch:dispatch`).

**Scenario (Lane watcher loss)** · `scenario:dispatch:log-eater-loss`

Recover the recorded duties, deadlines and offsets. Before starting a lost command again, make sure that the old one has ended. Correct a live agent by message. Replace only a dead agent. Stop its surviving tool process first because an abandoned call can wake the old agent beside its replacement. Report the instruction, obstacle and evidence to the orchestration loop so it can correct the instructions.

Reset the capture only where it failed and must be read again. Disclose truncation and replay the retained backlog before claiming continuity. Restore observation without restarting the producer or taking a result twice.

**Protocol (Lane watcher callback)** · `proto:dispatch:log-eater-callback`

For each duty under (`rule:dispatch:lane-callback-coverage`):

1. Before launch write down what is due, where the end will show and the absolute UTC deadline for looking (`inv:dispatch:callbacks-before-watchdog`). Keep the record across sessions with the lane, worker, step or gate and reporting route, and add the run or round directory as soon as the launch names it. For a step, hand the duty to the observer only once the driver has established it, so that the previous step's report is not taken for this one's end.
2. Use bounded capture calls for steps and the declared gate reader for gates. An agent waits in its own foreground. The command returns ready duties together. Report a missed deadline even if work continues.
3. Return the verified report or exit line by callback only, and never infer an end. The duty stays in the record until the session has taken its result, which it does once. An agent hands a result back once; if the session is lost before taking it, the record leads back to it. If the loop uses a shared command, it shows the result again until then. Taking a result accepts nothing and resumes nothing. To defer a live duty, record a future absolute UTC deadline and keep it covered. Rearm the command for remaining duties or message the continuing agent.
4. Recover gaps under (`scenario:dispatch:log-eater-loss`). Leave decisions to the session.

**Rule (Timing-led decisions)** · `rule:dispatch:timing-led-decisions`

Workers measure and report; the orchestrator decides with the numbers. It cites the last measured duration before starting expensive work, defines a budget for every recurring action, and treats an overrun or a missing timing as a finding. Verification is scoped to the content that changed, and full surfaces run at batch or merge boundaries. An instant identifies one point on the UTC timeline; elapsed durations and boot-clock readings do not. Every civil instant is reported as a calendar-valid `YYYY-MM-DDTHH:MM:SS[.fraction]Z`, as a machine epoch field with its unit and origin documented, or, in a sentence, as a time of day ending in `Z` whose date stands beside it or in its heading. Every duration states its unit. Current civil time is read with `date -u +%Y-%m-%dT%H:%M:%SZ`; only explicit UTC instants or declared epochs are parsed. Naive, local, zero-offset (`+00:00`) and nonzero-offset civil timestamps are refused by name rather than assigned a zone. Every lane duty deadline is an absolute UTC instant.

**Rule (Turn end)** · `rule:dispatch:turn-end`

An orchestrator turn ends only when its task is complete or it is blocked on the user. A harness message that there is nothing more to do in the turn ends nothing while work remains in flight.

## Owner interface · `sec:dispatch:owner-interface`

This division fixes how the orchestrator addresses the owner and how owner-facing material is shaped, so that an answer, a command, or a presentation can be judged from what the owner actually sees.

**Rule (The owner's desk receives visible choices)** · `rule:dispatch:owner-desk-boundary`

An operations question reaches the owner's desk only for a matter in (`reg:oper:owner-desk-list`), for the ratification of an invariant under (`rule:oper:owner-and-operations`), or for an act the documents keep as a person's own, such as permanent deletion of data that may be the only copy (`rule:dispatch:host-removal-authority`) or rewriting published history (`rule:dispatch:published-history-rewrite-authority`). Each loop brings its own matters directly, not through another loop; this routing does not bound the matters a loop without the operations profile brings to its owner. An operations loop applies (`rule:oper:owner-and-operations`) to determine which matters are the person's and how invariant ratification is raised. Every owner question states what the person would notice: a name they use, who acts, what they must do, or what is granted. A necessary owner question blocks the asker until answered and is asked only for a problem that blocks everything else; other uncertainty is carried as a stated assumption that work proceeds under and the report raises. A person's attention is the scarcest shared resource, and asking them to manage machinery by hand defeats the service the system provides.

**Protocol (Questions to the owner)** · `proto:dispatch:owner-questions`

A question that needs the owner's answer, and only that, has four parts in this order:

1. **In one breath**: the ask in one sentence.
2. **Analogy**: the same choice in familiar terms.
3. **Desk view**: what each answer changes, concretely.
4. **If it sits**: what happens unanswered, and the default taken.

The form lets the question be answered at a glance or safely left.

**Requirement (Reported commands and owner deletion)** · `req:dispatch:owner-commands`

A command run by the superloop for an operation granted by a loop row is fully qualified and self-verifying: absolute paths, nothing taken from the current directory, variables, or aliases, steps chained on success, and a final check that prints one verification token. Its output is retained in the operation report; a command that cannot be judged from that report is refused. A command prepared for a person's irreversible deletion outside reproducible places has the same form, but its check and apply belong to the person because the data may be the only copy (`rule:dispatch:host-removal-authority`).

A script prepared for a person's permanent deletion outside reproducible places has separate check and apply modes; the person runs the check first, and each precondition is tested in isolation before apply can destroy data. A pipeline under `pipefail` whose producer ends early may fail because the consumer closed the pipe, so that pipeline cannot serve as proof that the precondition failed. Destruction there remains the person's act because the bytes may be the only copy (`rule:dispatch:host-removal-authority`).

**Rule (Removal authority follows the place)** · `rule:dispatch:host-removal-authority`

The superloop may remove for good in the cache directory of the account it runs as and on transient compute servers where it acts as an unprivileged account. There it confirms each named path resolves inside that place, uses no greater privilege than that account has, and reports the removal as a repeatable loop-row operation: those places ordinarily hold what can be made again. Under (`rule:lanes:worker-arrival-activation`), the worker tree beneath the host home's cache is an explicit exception to that reproducibility reason (`def:lanes:host-worker`): its loop may remove it directly even if the only copy of unshipped work is lost, and keeping or shipping that work is the loop's responsibility, not a prerequisite checked before removal. Confinement, reporting and the no-greater-privilege condition still apply; engineering must establish the equivalent acting-account boundary for files belonging to the loop's workers identity, not infer it from cache placement. Everywhere else the loop moves what it removes to a recoverable place, the desktop trash on a host, and reports the recovery route; because that data may be the only copy, permanent deletion there is prepared as a script for a person, with separate check and apply modes and each precondition tested in isolation (`req:dispatch:owner-commands`).

**Rule (Published history is a person's own act)** · `rule:dispatch:published-history-rewrite-authority`

Rewriting published history is a person's own act. Commits that others have fetched cannot be recalled, so no later report can undo their replacement; loops and workers preserve that history and prepare any proposed rewrite for the person.

**Rule (User presentations)** · `rule:dispatch:user-presentations`

A presentation for the user is a standalone HTML file under `~/Downloads`; the orchestrator never publishes one as a harness artifact.

**Requirement (Local files remain readable presentations)** · `req:dispatch:local-file-reading-aid`

A reader who keeps exported pages as files and opens them from disk receives an ordinary reading path. Because a browser gives each local file its own origin, a page whose script reads across frames either provides a path that works for local files or says in words what the script would have shown. The reading aid makes no decision and reveals no value beyond the already exported page, which permits the weaker evidence of that fallback.

**Rule (Transcript extraction)** · `rule:dispatch:transcript-extraction`

Pasted chat is never transcribed by hand: its exact bytes are extracted from the registered session transcript with a small script, because a retyped copy can differ in bytes the reader cannot see.

## Degraded operation · `sec:dispatch:degraded-operation`

Degradation is an explicit recovery state, not an opportunistic model switch. It preserves the failed path's evidence, constrains fallback selection, and keeps probing for a demonstrated return to normal capability.

**Protocol (Degraded-mode entry)** · `proto:dispatch:degraded-mode-entry`

The orchestrator enters degraded mode in this order:

1. Detect a launch, API, capacity, overload, or provider-health failure on a declared normal-tier path and distinguish it from a task-specific worker failure or an invalid brief.
2. Preserve the error class, affected dispatch, provider and harness scope, observation time, last known success, and evidence supporting the impairment judgment.
3. Write the owned degraded-state record before fallback launch, including `degraded since`, `last normal attempt`, reason, affected scope, and the roster edition used for recovery.
4. Choose the disposition. When the impairment is isolated, dispatch the producing work to a healthy other-provider normal tier; otherwise split it into bites that tier carries, defer it, or pause it until the probe protocol clears the impairment. No smaller producing role substitutes for the impaired tier.
5. Create a new explicit dispatch for the chosen path, re-resolving model, reasoning, read-back, scope, callback, budget, verification, and report fields. Never reuse a failed context as an undeclared fallback.
6. Assign the wait until the next probe and its absolute UTC deadline under (`proto:dispatch:log-eater-callback`). Only the session launches the probe on return. Record whether work continued, moved or paused.

Entry is incomplete until both the degradation stamp and a deliberate disposition exist. A fallback launched first and documented afterward is an unrecorded substitution.

**Rule (Within-vendor degradation)** · `rule:dispatch:within-vendor-degradation`

An impaired vendor's degraded roster names no producing tier; observation stays with the watcher role (`term:dispatch:follower-task`). The predicate is roster position rather than model size: a producing role outside the approved normal roster costs more than it saves, because the review bar was never sized for it. Its work is reviewed by a normal-tier dispatch either way, so the reviewer outweighs the producer, and its characteristic failure is plausible work that misses a cross-file fact, which no automated gate tail detects. A normal-roster role carried for mechanical work is inside that bar and is not what this rule excludes.

The orchestrator therefore answers impairment by crossing producing work to a permitted healthy normal tier (`rule:dispatch:cross-vendor-normal`), splitting the work into bites that tier carries, or pausing it until recovery. The watcher role remains within the session harness, with its concrete model version resolved from the roster; impairment does not authorize another watcher model or a watching script of the session’s own.

**Rule (Cross-vendor normal tier)** · `rule:dispatch:cross-vendor-normal`

Crossing is the ordinary answer to isolated impairment. The orchestrator dispatches the producing work to another provider's approved normal tier when evidence isolates the impairment to one provider path and the other path is healthy, authorized, and capable of equivalent review evidence. The new dispatch uses that provider's matching harness and charter and repeats every explicit declaration and gate; no instruction context crosses provider boundaries implicitly.

Using the healthy provider does not clear or conceal the impaired provider's degraded state. Cross-vendor normal operation is forbidden when the failure is systemic, the task depends on a missing provider-specific capability, or the other path cannot satisfy the verification and report contract. Work that cannot cross waits for the impaired path's recovery; it is never re-aimed at a smaller producing role.

**Protocol (Normal-tier probe)** · `proto:dispatch:normal-tier-probe`

Recovery probing proceeds as follows:

1. The observer holds the wait until the next attempt and its absolute UTC deadline at the registry-owned cadence; on its hand-back the session selects each degraded provider path whose next attempt is due. The cadence must be bounded by the recovery objective while avoiding probe load that worsens the impairment.
2. The session, never the observer, launches a bounded, low-risk probe against the exact normal-tier harness path with explicit selection and completion evidence. A production dispatch is not silently repurposed as a probe.
3. Record start and finish times, provider response, event movement, callback, report, expected outcome, and the roster observation used.
4. Clear degraded state only when the probe demonstrates successful launch, execution, evidence flow, and completion on that normal path. Record the recovery time before routing later work back to the primary roster.
5. On failure or indeterminate evidence, retain degraded state, update the `last normal attempt` field and its evidence, and schedule the next attempt without disturbing healthy fallback work.

A response that merely accepts a request, a fallback success, or an unverified production result does not demonstrate normal-tier recovery.

**Scenario (Terminal worker failure)** · `scenario:dispatch:terminal-worker-failure`

Terminal failure is detected only when a condition declared before the attempt is met: an authority or safety boundary forbids continuation; instruction or work-state continuity cannot be restored; every permitted role and provider disposition is unavailable or unsuitable; an owned retry or runaway backstop is exhausted; the task is cancelled by its authority; or the required evidence can no longer be produced. Ordinary provider impairment enters degraded mode, and budget overrun with continuing evidence growth remains a timing finding rather than terminal failure.

On terminal detection, the orchestrator stops new launches and resumes for that dispatch, records the exact condition and time, and preserves the brief, roster observation, errors, transcripts or events, callbacks, heartbeat measurements, worktree identity, complete diff, checkpoints, degraded-state transitions, probes, and reports. It marks the deliverable incomplete unless the completion gate independently passes. Remaining work is returned to the backlog or escalated under its owner; any later attempt is a new dispatch, not an erased retry history.

**Verification (Dispatch record)** · `verif:dispatch:dispatch-record`

Verification reconstructs a dispatch from its evidence rather than trusting its summary:

1. Recompute the task class and role from the manufactured bite and the roster observation, then confirm that model, reasoning depth, read-back policy, budget, cadence, and terminal controls were explicit before launch.
2. Compare the declaration with harness launch evidence and prove that the selected identity, model, effort, working root, charter boundary, and callback agree.
3. Order every restatement, audit, correction, and proceed event; prove that there was no more than one correction and no gated task action before proceed.
4. Compare the starting state, complete diff, lane hand-backs, checkpoints, verification evidence, and report with the declared scope and constraints.
5. Recompute callback handling, progress deltas, wall times, budget findings, stall responses, degraded transitions, fallback selections, and probe outcomes from their underlying records.
6. Reconcile the final callback, process status, terminal report, retained evidence, and claimed dispatch outcome. For gated work, also verify the full-diff review and independent claim recomputation (`rule:dispatch:gated-tier-audit`).

The record passes only when every required field exists, ordering is possible, all measured values have a source and comparison basis, and no declaration, event, diff, report, or status contradicts another. The evidence meaning is the one fixed by (`term:architecture:evidence`); worker confidence cannot fill a missing record.

**Gate (Dispatch completion)** · `gate:dispatch:dispatch-completion`

A producing dispatch is accepted only when its declaration was authorized, its read-back policy was satisfied, the complete scoped deliverable exists, the verification bar passes over that deliverable, every deviation and timing finding is adjudicated, the terminal callback and status agree, and the exact report contract is fulfilled. Gated work additionally requires the diff and claim audit (`rule:dispatch:gated-tier-audit`). Deliverable without report, report without deliverable, partial scope, unauthorized extra work, or a green status over different state blocks completion.

An observer’s report never satisfies a producing dispatch's deliverable or gate. A successful degraded dispatch does not clear degraded mode without the probe protocol (`proto:dispatch:normal-tier-probe`). This is a dispatch-level gate, not the release verdict: accepted work remains subject to reviewed-host integration and the trusted final gate (`inv:architecture:trusted-final-gate`).
