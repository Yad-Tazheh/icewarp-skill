# Related topics: DNS, server variables, adminperm.dat, databases, small dialogs

Contents: DNS records | Server variables `%%...%%` | Domain admin rights: adminperm.dat | Databases | Bypass dialog ("B" button: antispam, antivirus, content filters, ...) | Schedule dialog | Select Accounts dialog | Server security (TLS ciphers) | RegEx in content filter conditions | php.user.ini | SNMP (`<install>/doc/snmp-mib.txt`), IceWarp SvcID items | Command line tool page | From our own KB (NOT vendor docs; research/design, untested unless said)

Vendor page base: `https://docs.icewarp.com/Content/IceWarp-Server/Related-Topics/<page>.htm`. These pages are partly `legacy` (old DB versions, V11/V12 wording); check against the live build.

## DNS records

| Purpose | Record |
|---|---|
| AutoDiscover / SmartDiscover (ActiveSync) | A `autodiscover.<domain>` -> server IP, or better CNAME `autodiscover.<domain>` -> `<server FQDN>` (only one A record to change later) |
| CalDAV | SRV `_caldav._tcp.<domain>. 86400 IN SRV 0 5 80 <host>` ; `_caldavs._tcp` with port 443 |
| CardDAV | SRV `_carddav._tcp.<domain>. 86400 IN SRV 0 5 80 <host>` ; `_carddavs._tcp` with port 443 |
| SIP | SRV `_sip._tcp`, `_sip._udp`, `_sip._tls` `.<domain>` |
| XMPP | SRV `_xmpp-server._tcp`, `_xmpp-client._tcp` `.<domain>` |

- Apple CalDAV/CardDAV clients need the SRV records, especially when the hostname differs from the mail domain. Without SRV they try ports 8800 (CardDAV), 8843 (CardDAV SSL), 8008 (CalDAV), 8443 (CalDAV SSL).
- The doc's template lines omit the `SRV` keyword; the full zone-file form is as in the table.
- MX/SPF/DKIM/DMARC are not on this page (see the mail-service notes).

[src: .../DNS Records Configuration.htm]

## Server variables `%%...%%`

Usable "at certain places" (autoresponders, content filter messages, reports); not every variable works everywhere.

