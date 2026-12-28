# System node (services, ports, storage, cluster, tools, backup, certificates, logging)

Contents: 1. Ports (TCP unless noted) | 2. Services (System > Services > General) | 3. Connection (System > Connection) | 4. Storage (System > Storage) | 5. Database tools | 6. Backup (System > Tools > System Backup; also File > Backup Settings / Restore Settings) | 7. Monitoring and automation (System > Tools) | 8. Server migration (System > Tools) | 9. Certificates (System > Certificates) | 10. Logging (System > Logging) | 11. Advanced (System > Advanced)

Menu paths are Admin console / WebAdmin "System > ...". `<install>` = IceWarp install directory. Source pages often show Windows paths; on Linux use the same relative layout: `<install>` = `/opt/icewarp`, seen on 14.3.0.16 with `config/`, `spam/`, `mail/`, `calendar/`, `logs/`, `archive/` under it.

## 1. Ports (TCP unless noted)

| Service | Plain | SSL | Notes |
|---|---|---|---|
| SMTP | 25; 2nd 587 (API `c_system_services_smtp_altport`) | 465 "obsolete, not to be used" | older installs used 366 as 2nd |
| POP3 | 110 | 995 | |
| IMAP | 143 | 993 | |
| Web (Control) | 80, 2nd 32000 | 443, 2nd 32001 | WebAdmin, webmail, proxy, WebDAV, CalDAV, iSchedule |
| GroupWare | 5229 | - | open only for 3rd-party GroupWare API access from outside |
| GW push notification | 32002 | - | |
| IM (XMPP) | 5222; 5269 (S2S 2nd) | 5223 obsolete | |
| LDAP | 389 | 636 | |
| FTP | 21 (or 20) + user range | 990 | |
| SIP | 5060 UDP+TCP + user range | 5061 | |
| SOCKS | 1080 | - | XMPP file transfer behind NAT |
| Minger | 4069 UDP | 4070 | domain sharing across servers |
| SNMP | 161 UDP | - | |
| Daytime | 13 | - | System > Advanced > Protocol |
| POP3 password change | 106 | - | must be bound manually to POP3/IMAP |

- Firewall: on Linux you must open the ports yourself; on Windows "it is done automatically".
- Services bind all IPs; a port/IP cannot be shared with other software (e.g. IIS). Restrict with binding.
- POP3 and IMAP are one module: stopping it stops both. Same for IM and SIP. WebClient and FTP run under Control: stopping/restricting Control cuts off webmail and FTP.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/Service Ports.htm]

## 2. Services (System > Services > General)

- Columns: name (green/red), status, logging level (click to change: none/Summary/Debug/Extended; multiselect works), module, running time, connections, memory.
- Right-click: Start, Stop (service available/unavailable, module keeps running), Properties, Statistics, Sessions, Logs, Restart/Stop Module "{module}", Restart/Stop All Modules. A module is one Windows service / Linux process and may host several services.
- From **remote** console the Control module cannot be stopped/restarted (it would disconnect you). Restart All skips Control.
- Server Diagnostics button: basic service checks.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/Services.htm]

### Service properties dialog
| Tab | Setting | Meaning |
|---|---|---|
| Properties | Module Startup | Automatic (recommended) / Manual. "Automatic startup does not apply for Linux." |
| Properties | All services (IP) | applies to every service: list of IPs (semicolon), `<none>`, `<All Available>` |
| Properties | Ports / Service IP addresses | per-service bind: IP, Port, SSL, Certificate (file path), "Require and verify peer certificate", CA File (blank = CA certificates) |
| Access | "Restrict access to all services", Access type Grant (only listed) / Deny (listed blocked), IP Addresses (`;` separated, masks `192.168.*.*`, `192-193.*.*.*`, CIDR/ranges, `[Pattern]`) | basic firewall, not an anti-relay setting; checkbox affects all services |
| Logging | Active | traffic logs (Traffic Charts). SOCKS service instead has "SOCKS server IP" |
| Other | Alert if connections / data transfer increased by (Multiplier) | mail to System Monitor address; integers for data; not evaluated first 30 min; do not use in load balancing |
| Other | Server thread cache, Max incoming connections, Max outgoing connections (SMTP, POP3, IMAP, FTP only), Max transfer bandwidth kB/s (0 = unlimited; not applied to trusted IPs) | tuning; leave thread cache default |

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/Service - Properties.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/Service - Access.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/Service - Logging.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/Service - Other.htm]

