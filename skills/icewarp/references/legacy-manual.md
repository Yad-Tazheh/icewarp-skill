# Useful content found only in the shipped manual.chm (14.3.0.16)

Contents: 1. Admin interfaces and tools | 2. Domain administrators (domain.dat) | 3. WebClient (mostly legacy 10.x) | 4. Directory sync: domain name mismatch | 5. Limits: which one applies | 6. Anti-spam notes | 7. Connection limit per IP (not in the online text set) | 8. SIP / SMS / IM leftovers (legacy) | 9. tool.sh / tool.exe | 10. API variables (names used with tool.sh get/set) | 11. Programming API (windows only for COM) | 12. Domains, limits, admin rights | 13. SMTP processing, filters, database | 14. Logs, Log Analyzer, SNMP | 15. Upgrade, LDAP, directory mapping | 16. Certificates, web server, DNS

Source for every section: pages of `manual.chm` from `<console folder>\doc\`, bundled in `sources\md\chm-shipped-manual-*.md`. `[src: chm N]` = topic `manual.chm/N.htm`.
**Treat as old unless stated**: most pages date from versions 9-12 (ports, defaults, UI paths, third-party engines may have changed). Verify on the live server (`tool.sh get system <name>`) before relying on a default.

## 1. Admin interfaces and tools
- WebAdmin: `http://host[:ControlServicePort]/admin/`; optionally its own web host whose home directory is `html\admin`. Limits: cannot run programs, configure DB connections (older page), or stop Web/Control without cutting you off; basic charts; some advanced options absent.
- Other tools: remote console (Windows; works in Wine), `tool.exe` / `tool.sh` (API), Linux `./wizard.sh` (accounts, storage, license).
- Remote console: version **must match the server** exactly; SSL and compressed; bookmarks = Main Menu / Connect (Ctrl+Shift+B), File Manager Ctrl+Shift+F, SQL Manager Ctrl+Shift+S, DNS Tool Ctrl+Shift+T. Server ships installer `<install>\install\remoteconfig.exe` (since 11.1.1); a mismatching console offers to download the right one from the server.
- Import users from Windows/AD: Accounts > Import/Export > Import Users from Windows (passwords cannot be read; type them or use AD authentication).
- Admin-only web tools (old): `/admin/old/tools/convert_user_data.php` (legacy charset conversion to UTF-8), `/admin/old/tools/convert_old_webmail.html` (V8 address books to GroupWare DB).
- Backup-domain users without accounts see their quarantine at `<host>/admin/index.html?view=gateway_login` (address + captcha, link is mailed).
[src: chm 1023, 1023_1, 219, 267, 279, 1913, 1914]

## 2. Domain administrators (domain.dat)
- Since 11.3 the manual recommends `adminperm.dat` for admin rights (§12).
- Locations: `<install>/config/domain.dat` = all domain admins; `<install>/mail/<domain>/<user>/domain.dat` = that admin only.
- `OPTION=name:0|1`; names from `<install>/html/admin/xml/accounts/domain.xml`; useful: `domain_type`, `domain_domatypevalue`, `domain_value`, `domain_all`, `user_password`; `OPTION=ALL:0` then enable single ones. All enabled by default.
- Let domain admins create domain admins: in `html/admin/xml/accounts/user.xml` change `user_permissions` `disable="admin|domainadmin"` to `disable="admin"` (a program file, so expect an upgrade to replace it; keep a copy of the change).
- Domain admins cannot read users' mailboxes but can access spam queues. "Restricted privileges" = may only change passwords.
- WebAdmin tooltip text: `tooltip*` attributes in `user.xml`, strings in `html\admin\lang\<code>\alang.html`.
[src: chm 1029, 1023_1]

