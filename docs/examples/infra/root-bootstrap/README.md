# Root bootstrap example · `guide:examplebootstrap:root-bootstrap`

Reading order and parent: (`guide:examples:infrastructure`).

This directory supplies documentation only. It contains no executable account provisioner, private registry, keys, policy module, filesystem-admission helper or service installer. The public CoreOS examples illustrate installation inputs and increments; they are not a complete replay kit for every selection in the [root-full setup guide](../../../root-full-server-setup.md).

## Inputs and implementation · `sec:examplebootstrap:inputs-and-implementation`

The implementing administrator supplies a reviewed, idempotent bootstrap from host-held inputs: account and auxiliary-role declarations, public keys, subordinate-id allocations, confined login mappings, sudo transition, persistent labels, storage mounts and quotas, temporary namespaces, resource drop-ins, tools and selected services. Keep credentials and transport coordinates outside the public tree. Retain the source identity and installation evidence with the private registry.

Prepare account temporary storage and unit labels before enabling lingering or accepting sessions. Inspect existing identities and key fingerprints, refuse collisions and unintended loss of admitted keys, and leave already-correct state unchanged. A missing input is a refusal, not permission to copy a live server's configuration into the public example.

## Replay acceptance · `sec:examplebootstrap:replay-acceptance`

Rehearse first boot, interruption and replay on disposable storage, then apply twice and compare the selected state. Prove fresh confined administrative and compute logins, separate auxiliary identities, correct mounts and quota assignments, manager startup, container bounds and the declared memory hierarchy. Test negative access cases and recovery independently. Record every absent optional mechanism and every unperformed failure case. An older platform's provisioning assumptions or a successful manual repair do not demonstrate that the current inputs reproduce the repaired system.

## Network replay · `sec:examplebootstrap:network-replay`

For a selected external SSH listener, supply its reviewed sshd configuration, firewall and SELinux inputs, bounded rollback and full effective-profile comparisons. Replaying these inputs does not create its account or keys. Test fresh positive and negative admissions before declaring success. For selective container device access, supply the type policy, root-owned node, effective ACL mask and replay tests; a global device-access boolean is not a substitute. Routes, listener allocations and secrets remain private selections, not values in this example.
