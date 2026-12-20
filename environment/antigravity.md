# Antigravity environment · `spec:environment:antigravity-environment`

Reading order and parent: (`spec:environment:global-project-environment`).

**Preamble (Antigravity audience)** · `pref:environment:antigravity-audience`

The standalone global file ``~/.gemini/AGENTS.md`` combines the common specification and this specification for top-level sessions using the host account's default ``~/.gemini`` home and their in-harness subagents. Keep no second global rule file beside it. Registered orchestration sessions receive their separate policy through ``SessionStart`` and ``PreInvocation`` hooks. Isolated worker homes receive their brief and charter, not this global file (`pref:environment:audience`).

**Rule (Antigravity desktop credentials)** · `rule:environment:antigravity-credential-custody`

The owner's own Antigravity desktop application and its ``~/.gemini`` tree fall within the desktop-application class of (`rule:environment:private-credential-custody`). This grants no exception for isolated CLI or lane-home sign-ins owned by a loop.

**Listing (Antigravity toolbox invocation)** · `listing:environment:antigravity-toolbox-invocation`

Antigravity runs natively on the host and calls ``toolbox run`` directly, without ``flatpak-spawn --host``. Apply the registered recipe's toolbox and storage parameters under (`alg:environment:host-tools-build-in-the-build-toolbox`); the Flatpak prefix applies only to a caller inside Flatpak.

**Convention (Antigravity local reports)** · `conv:environment:antigravity-local-reports`

Alongside the standalone Downloads delivery of (`conv:environment:default-human-presentation-format`), Antigravity may keep structured local Markdown reports and plans in ``~/.gemini/antigravity/brain/<conversation-id>/`` for its auxiliary pane. Durable records belong in repository Markdown; no externally hosted artifact service is introduced.

**Setting (Antigravity session notes)** · `setup:environment:antigravity-session-notes`

The conversation's ``~/.gemini/antigravity/brain/<conversation-id>/scratch/`` holds small session-local UI notes only, never checkouts, runs, builds or credentials. Ordinary work still follows the common temporary-storage profile, ``setup:environment:temporary-root`` in the instance overlay of (`spec:environment:global-project-environment`).

**Rule (Antigravity chat file links)** · `rule:environment:antigravity-chat-file-links`

Interactive chat replies use the harness's ``file://`` URI scheme for clickable file references. Committed text retains (`rule:environment:home-paths-from-tilde`); the chat presentation does not change portable path spelling.