| Group | Variables |
|---|---|
| From header | `%%From%%` `%%From_Email%%` `%%From_Alias%%` `%%From_Domain%%` `%%From_Name%%` |
| To header | `%%To%%` `%%To_Email%%` `%%To_Alias%%` `%%To_Domain%%` `%%To_Name%%` |
| Envelope sender | `%%Sender%%` (raw MAIL FROM, may include < >) `%%Sender_Email%%` `%%Sender_Alias%%` `%%Sender_Domain%%` |
| Envelope recipients | `%%Recipient%%` (all, `;`) `%%Current_Recipient%%` `%%Recipient_Email%%` `%%Recipient_Alias%%` `%%Recipient_Domain%%` (first; primary domain if empty) `%%BCC_Recipient%%` `%%Extension%%` `%%ExtensionNoSep%%` |
| Message | `%%Subject%%` `%%Message-ID%%` `%%Date%%` `%%Time%%` `%%RFC822_Date%%` `%%RFC822_Date Num%%` (Num seconds ahead) `%%FormatDateTime yyyy-mm-dd hh:nn:ss%%` `%%Header%%` `%%Header X-Mailer%%` `%%Body%%` `%%Body MaxSize%%` `%%Body_HTML%%` `%%Body_HTML MaxSize%%` `%%Size%%` (kB) `%%AttachmentNames%%` (`;`, high CPU) `%%MessageFile%%` `%%UniqueID%%` |
| Edit header text | `%%Copy HeaderItem Position Length%%` `%%Delete HeaderItem Position Length%%` (position zero based) |
| AV / AS | `%%VirusName%%` `%%VirusDBDate%%` `%%SpamScore%%` `%%SpamReason%%` `%%SpamProbability%%` `%%SpamPercentage%%` `%%SpamHits%%` |
| Session | `%%IP%%` `%%PORT%%` (sender) `%%Local_IP%%` `%%Local_PORT%%` `%%Secure_Connection%%` (1/0, SSL or STARTTLS) `%%Auth_Emai%%` (spelled so in the doc) `%%Auth_Username%%` `%%Temp%%` (last line from client, Milter) |
| Account (certain places only) | `%%MailboxPath%%` `%%Mailbox%%` `%%Alias%%` `%%PhoneAlias%%` `%%vcard FN%%` `%%vcard TEL#TYPE~WORK%%` (`FIELD#ATTR~VAL`; user is matched by From, then SMTP sender, then SMTP AUTH; else empty) |
| Relay lists | `%%Forward_recipients host#port%%` `%%Forward_local_recipients host#port%%` `%%Forward_domain_recipients host#port;domain1;domain2%%` (valid wherever `%%Recipient%%` is) |
| Server / external | `%%InstallPath%%` `%%Include FileName%%` (file may contain variables; example at end of `<install>/examples/variables.dat`) `%%Include_Base64 FileName%%` `%%Exec CommandPath%%` (replaced by the program's output: **runs a program**, review any rule or template that contains it) |

- In content filter "copy incoming/outgoing mail" with "apply content filter", `%%BCC_Recipient%%` uses the original recipients.
- The page's tables are missing online; the shipped `examples/variables.dat.html` (14.3.0.16) has them. Functions: `%%StrReplace Variable Old New CaseSensitive%%`, `%%CharEscape Variable EscapeChar Chars%%`, `%%Copy Item Pos Len%%`, `%%Delete Item Pos Len%%`, `%%FormatDateTime Format%%`, `%%Include File%%`, `%%Include_Base64 File%%`, `%%Exec Path%%`. Commands, only in autoresponders and content filter messages: `$$SetSender`, `$$SetRecipient`, `$$SetActualTo`, `$$SetActualFrom`, `$$SetSubject`, `$$SetReplyTo`, `$$SetMessageID`, `$$SetPartBoundary`, `$$SetContentType`, `$$SetHeader`, `$$Exec Path` (not in autoresponders), each closed with `$$`.

### Message commands `$$...$$`
Seen: `$$SetSubject <text>$$`, `$$SetHeader <Header: value>$$`, `$$SetPartBoundary --BoundaryXX$$`. For autoresponders and content filter message actions; MIME (attachment / inline image) examples work only in Content Filters "Send message" or "Reply with message", not normal autoresponders (security).

```
$$SetSubject Message Subject: %%Subject%%$$
$$SetPartBoundary --BoundaryXX$$
----BoundaryXX
Content-Type: text/plain

text part
----BoundaryXX
Content-Type: application/octet-stream; name="daily.txt"
Content-Transfer-Encoding: base64

%%Include_Base64 /path/to/daily.txt%%
----BoundaryXX
```

[src: .../Server Variables, Functions and Commands.htm]

## Domain admin rights: adminperm.dat

XML file that restricts what server and domain admins can see or change; WebAdmin enforces it (recommended way since 11.3). Edited by hand.

| Location | Applies to |
|---|---|
| `<install>/config/adminperm.dat` | all domain administrators on the server (docs page) |
| `<install>/mail/<domain>/adminperm.dat` | the whole domain (KB article only) |
| `<install>/mail/<domain>/<user>/adminperm.dat` | that one admin (also used to limit a server admin) |

Without the file: server admin has full rights; domain admin has full rights on own domain.

- `<domainspermissions>`: items of `<domainsset>` + `<domainsadministrativepermissions>` (different rights per domain set).
  - `<domainsset>`: domain masks (`*`, `?`), each with `<negate>` (1 = remove from the managed list).
  - `<domainsadministrativepermissions>`: `<prop>` = API variable name (apiconst.pas), `<perm>` = `0` no rights, `1` read only, `2` read/write. `D_` = domain, `U_` = account properties.
- `<globalpermissions>`: global server (`C_`) properties.
- Full XML example: "adminperm.dat example" in webadmin.md.
- Simpler GUI alternative: Domain Admin Rights dialog (default rights; "Restricted privileges" = admin may only change passwords).

[src: .../Domain Admin Rights - adminperm.dat.htm, .../Domain Admin Rights.htm]

## Databases

| DB | Holds | If unreachable or lost |
|---|---|---|
| Accounts | account records | no mail acceptance, no login, no domains/accounts in console; mail files stay, re-creating an account with the same primary alias reattaches them |
| Directory cache | folder structure of mail storage | very slow; IMAP may not list all folders; schedule a full re-index at once (can take long) |
| GroupWare | events, tasks, notes, contacts, other non-mail data | that data is gone/unavailable (mail unaffected); GroupWare service logs it |
| ActiveSync | sync metadata, devices, settings, ABQ | every device does a full resync (hours for large mailboxes) |
| Antispam | user black/white lists | lists not applied |
| Antispam reports | challenge/quarantine report data | reports not sent (see logs) |
| WebClient | cache of folders, mail metadata, colour flags | cache rebuilt at next login (heavy load); colour flags lost, IMAP flags kept |

- Split DBs: keep Accounts alone (needed to log in, above all on Linux where you manage through remoteconfig); GroupWare and WebClient separate; dircache + ActiveSync together and Antispam + reports together are fine.
- Engines: MySQL/MariaDB/Percona work best; SQLite for tests only. Page also lists SQLite, MS SQL, Oracle, Firebird, InterBase, MS Access (`legacy` versions: MySQL 5.1/5.5, MS SQL 2005/2008, Oracle 11).
- All DBs UTF-8. Old latin1 data shows broken diacritics: migrate, or `tool modify system C_System_MySQLDefaultCharset latin1`.
- WebClient and GroupWare DBs must be case **insensitive**.
- Database dialog: Primary Connection (connection string; server as `server(:port)`), Database Syntax, Database Driver (native MySQL/SQLite/Firebird, else ODBC), Database History, Test Connection (always run it). Oracle: do not enable Statement Caching.
- `windows only`: use a System DSN, not a User DSN; a 32-bit server needs the 32-bit ODBC tool `SysWOW64\odbcad32.exe`; 64-bit server still needs 32-bit `libmysql.dll` in SysWOW64; add MySQL/Firebird `bin` to system PATH.

Recover console access when the accounts DB is lost (Linux):
```
sudo -u icewarp /opt/icewarp/tool.sh create account iwadmin@example.com
sudo -u icewarp /opt/icewarp/tool.sh set account iwadmin@example.com u_password '<password>' u_admin 1
```
"Account-save problem" usually means the password fails the password policy.

SQLite -> other engine: SQLite ignores column types (over-long values, empty string vs NULL); fix table definitions in `calendar.xml` and bad rows (IceWarp SQL manager helps).

WebClient DB migration: stop the control service, delete session data in `php/temp`, firewall off webmail, migrate. Colour-flag entries can be lost; other cache rows are recreated at login. Vendor `cache_meter.zip` (extract under `html/`) measures cache size and flags before/after. With one DB for all users, deleted accounts stay in cache; cleanup (back up first; the doc's first query is missing a `)`, fixed here):
```sql
DELETE FROM item WHERE folder_id IN (SELECT folder_id FROM folder WHERE account_id LIKE :accountID);
DELETE FROM folder WHERE account_id LIKE :accountID;
```
`:accountID` = the full account e-mail. `_` is a wildcard in `LIKE`: run it as `SELECT` first.

[src: .../IceWarp ServerDatabases.htm, .../Database Settings.htm]

## Bypass dialog ("B" button: antispam, antivirus, content filters, ...)

| Type | Value |
|---|---|
| All (sender, recipient, IP) | address, domain or IP |
| Sender / Recipient | address or domain |
| Local Sender | blank: all local senders |
| Trusted session | blank: all authenticated users or trusted IPs |
| DNS A | server hostname |
| IP/Pattern | IP as seen in SMTP log; wildcards/masks (`192.0.2.*`, `192.0.2.0/24`) |
| DNSWL | DNSWL server name (one record per server) |
| File | path to a bypass file |

"Text File" edits the list as text; "Comment" shows the file syntax. [src: .../Bypassing Rules Filters.htm]

## Schedule dialog
Several schedules per task. Each: Days in Week, or Days in Month (`7;14;28`), Disabled, Once At (`hh:mm`), Every N minutes/hours, Between (time window for Every). "Force dial connection" only with dial-up (`legacy`). [src: .../Schedule.htm]

## Select Accounts dialog
Domain list + Account type filter; "Select Domain" adds only the users of the domain (not groups or mailing lists); "Select Account" adds one. [src: .../Select Accounts.htm]

## Server security (TLS ciphers)
V12+ new installs disable weak ciphers. Old installs where `sslcipherlist` was `HIGH` need GCM and ECDHE allowed explicitly:
```
tool set system c_system_adv_ext_sslcipherlist ECDH+AESGCM:DH+AESGCM:ECDH+AES256:DH+AES256:ECDH+AES128:DH+AES:RSA+AESGCM:RSA+AES:!aNULL:!MD5:!DSS
```
`legacy` string (the page also mentions prioritising RC4, which is obsolete). Verify with an external TLS test before and after. [src: .../Server Security.htm]

## RegEx in content filter conditions
Standard syntax: `^` start, `$` end, `*` `+` `?` repetition; a pattern without anchors matches anywhere. [src: .../Simple RegEx Tutorial.htm]

## php.user.ini
`php.ini` is overwritten on every upgrade. Put only the lines you change in `php.user.ini` in the same folder; it is appended to `php.ini` at upgrade and the later occurrence of a setting wins. Do not copy the whole `php.ini`. [src: .../php.user.ini Advantages.htm]

## SNMP (`<install>/doc/snmp-mib.txt`), IceWarp SvcID items
`1 svcName, 2 svcRunning, 3 svcUpTime, 4 svcServerOutData, 5 svcServerInData, 6 svcClientOutData, 7 svcClientInData, 8 svcServer (connections), 9 svcServerPeak, 10 svcClient, 11 svcClientPeak, 12 svcServerConns (total), 13 svcPeakWorkingSetSize, 14 svcPageFileUsage, 15 svcWorkingSetSize, 16 svcSMTPMessageOut, 17 svcSMTPMessageIn, 18 svcSMTPMessageFailed, 20 svcSMTPFailedVirus, 21 svcSMTPFailedCF, 22 svcSMTPFailedStaticFilter, 23 svcSMTPFailedBWFilter (rules), 24 svcSMTPFailedDNSBL, 25 svcSMTPFailedTarpit, 26 svcSMTPFailedSpam` (no 19 listed). [src: .../snmp-mib.txt File.htm]

## Command line tool page
Covered in `tool-sh-recipes.md`. Extra from this page: large `tool` batches can restart services (run at low load); multi-line values (autoresponder text) are not supported; `tool file userstatistics <yyyy/mm/dd> <yyyy/mm/dd> <filter> <outfile>` and `tool check account *@* passpolicy > out.txt`. [src: .../Command Line Tool.htm]

## From our own KB (NOT vendor docs; research/design, untested unless said)

Distributed domain, Minger (IWKB-010, read from vendor docs, nothing tested):
- `D_Type` 4: same domain on each server, each holds only its users; value = other hosts `;`-separated. Unknown local recipient is looked up on the others (VRFY/RCPT or Minger, Minger in parallel); not found = 5xx, a server unreachable and not found = 4xx.
- Minger ports 4069/UDP, 4070/TCP (SSL, from the ports page only); on 14.3.0.16 the port property is called "Basic Minger port (UDP)", 4069, service off by default. Service ships stopped. Verification "Minger with password" (domain shared secret, same everywhere) is needed for Remote GAL.
- Antispam is not run for external recipients of distributed domains unless `C_AS_BypassDistributedDomain` = 0. Lookup cache: `c_accounts_global_distributed_accounts_cacheexpire` (s, default 3600).
- Backup domain (`D_Type` 3) hosts are tried in order; ETRN/ATRN is `D_Type` 1.
- Cluster = 1 master + slaves, shared config/datadir/archive/SQL/PHP-session store. IceWarp does no replication or storage/DB failover; a distributed domain is not failover.
[src: repos/icewarp-api-kb/docs/IWKB-010, IWKB-013; vendor HA article https://support.icewarp.com/hc/en-us/articles/12958387661073-IceWarp-High-Availability-HA-and-Load-Balancing-Clustering-Options]

External authorization (IWKB-011; the no-hook claim is web/doc research. Live-checked on one server 2026-11-25 only for XML API details: rights strings, ACL read mode, `G_ListFile_Contents`, `U_Type`, authtype, trailing slash):
- No external authorizer hook for IMAP/ActiveSync/WebClient/folder access; only the mail-path static-route filter `R_ExternalFilterType` 3 (contract undocumented). Sync decisions into IceWarp ACLs instead (`integrations/rebac-sync`). Users can still share folders in WebClient.
[src: repos/icewarp-api-kb/docs/IWKB-011]
