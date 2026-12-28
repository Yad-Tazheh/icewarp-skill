# Antispam, antivirus, quarantine, greylisting, intrusion prevention

Contents: 1. Engines and how the verdict is built | 2. Actions (Antispam > Action > Action) | 3. General / Other (Antispam > General) | 4. SpamAssassin, RBL, custom rules | 5. Antispam LIVE | 6. Bayesian and learning | 7. Black / white lists | 8. Quarantine and Challenge/Response (Antispam > Quarantine) | 9. Misc checks (Antispam > Miscellaneous) | 10. Greylisting (Antispam > Greylisting) | 11. Antispam logs | 12. Intrusion Prevention (Mail Service > Security > Intrusion Prevention) | 13. Antivirus | Order of all message checks (from the official flowchart image, docs only) | Greylisting decision (official flowchart image, docs only)

`<install>` = install dir.

## 1. Engines and how the verdict is built

- Engines: SpamAssassin rules (IceWarp's own engine), Bayesian, Antispam LIVE (RPD, Commtouch `ctasd`), SURBL, SPF, DKIM, Razor2, DNSBL/RBL, greylisting, content/charset/sender checks, content filters, black/white lists, quarantine + Challenge/Response.
- One spam score 0.00-10.00 (capped at 10; bypassed messages get 0). Every check adds/subtracts; thresholds then pick the action. SpamAssassin score and AS score are logged separately.
- Distributed domains: AS is not performed for external recipients (API `C_AS_BypassDistributedDomain`).
- Order of checks: see "Order of all message checks" at the end of this file. Other stated facts: bypass rules skip processing; if From or From header is a local, unauthenticated address, whitelists/bypasses are skipped (API `SpamSkipBypassLocalUntrusted`, default on; linked to Mail > Security > General "Reject if originator's domain is local and not authorized"); LIVE is called only when other engines have not already classified the message as spam; Challenge/Response normally sees only messages that passed all whitelisting.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Antispam.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Spam Scores Concept.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/AntiSpam Flowchart.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/IceWarp Anti-Spam LIVE/IceWarp Anti-Spam LIVE.htm]

## 2. Actions (Antispam > Action > Action)

| Setting | Meaning |
|---|---|
| Score required to quarantine message | needs Quarantine enabled |
| Score required to classify message as spam | |
| Score required to refuse message | |
| Refuse message action | Delete (silent) / Reject (sender informed) |
| Archive refused messages to account | |
| Add text to Subject of spam message | variables allowed, e.g. `[Spam %%SpamScore%%]` |
| Default spam folder mode | Use spam folder / do not use (users then see no Spam folder in IMAP/WebClient). Per user: Options > Spam folder mode |
| Delete spam messages from spam folders when older than (Days) | |

API variables: `c_as_spammaxtextbyte (NOT in 14.3.0.16)` (4096 B; regex buffer, raise carefully or regex stack overflows), `c_as_ignorefileslarger` (128 kB; up to 512 kB), `c_as_live_ignorefileslarger` (25 MB).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Action/Action.htm]

## 3. General / Other (Antispam > General)

- General: DB Settings (SQLite default; MS Access slows >10K records, legacy), Updates Schedule of the reference base (Enable, time, days, Update now), info: last update date/size/version, indexed words/messages, SpamAssassin version.
- Outgoing messages: Process with full AS and refuse / with full AS (mark and send) / with LIVE only / do not process. (Mailing lists as outbound: `tool --filter="(u_type='1')" set account @ m_deliverexternally 1`; seen on 14.3.0.16: `display account @` lists the same accounts as `*@*`, so `@` means every account on the server. The `set` itself was not run.)
- Process unknown accounts (e.g. forwarded by rules).
- Antispam mode (whitelist level): User (ISP) / Domain / System (company). Changing it changes which entries apply.
- Local users mode: don't quarantine/whitelist/blacklist local users / all local users / local users from other domains.
- Thread pooling; Maximum message size to process with AS; "Antispam engine bypass file" (B). Access mode per domain/user in Policies.
- Rule stats: `spamassassinrulestats="yyyymmdd.txt"` in the settings file, or SpamAssassin tab "Log daily statistics to file".

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/General/General.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/General/Other.htm]

## 4. SpamAssassin, RBL, custom rules

