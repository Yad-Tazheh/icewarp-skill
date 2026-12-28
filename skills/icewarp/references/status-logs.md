# Status node: logs, queues, sessions, statistics

Contents: 1. Logs (Status > Logs) | 2. Message Queue (Status > Message Queue) | 3. Sessions (Status > Sessions) | 4. Spam Queues (Status > Spam Queues) | 5. Statistics, Traffic Charts, Volume | 6. Account Statistics

Menu: Administration Console > **Status** (queues, logs, statistics; first stop for diagnosis). Items: Logs, Message Queue, Sessions, Spam Queues, Statistics, Traffic Charts, Volume, Account Statistics.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Status/Status.htm]

## 1. Logs (Status > Logs)
Fields: Log (service), Date, From/To (hh:mm:ss allowed), Filter (any substring: IP, time, thread ID, user; `;` = AND; press Load), Refresh, Load, Clear, **Delete** (deletes the shown logs), Save To File, Find, Explore (opens the log directory, set in Tools > Storage > Directories; on Linux read files there).
Filtering is disabled for: Instant Messaging Archive, IM Presence, VoIP (SIP), LDAP, ActiveSync, SyncML, WebDAV, Antispam Reports, PHP Error, WCS (conferencing). SMTP and IMAP logs show real client IPs of WebClient users.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Status/Logs/Logs.htm]

### Log line formats
- SMTP server session: `IP [threadID] date Connected` / `>>> reply` (we send) / `<<< command` (we receive) / `*** <from> <to> <count> <bytes> <time> OK` / `SYSTEM [id] ... Disconnected`.
- SMTP client (outgoing) session: lines tagged `Client session`; there `<<<` = remote server's replies and `>>>` = our commands (arrow meaning inverts in the client session, per the example).
- **Thread ID correlation**: take the `[ID]` from the SMTP log and search it in Mail Flow and Performance logs. Example: SMTP "Start of mail processing"; Mail Flow `SYSTEM [2770] ... HandleLocalMail Begin/End` 30 s apart; Performance `SMTP: :25 s. waiting for ThreadLock(3) UserStatisticsUnit_61` = delay caused by user statistics (can be disabled; page says in Status - Account Statistics).
- DNS failure signature: `Client session Connecting to 'host'` then `Could not connect to 'host(0.0.0.0)'` then Disconnected. Check System > Connection > DNS Server.
- Forward-old-mail job (u_forwardolderdays / WebClient > Options > Mail > Forwarder "Forward mail older than (Days)"): `SYSTEM [0000] 00:03:52 Forwarded mails older than 20 days from 'a@example.com' to 'b@example.net'`, just after midnight, in SMTP logs.
- Mailing list: the list message has an original ID; resent copies have new IDs, the original ID appears in the log.
- Antispam report log: `Challenge [0001] <time> <duration s> <active accounts> <active spam admins> <spam items> <quarantine items>`.
- Auto Clean actions: Mail Flow log, around midnight (see mail-service.md).
[src: .../Status/Logs/Example – SMTP Logs.htm, Example – Mail Flow Logs.htm, Example – Mailing List Logs.htm, Example – Forwarding Logs.htm, Example – Anti-Spam Report Log.htm (all under https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Status/Logs/)]

### 5xx troubleshooting (SMTP session log; "5" = not delivered)
"Server-local" settings are under Mail Service > Security.