## 3. WebClient (mostly legacy 10.x)
| Item | Fact |
|---|---|
| Settings files | `<install>/config/_webmail/settings.xml` (`<basic>` tag: items not synced between Desktop and Tablet), `server.xml`, `spellchecker.xml` |
| Mandatory profile fields | `<MANDATORY_CONTACT_FIELDS>NAME,COMPANY,PHONE1,EMAIL1,IM1</MANDATORY_CONTACT_FIELDS>` in `config/_webmail/server.xml` (also ITMNICKNAME, ITMCOMPANY) |
| Per-host branding | file `<install>\config\_webmail\_hosts\<hostname>.dat` containing only the domain name; then that domain's title/logo apply |
| Custom logo (mobile) | `html\webmail\pda\skin\{pda,apple}\css\images\logo-custom.jpg|gif` (never overwrite `logo.jpg`, upgrades replace it) |
| Upload logo | WebClient admin options > General > Login Screen |
| Spell dictionary | copy Hunspell `.aff`/`.dic` (inside `.oxt`) to `<install>\enchant\myspell`, add `<xx_YY>Name</xx_YY>` under `<spellchecker_languages><item>` in `config\_webmail\spellchecker.xml` |
| Server options | IMAP/SMTP/XMPP server and HTTP port to change only if non-standard or not on localhost; "Allow SSO Login only"; "Login with email address"; logging level |
| Restrictions tab | toggles for licenses tab, profile/password edit, aliases, redirect, SmartAttach, search folders, Dropbox, export, WebPhone/VoIP/WebChat/SMS, rules, maps, forwarder, autoresponder, anti-spam tab, GAL in auto-complete, remote wipe, forced contact info |
| Forgotten password | can mail the current password to the alternate address (Administration Options > General > Password Reset) |
| Interfaces | `/webmail/`, `/webmail/basic` (no JavaScript), `/webmail/pda`; default redirect via `html\index.html` or a web rewrite `^/$` -> `/webmail/` |
| Web servers | integrated Web service, or Apache/IIS **on the same machine** only |
| Database | SQLite default "for max 500 users"; MySQL or MS SQL above (current vendor advice: always MariaDB in production) |
| Licensing | needs current WebClient and mail server license; without GroupWare license no sharing, no GAL |
| GAL | group account > members = whole domain, "Create a public folder", optional "Populate GAL with all members" |
[src: chm 1847, 1848, 1906, 1907-1933, 1904]

## 4. Directory sync: domain name mismatch
Directory Service "Domain" field takes a second value after `;` that maps the mail domain found in LDIF (`mail`, `otherMailbox`, `proxyAddresses`) to the IceWarp domain:
- AD domain differs, mail domain same: enter the AD domain.
- mail attribute uses another domain: `<ADdomain>;<maildomain>`; same AD and IW domain: `;corp.example.com`.
- `*` as the second value converts all LDIF mail domains to the IceWarp domain (groupware addresses too since 11.4.0).
[src: chm 2120, 2121]

## 5. Limits: which one applies
- Levels: global (only Max message size: Mail > General > Delivery), Global Settings > Domains (switches), domain Limits (totals of the whole domain), domain "Users" limits (defaults per user), user Limits.
- Ticked "Use domain limits"/"Use user limits": user limit always checked; domain-user limit only when the user value is 0; domain total limit always checked and can reject even when the user is within limit.
- Max message size: without "Override Global limits" the global value applies to all; with it, the first non-zero of user, domain-user, global.
[src: chm 2483, 2500, 2501]

## 6. Anti-spam notes
- Score scale up to 10. Sender-whitelist protection: with "Reject if originator's domain is local and not authorized" both envelope and header From are checked; `SpamSkipBypassLocalUntrusted` (default on) skips whitelists for forged local senders.
- Distributed domains: external recipients are not scanned unless `C_AS_BypassDistributedDomain` = false (and outgoing scanning on).
- Report URLs moved from `/challenge/` to `/reports/`.
- Learning-rule accounts also process attached `.eml`.
[src: chm 261]

## 7. Connection limit per IP (not in the online text set)
`C_Mail_SMTP_General_ParallelIPCconnectionsLimit (NOT in 14.3.0.16)`: 0 = off; >0 = global limit per IP, overridden by `<install_dir>\config\ipclbypass.dat`, lines `IP_or_range;limit` (`255.255.*`, `a.b.c.d-a.b.c.e`, CIDR), e.g. `127.0.0.1;10`.
[src: chm 2969]