| SpamAssassin tab | Notes |
|---|---|
| Active | recommended |
| Use SURBL | required for URIBL |
| Use SPF | softfail: Low +0.1, Medium +2.0, High +5.0 |
| Use Razor2 | needs port 2703 open |
| Use DKIM | unsigned mail from DKIM-record domain scores higher |
| Configuration file (local.cf) | **restart SMTP after rule change**, or refresh `spamupdateurl`: `tool modify system c_as_spamupdateurl http://www.icewarp.com/update/spam.xml` (rule.cf changes still need restart) |
| Reporting | added to headers/subject (recommended) / report with original attached / as text |

- Rules dir `<install>/spam/rules/` is overwritten by updates: never edit. Put overrides in `local.cf`, own `.cf` files in `<install>/spam/rules/custom/`.
- DKIM example: copy `score DKIM_VERIFIED -0.500` to local.cf and change. DNSWL via `check_rbl` / `check_rbl_sub` needs SpamAssassin RBL active.
- RBL tab: Active, tick lists; >4 DNSBL hosts gives a warning (performance). Two `dnsbl.sorbs.net` entries (A)/(B): tick only one. Scores: `spam/rules/rbl.list`, `20_dnsbl.tests.cf` (as printed; probably a typo for `20_dnsbl_tests.cf`, check the folder), `50_scores.cf`. DNSBL/DNSWL can also be tested in content filters.
- Safe sender whitelist tip: content filter Sender matches X AND rDNS (PTR) matches Y > Accept.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/SpamAssassin.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/SpamAssassin - RBL.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Rules Customization – local.cf File.htm]

## 5. Antispam LIVE

- Active; "Score bulk and suspected virus messages"; "Score confirmed spam messages" (recommended >=9); "Score non-spam messages" (subtracted; default 0).
- Zero-hour: suspected / confirmed virus: add score / delete / reject. Outgoing bulk/suspect and confirmed: add score / delete / reject / reject and disable sender. Block sender of outgoing virus: never / suspected+confirmed / confirmed. Notify administrator on block.
- Server: `Server_address = Resolver%d.icew.ctmail.com` in `<install>/spam/commtouch/ctasd.conf`; outbound HTTP (port 80) must be open.
- Does not replace the AV engine.

X-CTCH header / log code (no header = not classified by LIVE):
| Header | Log | Misclassification type |
|---|---|---|
| Spam=Confirmed | LIVE=Y | false positive |
| Spam=Bulk | LIVE=H | false positive |
| Spam=Suspect (deprecated) / Unknown / Non-spam | LIVE=N | false negative |
| VOD=Virus / High | Y / H | false positive |
| VOD=Medium / Unknown / Non-virus | N | - |

Report FP (only Confirmed/Bulk, Virus/High) to `aslive-genuine@icewarp.<lang>`, FN (Suspect/Unknown/Non-spam) to `aslive-spam@icewarp.<lang>` (no country code: support@icewarp.com): originals as EML/MSG/.imap/.tmp, unprotected ZIP `FP.zip`/`FN.zip`, files at root, recent (<1 week). Forwarding/redirect is useless.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/IceWarp Anti-Spam LIVE/IceWarp Anti-Spam LIVE Classifications/Email Address to Report To.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/IceWarp Anti-Spam LIVE/IceWarp Anti-Spam LIVE Classifications/IceWarp Anti-Spam LIVE Classifications.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/IceWarp Anti-Spam LIVE/IceWarp Anti-Spam LIVE Classifications/Reporting False Classifications.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/IceWarp Anti-Spam LIVE/IceWarp Anti-Spam LIVE.htm]

## 6. Bayesian and learning

- Bayesian > Active; "Compact the Bayesian Database" (User base only).
- Files: `<install>/spam/spam.db` (vendor reference base), `<install>/spam/spam.usr` (local; overrides spam.db). Line: `word timestamp genuine-count spam-count`.
- Auto learn: index as spam if score >= X; as genuine if <= Y; "Index genuine message if trusted IP or authorized session". Stop words (`;`).
- Max 100,000 words (`C_AS_SpamBayesMaxWords (NOT in 14.3.0.16)`). Advice: initial auto learn ~2 weeks, compact and re-learn every 3-4 months.
- **Learning Rules** (Antispam > Learning Rules): queue = account mailbox or IMAP folder; processed at midnight or "Process Now"; "Settings File" editable. Process as: Blacklist, Whitelist, Bayes Add Spam, Add Genuine, Change Spam->Genuine, Change Genuine->Spam. **All messages in the source mailbox/folder are deleted after indexing** - use dedicated folders. `.eml` attachments to learning accounts are processed.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Bayesian/Bayesian Filters – Basic Explanation.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Bayesian/Bayesian.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Learning Rules.htm]

