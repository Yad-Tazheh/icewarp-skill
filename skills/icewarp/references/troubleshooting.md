# G — Troubleshooting (symptom -> cause -> check -> fix)

Contents: Seen in the field (14.3.0.16) | SMTP, delivery and routing | IMAP / POP and mail clients | WebClient | WebAdmin / Remote Console | GroupWare and directory cache | ActiveSync | Outlook Sync | Antispam | Antivirus | Database | Certificates | License | IM / TeamChat / Documents / Conferences | Services, OS and logs

Headings without a KB symptom article say so instead of guessing.

## Seen in the field (14.3.0.16)
| Symptom | Cause | Check | Fix |
|---|---|---|---|
| Services misbehave or settings do not load after someone changed a setting on the command line | `tool.sh` or the PHP API was run as root and `config/settings.cfg` became root-owned | `stat -c '%U:%G %a' /opt/icewarp/config/settings.cfg`; `find /opt/icewarp/config -user root` | `chown` to the owner of the neighbouring files, restart the services, from now on `sudo -u icewarp` |
| PDF or other attachment opens blank in webmail | webmail was opened over http while the viewer links are https, so the frame policy blocks them | address bar, browser console (`frame-ancestors`) | open webmail over https, redirect http to https; OnlyOffice is not needed |
| XMPP clients cannot connect to 5222 on 14.3 | XMPP is served by the separate `xmppbridge` service, disabled by default on the studied server | `systemctl status xmppbridge`, `ss -lntp` | see "XMPP on 14.3" in `im-voip-sms-ftp.md` |
| `display system 'C_GW*'` prints nothing | wildcards are case-sensitive | use `'c_gw*'` | lowercase patterns |
| Reading `accounts.db` shows old data | the server was moved to MySQL/MariaDB and the SQLite file is a stale copy | end of `c_system_storage_accounts_odbcconnstring_real`: `;7;3` SQLite, `;3;2` MySQL | query the live database |
| Webmail or IceWarp breaks after an upgrade with SELinux enforcing | wrong file labels | `ausearch -m avc` | `restorecon -R /opt/icewarp` |

## SMTP, delivery and routing

### SMTP
- Logging: System > Services > General > SMTP log level "extended"; reproduce; Status > Logs > type SMTP.