## 8. SIP / SMS / IM leftovers (legacy)
- SIP: client login is the **alias only**, even if services use e-mail logins; multiple users behind NAT need NAT Traversal; SIP stats/settings are `C_System_Services_SIP_*`.
- SMS: GSM modem on the server or HTTP gateway; `sms:+15551234567@example.com` as recipient; multiple gateways are load balanced.
- IM file transfer through NAT: enable SOCKS service (System > Services) and add IM service `proxy.<domain>` (type proxy, category bytestreams, ns `http://jabber.org/protocol/bytestreams`); the JID needs no DNS record; restart Control and IM after changing the SOCKS IP.
- XMPP client: 5222 plain/STARTTLS, 5223 legacy SSL only.
[src: chm 1947, 1965, 2104, 2306, 2312, 2490, 1472]

## 9. tool.sh / tool.exe
`tool [options] <command> <object> <parameters>`
| Part | Values |
|---|---|
| commands | `create`, `set`/`modify`, `display`/`get`/`list`, `delete`, `check` (validate against password policy), `search`, `upgrade`, `export`, `import` |
| objects | `system`, `domain`, `account`, `remoteaccount`, `service`; also tables (`service`, `connectionstring`), `backup <file>`, `storage 1` (convert accounts to DB storage), `userstatistics <from> <to> <filter>` |
| options | `-m/--template`, `-r/--remote=user,pass,server:32001[,"ssl"]`, `-p/--path`, `-f/--filter` (SQL-like; double single quotes), `-q`, `-h`, `-t` tutorial, `-v` |

```
tool.sh get system C_System_Services_SMTP_Port
tool.sh export domain '*' > domains.txt
tool.sh modify account '*@*' U_SMTP 1          # touching every account also re-encrypts passwords after enabling encryption
tool.sh modify system C_System_MySQLDefaultCharset latin1   # only for an old latin1 DB; default is utf8
```
`tool upgrade 8.0.3` upgrades old DB schemas (back up first). Also: `sendmail`, `config` (console) exist in the same manual chapter.
[src: chm 3131, 3150, 3153, 485, 613]

## 10. API variables (names used with tool.sh get/set)
Prefixes: `C_` server, `D_` domain, `U_` user, `G_` group, `M_` mailing list, `L_` list server, `E_` executable, `RA_` remote account, `N_` notification, `T_` catalog, `ST_` statistics, `S_` schedule. Full list: `<install>/api/delphi/apiconst.pas`; console: File > API console. Result codes: S_OK, E_FAILURE, E_LICENSE, E_PARAMS, E_PATH, E_CONFIG, E_PASSWORD, E_CONFLICT, E_INVALID.

| Service (`C_System_Services_<S>_Port`) | plain | SSL | other |
|---|---|---|---|
| SMTP (`_SSLPort`, `_AltPort`) | 25 | 465 | 366 |
| POP3 / IMAP | 110 / 143 | 995 / 993 | |
| Control | 32000 | 32001 | |
| FTP / GW | 21 / 5229 | 990 / - | |
| IM | 5222 | 5223 | 5269 (server-to-server) |
| LDAP (`_LDAP_Enable` 0) | 389 | 636 | |

Per service also `_IPList` + `_AccessMode` (0 deny list, 1 grant list), `_Traffic`, `_MonitorData`/`_MonitorConn`. Manual lists thread cache 40, max incoming connections 256.