### SOCKS and Minger
- SOCKS IP = external (NAT) IP or a hostname that resolves differently inside/outside. Behind NAT set it (":" button auto-detects); with load balancing use master's NAT IP. Restart Control and IM, users relog.
- Minger: unknown local account is looked up on listed remote servers; mail/IM/VoIP forwarded. Shared secret = per-domain password under Domains and Accounts > Management > {domain} > Options, same on all servers. Service is stopped by default (start it to get logs).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/SOCKS and Minger Server.htm]

### SmartDiscover (autodiscover), System > Services > SmartDiscover
- Client GETs `https://autodiscover.<domain>/autodiscover/autodiscover.xml`, then `https://<domain>/autodiscover/autodiscover.xml`, then (IceWarp clients only) the MX hosts. HTTP auth with email+password; success = 200 `text/xml`.
- DNS: publish `autodiscover.<domain>` and the SRV record; one working name is enough, clients try them in turn. The pages differ in wording: System Node page says "both of these DNS records exist" (`autodiscover.<domain>` and `<domain>`) but then that one of the A records must exist for ActiveSync; GroupWare SmartDiscover page says "either"; ActiveSync page says any SRV or A record. [src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/SmartDiscover.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/SmartDiscover.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/ActiveSync/ActiveSync - Main.htm]
- CA-issued non-expired certificate needed for iPhone.
- Fields: Public Hostname (never blank; used in SMTP greeting/auth; same value as Mail > General > Delivery > Public Hostname; give it a PTR), per-protocol hostnames SMTP/POP3/IMAP/XMPP/SIP, "Standard / TLS/SSL (for all services)", URLs for MobileSync (ActiveSync; folder name cannot be changed), SyncML, WebDAV & SmartAttach, WebClient, WebAdmin, Free/Busy, Internet Calendar, SMS, Antispam Records, Install, TeamChat API URL, Collaboration API URL. Button "Set New Hostname For All". Some URLs are used internally (e.g. webmail "forgot password").

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/SmartDiscover.htm]

### LDAP (OpenLDAP-based, runs under Control; `<install>/ldap/`)
| Item | Value |
|---|---|
| Config | `ldap/slapd.conf` (schemas in `ldap/schema`; invalid schema = LDAP does not start) |
| Data dir | `./data` (backend `bdb`) |
| Default suffix / rootdn | `dc=root` / `cn=admin,dc=root`; rootdn must end with suffix |
| rootpw | `rootpw` line; sample shows `admin` - **change it** |
| Ports | 389 / 636 (SSL uses the server certificates); pick another if AD holds 389 |
| Access | since 11.2.0 only authenticated users may read; remove the `access` directive to allow anonymous |

- RESOLVED: `suffix ""` and `rootdn "cn=admin"` in `config/ldap/etc/slapd.conf` on 14.3.0.16, like the sample on the page; its text says default `dc=root`.
- Enable: tick Active, Save; check System > Services. Changing suffix means recreating records.
- Recovery after `bdb_db_open: ... unclean shutdown detected attempting recovery` + start failure: stop LDAP, delete contents of `ldap/data` (all LDAP records lost; re-sync), start.
- Rebuild flow (page titled "Linux" but uses Windows paths): stop Control, rename `ldap\data` to `data.bak`, new `data`, edit slapd.conf, start Control, `ldapadd -f file.ldif -D "cn=manager,<suffix>" -w <pw>`, verify `ldapsearch -b "<suffix>" objectclass=*`, then Domains & Accounts > Global Settings > Advanced (LDAP server ip:port, Base DN, User DN, password) > Synchronize All Users.
- Tools in `ldap/`: ldapadd, ldapsearch, slapadd; `create.ldif` + `create.bat` create the suffix.
- AD import over 636 (windows only): put the AD CA cert in Local Computer Trusted Root; hostname used in domain Directory Service must equal the cert CN.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/LDAP/LDAP.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/LDAP/LDAP Server.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/LDAP/LDAP Configuration.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/LDAP/LDAP Server Installation on Linux.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/LDAP/LDAP Tools.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/LDAP/Using LDAP.htm]

## 3. Connection (System > Connection)

| Setting | Meaning |
|---|---|
| DNS Server | IPs, `;` separated, 2-3 recommended; ":" fetches NIC DNS |
| DNS query timeout (Sec) | per server |
| Use DNS query cache / cache items limit | recommended limit <= 2000 |
| Test DNS Server | connectivity only |
| DNS Tool | tab Query (name, type, DNS server, timeout, cache) and tab Test (rounds) |
| Advanced tab | Network connection / Dial on demand router / Dial-up (legacy), Global Schedule for remote accounts (per-account schedule overrides), Connect Now, Execute Program |

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Connection/Connection.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Connection/Advanced.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Connection/DNS Tool.htm]

