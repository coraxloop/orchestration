# Claude environment · `spec:environment:claude-environment`

Reading order and parent: (`spec:environment:global-project-environment`).

**Preamble (Claude audience)** · `pref:environment:claude-audience`

The global file ``~/.claude/CLAUDE.md`` combines the common environment specification and this specification for Claude top-level sessions and their in-harness subagents. Isolated worker homes receive their brief and charter instead (`pref:environment:audience`). The host's ``~/.claude`` configuration tree is distinct from those worker homes.

**Rule (Claude desktop credentials)** · `rule:environment:claude-credential-custody`

The owner's own Claude desktop application and its ``~/.claude`` tree fall within the desktop-application class of (`rule:environment:private-credential-custody`). This grants no exception for a loop's lane-home sign-in.

**Setting (Claude memory)** · `setup:environment:claude-memory`

In the Claude harness a face names its memory directory with the project setting ``autoMemoryDirectory`` in the face's ``.claude/settings.local.json``, set to the absolute path of ``~/.var/loops/<loop>/memory/``, and a Claude lane home's derived settings carry ``autoMemoryEnabled: false``. Resolve the host-home spelling before writing the setting (`rule:environment:home-paths-from-tilde`); the worker's brief and charter remain its task authority (`pref:environment:audience`).

**Listing (Claude toolbox invocation)** · `listing:environment:claude-toolbox-invocation`

Use the registered toolbox recipe under (`alg:environment:host-tools-build-in-the-build-toolbox`). From a Flatpak caller, prefix ``toolbox run`` with ``flatpak-spawn --host``; a native host caller invokes it directly. The overlay supplies toolbox and storage parameters, not another build policy.
