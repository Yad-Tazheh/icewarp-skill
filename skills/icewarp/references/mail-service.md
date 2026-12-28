# Mail Service (SMTP) reference

Contents: 1. End-to-end mail flow (as far as the pages support it) | 2. General > Delivery | 3. General > Spool Manager / priorities | 4. General > Advanced | 5. General > Routing | 6. ETRN Download | 7. Security | 8. Rules (Mail Service > Rules) | 9. Archive (Mail Service > Archive) | 10. SMTP reply strings (error catalog) | Retry and queue: names behind the dialog (14.3.0.16)

`.../` in source tags = https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/ (and the folders of the preceding full URL).

Menu root in the Administration Console: **Mail Service** (also written "Mail" in page text). Subnodes: General, Security, Rules, Archive, ETRN Download. Defaults: unless a line says "default" or "recommended", the source pages state **no default** (check on the live server). Unless said otherwise, pages describe the Admin Console UI. IceWarp uses 7-Zip (.exe/.dll) for archive operations.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Mail Service.htm] [src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Administration Nodes.htm] (left panel nodes: (+)/(-) or click/double-click to expand/collapse)

## 1. End-to-end mail flow (as far as the pages support it)

Individual steps are from the pages; the order within steps 1, 2 and 4 is inferred:
1. **Connect**: optional greeting delay; Intrusion Prevention (blocked-IP refusal, connection/parallel limits); DNSBL (can close immediately); rDNS check; policy banner / server title.
2. **SMTP session**: HELO/EHLO required (option) + `heloehlo.dat` filter; AUTH / trusted IP / POP-before-SMTP decide relay rights; port 587 submission (if enabled) requires AUTH; sender checks (local-but-unauthenticated reject, sender domain A record, AUTH≠sender); recipient checks; max recipients; max message size; hop count.
3. **Accept**: with MDA queue **off** (default) processing happens during the SMTP session (rejections given as 5xx to the sender; archive is written during SMTP processing). With MDA **on** the message is accepted first, stored in `<install_dir>/mail/_incoming`, processed later by N threads; a later refusal becomes a **bounce** to the sender.
4. **Filtering**: Antispam, IceWarp Antivirus, content filters, rules, external filters (DLL), routing.
5. **Delivery**: local mailbox; or remote via DNS MX lookup or relay server(s); same-domain messages are aggregated into one SMTP session.
6. **Queue**: five outgoing queues by priority 0-4 (4 fastest, each 2x the next lower). Priority from the message header, whether mailing list / backup domain / distributed domain, and whether it is a retry.
7. **Retry**: per the Retry Intervals list (page says by default 2 min / 10 min / 38 min); throttled mail waits in the retry queue; warning to sender after "Warning after"; abort + NDR after "Undeliverable after".

Operate on the queue: Status > Message Queue (Outgoing/Incoming/MDA/SMS/Retry; Send Now, Bounce Back, Delete); trace one message by the SMTP log thread ID across Mail Flow and Performance logs.

The order of anti-spam, antivirus and filter checks is in antispam-antivirus.md, "Order of all message checks". Queue directories on disk, and queue viewing: see status-logs.md.
[src: .../Mail Service/General/General.htm, Advanced.htm, Delivery.htm]

## 2. General > Delivery
Path: Mail Service > General > Delivery.

| Option | Meaning / notes |
|---|---|
| Use DNS lookup | Direct delivery via MX. DNS servers set in System > Connection. |
| Use relay server | Smart host(s). Forms: `host`, `user:password@host`, `user@domain:password@host`, `...@host:port` (non-25 port must be given). Several separated by `;`, tried in order. Contains clear-text credentials. |
| Public Hostname | Name used in HELO and authentication to other servers. Must not be blank; should match DNS, IP should have PTR. Same value as System > Services > SmartDiscover > Public Hostname (linked). |
| Deliver messages via relay server when direct delivery fails | Only with Use DNS lookup plus a relay defined. **Overrides local SMTP retry intervals**: the relay's retry settings apply. |
| Max message size | Limit for send and receive; recommended 20 MB. Base64 adds ~30% (for 10 MB attachments set 13 MB). Non-zero user or domain limits replace it only while "Override global limits" is checked (Domains and Accounts > Global Settings > Domains); unchecked = this limit applies to everyone. Precedence: domains-accounts.md section 3. WebClient uploads (SmartAttach, groupware files) use `icewarp/php/php.ini` `upload_max_filesize = 2048M` (default 2 GB) instead. |
| Delivery reports | User-visible statuses: Delivered (local only), Sent (sent/relayed), Queue (deferred), Error (bounced). WebClient: composer > Options > Show Delivery Report. DSN strings `stDeliveryNotification`, `stRelayed`, `stDeliveryProblems`, `stCouldNotSend` accept `%s` = subject. Disable DSN with `c_mail_smtp_other_disable_dsn` (13.x+). |