## 7. Black / white lists

- Blacklist: Enable; action Mark as spam / Delete / Reject; keywords with score, "Match whole words only"; keyword field max 256 chars (else path(s) to one-line `;`-separated txt).
- Whitelist: Enable; options: trusted IPs and authenticated sessions; local domain senders (Sender and From must be existing local accounts); senders in GroupWare address books; in IM rosters; "Auto whitelist trusted email recipients to database" (level = Antispam mode). Only the last writes to the DB.
- Enabling Quarantine forces black and white lists on. Full automatic black/whitelisting needs the Spam folder.
- Purge auto-whitelist (backup first): `DELETE FROM Senders WHERE SndIP !='' AND SndWord ='';` (antispam DB, SQL Manager; manual entries have empty SndIP).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Black & White Lists/Blacklist.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Black & White Lists/Whitelist.htm]

## 8. Quarantine and Challenge/Response (Antispam > Quarantine)

| Setting | Meaning |
|---|---|
| Active | |
| Remove Pending messages after Days | |
| Deliver expired messages to mailbox as Spam | |
| Send Challenge response email | needs the Antispam Reports URL set correctly (System > Services > SmartDiscover URLs) |
| Sender | keep empty (fewer auto-responses) |
| Message (customize) | body must contain `%s` (the URL) |

- Flow: non-whitelisted sender -> pending; sender solves captcha page -> delivered and approved. `MAIL FROM:<>` is never challenged.
- CONFLICT: "Processing for Incoming Messages" says all non-whitelisted senders are held; "How It Works" says usually only messages already marked spam (plus the quarantine score threshold).
- Manage: WebClient, WebAdmin (users: queues, white/blacklists; domain admins: whole domain), console Spam Queues. Actions: Authorize (deliver + whitelist), Deliver, Delete/Blacklist. Blacklist does both: in the 14.3.0.16 code (`html/reports`, WebClient) it sets the sender to spam for that recipient; the report page also removes the message. The Quarantine page mentions only the deletion.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Quarantine/Challenge Response – How It Works.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Quarantine/Processing for Incoming Messages.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Quarantine/Processing for Pending Queue.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Quarantine/Quarantine Report.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Quarantine/Quarantine.htm]

### Reports (Antispam > Action > Reports)
- Active, Schedule, Run Now, Enable quarantine reports, Enable spam folder reports, Sender, From, Report Mode (New / All items), Log level (keep Summary), URL (e.g. `http://%%Recipient_Domain%%:32000/reports/`), DB Settings. Needs Web service; runs on master.
- Manual run: `http://localhost:32000/reports/challengelist.html` (`?report_type=spam|quarantine`, `?account=<email>`, `?domain=<d>`).
- Per user: `tool set account *@* U_QuarantineReports <0 disabled|1 default|2 new|3 all>`.
- `<install>/spam/reports/bypass.dat`: users/domains excluded, one per line (use for backup domains; those get only quarantine reports unless spam score <= quarantine score).
- Custom schedule: bypass.dat + Tasks/Events URL task, "Perform on master server only".
- API variables SpamLang, SpamReportsDateFormat, SpamReportsTimeFormat; debug: SpamReportsDebugLevel=1, SpamReportsLogLevel=4.
- Report URIs moved from `/challenge/` to `/reports/` (the Quarantine page example still shows `/challenge/`). If tasks call the report URL through the external IP, exempt that IP from the deny rule too.
- **Security:** the report URL is callable by anyone and exposes mail. Web site > Access tab: URI `/reports/challengelist.html*`, IP `NOT 127.0.0.1`, DENY. Reset debug variables to 0.
- Timeout 1920 s; see `<install>/logs/phperror.log`, raise max_execution_time in php.ini and php.user.ini.
- Backup-only-domain users: `<host>/admin/index.html?view=gateway_login`.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Action/Reports.htm]

## 9. Misc checks (Antispam > Miscellaneous)