## 4. Storage (System > Storage)

### Accounts tab
- File System (binary files; up to ~500 accounts) or Database (recommended >500; large installs: dedicated DB server, not SQLite). Buttons: DB Settings, Convert to DB, Convert to File System.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Storage/Accounts.htm]

### Directories tab
| Path | Notes |
|---|---|
| Mail path | mailboxes; outgoing queue in `<mail>/_outgoing` |
| Temp path | subfolders Control, GW, IM, POP3, SMTP, webmail, Other (FTP/LDAP use Control, SIP uses IM, IMAP uses POP3). **Emptied when the service starts** (except webmail) - store nothing there |
| Log path | default `<install>/logs` |
| Archive path | archived items |
| Mailbox path alphabetical sorting | prefix subdirs, e.g. `<path>/jo/hn/john`; set number of characters and group size (performance fix, Windows) |
| Do not start services if mailbox path unavailable | enable with network storage |

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Storage/Directories.htm]

### Load Balancing tab (cluster)
| Setting | Meaning |
|---|---|
| Server ID | max 2 chars (numbers), prefix of message and log files |
| Master host / Slave host | slaves `;` separated |
| "This server operates in master mode" | unchecked = slave: skips Remote Watchdog, Backup, AD Sync, Antispam Reports, mail archive backups and more |
| Automatically check if configuration has been changed and reloaded | keep on |
| Directories: Config, Antispam, GroupWare | shared paths to `config/`, `spam/`, `calendar/` |
| IP binding | overrides every service's "All Services" IP; applies on single node too |
| Hostname | name used between servers; unique per node |
| Remote logon | `\\server\mail;user;password|\\server\logs;user;password` |

Rules: share mail and logs dirs; **never share Temp**; unique hostname/IP per node; non-mapped-drive storage needs UNC paths and (Windows) services running as a user with rights, not Local System. Shared: settings and DB data, intrusion prevention list (merged). Per node: statistics, graphs, sessions, queues. `System > Storage > LB` (paths.dat) is per node. IM routes master -> slave: if master dies, promote a slave manually.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Storage/Load Balancing.htm]

## 5. Database tools

- Database Migration (System > Tools): databases Accounts, Antispam, GroupWare, Directory Cache, WebClient, ActiveSync, Spam Reports. Fields DSN, Server, Username, Password, Syntax, Driver, Test Connection, "Repair UTF-8 character set" (drops invalid chars).
  - Warning: only migration **from SQLite** to another engine. MS SQL not supported for Spam Reports and ActiveSync. Before switching WebClient DB: stop Control and delete all PHP sessions, else flags/statuses are lost.
  - Logs `<install>/logs/migration/mig_YYYYMMDD_HHNNSS_<type>.log` (Storage, Logs, GroupWare, ChallengeResponse, DirectoryCache, Webclient, EAS, Reports).
  - Spam reports CLI (Windows example from the page; values URL-encoded): `"<install>\php\php.exe" -c "<install>\php\php.ini" "<install>\html\reports\migrate.php" parameters="srcdbconnection=sqlite:<path>\spam\reports\reports.db&srcdbuser=%s&srcdbpass=%s&srcdbsyntax=%s&destdbconnection=mysql%3Ahost%3Dlocalhost%3Bdbname%3Dreports&destdbuser=<user>&destdbpass=<pass>&destdbsyntax=%s"`
- SQL Manager (System > Tools): run SQL on IceWarp DBs (also over remote console); Update/Delete only after `SELECT *` on one table; predefined queries; Export; "Analyze SQL Logs" sorts by duration.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/Database Migration.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/SQL Manager.htm]

## 6. Backup (System > Tools > System Backup; also File > Backup Settings / Restore Settings)

