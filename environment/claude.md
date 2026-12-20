# Claude environment · `spec:environment:claude-environment`

Reading order and parent: (`spec:environment:global-project-environment`).

**Preamble (Claude audience)** · `pref:environment:claude-audience`

The global file ``~/.claude/CLAUDE.md`` combines the common environment specification and this specification for Claude top-level sessions and their in-harness subagents. Isolated worker homes receive their brief and charter instead (`pref:environment:audience`). The host's ``~/.claude`` configuration tree is distinct from those worker homes.

**Rule (Claude desktop credentials)** · `rule:environment:claude-credential-custody`

The owner's own Claude desktop application falls within the desktop-application class of (`rule:environment:private-credential-custody`). This grants no exception for a loop's lane-home sign-in.

**Rule (Claude memory setting)** · `rule:environment:claude-memory-setting`

Claude names the loop's memory directory through ``autoMemoryDirectory`` in ``.claude/settings.local.json`` (`rule:environment:loop-memory-home`). The Claude profile (``sec:environment:claude-profile``) supplies the setting's exact form and the session's execution environment.

{{overlay:sec:environment:claude-profile}}