| Area | Variables (value meaning) |
|---|---|
| SMTP general | `C_Mail_SMTP_General_HostName`, `C_Mail_SMTP_General_DeliveryMode` (0 relay, 1 DNS), `C_Mail_SMTP_General_RelayMailServer`, `C_Mail_SMTP_General_DNSServer` |
| SMTP other (prefix `C_Mail_SMTP_Other_`) | `C_Mail_SMTP_Other_Dedupe`, `..._HeaderFunctions` (enables WebClient delayed send), `..._MaxHopCount` 20, `..._MaxRecipients` 32768, `..._MaxMTARecipients` 100, `..._SPFSRS`, `..._SPFSRSKey` |
| Relay security | `C_Mail_Security_Relay_RelayMode` (0 open, 1 closed), `C_Mail_Security_Relay_IPList`, `C_Mail_Security_Relay_POPSMTP`, `C_Mail_Security_Relay_RejectLocalUnauth` |
| SMTP protocol (prefix `C_Mail_Security_Protocols_`) | `..._AllowSMTPAuth`, `..._DenyVRFY`, `..._DenyEXPN`, `..._DenyTelnet`, `..._DenyESMTP` |
| Size limits | `C_Mail_SMTP_Other_IncomingMessageLimits` 1 = check incoming size; `C_Mail_SMTP_Other_FullMailboxPermanentError` = 5xx instead of 4xx |
| Anti-virus | `C_AV_Action_Mode` 1 reject, 2 strip attachments, 3 delete; `C_AV_Filters_BlockFiles`, `C_AV_Misc_RejectPassProtected`, `C_AV_MaxThreads` |
| Challenge/response | `C_AS_Challenge_ProcessingMode (NOT in 14.3.0.16)` (0 all, 1 all but selected, 3 group, 5 domains, 9 accounts) |
| Storage (prefix `C_System_Storage_`) | `C_System_Storage_Accounts_StorageMode (NOT in 14.3.0.16)` (0 professional FS, 1 standard FS, 2 ODBC), `..._Accounts_ODBCConnString`, `..._Accounts_ProModeCache`, `..._LB_ServerID`, `..._LB_AutoCheckConfig` |
| Account state | `U_AccountDisabled` 0 enabled, 1 no login, 2 no login/receive, 3 tarpit; `U_AccountValid(Till)`, `U_InactiveFor`, `U_DeleteExpire` |
| Account limits/flow | `U_MaxBoxSize` (kB), `U_MaxMessageSize`, `U_NumberSendLimit`, `U_MegabyteSendLimit`, `U_DeleteOlder(Days)`, `U_ForwardOlder(Days/To)`, `U_UseRemoteAddress`+`U_RemoteAddress`, `U_Respond` 0-3, `U_RulesContentXML`, `U_ExcludeFromGAL` |
| Account identity | `u_name`, `u_mailbox`, `u_alias`, `u_password`, `u_comment`; `U_FullMailboxPath` |
| Domain | `D_IPAddress`, `D_Hostname`, `D_Folderpath`, `D_AVScan`, `D_AntiSpam`, `D_IM`, `D_Calendar`, `D_SyncML`, `D_SIP`, `D_Backup`, `d_postmaster`, `d_adminemail`, `d_description` |
| Mailing list | `M_SendAllLists` (0 list file, 1 domain users, 2 system users, 3 domain admins, 4 system admins, 5 ODBC), `M_MembersOnly`, `M_ListBatch` (msgs/min), `M_DenyEXPNList` |
| Tools (prefix `C_System_Tools_`) | `..._AutoBackup_{Enable,BackupTo,Password,Schedule,DeleteAfter}`, `..._WatchDog_{SMTP,POP3,IM}`, `..._Watchdog_{GW,Control,Int}`, `..._Monitor_{Enable,ReportAddress,FreeMem,DiskSize,CPUUsagePerc,CPUUsagePeriod}` (FreeMem kB, DiskSize MB), `..._Migration_*`, `..._AutoArchive_*` |

`...` = the prefix named in that row. AV engine variables (`C_AV_Avast/AVG/Symantec/Kaspersky`: 0 default, 1 on, 2 off) are legacy.
[src: chm 2869-3018, 6391]

## 11. Programming API (windows only for COM)
- COM objects work on Windows only; on Linux use the PHP API (`<install>/api/`) or tool.sh. 32-bit objects for 32-bit server.
| Object | Highlights |
|---|---|
| `IceWarpServer.APIObject` | Get/SetProperty, Save, domain list/open/new/delete/rename, BackupConfig/RestoreConfig, `ReloadServices` (SMTP+POP3 only), SpamIndexNow, CreateTables/DropTables/CheckDBConnection (0 accounts, 1 logs, 2 groupware, 3 challenge/response) |
| `DomainObject`, `AccountObject` | open/new/delete; AuthenticateUser(Hash: CRAM-MD5, DIGEST-MD5, SHA256, MD5); `MailboxConvertMessages` IMAP<->POP3 |
| `RemoteAccountObject`, `ScheduleObject`, `StatisticsObject` | services SMTP, POP3, IMAP, IM, GW, FTP, Control, SIP, LDAP: IsRunning, Poll, Reset, Start, Stop |
| `TokenObject` | remote RPC, URL `admin:password@server`; only a short list of variables is readable remotely (rules/responder, mailbox size/quota, `D_IPAddress`, `C_TimeZone`, `C_AS_Info_*`, `C_AV_Info_*`, `C_License`), others return the local value |
| `Mailer` (default localhost:25, `RemoteHost "host:port"`), `IMMessage`, `IDP`, `Groupware` | Groupware functions: `<install>/calendar/doc/api.txt` |
- `IceWarpLicense` object is obsolete: use `GetProperty('c_license_xml')`. Examples in `API/COM/`.
[src: chm 3025-3130]

