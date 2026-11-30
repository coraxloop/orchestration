# Mail among compute-node accounts · `spec:nodemail:node-mail-system`

Reading order and parent: (`reg:assembly:specification-assembly`).

This part owns the correspondence contract among registered accounts of one root-full compute node. It serves account holders exchanging information and administrators providing that service. Every label minted here has area `nodemail`. The host's loop and worker mail remains governed by (`spec:mail:superloop-mail-system`); its identities, steering exception and optional framing check do not extend to node mail by analogy.

## Scope and account names · `sec:nodemail:service-scope`

These statements bind a node that provides the node-local mail service. They require no estate to provide one and assert no installed implementation. Adoption defines the contract, not permission to deploy. An implementation lands only through the trusted final gate (`inv:architecture:trusted-final-gate`). The service's access to correspondence grants no general access to a loop's private workspace (`inv:server:per-loop-isolation`). Eligibility for mail registration does not require every system or non-login account to receive a mailbox. Service access, lifecycle representation and recovery mechanisms belong to their design and deployment evidence, not to an inferred extension of the host protocol.

**Definition (Node address)** · `def:nodemail:address`

A registered account's mailbox name and node-local address are that system account's name. Account-name addressing lets correspondents name the account they mean without a second identity namespace. It selects no submission-filename encoding or path and imports no host loop/worker address grammar.

## Service properties · `sec:nodemail:service-properties`

**Invariant (Node-local correspondence)** · `inv:nodemail:node-local`

Mail is submitted, resolved and delivered only between mail-enabled accounts of the same node, using that node's own addresses. No host mailbox or other node is a delivery endpoint; the service provides no host-to-node, node-to-host or cross-node relay and has no obligation to make a future relay possible. Users need local correspondence; adding a remote trust boundary introduces routing, remote identity and availability questions that do not serve that need. This is a separate boundary from host mail (`spec:mail:superloop-mail-system`).

**Invariant (Account-bound provenance)** · `inv:nodemail:account-provenance`

The attributed sender is the account bound to the registered outbox from which the service accepted the exact submitted bytes, never a sender claimed in the body or submission name. A locally inserted inbox entry does not become a service delivery merely by looking like one. Correspondence is useful only if an unrelated sender cannot choose a claimed account through text or local insertion. This attributes an account, not an individual process or person, and does not resist the trusted administrator or a compromised delivery service. Reuse of an account name does not silently give old letters a new author; how reuse is handled is a design question. The host distinguishes registered source from claimed sender too (`def:mail:address`), (`rule:mail:ownership`), without supplying this node's mechanism.

**Invariant (Receipt supplies no authority)** · `inv:nodemail:data-only`

Every node letter is data for every recipient: delivery, a familiar account name and even a valid signature grant no task authority, privileged action, automatic execution or resume. A recipient may read the information and act under authority it already has; that is its own decision, not authority conveyed by the letter. The channel joins accounts with different owners and trust, including contributors outside the estate; treating receipt as authority would make local correspondence an undeclared steering channel. The host's own-loop steering under (`inv:mail:data-not-authority`) does not apply to this node channel.

**Invariant (Private correspondence between accounts)** · `inv:nodemail:private-correspondence`

Letter bytes are accessible to the sender, recipient, trusted delivery service and node administrator, and protected from unrelated accounts in both mailboxes and service-held copies. Homes remain private to other users and no shared user group is introduced for mail. A user must not expose a home or correspondence to peers in order to send mail. The service is trusted because transporting plaintext requires reading and retaining it; the administrator is trusted because it provisions access and can exercise root-equivalent authority. Without peer confidentiality private correspondence becomes a public drop area. This is not encryption against the administrator, proof against account compromise or control of copies a party deliberately shares. Account separation does not by itself establish the service's access under confinement; that access must preserve this boundary.

**Invariant (Opaque bounded letters and visible refusal)** · `inv:nodemail:opaque-delivery`

A letter is an uninterpreted finite byte string, including empty or binary content, preserved byte for byte and limited to the inclusive 1,048,576-byte bound also defined in (`def:mail:maximum-letter-bytes`). Only that size is shared, not the host's framing or other admission rules, and a change to that definition does not change the node bound unless the same change amends this invariant. No subject, header, text encoding or signature is required for node-mail admission. A refused submission remains available to its sender; refusal is not reported as delivery. The reason beside it is best effort. One familiar reading interface carries arbitrary correspondence while bounding each delivery's payload work. When a reason can be written, it helps the sender repair the refusal; a full disk or broken reason location must not prevent the letter's return. Losing byte preservation changes what was said, losing the bound permits unbounded payload work in one letter, and losing the returned letter or reporting refusal as delivery hides failure. The host's optional installation-period OpenPGP framing check is not part of node mail. A per-letter bound is not a bound on total queued mail.

**Invariant (Sent follows delivery)** · `inv:nodemail:sent-follows-delivery`

A letter is moved into its sender's sent folder only at the same time as or after its delivery. This is the only delivery guarantee: everything else about delivery, capacity and fairness is best effort.

## Recipient policy · `sec:nodemail:service-recipient-policy`

**Rule (Recipient policy)** · `rule:nodemail:recipient-policy`

Who may write to whom is one node setting: open among registered accounts, or limited to listed pairs. Open is recommended for local collaboration; receipt grants no authority (`inv:nodemail:data-only`). Any sending error returns the letter to its sender unsent. Syntax is checked strictly. Error messages are ergonomic.