### NDR section
| Option | Meaning |
|---|---|
| Undeliverable after | Value+unit; after it, delivery is aborted. |
| Warning after | Value+unit; sender warned, delivery continues. It goes by time, not by attempts: `c_mail_smtp_delivery_undelivwarning` is in minutes, and the text in the 14.3.0.16 SMTP program is "message still undelivered after %s minutes". The page's "third unsuccessful attempt" only fits the default retry times (2 + 10 + 38 minutes). |
| Report alias / Report name | From: header of system reports (undeliverable, disk monitor...). |
| Bad mail | Recipient(s) (`;`) of NDRs when the original sender can't be determined. |
| Return truncated message | Attach about 4 KB of the original (headers, maybe part of body). |
| Send information to administrator | Copy all undeliverables to primary domain administrator. |
| Bounce back messages | `All Senders`; `Local senders only` (bounces only for local senders; the page repeats the "all senders" text here by mistake, its own MDA advice and the console label say local); `Disabled`; `Validated senders only` (SPF and maybe MX checked at the last step; failing sessions get header `DontBounce: 1` in the `_outgoing` file, so no NDR in any mode). Recommended with MDA: Local senders only (backscatter). |
| Retry Intervals | List (Add/Edit/Delete/Up/Down), each interval counted from the previous attempt. Default shown in text: 2 / 10 / 38 min. |

Exclude IPs/domains from bounces: create `icewarp/config/smtpbouncebackbypass.dat` (same syntax as `spambypass.dat`, see Antispam > General > Other).
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/General/Delivery.htm]

## 3. General > Spool Manager / priorities
- Independent mails to the same target domain share one SMTP session; per-minute limits to and from a domain (Advanced tab).
- Normal mail is prioritized over mailing lists, backup domains, distributed domains, and "any entries" (sic). Mailing-list/backup-domain mail shows priority 1 or 2; on retry it shows 0.
- Current priority visible in Logs > Message Queue.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/General/General.htm]

## 4. General > Advanced

### IMAP / MDA
| Option | Meaning |
|---|---|
| Enable full text search | FTS in WebClient. |
| Processing incoming messages in MDA queue | Use MDA queue (off by default). Only for high traffic / heavy AS+AV. A huge queue (e.g. >13,000) can stop SMTP working; add threads, or run smtp.exe/systray from command line (service start timeout is 30 s, a command-line run has none). Windows wording. |
| Use MDA queue for internal message delivery | Internal mail (bounces, server messages, Account Forwarder...) goes through MDA and therefore through filters, rules, AS, AV. |
| Maximum number of simultaneous threads | Threads for incoming processing; non-zero means messages are stored to the incoming folder and the session is closed (no sender timeouts/duplicates). Recommended 8 for non-high-load. |

MDA side effects: local-to-local forwarding is not logged unless local MDA is on; with MDA, `<install_dir>/mail/_incoming` is used instead of the directory in System > Storage > Directories (local MDA changes folders only for local mail); auto-responders are always back-scattered either way; late rejections become bounces; routing may relay local mail (see Routing).

