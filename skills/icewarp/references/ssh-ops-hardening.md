# SSH operations and hardening (field experience, 14.3.0.16 on Rocky Linux 9)

Everything here was done on a real server unless marked otherwise.

## First look over SSH (read-only)
```bash
sudo stat -c '%U:%G %n' /opt/icewarp/config/settings.cfg       # owner that must run tool.sh
T="sudo -u icewarp /opt/icewarp/tool.sh"
$T get system c_version
systemctl list-units --no-pager 'icewarp*'
sudo ss -lntup
df -h / /opt; free -m
sudo ls -lt /opt/icewarp/logs | head
```

## Services
- Units: `icewarp-control`, `-smtp`, `-pop3` (also IMAP), `-cal`, `-im`, `-sophos`, optional `-ldap`, `-sophos-as`. Separate units, installed but usually disabled: `xmppbridge`, `yoda`, `yoda-scan`, `mundi` (XMPP and fulltext search).
- `systemctl restart 'icewarp-*'` may print `Job for icewarp-sophos.service canceled`. That is harmless, `icewarp-control` starts it.
- `icewarpd.sh --check smtp` reports one module.
- A restart drops IMAP and webmail sessions, so agree on a time first.

## Ownership
- The daemons run as the user given at install time (default here: `icewarp`), not as root.
- Saving settings as root (tool.sh, PHP API) makes `config/settings.cfg` root-owned and breaks IceWarp. Fix: `chown <owner>:<group>` on the file, using the owner of its neighbours, then restart.

## Firewall (firewalld)
- Public: 25, 465, 587, 110, 995, 143, 993, 80, 443 plus SSH. Close POP3/IMAP plain ports if no client needs them.
- 80 is needed for Let's Encrypt validation.
- 32000/32001 (admin) only from an admin address through a rich rule. The Remote Console also connects through 443, so these ports can usually stay closed.
- Keep 5060/5061 closed unless VoIP is used.
- 8080, 8088 and 8089 are Cyren helpers listening on all addresses when Anti-Spam Live is on: never open them. A Splunk forwarder also wants 8089, so the two collide.

## SELinux
- Enforcing works. Daemons started from `/opt/icewarp` run as `initrc_t`, so SELinux does not confine them strongly; do not count on it as the only barrier.
- Order: permissive, exercise every function (send, receive, webmail, AV), read denials with `ausearch -m avc --input-logs </dev/null`, build a local module only if there are denials, then enforce and test after a reboot.
- After every IceWarp upgrade: `restorecon -R /opt/icewarp`, then repeat the functional test.

## CIS Level 1
- Use `ssg-rl9-ds.xml` on Rocky; with the `rhel9` data stream every rule is `notapplicable`.
- `oscap` was killed for lack of memory on 3.5 GB; give the server 4 GB or more.
- Keep one exception: `has_nonlocal_mta`, because this server is a mail server.
- Exclude IceWarp mail, logs and databases from AIDE, or every run reports thousands of changes.
- Back up `/etc` and take a VM snapshot before applying the fix, and keep an SSH session open while testing the new login.

## Privilege boundary
Treat code execution as the IceWarp user (a mail process, PHP) as a compromise of the whole server: the services share one user, which also has service-control rights through sudo. Patch quickly and restrict admin access.

## Web and webmail
- Open webmail over **https**. Over http, attachments that open in the built-in viewer (PDF) stay blank, because the links are https and the frame policy blocks them.
- PDFs open in the WebClient's own viewer; OnlyOffice is not needed for that.
- Anti-spam works with the built-in SpamAssassin engine without Docker. The Docker parts (document editing and others) are optional.

## Installer
- A minimal Rocky lacks `wget` and `chkconfig`; the installer offers to add `chkconfig`.
- The installer asks about Docker; answer no if the container features are not needed.

## Functional test after any change
Send through 587 with authentication, receive through IMAP and POP3, open webmail and WebAdmin over 443, check that the EICAR test file is refused, then look for new errors in the logs and AVC denials. Use a dedicated test mailbox, never a real user's.
