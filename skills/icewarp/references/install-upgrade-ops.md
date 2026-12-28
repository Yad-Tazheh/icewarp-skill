# G — Installation, upgrade, operations (from support KB)

Contents: Supported systems and sizing | Install Linux | Install Windows | Preinstalled VM image (Hyper-V/VMware) | Docker | Service control (Linux) | Upgrade | Downgrade | EPOS vs Deep Castle (what moved) | Backup / restore | Misc operations | SNMP monitoring | Ports (official guide, updated 2026-12-01) | DB engine | Databases | Full-text search (YODA / yoda-scan / Mundi) | Relay server | Admin how-tos | tool.sh / tool.exe (in install dir) | API | High availability / load balancing | Mailing list or group? | Domains | Server migration | Accounts DB migration | GroupWare DB migration | Hybrid with M365 / Google Workspace (mail only) | Licensing | Support | Lifecycle and client-side basics

## Supported systems and sizing
- OS: Windows Server 2019+ (older install guides say 2016+; use the newer figure), RHEL 8/9, Rocky 8/9, CentOS Stream 9. RHEL 9 recommended, RHEL 8 "last supported". CentOS 7 EOL (support requires migration to Rocky); Windows Server 2012 unsupported since 2023-10. Deep Castle EOL: no updates for pre-EPOS from 2027-01-01.
- OutlookSync: after 2025-10-14 only Outlook Classic 2021/2024, Windows only (the architecture article still says Outlook 2019+; the newer EOL article wins).
- Clients: Chrome 80+, Firefox 72+, Edge 88+, Opera 66+, Safari 14+; Desktop Client Win10+/macOS 10.15+, .NET 3.5.1+.

| Users | CPU | RAM |
|---|---|---|
| 1-10 | 2 | 4 GB |
| 11-50 | 4 | 6 GB |
| 51-150 | 4 | 8 GB |
| 151-500 | 4 | 12 GB |
| 500+ | 6 | 16 GB |
| 1000+ | 8 | 20 GB |
| 1500+ | 12 | 24 GB |