### SMTP
| Option | Meaning |
|---|---|
| Maximum SMTP hop count | Reject when the message passed more servers (loop protection). |
| Maximum SMTP server recipients | Max recipients accepted in one session/message. |
| Maximum SMTP client recipients | Max recipients per outgoing session; more are split into several sessions. |
| Exceptions | Per target domain override of client recipients. |
| Max messages sent to one domain per minute | Throttle per remote domain; excess waits in retry queue. 0 = no limit. Exceptions dialog: per domain; `;`-separated domains share one limit. |
| Max messages sent from one domain per minute | Same per sender domain. To limit only one domain: leave global 0 and add an exception (the text calls this limiting "incoming connections"/client sessions per minute: UNCLEAR). |
| Enforce TLS/SSL on secondary SMTP port | Force TLS on 587. Warning: with `c_mail_smtp_delivery_messagesubmission` + `c_mail_smtp_delivery_enforcetlsonsecondarysmtpport`, PHP mailer can fail (no STARTTLS support). |
| Use TLS/SSL | Use TLS to remote servers when they support it. (Client STARTTLS uses port 25; implicit SSL uses the SSL ports.) |
| Hide IP address from Received: header | Hides internal topology. |
| Add rDNS result to Received: header | PTR lookup per incoming mail; can severely hurt performance. |
| Add Return-Path header | Debugging aid. |
| Dedupe email messages | One copy per end user (aliases, several lists/groups). Unusable together with WebClient "Bounce back for failed recipients" (Tools > Administrator Options > Mail > General): duplicates. **Data loss**: do not use with a standard domain + static route forwarding to a relay + catch-all forwarding to that route. |

### Header/Footer
`Active` + `Header/Footer` button (server-wide; per domain via Domain > Options > Header/Footer, only if enabled here). Fields: Header text file, Header HTML file, Footer text file, Footer HTML file, Top reply text file, Top reply HTML file (full paths; HTML files must be `.htm`/`.html`), Configure Top Reply Delimiters (lines `command = value`; commands `fullmatch`, `startswith`, `contains`, `regex`). Apply to: Local to local, Remote to local, Local to remote, Remote to remote. HTML: only `<BODY>` content; give both HTML and text files; vCard variables allowed (list in example directory `variables.dat.html`).
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/General/Advanced.htm]

## 5. General > Routing
Redirects by recipient (or sender) and can send via another host. Table columns Source / Destination / Hostname; Add, Edit, Delete, reorder arrows, **Edit File** = `redirect.dat` (Comments button shows examples).

| Field | Meaning |
|---|---|
| Source | Address or domain to match/replace. |
| Destination | Address or domain replacing it. Variables `%%alias%%`, `%%domain%%`, `%%current_recipient%%`. |
| Hostname | `[user":"password@]hostname [":" port]`: route through that host, optional SMTP AUTH, optional port (e.g. `user@example.com:passwd@relay.example.com:586`). Bypasses DNS lookup. Credentials in clear text, treat `redirect.dat` as secret. |
| Match sender instead of recipient (Sender is Source) | Route by sender. |
| Sender must be authenticated | SMTP AUTH required. |
| Local sender only / Local recipients only | Restrict. |
| Skip rules | Don't run rules on routed mail. |

File form for "send a whole domain to another server": `example.com=%%alias%%@%%domain%%;12;relay.example.com` (the number is a sum of flags, from the shipped `examples/redirect.dat.html`: 1 = recipient must be local, 2 = redirect regardless of filters, 4 = sender must be authenticated, 8 = match the sender instead of the recipient, 16 = sender must be local. So `12` = authenticated senders of that domain, matched by sender).
Gotcha: with MDA on, a route may relay local mail too; add a rule above it with Source = Destination = the domain, blank server, no options.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/General/Routing.htm]

## 6. ETRN Download
Fetch mail held on remote servers (ETRN / ATRN). Fields: Active; Add/Edit/Delete; Schedule; Download Now. Item: Description, Hostname (name/IP, optional port), Domain, User, Password (domain/user/password for authentication), ATRN checkbox (default mode is ETRN; use ATRN if the remote requires it).
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/ETRN Download.htm]

## 7. Security

