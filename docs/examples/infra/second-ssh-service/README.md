# Second SSH service example

Reading order and parent: (`guide:examples:infrastructure`).

This Fedora-style example is not an installer. Replace `ADMIN_ACCOUNT`, `ACCOUNT`, `PORT` and `SESSION_ID`; adapt paths and firewall chain. The outside daemon uses neither the ordinary configuration, `$OPTIONS` nor socket. Both services share the default host keys; copy site-specific `HostKey` selections into the outside file and compare effective `hostkey` values.

1. Keep a working administrative login and independent recovery route. Create the `outside-contributors` group, but install no contributor keys yet. `id -nG ADMIN_ACCOUNT` lists primary and further groups; stop if it includes that group. Inspect the ordinary file: its `Include` for the drop-in must stand before the first `Match`. A new global `DenyGroups` adds to existing global denials, but a matching block's own `DenyGroups` replaces them. Include `outside-contributors` in **every** `DenyGroups` inside a `Match` block before proceeding. Check profiles with each relevant address, because one fixed `-C addr=` can miss `Match Address`.

2. Choose a free outside port below 1024; `922` is fictional. Check `ss -ltn`, `semanage port -l` and `sysctl net.ipv4.ip_unprivileged_port_start`. The threshold must exceed the chosen port, and untrusted accounts must lack delegated bind capability. Do not reuse another service's listener or label.

3. Give the chosen port the static SSH label with `sudo semanage port -a -t ssh_port_t -p tcp 922`; check it with `sudo semanage port -l`. If it already has a different label, resolve that selection rather than overwriting it.

4. Copy the persistent firewall source first: `sudo cp -p /etc/sysconfig/nftables.conf /etc/sysconfig/nftables.conf.before-outside`. Edit it to add `tcp dport 922 accept` in `inet host input` before its reject, preserving the ordinary rule. Run `sudo diff -u /etc/sysconfig/nftables.conf.before-outside /etc/sysconfig/nftables.conf` and accept **exactly one added line**, then `sudo nft -c -f /etc/sysconfig/nftables.conf`. Install the live rule in the same position and inspect both with `sudo nft list chain inet host input`. Retain the backup through the restart test.

5. Install `sshd_config_outside` as `/etc/ssh/sshd_config_outside` and `external-sshd.service` as `/etc/systemd/system/external-sshd.service`, root-owned with normal modes and SELinux labels. Run `restorecon` on both, `sudo systemctl daemon-reload` and `sudo sshd -t -f /etc/ssh/sshd_config_outside`. Check `systemctl list-sockets` for a conflicting socket. Do not enable the outside unit yet.

6. Before installing the ordinary drop-in, save the administrator's complete profile privately from `sudo sshd -T -f /etc/ssh/sshd_config -C user=ADMIN_ACCOUNT,host=localhost,addr=192.0.2.1,laddr=192.0.2.2,lport=PORT`. Repeat for each site `Match Address` case.

7. Install `20-outside-contributors.conf` at `/etc/ssh/sshd_config.d/20-outside-contributors.conf` only if that path is absent. Run `sudo sshd -t`, save the same profiles again and use `diff -u`: only the new group denial should differ. Confirm that the administrator is outside the denied group and that each applicable `Match` profile denies it.

8. Rehearse this rollback as a systemd service on a disposable host. Arm it **before reloading** the ordinary daemon, and require `sudo systemctl is-active --quiet outside-deny-rollback.timer` to succeed:

   ```sh
   sudo systemd-run --collect --unit=outside-deny-rollback --on-active=10m /bin/sh -c 'rm -f /etc/ssh/sshd_config.d/20-outside-contributors.conf; /usr/sbin/sshd -t && systemctl reload-or-restart sshd.service'
   ```

9. Keep the old login open. Run `sudo systemctl reload sshd.service` and prove a fresh administrator login. Stop the timer, then check that the drop-in **still exists**. A restart during the ten minutes loses the timer but leaves the file. If rollback's `sshd -t` fails, the file is gone but the running daemon still denies; repair syntax and reload by hand. If the timer fired first, the denial may already be gone: stop, check the ordinary entrance, and restore the denial before provisioning keys.

10. Create each contributor account **in** `outside-contributors`; `id -nG ACCOUNT` must show it as a primary or further group. Only now install that account's keys. Compare complete `sshd -T -f FILE -C user=ACCOUNT,host=localhost,addr=192.0.2.1,laddr=192.0.2.2,lport=PORT` profiles for the administrator, contributor and unrelated account on both entrances and all relevant addresses. Expect the outside listener alone, its group allow rule, separate PID state, no root login, key-only authentication, PAM, crypto policy and SFTP. Compare forwarding, `ForceCommand` and `AuthorizedKeysFile`; carry site selections over by hand.

11. Open with `sudo systemctl start external-sshd.service`. Check its active state and listener, then prove fresh positive and negative logins on both entrances. On failure, `sudo systemctl disable --now external-sshd.service` and check absence. Confirm with `sudo systemctl enable external-sshd.service` only after success. An unconfirmed opening has no timer and stays open until stopped or restarted. Before `systemctl reload external-sshd.service`, run `sudo sshd -t -f /etc/ssh/sshd_config_outside`; restart the outside service after an OpenSSH update or host-key rotation.

12. Close **new admissions** with `sudo systemctl disable --now external-sshd.service`; check disabled, inactive and no listener. `sudo ss -tnp '( sport = :922 )'` shows established outside sessions that `KillMode=process` may retain. Find their IDs with `loginctl list-sessions`, inspect one with `loginctl session-status SESSION_ID`, and end it with `sudo loginctl terminate-session SESSION_ID` if needed. To end an account's access, expire it or remove its keys: **never remove only group membership**, which would open the ordinary entrance. The label and firewall rule stay static. After a restart, check the unit, both listeners, label and persistent firewall rule.

Packaged `sshd` passes this configuration's parse check and reports its intended listener and admission; `systemd-analyze verify` accepts the unit. Scratch logins with PAM off proved the group admission and refusal. PAM, SELinux, systemd execution, firewall persistence and restart remain untested.