| Option | Notes |
|---|---|
| Active, Schedule, Backup now | scheduled zip |
| Backup to file | default `<install>/backup`, empty name -> `yyyy-mm-dd-HHnn`; variables YYYY MM DD HH MM(min) SS; **never target config, spam (rules, reports), logs, calendar/attachments or mail** (backup fails); network share needs UNC and Control run under an account with rights |
| Password protection; Delete backup files older than (days) | |
| Backup Account / Antispam / GroupWare / Directory Cache database to | copies DB to another DB server |
| Backup user settings | mail/ data files (autorespond.dat, imapindex.dat, flags.dat ...) |
| Backup emails; skip if larger than / older than (days) | off unless needed |
| Backup groupware attachments; Backup logs | |
| Additional directories | `;` separated, **relative** paths (absolute need manual restore); `./` `.\` unsupported |

- `php.ini` is NOT backed up; `php.user.ini` is.
- Restore fails if the zip references paths (custom or paths.dat) that do not exist on the target; extract paths.dat manually.
- Missing backups with a schedule set -> check the target path rule above. On slaves backup does not run.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/System Backup.htm]

## 7. Monitoring and automation (System > Tools)

| Tool | Key settings |
|---|---|
| System Monitor | Active, Alert email (`;`), min free physical memory, min free disk (install disk; 0 = off), extra paths in `diskspace.dat` (alerts even if the general value is 0), CPU threshold + duration (min), max Web threadpool wait (s) - WebClient PHP slots default 15, set in `webserver.dat` |
| Service Watchdog | tick services; interval (0 = every minute); restarts stopped/unreachable ones; works only if SMTP or Control is running |
| Remote Watchdog | Active, report address, down after (min), notify on recovery, schedule; per item: Server, port, send string (`'...'#13#10`), result regex, URL watch (`datetime`, `%%filename%%`), `dns://<server>:<type>` (a, aaaa, mx, txt, ptr, cname, srv, naptr), download to file; cache in `config/_remotewatchdog` |
| Tasks & Events | Scheduled Task, or Event: Server started / Server stopped / Settings changed; type Executable, StdCall, Cdecl, URL; value, parameters, send mail, "Perform on master server only". Prefer running php.exe over URL (no PHP slot or time limit) |
| SSL Tunnel | Source `[IP]:port` (`:5001;SSL`), Source Certificate (blank = plain, `SSL`, or cert path; `cert.pem` = server cert), Destination `[IP]:port`, Destination Certificate, Rules `1:192.*.*.*;0:*.*.*.*` (1 allow, 0 deny; certificates preferred), require peer cert, CA file; "Edit File" edits the definition file |

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/System Monitor.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/Service Watchdog.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/Remote Watchdog.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/Task & Events.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/SSL Tunnel.htm]

## 8. Server migration (System > Tools)

- Smart proxy: point `mail.<domain>` (A/MX) at IceWarp and `oldmail.<domain>` at the old server; on first POP3/IMAP login IceWarp fetches the old mailbox with the same credentials.
- General: Source host (name/IP[:port]), POP3 / IMAP / Both (IMAP recommended: keeps flags, dates, folders), TLS Detect / Direct / Disable, Migration account (proxy mode only), Log file, Access Mode Standard (alias from From:) / **Username (recommended)** / Extended recipient resolving, Multi domain migration (needs per-domain unique IP binding, unless full-email logins), Migrate passwords only (verifies, does not reset), Post migrate script (args email, password), Start, Stop, Finish Migration (fetch late mail).
- Manual: domain must exist (`tool create domain <domain>`); single user or bulk file `user:pass` or `user:pass:alias@domain` per line (remote console: file on the console machine); "Migrate Accounts and their Messages" or "Migrate messages for existing accounts". Copy `<install>/mail/_rss` for RSS folders. With full-email logins use full addresses.
- Webmail message during migration: `<migration_in_progress>` in `<install>/html/webmail/client/languages/<lang>/data.xml`.
- vCard import sample: `<install>/api/php/importcontacts.php`. IceWarp-to-IceWarp: see IceWarp Exchange Migrator guide.
- Without a migration account, migrating users cannot access mail until done. Check Statistics tab for error count.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/Server Migration/Contacts Migration Script.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/Server Migration/General.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/Server Migration/IceWarp to IceWarp.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/Server Migration/Logs.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/Server Migration/Manual.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/Server Migration/Server Migration.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Tools/Server Migration/Statistics.htm]

## 9. Certificates (System > Certificates)

- Tabs: Server Certificates (assign certs to IPs), CA Certificates (.pem of trusted CAs), Secure Destinations.
- Server Certificates: `[Default]` built-in cert cannot be edited/deleted. Buttons Add/Create (IceWarp cert, authority cert, free Let's Encrypt), Reissue, Properties (tabs CSR, Details, Domains, Export; Export CSR, Bind certificate, Bind CA certificate), Set as Default, Delete.
- **A server certificate with a passphrase is silently unusable: secured ports will not open.**
- Let's Encrypt (since 11.4.1 wizard): needs WebService on ports 80 and 443; auto-renews; manual Reissue only when domains change; no wildcard certificates.
- Intermediate CA: merge private key + certificate + intermediate into one PEM by hand. Manual flow: create CSR+key (Certificates > Server), send CSR to CA, append signed cert to private key PEM, Add it for the IP.
- Secure Destinations: hostname (patterns `*.example.com`, `*`), Subject, Issuer, Fingerprint, Import from .pem. Mail to such host is **bounced** if TLS unavailable, if set Subject/Issuer/Fingerprint mismatch, or (when none set) if the cert is not from a CA in CA Certificates.
- CSR dialog fields: Common name (FQDN), Organization, unit, City, State, Country, Email, validity days (required), Bits (required).
- The VeriSign trial pages and IE import steps are legacy.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Certificates/CA Certificates.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Certificates/Certificates.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Certificates/Secure Destintions.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Certificates/Server Certificates.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Getting-Digital-Certificate/Generating the CSR and Private Key.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Getting-Digital-Certificate/Getting a Digital Certificate.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Getting-Digital-Certificate/Install Merged Certificate .htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Getting-Digital-Certificate/Installing VeriSign Trial Certificate.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Getting-Digital-Certificate/Merge Signed Certificate  with private key.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Getting-Digital-Certificate/Sending CSR.htm]