### 7.1 Security > General
| Option | Meaning |
|---|---|
| POP before SMTP (Min) | IP with a successful authenticated POP/IMAP login may SMTP-send like AUTH for N minutes. |
| Reject if originator's domain is local and not authorized | Local sender must use AUTH, trusted relay IP, or POP-before-SMTP. Whitelist and blacklist are **skipped** when the sender claims to be local but the session is neither authenticated nor from a trusted IP; only API `SpamSkipBypassLocalUntrusted` turns that off (bypass reason code H). Breaks users forced through other SMTP (hotels, ISP). |
| Trusted IPs (Add/Edit/arrows/Edit File) | Accepted without auth. CIDR, ranges (`192.0.2.1-50`), masks, hostnames. Needs "Whitelist trusted IPs and authenticated sessions" (Antispam > White & Black List > Whitelist > Advanced); the same list then bypasses Antispam. |

**Submission port (RFC4409), to force authenticated client sending on 587 while 25 stays for server-to-server:**
1. `tool modify system c_mail_smtp_delivery_messagesubmission 1`
2. Set SMTP service **2nd basic port** to 587 (System > Services > General > SMTP dialog > Properties). Only works as the 2nd basic port.
3. Tell clients to use 587.
4. Because WebClient authenticates, change its SMTP server field to `mail.example.com:587` (Console > WebClient > General); same for EAS and spam reports.

With it on, MAIL FROM an existing local account is permitted, but a non-existent local alias is still rejected: use bypass file `<install_dir>/Config/submissionbypass.dat` (standard bypass syntax, `l:` = local sender).
Unauthenticated WebClient operations (login screen, reports): add `<smtp_user>` and `<smtp_pass>` to `<install_dir>/config/_webmail/server.xml`, or keep localhost/127.0.0.1 in trusted hosts (default).
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Security/General.htm]

### 7.2 Security > DNS
| Option | Meaning / bypass file |
|---|---|
| Use IP Reputation | Allow/block by sender IP; `iprepbypass.dat` |
| Use DNSBL | DNSBL check; bypass button (IPs, domains, addresses); `rblbypass.dat` |
| Close connections for DNSBL sessions | Drop listed IPs immediately |
| Host | DNSBL server list (each adds latency) |
| Reject if originator's IP has no rDNS | Needs PTR; `rdnsbypass.dat` |
| Reject if originator's domain does not exist | Sender domain must have an A record; `mxbypass.dat`. The property behind it, `c_mail_security_protection_rejectmx`, reads "Reject if orig's domain has no MX rec" on 14.3.0.16, and the 5xx page also says MX; only this page says A. Make sure the sender domain has an MX record |
| Enable SRS | Rewrites MAIL FROM for forwarded mail (SPF). Uses the **primary domain**; to avoid that, also enable "Use domain IP address for outgoing connection" (Domains and Accounts > Global Settings > Domains > Other) or `C_Accounts_Global_Domains_IPAddress` = 1 |
| Use SRS NDR Validation | Drop incoming bounces without a valid SRS hash |
| SRS secret key | Any passphrase; must not be blank |
| B button (SRS) | `srsbypass.dat` |
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Security/DNS.htm]

### 7.3 Security > Advanced
| Option | Meaning |
|---|---|
| Greeting delay for new SMTP connection (s) | Delay before the banner (greylisting is in Antispam). |
| Reject if SMTP AUTH is different from sender | |
| Use global level POP before SMTP | Apply POP-before-SMTP (minutes from Security > General) with AUTH rights. |
| Relay only if originator's domain is local | |
| Require HELO/EHLO | Page says it should be enabled. |
| Use HELO/EHLO Filter | `heloehlo.dat` (syntax in its comments); "B" = bypass. |
| SMTP Policy Banner | Text shown to connecting clients (examples in file). |
| Server Title | Replace the default server identification. |
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Security/Advanced.htm]

### 7.4 Security > Intrusion Prevention (tarpitting)
Blocks IPs with suspicious behaviour. Authenticated sessions are mostly unaffected (exceptions: connections/minute, RSET, since RSET drops auth). Authenticated or trusted-IP sessions bypass even with an empty bypass file. Early-stage rules can't use bypass conditions that need later data (e.g. Local Sender cannot bypass failed-login blocking). Values in the page's screenshot (86 connections, 5 unknown users, 5 RSET, score 5.5, 100 MB, 30 min) are **examples, not defaults**.