| Reply | Cause | Remedy / variable |
|---|---|---|
| 500 5.5.1 Command unrecognized | bad/unsupported command, or telnet not allowed | Mail Service > Security > Advanced |
| 501 5.5.2 Domain name required | MAIL FROM without domain (client config) | |
| 501 5.5.2 Unbalanced | brackets/syntax | check command and `.dat` files |
| 501 5.5.4 Syntax error in parameters scanning | typo | |
| 501 5.5.1 HELO/EHLO requires domain address | blank/invalid HELO | |
| 501 5.0.0 Authentication canceled | | restart AUTH |
| 501 5.7.1 Message is too long | size limit | server/domain/user limits |
| 501 5.7.1 Permission denied | AUTH user differs from MAIL FROM; submission active and a **local** sender not using the submission port, or unauthenticated access to it; milter error at envfrom | "Reject if SMTP AUTH different from sender"; local senders use the submission port, or disable `C_Mail_SMTP_Delivery_MessageSubmission`; check filter |
| 501 5.7.1 Sender domain must exist | no MX for sender domain (the property text on 14.3.0.16 says MX too; the Security > DNS page says A record) | "Reject if originator's domain does not exist" / `C_Mail_Security_Protection_RejectMX` |
| 501 5.7.1 Sender IP must resolve | no rDNS | `C_Mail_Security_Protection_RejectrDNS` |
| 501 5.7.1 Sender refused by the DNSBL | listed | Security > DNS > Use DNSBL / `C_Mail_Security_Protection_DNSBL` |
| 501 5.7.1 Soft quota applied | over quota: receives but cannot send | |
| 502 5.5.1 Sorry, we do not support this operation | disabled operation | Security > Advanced |
| 503 5.5.1 Incorrect command sequence / Authentication already done / HELO/EHLO command required / already specified | protocol order | HELO requirement can be disabled or bypassed (Security > Advanced) |
| 504 5.7.6 Unrecognized authentication type | | |
| 530 5.7.1 Authentication required [AUTH] | | authenticate, or disable requirement |
| 535 5.7.1 Authentication credentials invalid (14.3.0.16 sends 535 5.7.8) | wrong user/password; milter auth action | |
| 550 5.1.1 User unknown; rejecting | domain rejects unknown accounts; not found on other distributed-domain servers | Domain > Options > Unknown accounts > Action |
| 550 5.1.1 User %s has invalid forward set and no mailbox | NULL mailbox, no valid forward | |
| 550 5.7.1 Access to recipient not allowed [SPF-SRS] | SRS hash failed on NDR | "Use SRS NDR Validation" / `C_Mail_SMTP_Other_SPFSRSNDRVerify` |
| 550 5.7.1 We do not relay | relay not allowed | authenticate / trusted IP |
| 550 5.7.1 We do not relay, account limits apply | account/domain/server limits | |
| 550 5.7.1 You have rights to send mail to local domains only | per-user option | Management > User > Options > "User can send mail to local domains only" |
| 550 5.7.1 Access not allowed | blacklist filter, or "Reject if originator's domain is local and not authorized" | |
| 550 5.7.1 Access to not allowed by rules | blacklist filter/rule or HELO/EHLO filter | bypass/whitelist |
| 550 5.1.1 Unknown local user / Unknown user; rejecting | unknown account | Management > Domain > Options > Unknown Accounts |
| 551 5.1.1 No such user found / No such mailing list found | not local | |
| 552 5.2.2 Mailbox has exceeded the limit | only when `C_Mail_SMTP_Other_FullMailboxPermanentError` set (else temporary 452) | quota at server/domain/user |
| 554 5.3.4 Message size exceeds fixed maximum | amount limit | Management > User > Limits; all 3 levels 0 = unlimited |
| 554 5.7.1 Permission denied | IP in a service's access deny list (System > Services > svc > Properties > Access; `C_System_Services_Firewall`); data sent before greeting; milter at connect | |
| 554 5.7.1 rules rejection | sender blacklisted; external filter; milter at eom | |
| 554 5.7.1 virus found | AV | false positive: Quarantine instead of Reject, or bypass |
| 554 5.7.1 content filter rejection / filter rejection | content filter | review filters |
| 554 5.7.1 spam filter rejection / spam rejection | antispam | tune, train Bayes, black/whitelist |
| (no code) Message deleted by filter | content filter | |
| 554 5.7.1 Maximal parallel connections from this IP reached | parallel limit | Intrusion Prevention bypass, or `c_mail_smtp_general_parallelipconnectionslimit` (0 = unlimited) |
| 554 Could not connect and send / Could not verify SSL connection / Permanent problems with remote server (got 4xx or 0) / while issuing MX query / Could not resolve target DNS | outbound client-session failures | check target server or DNS |
| 554 Too many hops | exceeded `C_Mail_SMTP_Other_MaxHopCount` | read Received: headers for loop |

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Status/Logs/Interpretation of 5xx Errors in Icewarp SMTP.htm]