## 12. Domains, limits, admin rights
- A primary domain is mandatory; its admin is the server admin and receives system mail; addresses without a domain go to it. WebClient appends it to bare names unless `<primary_domain_autofill>0` in `config/_webmail/server.xml`.
- Renaming a domain: keep all services running. Usernames that contain the full address are not renamed (fix in DB with SQL; back up first).
- Domain disk quota violation answers 4xx (temporary). Send-out limits count per recipient; local mail excluded. "Delete domain when expired" acts at midnight.
- DKIM: enable in Global Settings > Domains; per domain set Selector; publish the TXT at `<selector>._domainkey.<domain>`. The domain Information tab shows required DNS records and port status.
- `adminperm.dat` (since 11.3): `mail/<domain>/<admin>/adminperm.dat`, hand-edited XML. `<domainspermissions>` = `<domainsset>` (masks with `*`/`?`, `<negate>1` excludes) + `<domainsadministrativepermissions>` (`<prop>` = API variable, `<perm>` 0 none, 1 read, 2 full); `<globalpermissions>` covers `C_` settings. Absent file = full rights in the admin's scope. Enforced by the new WebAdmin.
- Password policy options include: encryption (applies only to new/changed passwords), expiry (needed for "Expire password now"; 0 days = never), "passwords cannot be read or exported" (tool shows `*`), recommended.
- Instant Messaging shared roster: domain Policies box creates `config/<domain>/roster.dat`; groups as `[group]` or `[group];;Shown name`.
[src: chm 318, 320, 325, 329, 2483-2501, 485, 1029, "Domain Admin Rights - adminperm.dat", 6499, 7632]

## 13. SMTP processing, filters, database
- MDA queue (Mail Service > General/Advanced): accepts then filters; max threads ~8 for a normal server; uses `mail/_incoming`; set bounce-back to "local senders only" (back-scatter). A very large queue (~13000+) can stall SMTP.
- "Dedupe email messages": do NOT combine with catch-all forwarding to a static route (mail loss); cannot be used together with WebClient "Bounce back for failed recipients" (users would get duplicates).
- Per-domain throttles: max messages/min to and from a domain, with exception lists. Enforcing TLS on the secondary port 587 can break PHP mailers that lack STARTTLS. The secondary SMTP port (`c_system_services_smtp_altport`) is 587 on the studied 14.3.0.16 server; the old variable list says 366. Check yours with `get`.
- Filter bypass: `config/cfbypass.dat` (syntax `examples/bypass.dat.html`). Content filters export/import as XML.
- Header/footer and top-reply files per direction (local/remote combinations); HTML files hold BODY content only.
- Database: primary + backup connection string (writes go to one DB only; replication is yours to set up); UTF8 and case-insensitive for WebClient/GroupWare; MySQL via native driver (manual only lists old versions); 32-bit server needs 32-bit ODBC DSN. SQLite account DB: `D_IP` column is not widened on v10->v11 upgrade (convert storage away and back).
- Learning-rule queues (Anti-Spam): processed at midnight and **all messages there are deleted afterwards**.
- Service watchdog interval 0 = every minute; needs SMTP or Control running. Services that keep stopping: check license expiry.
[src: chm 5752, 587, 613, 680, 798, 6352, 2972, 516]