| Option | Meaning |
|---|---|
| Process SMTP | Enable for SMTP |
| Process POP3/IMAP | Enable for POP3/IMAP (only the General-section rules) |
| Block IP with N connections in 1 minute | General |
| Block IP exceeding N failed logins | General |
| Block IP exceeding unknown-user delivery count | SMTP |
| Block IP denied for relaying too often | SMTP |
| Block IP exceeding RSET count (per session) | SMTP |
| Block IP exceeding message spam score | SMTP |
| Block IP listed on DNSBL | SMTP |
| Block IP exceeding message size | Closes as soon as the threshold is received, then blocks (unlike normal max size) |
| Max number of parallel connections | Variable `MailServer.ParallelIPConnectionsLimit`; 0 = unlimited; button for unlimited IPs/ranges |
| Amount of time for IP to be blocked | minutes/hours/days |
| Refuse blocked IP address | Stored in DB, further connects refused. Enable this and/or "Close blocked connection" |
| Close blocked connection | Close intrusive connections; new ones refused for the block time |
| Close all other connections from the blocked IP immediately | |
| Cross session processing | Accumulate stats across connections for the block time (pointless for spam score, DNSBL, size; connections/minute does it automatically) |
| Blocked IPs button | Opens the Intrusion Prevention queue (unblock there) |

Reason codes: `C` content filter; `I` connections/minute; `M` oversize; `R` RSET; `D` DNSBL; `A` tarpit account; `P` unknown users; `Y` relaying; `S` spam score; `U` manual (console); `L` failed logins.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Security/Intrusion Prevention.htm] [src: .../Mail Service/Security/Security.htm]

## 8. Rules (Mail Service > Rules)
- **Rules** apply to received messages only; **Content Filters** can apply to received and sent. For plain keyword blocking prefer Black & White Lists. External filters for own code. Which logs show hits: "Mail flow, queue and processing" debug logs (System > Logging > Debug).
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Rules/Rules.htm]

### 8.1 Rules tab (also per domain/user level)
Active; Add, Edit, Copy, Delete (CTRL multi-select), up/down, Edit file (strict text format; a mistake can reject good mail), "B" bypass, select all (SHIFT range). Rule dialog: Conditions (several; double-click to add same one twice), Actions, `!` negate, move, X delete, Title.

Conditions: From / To / Subject / Cc / Reply-To / Date header matches; priority is; is spam; size (greater/lower, kB/MB/GB); body matches (performance cost); custom header (format `<header>:<string>`, e.g. `MyHeader:a;b;c`); any header; attachment name; contains attachment; Sender; Recipient; sender/recipient local/remote (Ignore / exists / does not exist, Member of: local accounts only); sender IP; rDNS; sender IP trusted; spam score >/<; SMTP AUTH; All messages.
String functions: contains value from list (`;`), Matches (RegEx), Starts with, Ends with, Equals, value from file/pattern (one per line), Match case, Match whole word.

Actions: Send message (From/To/Subject/Text); Forward to address (also `sms:<number>`, `xmpp:<jabberid>`); Copy to address (several `;`); Move to folder (`%%Extension%%` delivers to the folder named in `user:%%folder%%@example.com`; `:` separator changeable via API); Copy to folder; Encrypt (needs `cert.pem` in the user's mailbox folder); Set priority; Set flags; Edit message header (add/edit/delete; header name must end with `:`; server variables like `%%sender%%`); Accept/Reject/Delete/Spam/Quarantine (default Reject); Stop processing more rules.
Forward sends the message as-is (without content-filter changes); Copy sends it after changes (provided internal MDA is enabled).
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Rules/Rules - Main.htm]

### 8.2 Content Filters
Server-level; restrict by users/domains through conditions. Page shows three predefined filters. `Active` (global) plus per-filter checkbox; Thread pooling (max threads; 0 = unlimited; use to cap CPU); Add/Edit/Delete; order = top first (CTRL+Add inserts above selection); Export/Import XML (backup, move between servers). Bypass: `IceWarp/config/cfbypass.dat`, syntax in `IceWarp/examples/bypass.dat.html`.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Rules/Content Filters/Content Filters.htm]
Rule dialog: Conditions, Actions, Description, Title. Conditions default to AND; click the word to toggle OR; `(` `)` brackets; `!` negate; arrows move; X delete.
[src: .../Content Filters/Adding a New Filter/Adding a New Filter.htm] [src: .../Adding a New Filter/Filter Description.htm]