## 2. Message Queue (Status > Message Queue)
- Server queues: **Outgoing** (Status column = priority queue), **Incoming**, **MDA**, **SMS**, **Retry**. Or view a user's Inbox/Spam folder (Account "..." + Mailbox). Double-click opens the message in a text editor.
- Filter: From/To/Subject expressions. Max Items: hard max 2000 (more may break the server).
- Buttons: Refresh, Delete (Ctrl/Shift multi), **Send Now** (force attempt), **Bounce Back** (stop trying, return as undeliverable), Whitelist, Blacklist (sender).
- Queue folders on disk (observed on 14.3.0.16): `mail/_outgoing/` with `priority_N/` subfolders created on demand, `mail/_incoming/`, `mail/_temp/`. The documented retry folder is `mail/_outgoing/retry/` (it appears when something waits there).
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Status/Message Queue.htm]

## 3. Sessions (Status > Sessions)
- Active: live sessions of all services (SMTP, POP3, IMAP, VoIP, GW, IM, FTP, Control...). Icons: `S` server session (we receive), `C` client session (we send); yellow active, green success, red failed. Double-click = session log (needs service logging on); save to file; **any session can be killed**. Shows transfer volume (SMTP/POP3/IMAP), current URL (Control), per-user connections.
- History (per service): red fatal error, green success, brown disconnected; double-click = log. In memory only, last 100 sessions, cleared at service restart (WebClient excepted: PHP sessions; shows non-logged-out ones because the file stays in `php\temp`; a closed browser stays active 15 min then moves to history).
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Status/Sessions.htm]

## 4. Spam Queues (Status > Spam Queues)
Common: filters (Sender, Owner=recipient, Domain), Max Items (higher = slower), Refresh.

| Tab | Content / actions |
|---|---|
| Quarantine | Sender, Subject, date, Owner, domain. Whitelist, Blacklist (sender), **Deliver** (without listing), Delete (Add inactive) |
| Whitelist | Add (Sender = **From header** address; Owner = user, domain, or `*` = all), move to Blacklist, Delete |
| Blacklist | Add (same fields), move to Whitelist, Delete |
| Greylisting | Sender, Owner, status Pending/Authorized/Expired, first attempt. **Authorize** (accepted only when the remote retries), Delete |
| Intrusion Prevention | Blocked IPs with expiry. Refresh, Add (CIDR/ranges; expiry per Antispam settings), Remove, Remove All Expired, Remove All. Reason codes: C content filter, I conn/minute, M oversize, R RSET, D DNSBL, A tarpit account, P unknown users, U manual, S spam score, Y relaying, L failed logins |

Blocked-IP troubleshooting: look here first, then Mail Service > Security > Intrusion Prevention.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Status/Spam Queues/Spam Queues.htm, Quarantine.htm, Whitelist.htm, Blacklist.htm, Greylisting.htm, Intrusion Prevention.htm]

## 5. Statistics, Traffic Charts, Volume
- **Statistics** (Status > Statistics): per service (dropdown): Server Connections, Client Connections, Server/Client Data Transferred, Antispam/Messages counters. A filter counter rises once per session per filter (several recipients, same filter = 1; different filters each count). SpamAssassin counter = messages SA scored non-zero (= times applied, not spam count). SNMP MIB: `<InstallationRoot>\doc\snmp-mib.txt`.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Status/Statistics.htm]
- **Traffic Charts**: service, category (e.g. "SMTP - Spam Refused #"), 1 Day/Week/Month/From-To, zoom by drag, Save As Image. Data: `.xml` files in `<install_dir>/status`.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Status/Traffic Chart.htm]
- **Volume**: Refresh computes current and previous volume for an account/group/domain (also Domains & Accounts > right-click > Display volume, or Accounts > Display volume). Walks all files: slow on big stores.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Status/Volume.htm]

## 6. Account Statistics
Enable: System > Logging > Services tab, or `tool set system C_Accounts_Global_Accounts_UserStat 1` (nothing recorded before that; can cause lock waits, see log example).
Chart tab: Filter (accounts/domains, `;`), Category, From/To (used with "Selection" period), Max Items, Refresh, Export To File, Save As Image. Export file: header line, one line per matching user, then an "unknown senders" line (only when filter empty: relayed/delivered for unknown senders), then totals (excluding unknown).
Export fields: Received/Sent/Sent Out Messages and Amount (Sent counts each recipient; Sent Out = external deliveries originated by the user, per recipient), Last Sent, Last Received, Last Login, Created (mailbox physically created, can differ from account creation), Messages Count/Amount (current mailbox).
List tab: ID, Last Login, Last IP, Last Host (needs Main Menu > Options > Resolve address in current view), Files #/size, Quota %, Received/Sent/Sent Out, Created.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Status/Account Statistics.htm]