## 10. Logging (System > Logging)

General tab:
| Option | Notes |
|---|---|
| Delete logs older than (Days) | 0 = never |
| Archive deleted logs to file | full file path (zip); a folder only "could cause deletion of all other files in this folder" |
| Log file cache; Rotate when size exceeds | |
| Send logs to system log (syslog, via `C_System_Logging_General_SystemLogFunction`, a Windows API); Send logs to server (syslog protocol, UDP) | |
| System maintenance log | None / Summary (config updates) / Debug (access denied) / Extended |
| Authentication log | None / Summary (login policy + failures) / Debug, Extended (all attempts). Methods 0=PASS 1=MD5 2=CRAMMD5 3=NTLM 4=DIGESTMD5 5=SHA1 6=OTP 7=SYNCMLMD5. `Result=0/1`; full address logged only on success; API logins show service Control |

Files: `<install>/logs/` name `<t><serverID>yyyymmdd-nn.log`: t = c Web/Control, e errors (incl. DB), f FTP, g GroupWare, i IM, m IMAP, p POP3, s SMTP. Subfolders: activesync, Antispam, antivirus, ldap, loganalyzer, maintenance (settings changes), purple, reports (spam/quarantine), setup (setup.log is windows only), sip, syncml, syncpush, voip, webdav, webmail. Server view: Status > Logs.

Debug tab (heavy output, turn off afterwards): System performance (log actions over N s); Mail flow, queue and processing logs (AS/AV actions; needed to see other content-filter hits - delivery changes appear in SMTP log, spam-score changes in AntiSpam log); API logs; DNS logs; SQL logs (None / all / failed only / connection maintenance incl. all SQL); AD sync, Kerberos (only Debug/Extended output), Directory Cache, WCS logs: None/Summary/Debug/Extended. Max record size `c_system_log_maxlogsize`.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Logging/General.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Logging/Debug.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Logging/Logging.htm]

## 11. Advanced (System > Advanced)

### Protocol
- Enable SSL/TLS (default on), Enable IPv6, Daytime server (port 13) + clock sync, Change password protocol (POP3, port 106), Multi CPU support, Multithreaded DB Access (thread count), "Strings translation" (`strings.dat` for server-generated mail texts).
- SASL: PLAIN, LOGIN, DIGEST-MD5, CRAM-MD5, NTLM, GSSAPI, "Disable plain authentication for all services" (overrides PLAIN and LOGIN; **breaks WebClient SMTP login** - add 127.0.0.1 to trusted IPs under Mail > Security > General and untick "Use SMTP authentication"; restart all services).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Advanced/Protocol.htm]

### Patterns
- Named lists (IPs with masks, emails/domains/accounts with masks, other patterns), referenced as `[Name]`. Usable in account aliases, Access, black/white filters, trusted IPs, rules/content filters, bypass, service IP binding, firewalls, forward/copy fields.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Advanced/Patterns.htm]

### Directory Cache
- DB of folder indices and sizes (since 10.4, replaces subdirs.dat/size.dat). File-system accounts -> SQLite; DB accounts -> same engine. Use MySQL on large installs, then Run Now (hours, low priority).
- Live Update plus weekly background scan (default Friday before midnight; Schedule changes it). Settings: DB Settings, Schedule, Run Now, Indexed Directories (read only; non-standard mailbox paths via `externaldirs.dat`), Journal (last 10 runs, F5).
- **Files copied into mailboxes by hand are invisible** until per-user Management > Options > Refresh Directory Cache (preferred) or Run Now. Built-in File Manager updates the cache and imapindex.dat itself.
- Stop the background wave: API variable `c_accounts_global_accounts_directorycache_wavestopped` = 1 (console > File > API console).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Advanced/Directory Cache.htm]