- Content (score each): HTML/text parts differ; external images; no text; blank subject and body; no intermediary server.
- Charsets: forbidden list + score; missing charset with non-ASCII + score (watch web forms).
- Senders: sender domain does not exist; HELO does not resolve to remote IP; SMTP callback fails (connects to port 25, up to 5 s, slow).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Miscellaneous/Charsets.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Miscellaneous/Content.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Miscellaneous/Miscellaneous.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Miscellaneous/Senders.htm]

## 10. Greylisting (Antispam > Greylisting)

| Setting | Meaning |
|---|---|
| Active | |
| Allow new authorization after (Seconds) | retries earlier are rejected |
| Expire pending sessions after (Hours); Delete authorized sessions after (Days, 0 = never) | |
| Greylisting mode | Sender (recommended) / IP / Sender&IP. Why not the IP modes: big senders such as Gmail retry from another IP address, which is then greylisted again |
| Owner mode | Email / Domain |
| SMTP Response | blank = default |
| Adaptive Mode | greylists senders only after they sent spam |
| Bypass file `greylist.dat` | users, domains, IP ranges |

Without bypasses (trusted IPs, outgoing excluded from scan, local-local bypass filter, greylist.dat) your own users' clients get temporary error `4.5.1`.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Greylisting/Greylisting.htm]

## 11. Antispam logs

Enable level in System > Services; view Status > Logs > Antispam. Line:
`IP [thread] time MSGID '<from>' '<to>' <rcpt count> score 10.00 reason [SpamAssassin=10.00,Bayes=99.99,Body=PE] action SPAM`
Actions: SPAM, QUARANTINE, REFUSE, NONE.

| Group | Codes |
|---|---|
| Body (spam) | P HTML/text differ, E external images, N no text, I embedded image, B no body+subject, R no intermediary, S script, F filter, K blacklist keyword, X cannot quarantine (e.g. AS DB inaccessible) |
| Charset | F not allowed, M missing |
| Bypass | B bypass file, G GroupWare address book, H local-untrusted (bypass skipped), K whitelist keyword, L **license invalid**, M access mode excludes account, O outgoing, Q local domain sender, R IM roster, S size over limit, T trusted/authenticated, U report sender from localhost/LB peer, W whitelist or rule ACCEPT, X not quarantinable, J access mode forbids quarantine |
| LIVE | Y, H, N |
| Sender | D domain missing, H HELO mismatch, S callback failed |

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Logging.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Reason Codes.htm]

## 12. Intrusion Prevention (Mail Service > Security > Intrusion Prevention)

(Page is in the mail-service section; summarized here.) Process SMTP / Process POP3/IMAP (general rules only); Bypass file (authenticated and trusted IP always bypassed, except connections/min and RSET checks).

| Rule | Notes |
|---|---|
| Connections per minute | general; cross-session automatically |
| Failed login attempts | general |
| Unknown user delivery count; relaying denials; RSET count; spam score above X; listed on DNSBL; message size above X (cuts connection at the limit) | SMTP |
| Max number of parallel connections | var `MailServer.ParallelIPConnectionsLimit`, 0 = unlimited, per-IP exceptions |

Action: block duration; "Refuse blocked IP address" (stored in DB); "Close blocked connection" (keep at least one of these two on); close all other connections; Cross session processing. Blocked IPs button -> Intrusion Prevention queue (also under Status > Spam Queues; shared across load-balanced nodes).
Reason codes: C content filter, I conn/min, M oversize, R RSET, D DNSBL, A tarpit account, P unknown users, Y relaying, S spam score, U manual, L failed logins.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Mail Service/Security/Intrusion Prevention.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Storage/Load Balancing.htm]

## 13. Antivirus

- Engine: Sophos for versions later than 13.0.3.x and Epos (legacy: Avast up to 10.1.2; Avast or Kaspersky up to 13.0.3.x). Outbound **443 to `sophos.icewarp.com`** required. Legacy Avast/Kaspersky update hosts in `<install>/sophos/setup/servers.def` and `<install>\kaspersky\kaspersky\bin\Bases\updcfg.xml`, port 80.
- General: update days + Once At / Every (Hours) / Disabled, Update Now; **Control service must run** for updates. "Send EICAR Virus Test Message" to test (may fail on relay reject, greylisting, DNSBL, especially from remote console). Access mode per domain/user Policies.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antivirus/Antivirus.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antivirus/Anti-Virus Reference/General.htm]