## 14. Logs, Log Analyzer, SNMP
- Log Analyzer: importer `mlaimp` imports SMTP, POP3, AV, AS logs (current docs list may differ) daily at 01:00; needs license; DB MS Access by default (MySQL/MSSQL for volume). Manual import: `mlaimp -dYYYYMMDD-YYYYMMDD`, `-dtoday`, `-?`. Linux: put a cron script calling mlaimp (with `ICEWARPDIR`) in `/etc/cron.daily`. Importer log `logs/loganalyzer/laYYYYMMDD.log`; settings `config/mla.dat` (`[STATS] HOST=` report SMTP host). Viewer `loganalyzer/ILA.exe` (windows only); `SQL_TIMEOUT=600` as first line of its `mla_config.cfg`; `LOG_PATH=` to read raw logs.
- Result codes in reports: DNSBL, ANA (access not allowed), AS, AV, DBF (deleted by filter), SDME (sender domain must exist), SCAN, TARP (intrusion prevention), WDNR (relay denied), UNK (unknown user), CNC (could not connect), GRLST (greylist).
- SNMP: MIB in `<install>/doc/snmp-mib.txt`; per service: running, uptime, traffic kB, current/peak connections, working set, SMTP sent/received/failed and failure reasons.
[src: chm 3164-3170, 4642, 6591, 5605, global, import_log_files]

## 15. Upgrade, LDAP, directory mapping
- Upgrade practice: from < 9.4.2 go to 9.4.2 first; back up settings, install dir (without mail/logs) and databases; raise SMTP/GW/Control logging; record php.ini changes (prefer `php.user.ini`); with AD sync set `c_system_adsyncmaxdeletethreshold` to 1 during upgrade, then restore. Linux: unpack, stop all services and verify none runs, run `install.sh`. Never kill a running upgrade.
- Upgrade to 11.3 (legacy; `.exe` commands = windows only): the old bundled OpenLDAP 2.2.29 stays. To move to 2.4: (1) stop services, at least LDAP; (2) inside `ldap/` run `slapcat.exe -l backup.ldif -f slapd.conf`; (3) **copy `backup.ldif` and any customised `slapd.conf` outside `ldap/`**; (4) delete `ldap/`; (5) rerun the installer (same version is fine, it stops services); (6) copy `backup.ldif` into the new `ldap/`, merge `slapd.conf`; (7) **delete the `ldap/directory` data**; (8) `slapadd.exe -l backup.ldif -f slapd.conf`; (9) start LDAP.
- AD/LDAP field mapping: per-domain `<VCARDMAP>` in `syncad.dat`, lines `VersitItem:${ldapAttr}`; `${!a}` drop line if empty, `a|b` first that exists, `a,b` one line each, `${manager[cn]}` sub-attribute, `$$` literal. **Lines of the map must end with CRLF**, otherwise sync misbehaves and can delete users (they seem to lack an e-mail address). Users missing: check the `mail` attribute / domain mapping. Reset sync: stop Control, move `adsyncrec.dat`, clear the Directory Service tab, start.
[src: chm v0002, v0003]

## 16. Certificates, web server, DNS
- Merged PEM = private key followed by signed certificate (plus intermediates, merged by hand); add under Certificates > Server per IP; CA tab is separate.
- Web Service scripting: ISAPI (default), FastCGI (`host:port`) or CGI; prefix forces interface, e.g. `(cgi)\bin\x.exe`. `config/webserver.dat` `<WEB><OPTIONS>`: `ISAPI_RESTART` (PHP requests before web restart), `ISAPI_RESTART500`, `ISAPI_RESTART500DATA`. Web service also acts as HTTP proxy on the control port (check it is restricted).
- DNS: `autodiscover.<domain>` A/CNAME (ActiveSync needs a valid certificate); (a certificate that is valid and trusted by the device is required) SRV `_caldav(s)._tcp`, `_carddav(s)._tcp` (80/443), `_sip._tcp/_udp/_tls`, `_xmpp-client/_xmpp-server._tcp`.
- Webmail extras in `config/_webmail/server.xml`: `<disable_delay>1`, `<signup_ips>ip1;ip2`; `signup.dat` = domains offered at self-signup; default `settings.xml`/`cookies.xml` there for new users (replace the address with `%%ACCOUNT_ID%%`).
[src: chm 3208, 3209, 632, 843, 865, 3264, 4350, 6480, 7381, 7635, v0015]
