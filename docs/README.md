# Documentation reading order · `guide:docnav:documentation`

Reading order and parent: (`guide:publicorchestration:orchestration`).

## If a step goes quiet · `sec:docnav:remote-node`

|What you see|What to do|
|------------|----------|
|Always first|Do not reboot. Do not repeat the step. Note the time. Check the nearest deadline. Try a fresh login in a second terminal.|
|A fresh login fails|Check your connection to another host. Try the node from an independent network. If your line failed, repair it while watching the deadline. The step may still be running.|
|The node is silent from elsewhere too|Allow the planned silence, including a timed reset and restart. At the call deadline contact rescue. Name the active step and say whether a hard reset is safe. If rescue cannot help, follow the loss plan.|
|You cannot tell which failed|Ask the rescue contact for an independent observation at the call deadline. Do not authorize a reset while its effect is unknown.|
|The node answers|Log in by the verified route. Identify the running system by its root and boot ID. Check the active timers immediately.|
|A fallback reset is armed|Run the prescribed login checks. Disarm before the deadline only if they pass. Otherwise let the planned reset happen.|
|You expected a restart or kernel load|Check for a new boot ID and the intended root. The previous kernel cannot print a completion line after it leaves.|
|You expected a unit to finish|Read the unit by name and its journal from the recorded start. A child process may log under a different invocation ID.|
|The unit is still running|Wait on the same unit only while time permits. Follow the timer instruction before a deadline intervenes.|
|The unit ended|Check this attempt’s completion line and the promised state. A stopped installer can report success on a blank drive.|
|Proof is missing or the wrong system answered|Look up the last proved step and the observed state in the recovery table. If no entry fits, stop and call the named decision maker.|

**Before each step.** Fill in this card in the private runbook. Keep it and the recovery table beside the terminal on a machine that will stay up.

|Fill in before the step|Value|
|-----------------------|-----|
|Step, last proved step, start in UTC, unit if any|___|
|Expected silence, reset time plus boot allowance, call deadline in UTC|___|
|Active timers, deadlines in UTC, safe action before each expires|___|
|What a hard reset does during this step|___|
|Verified login route, expected root and boot identities, proof of success|___|
|Recovery table entry and rescue contact|___|
|Who decides if no entry fits and what to do if the node never returns|___|

For a first installation with nothing to lose, write one recovery entry. [Activate rescue](coreos/operations.md#provider-rescue--seccoreosrescue-operations), then inspect or reinstall (`proto:coreos:rescue`). Set the call deadline from the measured reboot plus a margin (`obs:coreos:reboot-alarm`).

[Set up a first node](root-full-server-setup.md) · [Move an occupied node](moving-an-occupied-node.md) · [Recover access or replace the node](root-full-server-setup.md#recovery--secrootserverrecovery)

## Documentation index · `sec:docnav:index`

|Read in order|Label|
|-------------|-----|
|[Specification assembly manifest](spec/assembly.md)|(`reg:assembly:specification-assembly`)|
|[Assembled specification](spec.md)||
|[Root-full server setup](root-full-server-setup.md)|(`guide:rootserver:root-full-server-setup`)|
|[Moving an occupied node](moving-an-occupied-node.md)|(`guide:nodemove:moving-an-occupied-node`)|
|[The security posture of the root-capable servers](security-posture.md)|(`spec:security:root-server-security-posture`)|
|[Administering a confined SELinux server](confined-admin.md)|(`guide:confinedadmin:confined-selinux-administration`)|
|[Bare-metal Fedora CoreOS server guides](coreos/README.md)|(`guide:coreos:bare-metal-server-guides`)|
|[Operator-visible message channels in the Claude Code harness](harness-user-channels.md)|(`spec:harness:user-channels`)|
|[GPG keys and commit signing](commit-signing.md)|(`spec:signing:gpg-keys-and-commit-signing`)|
|[Build policy for published repositories](build-policy.md)|(`spec:buildpolicy:published-repositories`)|
|[Public decisions](decisions.md)|(`reg:decisions:governing-rulings`)|
|[Backlog of the generic repository](backlog.md)|(`plan:genericbacklog:orchestration-backlog`)|
|[Proposal reading order](proposals/README.md)|(`guide:docnav:proposals`)|
|[Reference archive](reference/README.md)|(`reg:reference:reference-archive`)|
|[Fictional instance repository](examples/README.md)||