| Symptom / log text | Cause | Fix |
|---|---|---|
| `535 5.7.8 Authentication credentials invalid` | wrong login | check credentials/client auth |
| `SSL: Handshake with client failed <IP>` | invalid cert or TLS version mismatch | install valid cert (System > Certificates, Let's Encrypt); check SSL port 465 in SMTP service properties |
| WebClient send: `503 5.5.1 Incorrect command sequence` after DATA | wrong default folder mapping | WebClient avatar > Settings > General > Default folders |
| `not delivered. Reasons:[Live=N,Blacklist], Action:DELETE` | sender blacklisted (incl. via "use IP reputation", Mail > Security > DNS) | Status > Spam queues > BlackList, delete |
| `421 4.7.1 Intrusion prevention active for [IP] [L]` | IP blocked; letter = reason code (F1 on Mail > Security > Intrusion prevention) | Status > Spam queues > Intrusion Prevention: delete IP; add to bypass (B) only if trusted |
| `MDA *** ... CONTENT-FILTER` / "not delivered" | rule or content filter | Mail > Rules (Rules, Content Filters tabs); give each a unique Title so it appears in logs; users also have own rules |
| `550 5.7.1 <a@..> Access to <b@..> not allowed` (local to local) | client not using SMTP auth / forced auth on 587 while using 25 | fix client SMTP settings/ports |
| disconnected right after connect to remote | remote blocks your IP / DNSBL | relay or routing below |

[src: https://support.icewarp.com/hc/en-us/articles/12115124344721-Troubleshooting-guide-for-SMTP-in-IceWarp]

#### Reading one SMTP session in the log
- Lines share a thread number in brackets, `[00007F...]`: filter by it to get one session. `<<<` = received by this server, `>>>` = sent by it.
- Order of a good session: connect > EHLO > STARTTLS, `220 2.0.0 Ready to start TLS` > EHLO again > AUTH, `Authentication [SMTP] - Result=...` (0 = failed) > MAIL FROM, `250 2.1.0` > RCPT TO, `250 2.1.5 ... Recipient ok` > DATA, `250 2.6.0` > QUIT, `221 2.0.0`.
- Summary line `*** <from> <to> 1 <bytes> <time> OK <id>` = accepted; `INCOMPLETE-SESSION` = ended before a mail was accepted. Take the `<id>` to the antispam log.
- "OK" in the session does not mean delivered: the MDA line later can still say `not delivered. Reasons:[...]`.
- After `AUTH LOGIN` the user name and password stand in the log as Base64, which is readable. Cut those lines before you share a log; change the password if you already did.
- 550-559 answers mostly concern the recipient address or a rejection by policy.
[src: https://support.icewarp.com/hc/en-us/articles/12115124344721-Troubleshooting-guide-for-SMTP-in-IceWarp , https://support.icewarp.com/hc/en-us/articles/115000725307]

#### Outbound routing / relay
- Mail > General > Delivery: "Use DNS Lookup" (DNS servers from System > Internet connection); "Use relay server" + "Deliver messages via relay server when direct delivery fails" as fallback; relay with auth `user:pwd@relay.example.com`, full-mail login `user%example.com:pwd@relay.example.com` (try `@` if `%` fails).
- Mail > General > Routing (Edit file): `example.com=%%alias%%@example.com;;relay.example.net` or `;;user:pwd@relay...`. Relay must trust your IP (Mail > Security > Trusted IPs & Hosts) if it is IceWarp. Restart SMTP, check logs.
[src: https://support.icewarp.com/hc/en-us/articles/4854932624785-Relay-server-DNS-lookup-and-SMTP-Routing-in-IceWarp]

### Delivery: `451 4.3.5 Requested action aborted: local error processing` (MDA log)
- Causes: dirs in System > Storage > Directories missing/no permission; disk full/corrupt; inbox missing; user near quota saving to Sent; Antispam Live rejecting outgoing (set AntiSpam > AntiSpam Live > Outgoing: "Outgoing bulk and suspicious spam message action" and "Outgoing confirmed spam message action" to "Add spam score").
[src: https://support.icewarp.com/hc/en-us/articles/360009985057-I-got-a-451-4-3-5-Requested-action-aborted-local-error-processing-error]

### Forwarding loops / rules
- Two users forwarding to each other loop. Fix: share folders instead, or rule: All messages AND NOT subject contains `Fw` -> Forward to (mails from other forwards are then also skipped; use redirect on the other side). [src: https://support.icewarp.com/hc/en-us/articles/25498692181521]
- Rules apply only to incoming mail; Content Filters (Remote Console only) to in and out. Rule order top-down; enable "Stop processing more rules". Server rules: Mail > Rules (RC) / Content rules (WebAdmin); domain: Management > domain > Rules. [src: https://support.icewarp.com/hc/en-us/articles/26416792006545 , https://support.icewarp.com/hc/en-us/articles/26286542860433]
- Mailing list made by admin not visible in WebClient "To": add it in Management > GAL > Members, then GroupWare > General > "Synchronize all GAL folders now". [src: https://support.icewarp.com/hc/en-us/articles/26341321399441]
- Stale autocomplete entry: delete from Contacts and matching mails in Sent (GAL entries need admin). [src: https://support.icewarp.com/hc/en-us/articles/23105982892561]
- Export black/white list: DB table `senders`, `SndAuthorized=0` (black) / `1` (white), filter `SndOwner`/`SndDomain` (antispam DB). [src: https://support.icewarp.com/hc/en-us/articles/115000314248]

### Limits / delivery rejections
- Oversize rejected: check user > domain > global limits and "Override global limits". [src: https://support.icewarp.com/hc/en-us/articles/25904728475793]

### Outlook recall loop
- IceWarp doesn't support recall; errors loop: restart SMTP module, delete and recreate the Outlook profile; disable cloud message recall in Exchange admin > Settings > Mail flow. [src: https://support.icewarp.com/hc/en-us/articles/25512841333137]

## IMAP / POP and mail clients

### Client connection problems (WebClient / Outlook Sync / IMAP)
- Auth fail: username format, password, SMTP auth on. TLS errors: valid cert, hostname, port (IMAP 993, SMTP 465/587). Not syncing: IMAP service on, firewall, client AV.
- Outlook Sync: Maintenance "Clean Mailbox", recreate profile, reinstall, check version (2021/2024/365 per this article), licence/permissions.
- Desktop mail clients cannot use ActiveSync (mobile only); macOS = IMAP + CalDAV + CardDAV.
[src: https://support.icewarp.com/hc/en-us/articles/46410555968145-How-to-configure-IceWarp-email-accounts-on-Windows-and-macOS]
- Admin access to a user's mailbox for debugging: user creates one-time link in WebClient Options > Accounts > Troubleshooting (passwords are never visible). [src: https://support.icewarp.com/hc/en-us/articles/26073310450449]

### Desktop Client autodiscover wrong (domain previously on another server) — windows/mac
- String value named after domain, data = autodiscover URL, in `HKCU\Software\IceWarp Desktop Client\Autodiscover` (the article's removal step names `HKCU\Software\eM Client\Autodiscover`; remove the value from the key where you added it, and look in the other one too). macOS: `plutil -insert ... ~/Library/Preferences/com.emclient.mail.client.plist`. [src: https://support.icewarp.com/hc/en-us/articles/43789106793233]
- Third-party .ics/WebDAV/FreeBusy URLs: WebClient > Help > Integrations tab. [src: https://support.icewarp.com/hc/en-us/articles/41067984765073]

### Mobile / macOS
- iOS 18+ native Mail: attachments stuck "Downloading/Tap to download" (Apple bug): toggle Protect Mail Activity / remote content, re-add account, or use eM Client/Gmail. [src: https://support.icewarp.com/hc/en-us/articles/37362645681553]
- macOS blocks app as malicious: right-click > Open. [src: https://support.icewarp.com/hc/en-us/articles/4560575582737]

## WebClient

### WebClient: missing mails/folders
- Chain: file system -> Directory Cache -> WebClient Cache. 1) Check files: Mail path (System > Storage > Directories) `{mailpath}/{domain}/{account}/{folder}`; if absent only backup helps. 2) Directory cache: all = System > Advanced > Directory Cache > Run Now; user = Management > domain > Users > user > Options > Refresh directory cache (debug: System > Logging > Debug > Directory Cache Extended; special chars in folder names can break it). 3) WebClient cache (14.1+): GroupWare > WebClient > DB settings, System > Tools > SQL Manager on that DB:
  `DELETE i FROM item AS i INNER JOIN folder on i.folder_id = folder.folder_id WHERE folder.account_id = 'user@example.com'` then `DELETE FROM folder WHERE folder.account_id = 'user@example.com'`; reload folders in WebClient. SQLite: rename user's `~webmail/cache.db`. (Deep Castle / 14.0.0.1-15: WCCM tool.) User must be logged out; restart services after.
[src: https://support.icewarp.com/hc/en-us/articles/24005999342609-Troubleshooting-missing-emails-in-IceWarp-WebClient]

### WebClient search
- Operators: `Subject:invoice*`, `From:*example.com`, `To:`, `Body:`, `After:2026-01-01`, `Before:`, `Has:attachment`; leading `*` slow; body search incomplete if full-text indexing disabled. [src: https://support.icewarp.com/hc/en-us/articles/47885331146129 , https://support.icewarp.com/hc/en-us/articles/47885117583377]

## WebAdmin / Remote Console

- No dedicated WebAdmin troubleshooting article among the 164. Related: API check and microservice "no access" below (IM / TeamChat / Documents); restart limits under Services.

## GroupWare and directory cache

- Collation errors on events/attachments: see Database. Enable groupware: see Services.

### Directory cache refresh stuck (>1 day; users see no mail)
- Weekly refresh default Fri before midnight; log Status > Logs (directory cache). Fix: System > Tools > SQL Manager > Directory Cache: `select * from directorycachejournal`, delete the unsuccessful row, restart all services, refresh WebClient cache.
[src: https://support.icewarp.com/hc/en-us/articles/23548395944849-How-to-stop-ongoing-Directory-Cache-refresh-in-IceWarp]

## ActiveSync

- No symptom article among the 164. Facts: database "eas" (cache-like, not needed in migration [src: https://support.icewarp.com/hc/en-us/articles/360016274658]), API `C_ActiveSync_DBConnection` / `C_ActiveSync_DBUser` / `C_ActiveSync_DBPass`; DB settings under GroupWare > ActiveSync; mobile devices find the server via Autodiscover; desktop clients cannot use EAS (see IMAP / POP).
[src: https://support.icewarp.com/hc/en-us/articles/360014065658-How-to-change-case-sensitive-DB-to-case-insensitive-for-MariaDB]
[src: https://support.icewarp.com/hc/en-us/articles/9049884944273-How-to-configure-Autodiscover-in-IceWarp]

## Outlook Sync

### Outlook keeps asking for the password (or login fails again and again)
No official article covers this symptom; the order below is put together from the settings the official pages describe, not tested in Outlook.
1. Password changed lately? Outlook Sync does not take over the new one: IceWarp Sync > Settings > Login credentials, type it again and tick Remember password. "Do not show login errors" on that page hides the reason.
2. Same login in WebClient. Fails there too: wrong or expired password, account disabled or expired (User > Options), or blocked by Login Policy after failed attempts (Unblock on the User tab; an old password saved in a phone or a second Outlook blocks it again). SMTP log line: `535 5.7.8` (`535 5.7.1` in the docs).
3. Username form: name only or full address depends on the login setting in Domains & Accounts > Policies > Login Policy.
4. Host and ports on the same page: IMAP 143 with STARTTLS or 993 with SSL; SMTP as set on the server. Certificate name must match the host name.
5. SSO in use: check `security.md`, "SSO: checks in order, and traps".
6. Still unclear: Logs > level Debug, repeat once, "Prepare logs from last two days".

### Outlook Sync (windows only)
| Symptom | Fix |
|---|---|
| Large mail shows headers only | Outlook Sync > Settings > Advanced > "Threshold for full download (MB)" bigger than message (+ "Apply threshold to already existing messages"), or Full sync |
| Folder out of sync | Folders view > right-click folder > Resynchronize (no new profile needed) |
| `ETnefUnknownMapiType ... Encountered unknown MAPI type: 72` / winmail.dat | disable TNEF (Advanced, on by default); sender: HTML format, "Convert to HTML" for external |
| Add-in won't load | add the VSTO system env var (not documented in text: its name is only in a screenshot); set `VSTO_SUPPRESSDISPLAYALERTS=0`, then Options > Add-ins > COM Add-ins to see error |
| `FileNotFoundException ... assembly 'office, Version=14/15'` | copy GAC_MSIL (14 or 15 zip) to `Windows\assembly` |
| `FileLoadException ... Access is denied` | fix rights on `%windir%\assembly\GAC_MSIL` or run GAC_MSIL_RESET.CMD |
| Sync problems with ESET | disable mail transport & mailbox protection, Outlook integration, exclusions; server with ESET: exclude 127.0.0.1 |
| Free/Busy period error "0 to 36 months" | tick "Publish at location", set 0, untick |
- Install: admin rights; VSTO 4.0 + Outlook PIA 2010 auto-installed; SmartDiscover else manual; "Test settings" required; STARTTLS 143 or SSL 993.
- Ports come from RC service properties; policies: GroupWare > Outlook Sync > Policies / domain / user > Policies > Outlook Sync. Local inner-server POP3 port must be >5000 if changed (stop inner server).
- Free/Busy URL `https://<host>/freebusy/?%NAME%@%SERVER%`; only 30 days shown: edit `$to = $from + 30` in `<install>/html/freebusy/index.html`.
- Licence: 1 activation per key; more: new key (Policies > Activation keys); free one: Help > Licenses > Manage license > deactivate.
[src: https://support.icewarp.com/hc/en-us/articles/26226256904849 , https://support.icewarp.com/hc/en-us/articles/25702095143697 , https://support.icewarp.com/hc/en-us/articles/12116739091985 , https://support.icewarp.com/hc/en-us/articles/11345534889233 , https://support.icewarp.com/hc/en-us/articles/4561419044113 , https://support.icewarp.com/hc/en-us/articles/4515631685393 , https://support.icewarp.com/hc/en-us/articles/360019543538 , https://support.icewarp.com/hc/en-us/articles/360011901337 , https://support.icewarp.com/hc/en-us/articles/360035441773 , https://support.icewarp.com/hc/en-us/articles/115000311287 , https://support.icewarp.com/hc/en-us/articles/360008073678]

## Antispam

### Antispam
- Logs: Status > Logs > Anti-Spam; set level Extended (System > Services > Anti-Spam). Format `'<from>' '<to>' 1 score N reason [layers] action X`. `Bypass=T` trusted, `Bypass=H` likely bulk, `Bypass=B` bypassed by B-list/content filter; `Live=Y/N`; `SPF_FAIL` from SpamAssassin. Reason codes in docs "Reason Codes".
- SMTP log `<sender>... Permission denied` / "blocked with antispam Action: Reject": look up same message in antispam log.
- Legit mail flagged by SPF: fix sender SPF, or bypass via Mail > Security > General > "B" next to "reject if originator's domain is local and not authorized".
- Spam getting through: lower "Score required to classify" (Anti-Spam > Action); word list Anti-Spam > Black&White List; content filter "message body matches words" -> reject/spam/quarantine; SpamAssassin "Configuration File"; RBL tab; WebClient Options > Mail > General: disable auto external images. Outgoing: General > Other "Process with full Anti-Spam" / "Do not process" (external gateway). Extensions: Anti-Virus > Extension Filters.
[src: https://support.icewarp.com/hc/en-us/articles/26354511067537 , https://support.icewarp.com/hc/en-us/articles/25601624816657 , https://support.icewarp.com/hc/en-us/articles/12458258204561]

#### Reading an antispam line, three examples
| Line (shortened) | Meaning | Do |
|---|---|---|
| `score 5.60 reason [SpamAssassin=4.10:(MIME_HTML_ONLY=0.10,SPF_FAIL=4.00,SPF_HELO_FAIL=0.00,HTML_MESSAGE=0.00),Other=1.50:Sender,Bypass=H] action SPAM` | SPF gave nearly all points: the sending IP is not in the sender's SPF | the sender repairs SPF; bypass only if you are sure |
| `score 9.10 reason [SpamAssassin=-1.90:(BAYES_00=-1.90,SPF_PASS=0.00,SPF_HELO_PASS=0.00),Other=11.00:Body=R,Live=Y] action SPAM` | SPF and Bayes were fine; the Live service and the body check gave the 11 points | look up Body=R in the reason codes; false alarm: whitelist or report |
| `score 6.00 reason [SPF=6.00,Live=N,ContentFilter=<name>,Bypass=B] action NONE` | it was spam, but a content filter of yours let it through | narrow that filter |

- A number after a name is points; 0.00 = seen, no effect. Refused mail: the SMTP log only shows `Permission denied` and `INCOMPLETE-SESSION`; the reason is in the antispam log at the same time.
- Update check in the same log: `Checking for a new update...`, `Applying new update done [1]` = success.
[src: https://support.icewarp.com/hc/en-us/articles/12458258204561-Antispam-log-troubleshooting-guide]

## Antivirus

### Antivirus (Sophos) not updating
- Check: license (expired disables updates); service: Services pane or `systemctl status icewarp-sophos` (`savdid -c /opt/icewarp/config/sophos/savdid.conf`); AntiVirus tab engine must be SOPHOS (disable others in API console); firewall (443 to https://sophos.icewarp.com). Last resort: delete `sophos` folder in install root and run latest installer over it, then "Update Now".
[src: https://support.icewarp.com/hc/en-us/articles/18374529058961-Antivirus-engine-does-not-update]

## Database

### Database
| Symptom / error | Cause | Fix |
|---|---|---|
| `Illegal mix of collations for operation 'UNION'` (Event/EventChat), WebClient "Database error or no value returned.", attachments/events fail (14.2) | collation mismatch | GW DB: `SHOW FULL COLUMNS FROM Event WHERE Field = 'EvnLocation'`, then `ALTER TABLE EventChat MODIFY COLUMN EvnLocation longtext CHARACTER SET <cs> COLLATE <coll>` |
| `SQLSTATE[22007] ... 1366 Incorrect string value ... latin_webclient.folder.name` | latin1 DB | backup; dump schema (`--no-data`) and data (`--no-create-info`) separately; `sed` latin1_bin->utf8mb4_unicode_ci, latin1->utf8mb4 on schema only; create utf8mb4 DB; import both |
| DB connect fails after MariaDB upgrade / "SSL Connection Error" | SSL default on | `ssl=0` / `skip_ssl` |
| "MySQL client library not found" (Windows) | DLL bitness swapped | 64-bit in System32, 32-bit in SysWOW64 |
[src: https://support.icewarp.com/hc/en-us/articles/36040122779025 , https://support.icewarp.com/hc/en-us/articles/360018891997 , https://support.icewarp.com/hc/en-us/articles/40718557294097 , https://support.icewarp.com/hc/en-us/articles/12955995409041]

#### Reset Directory / WebClient caches (missing mail or empty-content mail)
- Order: Directory cache first, then WebClient. UI: Management > domain > (Users > user >) Options > Refresh Directory Cache; server: System > Advanced > Directory Cache > Run Now.
- SQL (dircache DB): check `SELECT * FROM DirectoryCache WHERE search_path like '%example.com/user%'` (Windows `\`), then same with `DELETE`, then refresh; do with user logged out, restart services if stubborn.
- WebClient DB: first try `UPDATE folder SET uid_validity = 1 where account_id = 'user@example.com' and name = 'inbox';` (omit name for all); else delete `item` rows first (until 0 rows), then `folder`.
[src: https://support.icewarp.com/hc/en-us/articles/360013722178-Reset-the-Directory-and-WebClient-Caches]

## Certificates

### Let's Encrypt certificate not issued (red cross)
- Causes: ports 80/443 blocked; wrong DNS records (RC: Domains & Accounts > Management > domain > Information).
- Check: System > Services > General > Web log level Extended, create again (System > Certificates > Add Certificate), Status > Logs > Web > "Certification" section; test with Let's Debug.
[src: https://support.icewarp.com/hc/en-us/articles/39146963712657-How-to-troubleshoot-Let-s-Encrypt-Certificate]
- Bought certificate: one PEM `.txt` = certificate, private key, CA (in that order); `.pfx` not supported (article's openssl command builds a PFX, i.e. wrong direction; see security file).
[src: https://support.icewarp.com/hc/en-us/articles/16499781329041-How-to-install-an-SSL-certificate]

## License

### License
- Services failing (AV, AS, WebDocs, WebClient): revalidate license first; unreachable `licenseprocessor.icewarp.com`: telnet port 80; "Revalidation failure": rename `config/license.key`. [src: https://support.icewarp.com/hc/en-us/articles/23244720225937]

## IM / TeamChat / Documents / Conferences

### Documents / WebDocuments / Dashboard / microservices
| Symptom | Fix |
|---|---|
| After upgrade to 14.1.0.5 documents don't open/download | all URLs in System > Services > SmartDiscover must be `https://`; relogin |
| Security token error in WebDocuments | restart GroupWare service; recurring: support |
| "No access to your applications" / "no access screen" / app icon missing | check license; ports 443/80 to login/api/webui.icewarp.com, 443 documents/videoconf, UDP 10000 clients; cloud API must reach server |
| Cannot connect WebDocuments server | reactivate license (WebAdmin > Dashboard > Manage Subscription); API console `c_webdocuments_connection` correct and enabled, log level 4; SmartDiscover "TeamChat API URL" valid and reachable from WebDocs cloud; restart GroupWare, `sync_setup` must return status 1 |
- On-prem WebDocuments ended with EPOS; microservice needs a purchase then license reactivation; path shows in GroupWare > WebClient > WebDocuments.
- API check fails: 80/443 open both ways, nothing else on 443, telnet api/webui/login.icewarp.com 80/443, hostname resolvable externally, DNS records (RC: Management > domain > Information; WebAdmin: Users & domains > domain > Properties), SmartDiscover URLs use public hostname (SMTP/POP3 fields public host/IP), valid certs incl. autodiscover. Skip flags in ops file.
[src: https://support.icewarp.com/hc/en-us/articles/23641566603665 , https://support.icewarp.com/hc/en-us/articles/30296708812433 , https://support.icewarp.com/hc/en-us/articles/6808467126289 , https://support.icewarp.com/hc/en-us/articles/360018920898 , https://support.icewarp.com/hc/en-us/articles/23103286408849 , https://support.icewarp.com/hc/en-us/articles/24009090797457]

### Conferences
- Black window: F12 console. Licensed server creates `config/jitsicert.dat`; if missing, on Control restart it calls `https://jwt-global.icewarp.com/api/configure` (JitsiAutoConfig, license param `teamconferenceprovisioningservice`); see Maintenance log. [src: https://support.icewarp.com/hc/en-us/articles/28279908826897]
- macOS Chrome screen share: System Preferences > Privacy & Security > Screen Recording > allow Chrome, restart. [src: https://support.icewarp.com/hc/en-us/articles/25676920081681]

## Services, OS and logs

### Restarting modules
- Windows: RC System > Services, right-click > Restart Module / Restart All Modules.
- Linux: not from Remote Console (it connects over 80/443 and would drop): `/opt/icewarp/icewarpd.sh --restart control|SMTP|all`. Restart also binds new certificates.
- Module missing after license change: reactivate license (Help > License > Activate), then System > Services > Start (red = disabled); open its ports.
[src: https://support.icewarp.com/hc/en-us/articles/26374280668817-How-to-restart-modules-in-IceWarp]
[src: https://support.icewarp.com/hc/en-us/articles/360006805277-How-to-enable-Groupware-on-IceWarp]

### Linux connectivity (RedHat/CentOS)
- Check: `iptables -L`; postfix on 25 (`postconf mail_version`, `yum remove postfix`); `systemctl status firewalld`; nginx; apache on 80 (`lsof -nPi | grep ":80 (LISTEN)"`); SELinux in `/etc/selinux/config`. The article says remove firewalld and disable SELinux: **do not**. 14.3.0.16 was seen running with SELinux enforcing and firewalld on; open the ports instead.
[src: https://support.icewarp.com/hc/en-us/articles/24043204416913-Troubleshooting-IceWarp-communication-on-RedHat-CentOS]

### Logs (recommended levels)
- System > Services > General: SMTP Extended, Web Extended (cert creation, PHP workers), Antivirus Debug+, Anti-Spam Extended.
- Logging > General: retention days (cloud default 9, max 14); System maintenance log Extended (who changed what); Authentication log Extended (success/fail + IP).
- Logging > Debug: System performance (slow actions threshold), Mail flow (antispam detail), SQL (failures only), AD sync, Kerberos. Syslog: General > Syslog (IP, port).
[src: https://support.icewarp.com/hc/en-us/articles/39320524192401-Important-logs-in-IceWarp]

### Known issues (build 14.2.0.8, on-prem; page dated 2026-09-09)
| Text/symptom | Status |
|---|---|
| Deleting multiple emails in WebClient returns them to inbox | listed open |
| IceWarp Mobile documents: "Sorry, connection to server failed" | listed open |
| `Sevenzip: Error result (00000001) "Operation not permitted”` (system backup 7zip error) | listed open |
| `AS: Anti-Spam Live service 'ctasd' error: could not connect` / same for `'ctipd'` | listed open |
| "Illegal mix of collations" (opening/sending attachments, opening events) | see KB 36040122779025 |
| AD sync after migration: unknown account floods error log | listed |
| 14.1.0.17: 2FA setup "Verification error"; attachment issues | fixed in 14.2.0.x |

The page is about build 14.2.0.8 and lists ctasd/7zip twice: open in that build, and fixed "in version 14.2.0.X". On 14.3 treat a new case as a new problem. [src: https://support.icewarp.com/hc/en-us/articles/32614131987985-Known-issues-in-Epos-Gen-2]