**Header vs envelope**: From/To conditions = message **headers**; Sender/Recipient conditions = SMTP envelope. Variables: `%%From%%`, `%%From_Email%%`, `_Alias`, `_Domain`, `_Name` (same for `%%To%%`); `%%Sender%%`, `%%Sender_Email%%`, `_Alias`, `_Domain` (same for `%%Recipient%%`). SMTP log line shape: `IP [session-id] date >>> server reply` / `<<< client command` / `*** <from> <to> 1 size time OK`.
[src: .../Rules/Content Filters/Understanding SMTP.htm]

**Conditions** (beyond the Rules set):
| Condition | Notes |
|---|---|
| From/To/Cc/Subject/Reply-To/Date header, custom header, any header | To/Cc/Recipient/Attachment support multiple-item matching |
| Priority is / Is Spam / Size (>,<; kB/MB/GB) | |
| Body matches | "Parse XML" strips HTML tags; put a size condition (e.g. <50 kB) first |
| Attachment name matches | |
| Strip Attachment where name matches | removes matching attachments |
| Rename Attachment where name matches | `newstr;oldstr` replaces substring (`dog;cat`); `*.ex_;.exe` appends the extension to every name **containing** `.exe` |
| Contains attachment / Charset matches | |
| Sender matches | for "Starts with" include `<`, e.g. `<john` |
| Recipient matches | same note |
| Sender/Recipient local/remote | account exists / does not / member of |
| Sender's hostname matches | page: checks sender and recipient |
| Violates RFC2822 | pick from five common violations |
| Execution of application | gets message file path as argument; output 0 = not met, non-zero = met |
| Sender IP / rDNS matches | |
| Sender IP listed on DNSBL | server (else all from AS > SpamAssassin > RBL); regex on the answer (else any answer matches); add "NOT SMTP AUTH". To act on listed mail yourself, disable server DNSBL/RBL. For list.dnswl.org the regex `127.0.\d+.3` of the page is right and its text is wrong: the last number is the trust, 0 none, 1 low, 2 medium, 3 high [src: https://www.dnswl.org/?page_id=15] |
| Session is trusted / SMTP AUTH | |
| Spam score >/< | max score 10 (">10" is never true. The page also says "<10" is always false, which is plainly wrong for a normal comparison: most mail scores below 10) |
| Bayes score % / Scanned by Antivirus (four results; cannot require both virus and no virus) | |
| Local time meets criteria | date range + weekdays + hours, server time |
| SQL returns records | DB connection + query; true if any row |
| All messages | |

String dialog functions: Contains list of strings (`;`), Regex, Contains string (server variables allowed), Starts with, Ends with, Is string, Contains list from file/pattern (one per line; patterns from System > Advanced > Patterns); NOT, Match case, Match whole word.
Multiple items (content filters only): `Convert to single string` (default; all joined as `<a@d1>;<a@d2>;`), `All items match`, `At least one item matches`. With NOT: single string and All items give "no match" when one recipient contains the string; At least one gives match.
Attachment allow-list recipe: Recipient matches `user1;user2` (single string) AND NOT Attachment name `.doc;.pdf` (at least one) → Reject + Stop.
[src: .../Adding a New Filter/Filter Conditions.htm]

**Actions** (several allowed):
| Action | Notes |
|---|---|
| Accept/Reject/Delete/Spam/Quarantine | |
| Stop processing more rules | |
| Forward / Copy to email address | `;` list; `%%Forward_local_recipients Host%%` sends unchanged to another server and keeps the local copy. Forward = unchanged; Copy = after CF changes (needs internal MDA) |
| Move to / Copy to folder | disk path `<path>`; `<folder name>` in each local recipient's mailbox; `<email_address:folder_name>` for one account; works only if recipients have the folder |
| Encrypt message | incoming only; recipient cert uploaded (WebClient > Options > Security > Certificates) |
| Respond with message / Send message | From/Subject/Text or file; Email, IM or both / To, type text/HTML/attachment |
| Edit message header | add/remove/change, server variables (`Subject: [X] %%Subject%%`) |
| Set priority / flags | |
| Add score | negative allowed; message re-evaluated for spam |
| Execute application | Executable, StdCall, Cdecl, URL. URL: 2xx TRUE, 5xx FALSE, 301/302 follow, other 3xx FALSE, 4xx FALSE except 401/407 with credentials in URL (retried) |
| Add header/footer | files |
| Strip all attachments / Extract all attachments to directory | IDP package extraction and overwrite optional |
| Perform SmartAttach | |
| Add text to a file | custom logs; variables; option new file each time |
| Respond with SMTP message text | numeric code + text |
| Fix RFC822 message | page recommends instead deleting violators + stop |
| Block sender's IP address | via Intrusion Prevention for a time (reason C) |
| Execute SQL statement | |
| Skip archive | |
[src: .../Adding a New Filter/Filter Actions.htm]

### 8.3 External Filters
DLL modules (Windows wording) loaded in memory and called for each received message. Add/Edit/Delete/reorder (top first); "B" bypasses senders/recipients/domains/IP ranges. Fields: Title, Module, Message (used with a predefined prefix if no SMTP message), SMTP Message (SMTP reply when caught), Enabled.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Rules/External Filters.htm]