### Action tab
| Section | Options |
|---|---|
| Mail | Enabled; Mode: attachments only / all parts + MIME message / MIME message only; Reject; Delete (accept and drop); Remove infected attachments (rejects if not removable; does not work properly with "parts and MIME message" mode); No action (flag as spam; needs content filter "Where Scanned by Antivirus"); Apply extension filters (+ to archives); external filters; scan outgoing |
| FTP | Enabled, extension filters, archives, external |
| SOCKS/Proxy | Enabled |
| GroupWare | Enabled, extension filters, archives, external |

### Advanced tab
- Reject password protected files (zip/rar/encrypted docx/xlsx; otherwise delivered unscanned). Do not rely on it: observed on 14.3.0.16, the option was on and password-protected zips were still delivered; see `antivirus-attachments.md`.
- Disable internal engine; Thread pooling; Max message size to scan (larger skip AV - risk); AV bypass file (addresses, domains, IP ranges).
- Stream (SOCKS/Proxy): bypass extensions (`.jpg;...`), memory/large-file threshold, percentage sent while scanning.
- Quarantine infected message to email/directory (whole or attachments only). Separate from AS quarantine.
- Notifications to Administrator/Recipient/Sender, customizable, per-target bypass; sent for virus, extension filter, blocked file in archive, external filter, password-protected.

### Extension Filters / External Filters
- Mask with `*.` prefix; "Archived in (Mask)", scope All/Local/Remote, Block / Not Block; **first matching rule wins** (order with arrows). Never block `.TMP` (everything becomes a virus).
- External: Executable or StdCall/Cdecl library; parameters; return values meaning virus (comma list; AVGscan example 4,5,6) or "Check for file deletion". Kept for compatibility, not recommended. **Exclude `<install>/Temp` from any on-access scanner.**

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antivirus/Anti-Virus Reference/Action.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antivirus/Anti-Virus Reference/Advanced.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antivirus/Anti-Virus Reference/Extension Filters.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antivirus/Anti-Virus Reference/External Filters.htm]

## Order of all message checks (from the official flowchart image, docs only)
Every message carries an action (None, Quarantine, Spam, Delete, Reject), a spam flag and a whitelisted flag. The stages run in this order, and Reject or Delete skips straight to the end:
1. Max message size (global/user limits; user limits apply to local senders by default) -> Reject.
2. Antivirus, if set to run first -> Reject, Delete or Spam.
3. Anti-spam engine, score starts at 0:
   1. Whitelist and blacklist, first match wins: trusted IP or authenticated session; sender from a local domain (on 14.x an unauthenticated sender that merely claims a local address is NOT accepted here while `c_as_spamskipbypasslocaluntrusted` = 1, the value seen live); bypass file; whitelisted words; then, only if the MIME From is believed genuine: sender in the recipient's GroupWare contacts; IM roster; database whitelist; database blacklist (-> Spam or Delete). A whitelist hit accepts the message and skips the scoring.
   2. Bypass evaluation: bypass file; message too large; recipient has no anti-spam access mode. A bypass skips the scoring.
   3. Scoring: charset filter, Bayes, body filter, SpamAssassin, Anti-Spam Live and others add up.
   4. Action by score: >= refuse score -> Reject or Delete (refusal action); >= spam score -> Spam; >= quarantine score -> Quarantine.
4. Static filters: may add score (the action is recalculated) or set Spam, Delete, Reject.
5. Content filters: Accept, Quarantine, Spam, Delete, Reject.
6. Rules: global, then domain, then user. A later stage can override an earlier Accept, Quarantine or Spam.
7. Antivirus, if set to run last -> Reject or Delete.
8. Quarantine is validated: disabled or no access mode -> delivered (as spam if the spam flag is set); in DB whitelist -> accepted; in DB blacklist -> Spam or Delete. Spam is validated: anti-spam off or no access mode -> accepted; outgoing spam can be rejected.
9. Final action: accepted, spam (tarpitting), quarantined and deleted messages all get SMTP success; only Reject returns an SMTP failure. So a deleted message is lost silently for the sender.
[src: image on https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/AntiSpam Flowchart.htm]

## Greylisting decision (official flowchart image, docs only)
Known authorised server -> accept. In the bypass file -> accept. Not yet pending -> write a pending record and reject. Pending for more than 120 seconds -> accept, otherwise reject. Hourly job deletes pending records older than 4 hours; the midnight job deletes authorised records older than 30 days.
[src: image on https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Antispam/Greylisting/Greyisting flowchart.htm]