- >2000 users: 2+ load-balanced nodes. One appliance can scale to 24 CPU/64 GB for 4000 users with kernel tuning.
[src: https://support.icewarp.com/hc/en-us/articles/16576996201745-Architecture-planning-for-EPOS ; https://support.icewarp.com/hc/en-us/articles/35848468046865-Outlook-2016-and-2019-end-of-life-EOL ; https://support.icewarp.com/hc/en-us/articles/25067320470673-CentOS-7-end-of-life-EOL]

## Install Linux
- Ports (TCP) incoming: 80,443,25,465,587,993,995,1080,5229 (+22 SSH; 32000,32001 only if the extra admin ports are wanted, from admin addresses; optional 5222,5223,5269 XMPP). Outgoing: 25,443,80,9001.
- Verify `sha256sum IceWarpServer-*_RHEL9_x64.tar.gz`, `tar xvf`, `cd`, `sh install.sh` / `./install.sh`. Create non-root `icewarp` user/group first and give it at the prompt. Archive >1 GB.
- Flags: `--skip-api-check` (Dashboard unavailable afterwards), `--skip-ffmpeg-check`. Windows: `install.exe /skipapicheck`.
- API check: installer contacts IceWarp cloud Dashboard, which calls your server back via SmartDiscover settings; fails on firewall/SmartDiscover problems.
- Post-install: `/opt/icewarp/wizard.sh` (domain, accounts, security, mail); migrate SQLite to MariaDB (Percona for large). SQLite: no foreign keys, limited scale.
- Trial: 30 days, up to 100 users.
- Full-text (YODA) settings: `https://<host>/admin/#menu=server_settings&tab_server_settings=fulltext_search`.
- systemd replaced icewarpd in EPOS; `icewarpd.sh` remains as wrapper.
[src: https://support.icewarp.com/hc/en-us/articles/40719167013777-IceWarp-Installation-Guide-for-Red-Hat-9 ; https://support.icewarp.com/hc/en-us/articles/12868451777937-IceWarp-Installation-Guide-for-Linux]

## Install Windows
- Run installer as Administrator; activate with Order ID or trial; default dir `C:\Program Files\IceWarp\`. Migrate to MariaDB afterwards. API check applies.
[src: https://support.icewarp.com/hc/en-us/articles/12795032593681-IceWarp-Installation-Guide-for-Windows]

## Preinstalled VM image (Hyper-V/VMware)
- Give >=4 vCPU; log in root with default password shown on console; run `install-icewarp`: domain (admin = admin@domain), auto admin password saved in `/root/iw_password`, licence key or Enter for trial, Percona local by default (answer n only for remote DB). Then `https://<ip>`.
[src: https://support.icewarp.com/hc/en-us/articles/16578570182801-How-to-install-IceWarp-using-preinstalled-image]

## Docker
- Image `icewarptechnology/icewarp-server:14`, data volume `/opt/icewarp-data`; with `mariadb:10.6`, `redis` and `laforge` containers. Ports: 25,80,110,143,443,465,587,993,995,1080,5060/5061(udp+tcp),5222,5223,5269.
- Env (required): `ICEWARP_ADMIN_USER`, `ICEWARP_ADMIN_PASS`, `ICEWARP_DOMAIN`, `ICEWARP_PUBLIC_HOSTNAME`, `MARIADB_ROOT_PASSWORD`; optional `ICEWARP_IMAGE`, `ICEWARP_LICENSE`, `ICEWARP_GENERATE_LETSENCRYPT`, `ICEWARP_USE_HTTPS`, `LAFORGE_URL`, `MARIADB_HOST`, `MARIADB_ROOT_USER`, `REDIS_HOST`(`tcp://redis:6379`).
- Extra settings: `/opt/icewarp-data/custom_variables/*.conf`, lines `set <section> <variable> <value>` (tool.sh syntax), applied at start.
- Update: `docker compose pull && docker compose up -d`.
[src: https://support.icewarp.com/hc/en-us/articles/12647046914833-How-to-install-and-update-IceWarp-EPOS-in-Docker]

- Compose details: folders `./iwserver-data` (all IceWarp data), `./iwserver-mariadb` (`/var/lib/mysql`), `./iwserver-redis` (redis runs with `--appendonly yes`): back these up. Image tags in `.env`: `ICEWARP_IMAGE` (pin it, e.g. 14.3, or an update can jump a version), `LAFORGE_IMAGE`, `MARIADB_IMAGE`, `REDIS_IMAGE`. `restart: unless-stopped`. Without a key a 30-day trial starts. The article's file lists `ICEWARP_ADMIN_USER` as required but its sample `.env` leaves it out: set it.
[src: https://support.icewarp.com/hc/en-us/articles/12647046914833-How-to-install-and-update-IceWarp-EPOS-in-Docker]

## Service control (Linux)
- `/opt/icewarp/icewarpd.sh --restart control|SMTP|all`, `--stop control`. Remote Console: the KB says it cannot restart modules, the console manual says only the Control module is impossible (it carries the console's own connection). Safe choice on Linux: use the command line; on Windows: System > Services > right-click > Restart Module / Restart All Modules.
- Windows service: `net stop "IceWarpControl" & net start "IceWarpControl"`.
[src: https://support.icewarp.com/hc/en-us/articles/26374280668817-How-to-restart-modules-in-IceWarp]

## Upgrade
- Back up whole server first; go one version at a time. Accounts in filesystem storage are NOT supported on EPOS: migrate accounts to DB first. SQLite -> MariaDB recommended before upgrade. Before EPOS be at Deep Castle 2 build >=13.0.3.10.
- Path (RHEL7): 11.x -> 11.4.6 -> 12.0.0 -> 12.2.0 -> 12.3.0 -> 13.0.0 -> 13.0.3 -> 14.0.0.17 -> 14.1.0 -> (RHEL8/9 only from 14.2) 14.2.0 -> 14.3.0. RHEL8 builds start 12.3.0, RHEL9 at 14.0.0.17. Windows same chain; <11.0 = new install.
- Linux: `unzip`, `./install.sh` (auto-detects old version, confirms prefix/user, API check, stops services, starts upgrade). Windows: run installer as admin; destination path fixed on upgrade.
- CentOS 7 upgrade fails on missing repos: `sed -i 's/#baseurl=http:\/\/mirror/baseurl=http:\/\/vault/g' /etc/yum.repos.d/CentOS-Base.repo` (temporary only).
[src: https://support.icewarp.com/hc/en-us/articles/14132678631185-Upgrade-to-IceWarp-EPOS-from-previous-version-Linux ; https://support.icewarp.com/hc/en-us/articles/12793070493329-Upgrade-to-IceWarp-EPOS-from-previous-version-Windows ; https://support.icewarp.com/hc/en-us/articles/26821942387729-How-to-add-missing-repositories]

### Upgrade steps by system
One row at a time; "-" = no build for that system.

| Your current version | RHEL 7 | RHEL 8 | RHEL 9 |
|---|---|---|---|
| 11.x | 11.4.6 | - | - |
| 11.4.6 | 12.0.0 | - | - |
| 12.0.0 | 12.2.0 | - | - |
| 12.2.0 | 12.3.0 | 12.3.0 | - |
| 12.3.0 | 13.0.0 | 13.0.0 | - |
| 13.0.0 | 13.0.3 | 13.0.3 | - |
| 13.0.3 | 14.0.0.17 | 14.0.0.17 | 14.0.0.17 |
| 14.0.0.17 | 14.1.0 | 14.1.0 | 14.1.0 |
| 14.1.0 | - | 14.2.0 | 14.2.0 |
| 14.2.0 | - | 14.3.0 | 14.3.0 |

- So a server on RHEL 7 stops at 14.1.0: move it to a new RHEL 9 machine with the same IceWarp version first (see "Server migration"), then go on. Destination version = the last build of that line.
- The installer asks in this order: license agreement, upgrade yes/no, install folder and user, API check, start at boot, ffmpeg (video thumbnails), start and upgrade now. Services stop after the API check.
[src: https://support.icewarp.com/hc/en-us/articles/14132678631185-Upgrade-to-IceWarp-EPOS-from-previous-version-Linux]

### 32-bit -> 64-bit (legacy, windows only)
- Set all web script handlers to FastCGI (Web > Default > Scripting). MySQL: 64-bit libmysql.dll in System32 (no 32-bit there), 32-bit one in SysWOW64 (and IceWarp\PHP if WebClient login fails). MSSQL: identical System DSN in both 32/64 odbcad32. Test all DB connections.
[src: https://support.icewarp.com/hc/en-us/articles/360019959358-How-to-upgrade-IceWarp-32-bit-to-64-bit]

### Upgrade checklist (Linux, field practice)
1. Read the release notes and the version path above. Agree on downtime.
2. Back up: `config/`, `mail/`, a dump of every database (find the live engine first, see `databases.md`), and a VM snapshot.
3. Note the state: `tool.sh get system c_version`, `getenforce`, `ss -lntup`, `systemctl list-units 'icewarp*'`, owner of `config/settings.cfg`, local changes to units, sudoers and `php/php.ini` (an upgrade can overwrite them).
4. Upgrade with the installer.
5. SELinux enforcing: `sudo restorecon -R /opt/icewarp`, then `ausearch -m avc -ts recent --input-logs </dev/null`.
6. Compare with step 3, then test: send on 587, receive over IMAP, open webmail and WebAdmin, antivirus test file.
7. If it fails: there is no downgrade, go back to the snapshot.

## Downgrade
- Talk to support first. Upgrade to EPOS changes DB irreversibly; running an older installer over EPOS loses data. Only way back: fresh install of old version + restore full IceWarp dir + all DB dumps (last pre-upgrade backup).
[src: https://support.icewarp.com/hc/en-us/articles/12793261856529-How-to-downgrade-IceWarp-to-its-previous-version]

## EPOS vs Deep Castle (what moved)
- Accounts in Accounts DB (SQLite default), Conferences.xml and teamchatpush.dat into GroupWare DB, plan.dat (was in the mail folder) into the database, tarpit.dat into Antispam DB; new TeamChat tables TeamChatOwnerChannel/Thread/OwnerThread.
- Dirs split: LDAP/PURPLE config in `config/`, calendar binaries in `Groupware`, `Cyren/` (ctasd/ctipd), spam DBs in `spam/`.
- ctasd runs twice (ctasdconf inbound, ctasdoutconf outbound). VoIP (echo, voicemail, IVR) removed. WebClient Indexing Service on by default (log tag `WCIndexingService` in IMAP/SQL logs).
[src: https://support.icewarp.com/hc/en-us/articles/14122661686929-Explore-the-latest-features-in-the-IceWarp-Epos]

### Smaller EPOS changes
- WebClient Indexing Service: takes the data SMTP already parsed, so WebClient knows a new mail before IMAP has given it a UID.
- GroupWare "Getlasterror" is kept per session, no longer one value for the whole server: errors in the log belong to the session they stand in.
- TeamChat room owners (moderators) can make others moderators and can leave the room themselves. The old GroupChatUnread table became TeamChatOwnerChannel: one reason a downgrade fails.
- Presence cache of XMPP, full-text search and the thumbnail generator can run outside the IceWarp machine, so they are no longer tied to the master node.
- SmartAttach and shareable links are one thing now: password, expiry, short URL by default, extra "Document reference" header in the mail.
- Weather comes from OpenWeatherMap through IceWarp's cloud. WebAdmin exports account statistics to CSV. The mobile app is "IceWarp" (replaces the TeamChat app, EPOS only, pairs by QR code).
[src: https://support.icewarp.com/hc/en-us/articles/14122661686929-Explore-the-latest-features-in-the-IceWarp-Epos]

## Backup / restore
- Data: mail/documents = `.imap` files on disk; groupware/antispam/accounts = DB. Combine snapshots + DB dumps + file copy; test restores (single folder/file too). Run a manual backup before every update; watch free space.
- Config dirs: `config/`, `spam/`, `calendar/`, `_webmail/config/` (spam and calendar hold default SQLite DBs). Built-in: File > Backup settings; Tools > System Backup (DB sync to another server). Built-in mail backup makes one huge zip: not recommended.
- DB settings read by tool.sh (names): `c_system_storage_accounts_odbcconnstring`, `c_as_challenge_connectionstring`, `c_gw_connectionstring`, `c_accounts_global_accounts_directorycacheconnectionstring`, `c_activesync_dbconnection`, `c_activesync_dbuser`, `c_activesync_dbpass`, `C_System_Storage_Dir_MailPath`; WebClient DB in `config/_webmail/server.xml` (`dbconn`,`dbuser`,`dbpass`). Dump each with `mysqldump --single-transaction`.
- Exports: `tool.sh export account "*@*" u_backup > acc.csv`; `tool.sh export domain "*" d_backup > dom.csv`.
- The article's sample bash script reads `/etc/icewarp/icewarp.conf` (`IWS_INSTALL_DIR`); it has bugs (dbpass regex quoted, `config/_webmail/server.xml` cat-pipe): review before use.
- Restore mail: copy `.imap` files back (e.g. `rsync -av --include="*/" --include="*.imap" --exclude="*" <snap>/ <maildir>/`), `chown -R icewarp:icewarp`, `/opt/icewarp/tool.sh set account "user@example.com" u_directorycache_refreshnow 1`; if not enough reset WebClient cache `https://<domain>/wccm/main.php` (or `/webmail/wccm/main.php`), then restart IMAP and repeat. Find a lost mail: `grep -Rl "text" <snap>/<maildir>`.
[src: https://support.icewarp.com/hc/en-us/articles/16578110038161-IceWarp-Basic-Backup-Configuration]

### What a full backup set holds
| Part | How |
|---|---|
| 7 databases (accounts, groupware, antispam, asreports, webclient, dircache, eas) | `mysqldump --single-transaction` each. dircache, webclient, eas can be rebuilt; the first four cannot |
| settings | `config/` and `calendar/` as archive, plus the two CSV exports (`u_backup`, `d_backup`) |
| mail, archive | snapshot or file copy, not the built-in zip |

- Traps in the sample scripts: the Linux one writes into a `backup` folder next to the mail folder, on the same disk, so copy it off the server; it logs "Finished DB backup" while the dumps still run and then waits only for the last one, so check that each file is complete; it uses one password for five databases; it installs packages by itself. It keeps 3 days. The RHEL 9 MariaDB sample dumps only 4 databases. asreports is in neither Linux script. All of them put the password on the command line: use a `--defaults-extra-file` readable by root only.
- Windows sample (`.bat`): loops over the folders of the MariaDB data directory, `mysqldump.exe` + `7z.exe`, `tool.exe export`, and meant to remove old ones with `ROBOCOPY /mov /minage:3`, but that line has no `/S` or `/E` while the backups sit in dated subfolders: expect them to stay and fill the disk. The date parsing depends on the Windows language.
- One lost mail: find it in the snapshot (`grep -Rl`), copy the `.imap` file back, `chown`, refresh the directory cache of that account; still missing: restart IMAP, refresh again, then the WebClient cache.
- Know the RPO (one backup a day = up to 24 h lost) and RTO (how long a restore takes), and monitor that the backup ran and that space is left.
[src: https://support.icewarp.com/hc/en-us/articles/16578110038161-IceWarp-Basic-Backup-Configuration , https://support.icewarp.com/hc/en-us/articles/40718557294097]

## Misc operations
- Remote console download: https://www.icewarp.com/downloads/download/?tab=admin ; cloud blocks it by default (ask support). [src: https://support.icewarp.com/hc/en-us/articles/24696897502993]
- WebDocuments microservice needs: 443 open, `*icewarp.com` allowed (exact URL: GroupWare > WebClient > WebDocuments), valid SSL cert, SmartDiscover hostname resolvable in public DNS (System > Services > Smart Discover), Chrome. [src: https://support.icewarp.com/hc/en-us/articles/24039349265681-How-to-set-up-WebDocuments-as-microservice]
- Enable groupware modules: reactivate license (Help > License > Activate, Order ID; Linux: WebAdmin or wizard.sh), System > Services > Start (red = stopped), open ports (service properties). TeamChat: MySQL/MSSQL/Oracle recommended (migrate GroupWare DB from SQLite), needs group with public folder + "Create TeamChat". [src: https://support.icewarp.com/hc/en-us/articles/360006805277-How-to-enable-Groupware-on-IceWarp]

## SNMP monitoring
- System > Services > General: SNMP port (example 1161). MIB file `<install>/doc/snmp-mib.txt`. Example `snmpwalk -v 1 -c private <host> 1.3.6.1.4.1.23736.1.2.1.1.2.2` (service status).
- Root `1.3.6.1.4.1.23736.1.2.1.<PROD>.1.<SysID>` (PROD 1=server). Service `...1.2.1.1.2.<SvcID>.<SVC>`; SVC 1 SMTP,2 POP3,3 IMAP,4 IM,5 GW,6 FTP,7 Control; SvcID 2 running, 3 uptime, 12 server connections, 16-26 SMTP counters (in/out/failed/virus/CF/DNSBL/tarpit/spam).
[src: https://support.icewarp.com/hc/en-us/articles/115001343547-How-to-use-SNMP-in-Icewarp]

### SNMP numbers in full
System node `1.3.6.1.4.1.23736.1.2.1.1.1.<SysID>`; service node `1.3.6.1.4.1.23736.1.2.1.1.2.<SvcID>.<SVC>`.

| SysID | | SvcID | | SvcID | |
|---|---|---|---|---|---|
| 1 | sysDesc | 1 | svcName | 14 | svcPageFileUsage |
| 2 | sysObjectId | 2 | svcRunning | 15 | svcWorkingSetSize |
| 3 | sysUpTime | 3 | svcUpTime | 16 | svcSMTPMessageOut |
| 4 | sysContact | 4 / 5 | svcServerOutData / svcServerInData | 17 | svcSMTPMessageIn |
| 5 | sysName | 6 / 7 | svcClientOutData / svcClientInData | 18 | svcSMTPMessageFailed |
| 6 | sysLocation | 8 / 9 | svcServer / svcServerPeak | 19 | svcSMTPFailedTooData |
| 7 | sysServices | 10 / 11 | svcClient / svcClientPeak | 20 / 21 | svcSMTPFailedVirus / svcSMTPFailedCF |
| 8 | sysVersion | 12 | svcServerConns | 22 / 23 | svcSMTPFailedStaticFilter / svcSMTPFailedBWFilter |
| | | 13 | svcPeakWorkingSetSize | 24 / 25 / 26 | svcSMTPFailedDNSBL / svcSMTPFailedTarpit / svcSMTPFailedSpam |

- Useful alarms: SvcID 2 = 0 for SMTP, IMAP or Control; fast growth of 18, 24 or 26; 9 close to the connection limit.
- `-c private` in the article is the default community name and SNMP v1 has no encryption: allow port 1161 only from the monitoring server.
[src: https://support.icewarp.com/hc/en-us/articles/115001343547-How-to-use-SNMP-in-Icewarp]

## Ports (official guide, updated 2026-12-01)
| Use | Port/proto | Direction |
|---|---|---|
| HTTP (Let's Encrypt, redirect) | 80/tcp | in |
| HTTPS WebClient/WebAdmin | 443/tcp | in |
| Control HTTP/HTTPS (admin console, optional) | 32000/32001 tcp | in |
| SMTP / SMTPS / submission | 25 / 465 / 587 tcp | in |
| IMAP / IMAPS; POP3 / POP3S | 143 / 993; 110 / 995 tcp | in |
| XMPP client/TLS/S2S | 5222 / 5223 / 5269 tcp (client 5222/5223 "available up to 14.2") | in |
| SOCKS (IM files) | 1080/tcp | in |
| GroupWare API (OutlookSync, IWDC, eM) | 5229/tcp | in |
| SIP / SIP TLS / RTP | 5060 tcp+udp / 5061 tcp / 10000-10255 udp | in |
| Minger | 4069/udp, 4070/tcp | in, optional |
| Zabbix agent / SSH | 10050 / 22 tcp | trusted only |
| Outbound SMTP | 25 | out |
| Antispam Live / IP reputation | 80 to resolver%N.icew.ctmail.com, iprep%N.icew.ctmail.com (N 1-5) | out |
| Antivirus update | 443 sophos.icewarp.com (client cert; proxy configurable) | out |
| Antispam update | 443 www/dl.icewarp.com | out |
| License check | 80, 443 licenseprocessor.icewarp.com | out |
| Smartlinks | 9001 icw.li | out |
| Sophos anti-spam live | 443 4.sophosxl.net/lookup | out |
| Conferences setup | 443 jwt.{ttc.cz,bom.in,wdc.us,tas.uz}.icewarp.com, jwt-global.icewarp.com | out |
| Dashboard (client PC) | 80/443 login.icewarp.com, webui.icewarp.com, api.icewarp.com | client out |
| Videoconference client | 10000/udp | client out |
| Cluster cache invalidation (between nodes) | UDP 25,110,80,5222,5229,32002 | inter-node |
- OS updates: dnf mirrors 443/80 (Rocky: mirrors.rockylinux.org, dl.rockylinux.org; EPEL: mirrors.fedoraproject.org; RHEL: cdn.redhat.com). Let's Encrypt also needs 443 out. AV, AS and license checks can use the HTTP proxy.
- 25 = STARTTLS or plain; 465, 993, 995, 5223 = TLS from the start; 587, 143, 110, 5222 = STARTTLS.
[src: https://support.icewarp.com/hc/en-us/articles/6808711405585-Network-ports-guide-in-IceWarp]

### Ports by their official name
For filling in a firewall request. "Any" = the whole Internet.

**Incoming - from the Internet to IceWarp server(s)**

| Item | Port | From | Needed when |
|---|---|---|---|
| Web | 80, 443 tcp | any | always (80: certificate check and redirect) |
| IceWarp admin console / control http | 32000 tcp | admin addresses only | rarely, second door beside 80 |
| IceWarp admin console / control https | 32001 tcp | admin addresses only | rarely, second door beside 443 |
| SMTP | 25 tcp | any | receiving mail |
| SMTP (SSL/TLS) | 465 tcp | any | mail programs |
| SMTP (STARTTLS) | 587 tcp | any | mail programs |
| IMAP (SSL/TLS) | 993 tcp | any | mail programs |
| POP3 (SSL/TLS) | 995 tcp | any | only if POP3 is used |
| IMAP (unencrypted not recommended) | 143 tcp | any | leave closed if 993 works for everyone |
| POP3 (unencrypted not recommended) | 110 tcp | any | leave closed |
| XMPP (unencrypted) | 5222 tcp | chat programs | other chat programs, listed up to 14.2 |
| XMPP (encrypted) | 5223 tcp | chat programs | same |
| XMPP (server-to-server connection) | 5269 tcp | the other chat server | chat with other servers |

**Outgoing - from IceWarp server(s) to the Internet**

| Item | Port | To | If blocked |
|---|---|---|---|
| Webdocs | 443 | address shown in GroupWare > WebClient > WebDocuments | documents do not open for editing |
| Videoconferences | 443 | `jwt-global.icewarp.com` or the regional `jwt.*` name; an older article says `jwt.conference.icewarp.com` | black conference window |
| Certificates and their automated provisioning | 443 | the certificate authority, e.g. Let's Encrypt | no renewal |
| OS package updates (dnf) | 443, some mirrors 80 | mirrors or your own proxy | no system patches |
| Antispam Live!, IP reputation | 80 | `resolverN` and `iprepN` at `icew.ctmail.com` (N = 1 to 5) | `ctasd` / `ctipd` cannot connect, more spam |
| Smartlink tracking | 9001 | `icw.li` | short links and link statistics fail |

**Outgoing - from clients** (the user's own network, often forgotten in offices)

| Item | Port | To |
|---|---|---|
| Dashboard microservice, Notes microservice | 443 (80 if deep inspection breaks 443) | `login.icewarp.com`, `webui.icewarp.com`, `api.icewarp.com` |
| Videoconference webclient | 10000 udp | any; bridge addresses change, support gives the list. Optional but calls are poor without it |

- `api.icewarp.com` answers from five regions (Czechia, USA, India, Singapore, South Africa). The guide lists their IPs; allow by name, or take the current IPs from the article, because they can change.
- The guide's Dashboard rows under "incoming" really mean the user's browser going out to IceWarp's cloud. In the other direction the cloud API also calls your server on 443.
[src: https://support.icewarp.com/hc/en-us/articles/6808711405585-Network-ports-guide-in-IceWarp , https://support.icewarp.com/hc/en-us/articles/6808467126289]

## DB engine
- EPOS needs foreign keys: MySQL/MariaDB engine must be InnoDB (MyISAM breaks table creation). Check `show create table <t>`; migrate with built-in DB migration tool. [src: https://support.icewarp.com/hc/en-us/articles/19130085128337]

## Databases
- Roles: accounts, groupware, webclient (cache), dircache (directory cache), eas (ActiveSync), antispam, asreports. SQLite default; MariaDB recommended, Percona for large. MySQL/MariaDB must be InnoDB, utf8mb4.
- IceWarp does not support SSL to MariaDB per setup guides: `ssl=0` / `skip_ssl` under `[mysqld]` (newer MariaDB enables SSL by default). Another KB asks for TLS to a remote MySQL unless it is on the same host, a private VLAN or a tunnel: with MariaDB use the VLAN or tunnel (https://support.icewarp.com/hc/en-us/articles/36791404145169).
- Where to set (RC): System > Storage > Databases / Accounts > DB Settings; also System > Advanced > Directory Cache; Groupware > General; Groupware > WebClient; Groupware > ActiveSync; Anti-Spam > General; Anti-Spam > Action > Reports. Flow: Test Connection > Create Tables > Migrate (accounts: answer Yes to migrate, switch storage mode to Database).
- MariaDB sizing (dedicated DB): <=1000 users 4-6 CPU/16-24 GB/SSD 120+ GB; 1000-5000 8-12/32-48 GB/250+ GB NVMe; >5000 16+/64-128 GB/500+ GB RAID10, clustered. innodb_buffer_pool_size 70-80% RAM.
- RHEL9 guide: `dnf install mariadb-server`, `mysql_secure_installation`, `/etc/my.cnf.d/mariadb-server.cnf` (utf8mb4_unicode_ci, innodb_flush_log_at_trx_commit=2, max_connections=200, max_allowed_packet=256M). After switch: `systemctl restart icewarp`, log `/opt/icewarp/logs/server.log`; stop watchdogs if migration fails. Older Linux/Windows example my.cnf: flush_log=0, max_connections=600, max_allowed_packet=512M, `lower_case_table_names=1`, `default_storage_engine=innodb`. Windows: MariaDB 11.4 LTS, `my.ini`, attached client DLLs.
- Remote DB firewall: 3306/tcp only from IceWarp IP.
- MySQL 8: set `lower_case_tables_names=1` (article spelling; MySQL's option is `lower_case_table_names`) before first start, `default_authentication_plugin=mysql_native_password`, `tls_version=''` if connection fails; RC File > API Console `mysqldefaultcharset` = utf8mb4. Windows: Legacy Authentication; 64-bit libmysql.dll in System32, 32-bit in SysWOW64 (else "MySQL client library not found").
[src: https://support.icewarp.com/hc/en-us/articles/40718557294097 , https://support.icewarp.com/hc/en-us/articles/360018895417 , https://support.icewarp.com/hc/en-us/articles/360016806578 , https://support.icewarp.com/hc/en-us/articles/12101188608529 , https://support.icewarp.com/hc/en-us/articles/12955995409041]
- Change to case-insensitive: disable watchdogs (`/opt/icewarp/tool.sh set system C_System_Tools_WatchDog_SMTP 0`, `..._WatchDog_POP3`, `..._WatchDog_IM`, `..._Watchdog_GW`, `..._Watchdog_Control`), stop IW, `mysqldump --skip-set-charset --default-character-set=utf8mb4 --single-transaction`, add `lower_case_table_names = 1`, import into NEW utf8mb4 DBs, start, test every DB connection. [src: https://support.icewarp.com/hc/en-us/articles/360014065658]

### MariaDB from zero, in order
1. `dnf install mariadb-server`, `systemctl enable --now mariadb`, `mysql_secure_installation` (`/usr/bin/mysql_secure_installation`).
2. Settings in `/etc/my.cnf.d/mariadb-server.cnf` (older guide: `/etc/my.cnf`) under `[mysqld]`. Defaults to know: data `/var/lib/mysql`, socket `/var/lib/mysql/mysql.sock`, log `/var/log/mariadb/mariadb.log`, pid `/run/mariadb/mariadb.pid`.
3. Per database: `CREATE DATABASE accounts DEFAULT CHARSET utf8mb4 COLLATE utf8mb4_unicode_ci;` The same for groupware, webclient, dircache, eas, antispam, asreports (the older guide has no asreports and uses the prefix `iw_`).
4. `CREATE USER 'icewarp'@'<IceWarp IP or localhost>' IDENTIFIED BY '...';` then `GRANT ALL PRIVILEGES ON <db>.* TO ...` for each one, `FLUSH PRIVILEGES;`
5. Separate DB server: allow 3306 only from the IceWarp IP: `firewall-cmd --permanent --add-rich-rule='rule family="ipv4" source address="<IP>" port protocol="tcp" port="3306" accept'`, then `--reload`. Do not use the open `--add-port=3306/tcp` line the guide shows first.
6. Test the login as `icewarp`, then Test Connection > Create Tables > Migrate in the console.

| Tuning | RHEL 9 guide | older guide (500 users) |
|---|---|---|
| innodb_buffer_pool_size | 4G (70-80% of RAM on a DB-only server) | 6G (up to 85%) |
| innodb_log_file_size / innodb_log_buffer_size | 512M / 128M | same |
| innodb_read_io_threads, innodb_write_io_threads | number of CPU cores | same |
| innodb_buffer_pool_instances | pool size in GB | same |
| innodb_flush_method, innodb_file_per_table | O_DIRECT, 1 | same |
| query_cache_size | 64M | 64M |
| open-files-limit, wait_timeout, table_open_cache | not set | 331072, 93600, 512 |

- DANGER: both guides delete `ibdata1`, `ib_logfile0`, `ib_logfile1`, `ib_buffer_pool` in `/var/lib/mysql` after changing settings. That is for an empty, brand-new server only; on a server with data it destroys the databases.
- `innodb_flush_log_at_trx_commit` 0 or 2 is faster but can lose about the last second of data on a crash; 1 is the safe value.
- Minimum for up to 1000 users: 2 cores, 8 GB, 60 GB; 1000-5000: 4 cores, 16-32 GB, 100 GB SSD; above 5000: 8 cores, 32 GB, 200 GB SSD. On one machine with IceWarp add IceWarp's own need (4 cores, 8 GB).
- Look at load: `SHOW ENGINE INNODB STATUS\G`, MySQLTuner after some days of use.
- MySQL 8 on CentOS Stream 8: package `mysql-community-server`, log `/var/log/mysqld.log`.
[src: https://support.icewarp.com/hc/en-us/articles/40718557294097 , https://support.icewarp.com/hc/en-us/articles/360018895417 , https://support.icewarp.com/hc/en-us/articles/12101188608529]

## Full-text search (YODA / yoda-scan / Mundi)
- IceWarp: System > Storage > Fulltext Search; remote mode: "Connect to remote Database service" and "...Document conversion service" URLs (scanner stays local). Index by Directory Cache refresh (System > Advanced > Directory cache > Refresh now). Status: `tool.sh get system C_System_Services_Fulltext_Scanner_Status`.
- Ports: yoda 25793, mundi 25797 (`curl http://127.0.0.1:25793/version`).
- Standalone: VM image (>=4 vCPU, since 12.3) or rpm from `https://rpm.icewarp.com/icewarp.repo`: `yum install yoda mundi yoda-scan`; update `yum update yoda|mundi` (brief outage). Configs `/etc/yoda/config/yoda.xml`, `/etc/mundi/config/mundi.xml`, `/etc/yoda-scan/config/yoda-scan.xml` (`<fulltext_api>`, default `http://yoda:25793`; `<document_api>`, default `http://mundi:25797` - set empty if no Mundi, else yoda-scan hangs); `docker restart <name>`. Custom paths via `/etc/yoda*/docker.args` (copy from `docker.args.default`), then `yum reinstall`; index default `/mnt/data/yoda/index`.
- yoda-scan needs read access to mail+archive at `/mnt/data/{mail,archive}` (container `/var/data/server_storage`); different path on IW host: map/rewrite in yoda-scan.xml (source = IW path, dest `/var/data/server_storage`).
- Tuning (local: files in `yoda` folder of IceWarp dir; 0 = unlimited): yoda.xml `max_cpus` 4; yoda-scan.xml `max_cpus` 4, `max_jobs` 4, `max_indexed_items_per_sec` 0, `listed_files_batch_size` 25; mundi.xml `max_cpus` 4, `max_jobs` 4, `max_ooconverters` 2, `max_ocrs` 4.
[src: https://support.icewarp.com/hc/en-us/articles/15027592395665 , https://support.icewarp.com/hc/en-us/articles/13550552703633 , https://support.icewarp.com/hc/en-us/articles/12063916325521 , https://support.icewarp.com/hc/en-us/articles/11773967861905]

### Full-text server: updates and paths
- Old CentOS 7 image: `yum-config-manager --add-repo https://rpm.icewarp.com/icewarp.repo`, `yum install yoda`, `yum install mundi` (about 500 MB), accept the GPG key; check with `docker ps` and the two `/version` addresses; remove the old Mundi image once (`docker rmi gitlab.icewarp.com:4567/go/mundi:2.21.0`). Later: only `yum update yoda` and `yum update mundi`.
- Own index path: copy `/etc/yoda/docker.args.default` to `/etc/yoda/docker.args`, change the bind mount of the container's index folder, `yum reinstall yoda`, check with `docker inspect yoda`. CONFLICT: the article calls that folder `/var/data/_yodaidx` in one step and `/var/data/_yodaindex` in the next: take the name from `docker.args.default`.
- yoda-scan sees three file systems: IceWarp's own path (sent through the API), the path on the full-text machine (mounted by NFS or Samba, read-only is enough), and the container path `/var/data/server_storage/mail` and `/var/data/server_storage/archive`.
  - IceWarp path differs from `/mnt/data`: mount the storage at `/mnt/data`, set `source` of map/rewrite in `/etc/yoda-scan/config/yoda-scan.xml` to IceWarp's path, leave `dest`.
  - Mount point differs: copy `/etc/yoda-scan/docker.args.default` to `/etc/yoda-scan/docker.args`, change `--volume`.
  - Then `yum reinstall yoda-scan`, read its log.
- Search finds nothing on a separate server: first suspect these paths, then `<document_api>` pointing at a Mundi that is not there.
[src: https://support.icewarp.com/hc/en-us/articles/13550552703633 , https://support.icewarp.com/hc/en-us/articles/15027592395665]

## Relay server
- Mail > General > Use relay server: `user:pwd@relay.example.net[:port]` (default 25; example uses :465); primary (all mail) or fallback ("Deliver messages via relay server when direct delivery fails"). [src: https://support.icewarp.com/hc/en-us/articles/37240932753297]

## Admin how-tos
- Shared mailbox = WebAdmin > Users & Domains > domain > + New Group; Info > Group Sharing: "Create a public folder"; Info > Group Email Delivery: "Deliver mail to shared folder" (leave "Only members can post" off for external senders); Members (local users only; external -> mailing list); Permissions > Show all folders > root folder > give the group "All" (Full also manages permissions). Sent folder: add in WebClient, Domain Options > Mail > Groups > Sent Folder. Each user adds+confirms the alias (Options > Mail > Aliases); Desktop Client needs a local outgoing rule. [src: https://support.icewarp.com/hc/en-us/articles/49754712755345]
- Rename user: add alias; rename domain: domain alias (or WebAdmin rename; API `c_domain_cannot_be_renamed` = false); back up DBs + config/mail/archive first. [src: https://support.icewarp.com/hc/en-us/articles/36791325677457]
- Quota warning: Domains & Accounts > Global Settings > Domains > "Warn users when account size exceeds quota". [src: https://support.icewarp.com/hc/en-us/articles/39146648202897]
- SmartAttach: WebClient admin > Mail > Mail Compose "Use standard attachment" (Yes = SmartAttach off by default); General > Restrictions "Disable SmartAttach switch in Mail Compose"; size trigger: Server Administration > Mail > Rules > Content Filters: message size > X MB -> Perform SmartAttach (needs storage account). [src: https://support.icewarp.com/hc/en-us/articles/39321494403857]
- Signature image: use public link (IceWarp Files / group docs), not paste. [src: https://support.icewarp.com/hc/en-us/articles/39322603170961]
- Cloud backup: 30-day history, restore via support; cancel: Settings > Subscription (instance deleted 14 days after). [src: https://support.icewarp.com/hc/en-us/articles/25515538446097 , https://support.icewarp.com/hc/en-us/articles/48221527628817]
- Read receipts: WebClient asks user before sending MDN; Outlook Sync uses IceWarp handler. [src: https://support.icewarp.com/hc/en-us/articles/46883763576465]
- ChatGPT: per user, WebClient > Marketplace > Integrations > ChatGPT > Enable, paste an OpenAI API key, accept the data agreement. The article asks for a paid ChatGPT account, but use is billed on the API account, separately from any subscription. Then icon at the top right: free chat; on a received mail: Suggest reply, Make a quick overview, Translate, Read aloud; on selected text in a new mail: overview, Translate, Fix grammar, Change tone, Improve styling, Make bullet points, Make it shorter, Make it longer; in TeamChat: Suggest reply, overview. Off, or change the key: Marketplace > Integrations > ChatGPT Settings > Deactivate. The text of the mail goes to OpenAI: decide first whether your rules allow it. [src: https://support.icewarp.com/hc/en-us/articles/50129099160849]

## tool.sh / tool.exe (in install dir)
- Commands: `create|delete|modify(set)|display|export <account|domain|system> ...`, `import`, `file userstatistics <yyyy/mm/dd> <yyyy/mm/dd> <filter> <out>`, `batch <file>` (no "tool" prefix per line), `check account *@* passpolicy`, `search`, `tutorial`. Property names: `<install>/API/Delphi/APIconst.pas`. No multi-line values. Big batches may restart services: run at low load.
- Examples: `create account a@example.com u_name "A" u_password "..." u_accounttype 2`; mailing list `u_type 1 m_owneraddress`; `export account "*@example.com" u_backup > f.csv`; `-filter="u_comment like '%x%'"`; `display system c_version c_configpath`; `display service smtp st_runningtime`; `-remote="admin,pass,host:32000" display domain "*"`.
- `tool export backup <zip>` / `tool import backup <zip>` = File > Backup/Restore Settings. `tool set storage 1|0` = accounts to DB / filesystem. `create tables 0|2 <file>;;;;;3` (accounts/groupware SQLite); `delete tables` drops.
[src: https://support.icewarp.com/hc/en-us/articles/115005517887-How-to-use-Tool-exe-tool-sh-in-IceWarp]

## API
- WebAdmin uses the same API: POST XML to `https://<host>/icewarpapi/`; `<iq uid="1" format="text/xml"><query xmlns="admin:iq:rpc"><commandname>authenticate</commandname><commandparams><email/><password/><digest/><authtype>0</authtype><persistentlogin>0</persistentlogin></commandparams></query></iq>` returns SID; then `<iq sid=".." type="set">` with `CreateDomain`/`deletedomain` + `<domainstr>`. Capture calls in browser DevTools. [src: https://support.icewarp.com/hc/en-us/articles/14185280747409]

## High availability / load balancing
- Model: 1 master + N slaves, shared-everything: config, mail, archive on shared FS (NFS); shared SQL; shared Redis/KeyDB for PHP sessions. IceWarp provides no sharding, replication or backend HA. Master does admin/blocking work: send users to slaves, master fallback (LVS wrr weights 1 vs 640).
- `<install>/path.dat`, line-number sensitive: 1 config path*, 2 HTML path, 3 empty, 4 node ID* (IWSV1), 5 remote logon paths, 6 spam (deprecated), 7 groupware (deprecated), 8 outgoing, 9 retry, 10 IP bindings, 11 hostname, 12 local license file* (never shared; each node own), 13 incoming, 14 slave flag* 0/1, 15 master host*, 16 slave hosts* (`;`), 17 public TeamChat API URL* `https://<lb>:<port>/teamchatapi/`.
- Same paths on all nodes: `C_System_Storage_Dir_MailPath`, `C_System_Tools_AutoArchive_Path`; DB strings `'db;user;pass;host:port;3;2'` in `c_system_storage_accounts_odbcconnstring`, `c_as_challenge_connectionstring`, `c_gw_connectionstring`, `c_accounts_global_accounts_directorycacheconnectionstring`; EAS `C_ActiveSync_DBConnection` (`mysql:host=..;port=..;dbname=..`), `C_ActiveSync_DBUser`, `C_ActiveSync_DBPass`; WebClient DB only in `config/_webmail/server.xml` (`dbconn`,`dbuser`,`dbpass`,`dbsyntax`).
- Redis sessions: `php/php.ini` and `php/php.user.ini`: `extension=igbinary|msgpack|redis`, `session.save_handler = redis`, `session.save_path = "tcp://<vip>:<port>?auth=<pw>&prefix=IWCPHPSESS:"`, `redis.session.locking_enabled = 1`, `lock_expire = 60`, `lock_retries = -1`.
- LB TCP: 25,587,465,110,143,995,993,5222,5223,80,443; preserve client IP (LVS NAT, node default route = LB internal IP, SNAT only for egress). Node-to-node cache invalidation UDP 25,110,80,5222,5229,32002.
- Appendix F firewall list is "any -> any" incl. 3306, 161, 389, 53: do not copy; restrict these.
- Backend reference: MySQL primary+2 replicas (GTID, `read_only=1` default) + Orchestrator + ProxySQL pair VIP (read_only selects writer); KeyDB 2-node multi-master + VIP; ZFS replication + NFS active/passive (RPO = snapshot interval).
[src: https://support.icewarp.com/hc/en-us/articles/12958387661073-IceWarp-High-Availability-HA-and-Load-Balancing-Clustering-Options]

- Firewall marks in hex for all balanced ports: 25 `0x19`, 80 `0x50`, 110 `0x6e`, 143 `0x8f`, 443 `0x1bb`, 465 `0x1d1`, 587 `0x24b` (SMTP submission), 993 `0x3e1`, 995 `0x3e3`, 5222 `0x1466`, 5223 `0x1467`.

### HA build order and tests
- What must be shared by all nodes: config, mail and archive folders at the same path, the SQL databases, the session store. What must stay local: `license.key`, `path.dat`, usually the outgoing queue.
- `path.dat` counts lines, so keep the empty ones. The article's two sample files are one empty line short near the top (node ID on line 3, licence file on 11). The numbered list is right: the shipped `examples/path.dat.html` also has LocalServerID on 4 and LicenseFile on 12. Build the file from the list and count the lines. Node ID differs per node (IWSV1, IWSV2) and prefixes message and log files; exactly one master.
- Load balancer (Keepalived + LVS): one VIP for IPv4 and one for IPv6, moved together. Each port gets a firewall mark equal to the port number (`iptables -t mangle -A PREROUTING -d <VIP> -p tcp --dport 25 -j MARK --set-xmark 0x19/0xffffffff`, hex of the port: 587 = 0x24b, 465 = 0x1d1, 443 = 0x1bb), and a block `virtual_server fwmark <port>` with `lb_kind NAT`, `lb_algo wrr`, `delay_loop 20`, and `TCP_CHECK` with `connect_timeout 5`.
- Nodes use the balancer's inner address as default route. SNAT only for traffic that starts inside; if it also catches incoming mail, all clients show the balancer's IP and antispam, intrusion prevention and logs become useless. Test: `tcpdump -ni any 'tcp port 25'` on a node must show the real client IP.
- Storage (ZFS + NFS, active/passive): snapshot copy every 1-5 minutes (that is the data you can lose), only one node exports at a time, Keepalived `notify_master` / `notify_backup` / `notify_fault` scripts start and stop NFS. After a failover check the copy direction by hand. Clients see a short stall.
- Database: 3 servers start with `read_only=1` (better also `super_read_only=1`), GTID replication, Orchestrator promotes, ProxySQL sends writes to the one with `read_only=0`; a Keepalived `track_script` holds the VIP only on a healthy ProxySQL.
- Sessions: two KeyDB servers copying each other, VIP in front; losing them logs users out, no mail is lost.
- Before going live, stop in turn: one slave, the master, the active balancer, the VIP holder of ProxySQL and KeyDB, the primary database, the active storage. Log in, send and read mail after each.
[src: https://support.icewarp.com/hc/en-us/articles/12958387661073-IceWarp-High-Availability-HA-and-Load-Balancing-Clustering-Options]

## Mailing list or group?
| | Mailing list | Group |
|---|---|---|
| For | news to many people, also external | a team working on the same mail |
| Members | local and external | local users only |
| Mail goes to | each member | each member, or one shared folder ("Deliver mail to shared folder") |
| Reply as the address | not described | yes: WebClient Administrator Options > Mail > Groups > Add (all members at once), or each user adds the alias |

- The group starts with an Inbox only. Add `Sent` under Public, then choose it as Sent Folder, else sent mail stays in the personal folder. Cannot add a folder: rights must be Full, Modify or Administer.
- Desktop Client: alias under Menu > Accounts > account > General > Aliases; copy to the shared Sent with Rules > Local Rules > "Apply custom rule on message I send" > from people (Exact match) > copy to folder. Each user does it. Public folders sit under "More...".
[src: https://support.icewarp.com/hc/en-us/articles/26341321399441 , https://support.icewarp.com/hc/en-us/articles/49754712755345]

## Domains
- Distributed domain: same name, type Distributed on each server, MX per server, other servers' IPs (`;`), Verification = RCPT TO. Unreachable peer => 4xx (backup domain queues instead). Antispam skipped for external recipients: API `C_AS_BypassDistributedDomain`=0. [src: https://support.icewarp.com/hc/en-us/articles/9576855724433]
- Translations/folders: GroupWare > General > Rename Folders (check WebClient default folders after). Notification templates: copy `Examples/strings.dat` to `config/`; server language `c_system_server_language`. [src: https://support.icewarp.com/hc/en-us/articles/11753348632465]
- Keep cloud `onice.io` domain. [src: https://support.icewarp.com/hc/en-us/articles/10873614135313]

## Server migration
Common: same IceWarp version on both; full backup of install dir first; same license usable in parallel 30 days (new server: Help > License > Activate with Order ID, or `tool.sh modify system c_onlinelicense <OrderID>`). Copy `mail` (keep timestamps: rsync / `robocopy /MIR /FFT /R:3 /W:5 /MT:16 /Z /NP /NDL`), `spam`, `calendar` (if SQLite), `config`. DBs: stop services, dump only accounts, antispam, antispam reports, groupware (dircache, webclient, eas are caches); `mysqldump --opt --quote-names --skip-set-charset --default-character-set=utf8mb4 --single-transaction`; create utf8mb4 DBs first; API `system.mysqldefaultcharset` = utf8mb4; refresh directory cache (System > Advanced > Directory Cache). Upgrade after migration step by step (11.x: 11.4.6 -> 12.2 -> 13.0 -> 13.0.3.10 -> 14.x; safest path is the longer one of the two upgrade articles: 11.4.6 -> 12.0 -> 12.2 -> 12.3 -> 13.0 -> 13.0.3 -> 14.x).
- Accounts in file system (only <=13): `tool.sh export account "*@*" u_backup` / `export domain "*" d_backup`, then `import account|domain`; Windows console "Export/Import accounts to/from a file".
- Windows -> Linux: copy `config` without `webserver.dat`, `imservices.dat`; watch license key in config; files possibly holding paths: `content.xml, filter.dat, staticfilters.dat, autoclean.dat, externaldirs.dat`; local IPs in bypass/binding. Fix mailbox paths: `tool.sh export account "*@*" u_type u_mailboxpath | grep ",0," | sed -r 's|\\|/|g' > path.txt; tool.sh import account path.txt u_type u_mailboxpath`; copy mailing list .txt files. Accounts DB check: `get system C_System_Storage_Accounts_StorageMode (NOT in 14.3.0.16)`, `c_system_storage_accounts_odbcconnstring` (SQLite `accounts.db;;;;7;3`), set mode 2. To cloud: don't transfer `settings.cfg, license.key, webserver.dat, ftpserver.dat, voicemail.xml, imservices.dat`.
- Old server afterwards: stop services (Windows: uninstall.exe frees activation).
[src: https://support.icewarp.com/hc/en-us/articles/360016274658 (L-L) , https://support.icewarp.com/hc/en-us/articles/360016273618 (W-W) , https://support.icewarp.com/hc/en-us/articles/360037241673 (W-L)]

## Accounts DB migration
System > Storage > Accounts > DB Settings > Test Connection > Create Tables > Yes migrate > switch "File System" to "Database" > restart all modules. `C_System_Storage_Accounts_StorageMode (NOT in 14.3.0.16)` 0 professional FS, 1 standard FS, 2 ODBC. This property does not exist on 14.3.0.16, where the connection string alone decides (`databases.md`), so the rollback below is for older builds. Login broken: `tool.sh set system C_System_Storage_Accounts_StorageMode (NOT in 14.3.0.16) 1` (rollback to FS). Do not mix it up with `tool set storage 1`, a command that converts accounts to the database (`0` = back to files). [src: https://support.icewarp.com/hc/en-us/articles/360019017318]

## GroupWare DB migration
SQLite `calendar/groupware.db` (ok <400 users). GroupWare > General > DB Settings (create new), then System > Database Migration (source/destination, Start, switch to destination = Yes). [src: https://support.icewarp.com/hc/en-us/articles/4403216033169]

## Hybrid with M365 / Google Workspace (mail only)
- IceWarp domain type Backup (or Distributed), WebAdmin: Users & domains > domain > Properties > Type; each user on one side only; Google: add domain to Mail > Security > Bypass, Gmail Hosts route port 587 + Default routing.
- M365: accepted domain "InternalRelay" (`Set-AcceptedDomain -Identity example.com -DomainType InternalRelay`), connectors both ways to SmartDiscover hostname; SPF `v=spf1 include:spf.protection.outlook.com include:mail.example.com -all`; add O365 IPs to Trusted IP (RC only) and untick "Reject if originator's domain is local and not authorized" (note: weakens anti-spoofing). GAL only via external LDAP. Calendar invites limited.
- M365 password-only migration: disable M365 security defaults (MFA), System > Tools > Server Migration, users log in to WebClient twice (first captures password). [src: https://support.icewarp.com/hc/en-us/articles/38980835690769 , https://support.icewarp.com/hc/en-us/articles/9752645141265 , https://support.icewarp.com/hc/en-us/articles/12103636172305]

### Hybrid: order and limits
1. IceWarp first: it must send and receive, with DNS and a valid certificate. Microsoft proves the connector with a test mail to an IceWarp user.
2. Create each person on one side only; if someone exists on both, give a different alias.
3. DNS at Microsoft: first "Verification by DNS" with a TXT record `MS=ms<number>` on `@`; then MX `<domain-with-dashes>.mail.protection.outlook.com`, CNAME `autodiscover` to `autodiscover.outlook.com`, and one SPF record that names both sides. Can take up to 48 hours.
4. Exchange admin center > Mail flow > Accepted domains: InternalRelay. "Failed to update the accepted domain": do it in PowerShell: `Install-Module ExchangeOnlineManagement`, `Import-Module ExchangeOnlineManagement`, `Connect-ExchangeOnline -UserPrincipalName <admin>`, then the `Set-AcceptedDomain` line above.
5. Mail flow > Connectors, two of them: from "Your organization's email server" to Microsoft 365, and back to the IceWarp host name (System > Services > Smart Discover > Hostname).
6. IceWarp domain type: Backup, not Distributed, for the cloud services: Google and Microsoft answer "user exists" for every address, so the Distributed check proves nothing. Exchange on your own server can use Distributed.
- Google: Admin center > Apps > Google Workspace > Gmail > Hosts (name, host, 587, "Test SSL connection"), then Default routing to that host.
- With MX and autodiscover at Microsoft, IceWarp users' programs do not find their server by themselves: enter it by hand.
- Limits: mail only. An invitation from IceWarp arrives at Microsoft, the acceptance does not come back; from Microsoft it cannot be sent at all. Shared address list only through an external LDAP: domain > Groups > group > "Populate GAL from an external source (Directory Service)".
[src: https://support.icewarp.com/hc/en-us/articles/9752645141265 , https://support.icewarp.com/hc/en-us/articles/38980835690769]

## Licensing
- Order ID: Help > License (Linux: `/opt/icewarp/wizard.sh` > License operations (2) > Display license information (1); Cloud: avatar > Subscription).
- Revalidate: Help > License > Activate License; "Revalidation failure": rename `config/license.key`, reactivate; `licenseprocessor.icewarp.com:80` must be reachable.
- Expired: no AV/AS updates or upgrades; services stop after 14-day grace, users cannot log in; renewal possible up to 30 days after term, else cancelled. Components not renewed expire in 7 days. [src: https://support.icewarp.com/hc/en-us/articles/23244720225937 , https://support.icewarp.com/hc/en-us/articles/8547593005969 , https://support.icewarp.com/hc/en-us/articles/360016672437]

## Support
- On-prem license-only: free chat for severity 3/4, paid emergency for 1/2; SLA response 1-5 h for sev 1. Support may access logs, emails, DB in remote sessions. [src: https://support.icewarp.com/hc/en-us/articles/30393973239569 , https://support.icewarp.com/hc/en-us/articles/6037393041041 , https://support.icewarp.com/hc/en-us/articles/10435570992273]

| Severity | Meaning |
|---|---|
| 1 Urgent | service or a key part is down |
| 2 High | many users cannot work normally |
| 3 Normal | several users affected, work goes on |
| 4 Low | small faults, how-to questions, wishes |

| Customer | Sev 1-2 answer | Sev 3-4 answer |
|---|---|---|
| Cloud | 2 h | 48 h |
| SLA Platinum plan / SLA Gold plan / SLA Silver plan | 1 h / 2 h / 4 h | 48 h |
| SLA Bronze plan | 5 business hours | 48 h |
| No SLA, own server | paid emergency support, 2 business hours | 40 business hours |

| Support type (accessing customer's data) | Request type |
|---|---|
| SLA (priority on-premises support) | technical requests / remote sessions, monitoring, upgrades |
| CLOUD (priority cloud support), ON-PREMISES (standard on-premises support) | technical requests / remote sessions |
| SERVICES (paid options) | consultancy, installations (OS, server, DB, HA, certificate), upgrades, migrations, health checks |

They may see logs, mails, database, screenshots, system and network settings, stated as only for debugging. For your own rules: agree on it in writing, watch the session, change passwords that were shown. [src: https://support.icewarp.com/hc/en-us/articles/10435570992273]

Time to the first answer, not to the solution. The page merges severity 1 with 2 and 3 with 4; that is how this table reads it. [src: https://support.icewarp.com/hc/en-us/articles/6037393041041]

## Lifecycle and client-side basics
- Deep Castle and older: no updates/patches from 2027-01-01. [src: https://support.icewarp.com/hc/en-us/articles/43185859494417]
- Windows Server 2012 unsupported since 2023-10-10; move to 2016+ (W-W migration). [src: https://support.icewarp.com/hc/en-us/articles/19244025305745]
- Microservices (EPOS): Dashboard/Notes UI and API transform run in IceWarp's cloud and request data from your server, so it must be reachable from outside. [src: https://support.icewarp.com/hc/en-us/articles/35818993145617]
- Auto-responder (WebClient) accepts variables `%%From_Email%% %%To_Email%% %%Sender_Email%% %%Recipient_Email%% %%Subject%% %%Message-ID%% %%Date%% %%Time%% %%Size%% %%IP%% %%Header%% %%Body%%` (each address also as `_Alias`, `_Domain`, From/To also `_Name`; one header: `%%Header HeaderItem%%`) and commands `$$SetSubject ...$$`, `$$SetSender ...$$`, `$$SetRecipient ...$$`, `$$SetActualFrom ...$$`, `$$SetActualTo ...$$`, `$$SetReplyTo ...$$`, `$$SetMessageID ...$$`, `$$SetHeader ...$$`. [src: https://support.icewarp.com/hc/en-us/articles/115001316987]
- Sharing: right-click folder > Share Folder > address + rights; recipient subscribes, item appears under "Shared". [src: https://support.icewarp.com/hc/en-us/articles/25700965772817]
- Holidays: avatar > Options > Calendar > Holidays, or import `.ics`. [src: https://support.icewarp.com/hc/en-us/articles/25860729804561]
- What leaves your server for IceWarp's cloud (matters for privacy rules): Dashboard and Notes: the API service in the cloud fetches the data, converts it and hands it to the browser; only background images are stored on your server by the Dashboard itself. Documents: opening is local, but on editing the file goes to the cloud encrypted, is opened there and sent back. Conferences: the interface runs in the cloud, schedule, contacts and history stay on the server. Recordings: stored in the cloud, 30 days to download them. [src: https://support.icewarp.com/hc/en-us/articles/35818993145617]

- Which way to connect: Outlook on Windows with calendar, tasks, notes, shared folders = Outlook Sync; mail only = IMAP + SMTP; macOS = IMAP + CalDAV + CardDAV; phones = ActiveSync; everything in one program = Desktop Client. Desktop programs cannot use ActiveSync. [src: https://support.icewarp.com/hc/en-us/articles/46410555968145]
- "Upload" folder in Files: where files from drag and drop, TeamChat, SmartAttach and Direct Attach land. No path setting for it; from 14.1.0.1 a shared account can have its own Draft and Upload folder. Emptying it can break links already sent. [src: https://support.icewarp.com/hc/en-us/articles/43590740738705]
- Desktop: Windows = Desktop Client + office suite; macOS = client only. [src: https://support.icewarp.com/hc/en-us/articles/25699931813649]