### 8.4 Auto Clean (mailbox maintenance, runs every midnight)
Log: Status > Logs > Mail Flow (filter by time). Rule list: Active checkbox, Add/Edit/Copy/Delete, order, Export/Import XML, select all, **Run Now** (all or selected).
Conditions: size greater than; older than (days) (both apply to all users); resides in folder (specific disk folder / folder in each recipient mailbox e.g. Trash / folder of a specific account, else all users; "Apply recursively"); belongs to owner (account or domain).
Actions: Delete; Forward to address; Move/Copy to folder; Move to archive; Copy to archive (by Date: header and owner; uses archive directory, trailer path, forward-to; **ignores** Active, exclude spam/RSS and message-type settings, so archives even when those would forbid; Copy to archive re-copies on every run, use only manually); Title.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Rules/Auto Clean.htm]

## 9. Archive (Mail Service > Archive)
Messages stored as `.imap` files with Seen flag; SMS archived automatically; the archive can be linked to a public folder; users see a read-only "Archive" folder over IMAP/WebClient (no delete/flag/read change). Structure examples: `<Archive>\Inbox\2014-04\`, `<Archive>\Sent\2014-05\`, `<Archive>\2014\`.

| Option | Meaning |
|---|---|
| Active | Turns archiving on (`c_system_tools_autoarchive_enable`, "Enable Auto archive"); the page prints the text of the next field here |
| Archive to directory | Fast local disk or iSCSI/SAN; slow SMB slows SMTP because writing happens during SMTP processing (with UNC, enable MDA so mail is received before archiving). A local path works: 14.3.0.16 on Linux has `/opt/icewarp/archive/` in `c_system_tools_autoarchive_path`. The page's "UNC, no drive letter" only makes sense for a network share, where the service does not see mapped drives. |
| Directory trailer path | Directory before inbox/sent; blank or date variables; recommended `yyyy-mm` |
| Integrate archive with IMAP folder | Show Archive folder (auto in WebClient; subscribe in other clients) |
| Archive messages | Received+sent to Inbox/Sent; Received to Inbox; Received+sent to root (mailbox root, no subfolders); Received to root; Deleted messages (page says "four options" but lists five) |
| Forward archived messages to | `;` list, local or external |
| Do not archive spam / RSS | exclude |
| Delete messages from archive older than (Days) | pruning |
| Backup deleted messages to file | standard ZIP; name may contain `yyyymmdd`; relative paths: extract to top mail dir with folder names |
| Password protection | for the backup file |
| Delete Backup files older than (Days) | 0 = keep. Deletes **all files with the same extension** by timestamp: use a dedicated directory |

Compatibility: old archive kept; POP3 `.tmp` files are not in the new IMAP archive; old structures show as unread.

**Archivist access:** create a group with a public folder (Management > domain > Groups); remove `<install_dir>/mail/<domain>/<group_folder>`, then link it to the archive: Linux `ln -s /opt/icewarp/archive /opt/icewarp/mail/example.com/groupfolder` (link must not exist); Windows `junction.exe <junction dir> <target>`; refresh the directory cache; Group > Group tab > Permissions > Folders, grant archivists (need not be members). Scope: whole server, domains, users/groups.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Archive/Archive.htm] [src: .../Archive/Mail Archive.htm]

## 10. SMTP reply strings (error catalog)
`%s` = variable text; enhanced status codes in names. For 5xx interpretation see the Status > Logs page (status-logs.md) and https://esupport.icewarp.com/index.php?/Knowledgebase/Article/View/12/0/interpretation-of-5xx-errors-in-icewarp-smtp

| Code | Text | Enhanced code |
|---|---|---|
| 221 | `%s closing connection` |2.0.0 |
| 235 | `Authentication successful` |2.0.0 |
| 421 | (too bad commands) / (tarpitted) / `%s... %s` (temporarily not allowed sender) |4.0.0 / 4.7.1 |
| 450 | `ATRN request refused` |4.0.0 |
| 451 | `Requested action aborted: local error processing` / `...quarantine error processing` / `Please try again later` / greylisting |4.3.5 / 4.7.1 |
| 452 | `Too many recipients` / `%s Mailbox has exceeded the limit` |4.5.3 / 4.2.2 |
| 453 | `You have no mail` |4.0.0 |
| 500 | `Command unrecognized: "%s"` |5.5.1 |
| 501 | `%s... Domain name required` / `Unbalanced "%s"` / `Syntax error in parameters scanning` / `HELO/EHLO requires domain address` / `Authentication cancelled` / `%s... %s` (sender not allowed) |5.5.2 / 5.5.4 / 5.5.1 / 5.0.0 / 5.7.1 |
| 502 | `Sorry, we do not support this operation` |5.5.1 |
| 503 | `Incorrect command sequence` / `Authentication already done` / `HELO/EHLO command required` / `HELO/EHLO already specified` |5.5.1 |
| 504 | `Unrecognized authentication type` |5.7.6 |
| 530 | `Authentication required [AUTH]` |5.7.1 |
| 535 | `Authentication credentials invalid` | `535 5.7.8` in the 14.3.0.16 SMTP program; the 5xx page prints 5.7.1 |
| 550 | we do not relay (`%s...%s`, optionally `, account limits apply`) / `You have rights to send mail to local domains only` / unknown local user / `%s User unknown; rejecting` / `No replies to %s are accepted; rejecting` / `Access to %s not allowed` (+`[SPF-SRS]`, `by rules`, `by rule %s`) / permission denied |5.7.1 / 5.1.1 |
| 551 | `No such user found` / `No such mailing list found` |5.1.1 |
| 552 | `message size exceeds` (the 5xx log page also lists `Mailbox has exceeded the limit` as 552 when `C_Mail_SMTP_Other_FullMailboxPermanentError` is set) |(none in string; 5xx page 5.2.2) |
| 554 | permission denied (session) / `Message size exceeds fixed maximum message size` / `virus found %s` / `content filter rejection` / `rules rejection` / `spam rejection` |5.7.1 / 5.3.4 |

Success replies: `250 %s... Sender ok`, `250 %s... %s` (recipient), `250 ... bytes received in %s; Message id %s accepted for delivery`.
[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/SMTP Errors.htm]

## Retry and queue: names behind the dialog (14.3.0.16)
- `c_mail_smtp_delivery_undelivwarning` and `c_mail_smtp_delivery_undelivafter`: warning and give-up time, both in **minutes**. `c_mail_smtp_other_noretryqueue`: do not queue at all. `c_mail_smtp_delivery_retrysmtp`: retry with SMTP when ESMTP failed.
- The Retry Intervals list itself has **no** `c_` property. The SMTP daemon knows a file `interval.dat`, which is probably where the dialog stores it (inferred from the name; the file did not exist with default values). Change it in the console or WebAdmin, not by hand.
- On disk: `mail/_outgoing/` and its `priority_N/` folders. In the UI: Status > Message Queue. In the log: `logs/sYYYYMMDD.log`, search for the recipient, then follow the thread ID.
