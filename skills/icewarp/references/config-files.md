# IceWarp config and data file formats (from the `examples` folder of 14.3.0.16)

Contents: Index | 1. path.dat (positional: the line number is the meaning; blank line = default) | 2. Network and access lists | 3. filter.dat (rules; normally edited in the Rules dialog) | 4. spam.dat (anti-spam keys, `Key=value`; vendor says change only if you know why; most are in the Anti-Spam dialog) | 5. Mail routing and policy | 6. Domains, accounts, lists | 7. Texts, variables, IM | 8. Other

All sections: source = `<console folder>\examples\<name>` (the file named in the heading). The samples are syntax references and partly old (legacy products and dead services inside).
The samples do not say where the live files sit: it is the config directory (`ConfigPath`, `/opt/icewarp/config` by default). Optional files such as the `*bypass.dat` ones are missing on a fresh server until you create them (seen on 14.3.0.16). Verify on the server before editing. Most are normally edited through WebAdmin / Remote Console dialogs; hand edit only deliberately, back up first.
General: one item per line unless stated; "mask" = `*` wildcard. `examples1.css` is only the stylesheet of the samples.

## Index
| File (sample = name + `.html` for .dat/.ini/.txt) | Purpose |
|---|---|
| path.dat | override system paths, IP binding, hostname, cluster role |
| bind.dat / servicebind.dat | outgoing and IPv6 bind / per-service IP:port |
| relay.dat / twofactorbypass.dat | IPs allowed to relay / skip 2FA |
| iplogin.dat | per-user login IP restriction |
| domainshield.dat | IPs allowed to send "from" a domain |
| bypass.dat | bypass conditions |
| groups.dat | named patterns `[Name]` |
| filter.dat | content/SMTP rules |
| spam.dat | anti-spam engine keys |
| rbl.dat | DNSBL/DNSWL servers |
| spamqueue.dat | folders to train the spam database |
| heloehlo.dat | HELO/EHLO accept/reject |
| redirect.dat | recipient rewrite and per-domain relay |
| subdomains.dat | subdomain to domain mapping |
| domain.dat | domain administrator scope and rights |
| diskquot.dat / diskspace.dat | domain quota / free-space alarm |
| listfile.dat / groupfile.dat | mailing list members / group members |
| messages.dat | welcome message per domain |
| strings.dat / variables.dat | server message texts / `%%variables%%` |
| header.dat | header/footer files |
| smartattach*.{dat,html} | SmartAttach texts |
| roster.dat / imhosts.dat / imservices.dat / imformdata.dat | IM and XMPP |
| proxyfilter.dat / proxytunnelfilter.dat / tunnel.dat | proxy access rules, TCP/SSL tunnels |
| rest: db.ini, setup.ini, daytimeservers.dat, demand.dat, dialheader.dat, policy.txt, servertitle.dat, sms.html, topreplydelimitersuser.dat, formalsyntax.dat | see section 8 |

## 1. path.dat (positional: the line number is the meaning; blank line = default)
| Line | Meaning | Example |
|---|---|---|
| 1 | ConfigPath | `<install>\config\` |
| 2 | WebPath (HTML directory) | `<install>\html\` |
| 3 | (not described) | |
| 4 | LocalServerID, prefix for all message files | |
| 5 | RemoteLogonPath `\\server\share;user;password` entries separated by `\|` | |
| 6 | SpamPath | `<install>\spam\` |
| 7 | GroupwarePath | `<install>\calendar\` |
| 8 | OutgoingPath | `<install>\mail\_outgoing\` |
| 9 | OutgoingRetryPath | `<install>\mail\_outgoing\retry\` |
| 10 | IPBinding (server binding `\|` outgoing binding) | `127.0.0.1;192.0.2.10` |
| 11 | HostName used toward other servers | `mail.example.com` |
| 12 | LicenseFile | `license.key` |
| 13 | IncomingPath | `<install>\mail\_incoming\` |
| 14 | SlaveServer `0/1` | |
| 15 | MasterHost | `192.0.2.10` |
| 16 | SlaveHosts `;` separated | |
| 17 | TeamChatAPIURL | `https://lb.example.com/teamchatapi/` |
- Meant for load-balanced installs. **Not loaded during upgrade**: upgrade procedures may change settings in the original path that you will not see through your overridden path.
- Line 5 holds a clear password: treat the file as secret.

## 2. Network and access lists
| File | Syntax | Example |
|---|---|---|
| bind.dat | `Outgoing_Bind=ip;...` and `IPv6_Bind=ipv6;...` (enables IPv6) | `Outgoing_Bind=192.0.2.10` |
| servicebind.dat | `SERVICE;ip-or-unix-socket;[port][;sslcert;requirepeer;cafile]`; SERVICE = SMTP, SMTPSSL, POP3, POP3SSL, IMAP, IMAPSSL, CONTROL, CONTROLSSL, GW, IM, IMSSL. **Applied only if global binding is enabled**; several lines per service allowed | `SMTP;192.0.2.10;2525` |
| relay.dat | one per line: IP, mask `192.168.1.*`, range `192.0.2.5-20`, CIDR | `127.0.0.1` |
| twofactorbypass.dat | same forms as relay.dat | `192.0.2.0/24` |
| iplogin.dat | `user=ip;mask;...` or `*@domain=...` or `domain=[patternname]`. **First matching line wins**, so put specific users above `*@domain`. Applies to all services; unlisted users are unrestricted | `john@example.com=127.0.0.1;192.168.*.*` |
| domainshield.dat | `domain=ip;mask;cidr`; used by the "Relaying from" option; domain not listed = any IP may relay | `example.com=127.0.0.1;192.0.2.0/24` |
| bypass.dat | `[prefix]item`: `s:` sender, `r:` recipient, `a:` A record, `i:` IP, `w:` DNSWL server, `f:` include file, `l:` local sender, `t:` trusted IP. Items: domain/mask, IP/mask/CIDR, address/mask, server. `//` starts a comment; `[patternname]` usable | `s:john@example.com` |
| groups.dat | `[Name]` then members: IP/mask/CIDR, address/mask, domain/mask, alias, other `[Pattern]`, `{includefile}` | see below |

```
[Admins]
administrator
postmaster
[FireWall]
192.0.2.0/24
```
Patterns are used by name in Alias, Firewall and B&W filter fields. `Alias: admin;[Admins]`: the first alias is the primary and cannot be a pattern.

## 3. filter.dat (rules; normally edited in the Rules dialog)
Line forms: a default action line, `[action][(flags)]:condition[{(n)=&}condition...]`, or a bare IP/domain/address (standard item).

| Action | Meaning |
|---|---|
| 0 | Reject (**default when a line has no prefix**) |
| 1 | Accept |
| 2 | Delete |
| 3 | Mark spam |
| 4 | No action (exception that does not affect other filters) |
| 5 | Quarantine |
A line holding only `0` or `1` sets the default action for the following filters.

Joiners: `{(O)=&}` AND, `{(O)=|}` OR (sample writes e.g. `{(0)=&}`).

| Item | Matches | Item | Matches |
|---|---|---|---|
| `*` | all messages | `G` / `L` | size greater / lower (bytes) |
| `H` | header | `M` | is spam |
| `B` | body | `C` | spam score >= (value x 100, truncated) |
| `A` | attachment | `D` | has attachments |
| `S` / `R` | sender / recipient | `E` | trusted or authenticated IP |
| `I` | IP | `N` | sender/recipient local/remote |
| `Y` | any header | `F` | time condition |
| `P` | rDNS (PTR) | `T` | session SMTP authenticated |

| Function | Meaning | Function | Meaning |
|---|---|---|---|
| `~` | contains | `&` | contains entry from list file |
| `^` | regex | `!` | NOT |
| `{` / `}` | starts / ends with | `$` | case sensitive |
| `=` | is (used as `I=...`; the symbol for "Is" is blank in the text) | `%` | whole word |
| | | `#` | ignore XML |
Values are `;` separated. No item and no function = standard item (sender address, domain or IP). Function without item = Header, and the value must start with the header name and colon.

| Flag in `( , )` | Meaning |
|---|---|
| `X` | disabled rule |
| `C` | continue with next filters |
| `I` | send the forwarded mail also to IM |
| `M=text` | custom headers/text for the forward (URL encoded) |
| `F=addr;` | forward to (URL encoded) |
| `R=0/1` | return result |
| `B` | apply only when full message received |
| `D=folder` / `P=folder` | move / copy to folder (account filters only) |
| `S` | stop here if the message body is not received yet (SMTP stage); use as standalone line before body filters |
| `T=title` | title/comment |
| `E` | encrypt |
| `Y=1..5` | priority, 1 highest |
| `G=n` | IMAP flag bits (Flagged, Seen, Junk, NonJunk, Label1-6) |
| `H=...` | edit headers: lines of `0Name: value` add/edit, `1...` delete |
Flag values may contain `%%variables%%`.

```
1:T                                accept SMTP-authenticated mail
A~.com;.exe;.bat;.cmd;.scr         reject these attachment types
1:~Subject: help{(0)=&}I=192.0.2.10
S&C:\reject.txt                    reject senders listed in file
1(C,I,F=john@example.com):A~.exe   forward and continue
```

## 4. spam.dat (anti-spam keys, `Key=value`; vendor says change only if you know why; most are in the Anti-Spam dialog)
`b` = 0/1.

| Group | Keys |
|---|---|
| Bayes | `SpamBayesian` b, `SpamBayesianNoTag` (obsolete), `SpamBayesianIgnoreMissing` b, `SpamBayesianMaxWords`, `SpamBayesCompactDays`, `SpamPercentage` (overridden if SpamAssassin on), `ArchiveIndexedMessages` b, `IndexGenuineAuth` b, `MaxIndexMessagesPerDay`, `WordStopList` `;` list, `SkipIndexingForCharsets`, `SpamFilterRecords` `days,genuine,spam;` (purge rules for Compact) |
| Scope | `IgnoreMessagesLarger` kB (bigger = genuine), `SpamMaxText` kB (only this much body is tested), `BypassLocalIPs` b (trusted and authenticated), `BypassLocalDomains` b, `SpamBypassNonUsers` b, `SpamSkipBypassLocalUntrusted` b, `SpamBypassGroupware` / `SpamBypassIMRoster` b, `SpamMaxThreads` (0 unlimited), `OutgoingRules` 0 check, 1 don't check, 2 reject outgoing spam |
| Actions | `AddSubject` b, `AddSubjectString`, `SpamRefuse` b, `SpamRefusePath`, `UseSpamFolder` b, `DeleteSpamMailOlder` days (0 off), `SpamUseIMAP` b, `SpamIMAPFolder`, `BypassKeywords` / `BlockKeywords` (`;`), `BlockKeywordScore`, `spamReset` 0-2 (stored level) |
| DB update | `SpamUpdate` b, `SpamUpdateDays` bitmask = **127 minus** the wanted days (Sun 1, Mon 2, Tue 4, Wed 8, Thu 16, Fri 32, Sat 64; 0 = daily, 126 = Sunday only), `SpamUpdateTime` hh:mm, `SpamUpdateURL`, `SpamUpdateProxy` `host:port;user:pwd`, `SpamUseCustomDB` b (indexing goes to `spam.db.usr`, downloads only update `spam.db`) |
| Content scores (flag + `...Score`) | `CharsetSpam`, `MissingCharset`, `SpamHTMLExternalURL`, `SpamHTMLNoText`, `SpamHTMLScript`, `SpamHTMLEqual` (text vs HTML part differ), `SpamBlankMail` (+`SpamBlankMailScsore`, sic), `SpamReceivedHeade` (one Received header; sic), `SpamHTMLEmbdeddedImage` (sic), `SpamHTMLOtherFilters` |
| Sender checks | `SpamNoSenderDomain` (+Score: no MX), `SpamHELOIP` (+Score: HELO does not resolve to remote IP), `SpamRemoteSMTP` (+Score, `SpamRemoteSMTPConnectTimeout` ms) |
| SpamAssassin | `SpamAssassinEnabled`, `SpamAssassinMarked` (also run on already marked), `SpamAssassinRulesPath` (default `spam\rules`), `SpamAssassinRulesStats` (file, time variables), `SpamAssassinReporting`, `SpamAssassinNoCustom` (ignore `spam\local.cf`), `SpamAssassinMaxScore` |
| Score thresholds | `SAScore`/`SAScoreValue` (mark), `SAQuarantine`/`SAQuarantineScore`, `SADelete`/`SADeleteScore` |
| Greylisting | `SpamGLActive`, `SpamGLAllow` seconds (temporary reject), `SpamGLPending` hours (forget if no retry), `SpamGLAuthorized` days (0 never expires), `SpamGLResponse`, `SpamGLDisconnect` b (break loops), `SpamGLMode` 0-3 |
| Content hash | `SpamHashActive`, `SpamHashScore`, `SpamHashThreshold`, `SpamHashThresholExpire` (sic), `SpamHashExpire`, `SpamHashMode` 0-2 |
| Quarantine (challenge) | `SpamChallenge` b, `...LocalDomains` 0-2, `...AddOutgoing`, `...Marked`, `...UnMarked`, `...Manual` (no confirmation mail), `...Expires` days, `...URL` (e.g. `http://mail.example.com:32000/challenge/`), `...Connection` (DB), `...EmailFrom`, `...MailFrom`, `...Perc`+`...Spam`/`...Genuine` (Bayes range), `...SAPerc`+`...SASpam`/`...SAGenuine`, `...SeparateUsers` 0-2, `...SendOnce` (0 = every message challenged), `...Font`, `...FontSize` |
| Reports / lists | `SpamQReports`, `SpamFReports`, `SpamReportMailFrom`, `SpamQReportsMode`, `SpamReportLogs`, `SpamLang`, `SpamBList`, `SpamWList`, `SpamBDelete` |

## 5. Mail routing and policy
### redirect.dat
`source=target[;flags[;[user:password@]host[:port]]]`; replaces the RCPT TO recipient for local and remote, incoming and outgoing. `source`/`target`: address or domain (domain may map to an address).
Flags bits: 1 = local recipients only, 2 = redirect regardless of filters, 4 = sender must be authenticated, 8 = match sender instead of recipient, 16 = sender must be local (table lists 0, 1, 2, 3, 4; 12 = 4+8 used in a sample).
Variables: `%%alias%%`, `%%domain%%`, `%%current_recipient%%`.
```
sales@example.com=info@example.org
old.example.com=example.com;1
example.net=%%alias%%@example.net;;relay.example.com
example.org=%%alias%%@example.org;1;user:PASSWORD@relay.example.com
user@example.com=%%alias%%@%%domain%%;12;relay.example.com
```
May contain relay passwords.
### subdomains.dat
`subdomain-or-mask=domain`, e.g. `*.example.com=example.com`. Recipient address is preserved; target domain must exist; if it is a backup domain, the subdomain name is kept when forwarding.
### heloehlo.dat
A line `1` or `0` sets accept/reject for all following entries; entries are hostnames or masks.
```
1
mail.example.com
0
*spamsite.example
```
### rbl.dat
`[0:|1:]server[,1][;comment]`; `,1` = TXT lookup mode; `1:` = DNSWL (whitelist); comment is shown in the SMTP session. Vendor suggests only one list; several listed servers in the sample are dead (legacy), `zen.spamhaus.org` and `bl.spamcop.net` among them.
### spamqueue.dat
`path-or-folder[|account];type[;keepmessage]` for spam database indexing. type: 0 genuine, 1 spam, 2 spam to genuine, 3 genuine to spam, 4 whitelist sender; the example also uses 5 for a blacklist folder (not documented). keepmessage 1 keep, 0 delete. `Spam|spam@example.com;1`
### dialheader.dat / demand.dat (legacy dial-up)
Header lines that force an immediate connection (`Priority: High`); demand.dat = one command line run before demand dialing.

## 6. Domains, accounts, lists
| File | Syntax |
|---|---|
| diskquot.dat | `domain=kB`; `*=10240` default must be **last**; domain over quota rejects all its messages |
| diskspace.dat | `path=MB` minimum free; alert mail when below. `/mnt/data=800` |
| groupfile.dat | member per line: `user@example.com`, `[group@example.com]`, `[example.com]` |
| listfile.dat | `member[;flags[;fields]]`; list flags: bit0 read/receive, bit1 post, bit2 digest (no value = post+read; `;2` post only, `;5` digest). Groups use GroupWare ACL bits. Fields URL-encoded `name=Bill&code=1`, used as `{{name}}` in personalised lists: `bill@example.com;;name=Bill` |
| messages.dat | `domain\|*=value`; value = path to `.eml` or `.html`, a language code (`de`), or empty (no welcome). Default template follows `c_system_server_language` |
| domain.dat | `RIGHTS=letters`, then `OPTION=name:0\|1` lines, then one domain per line (`!domain` excludes, `*` all) |

Location: `<install>/config/domain.dat` (all domain admins) or `<install>/mail/<domain>/<user>/domain.dat` (that admin only). [src: chm 1029]

domain.dat rights letters: U users, G groups, M mailing lists, O resources, L list servers, E executables, R remote accounts, S static routes, N notifications, C catalog, V disable mailbox view, Q manage domain quarantine. Option names are XML item names under `html\admin\xml\`; `ALL` toggles everything.
```
RIGHTS=UML
OPTION=ALL:0
OPTION=user_password:1
OPTION=user_confirmpassword:1
example.com
```

## 7. Texts, variables, IM
### strings.dat (translate server-generated mail)
`name= 'text'`; CRLF as `'...'#13#10'...'`; keep every `%s`, `%d`, `%%name%%` and their order. Families: `st...` (delivery status, system monitor, watchdog, expiry, send-out limits, virus, quota, licence), `cLS...`/`ls...` (list server), `stTChImNo...` (TeamChat mails).
Useful for recognising server alerts: `stAccountExpire`, `stDomainExpire`, `stDomainSentOutLimitExceeded*`, `stOutgoingAntiSpamNotifyAdminWhenAccIsBlocked*` (account is blocked for all services until an admin unblocks it in account settings), `stDiskSpace`, `stCPUUsage`, `stMemoryUsage`, `stServiceMonitor*`, `stRemoteServer*`.
Licence failure behaviour stated by these texts: revalidation failure forces **Emergency Mode**; validate with "Activate License" or an offline activation file from the IceWarp site; services stop after a **7-day grace period**.
### variables.dat (usable in filters, responders, content filter actions, message templates)
| Group | Variables |
|---|---|
| Headers | `%%From%%` `%%From_Email%%` `%%From_Alias%%` `%%From_Domain%%` `%%From_Name%%`, same set for `To`; `%%Subject%%` `%%Message-ID%%` `%%Header%%` `%%Header X-Mailer%%` |
| Envelope/session | `%%Sender%%` `%%Sender_Email%%` `_Alias` `_Domain`; `%%Auth_Email%%` `%%Auth_Username%%`; `%%Recipient%%` `%%Recipient_Email%%` `_Alias` `_Domain`; `%%Current_Recipient%%`; `%%BCC_Recipient%%`; `%%IP%%` `%%PORT%%` `%%Local_IP%%` `%%Local_PORT%%`; `%%secure_connection%%` 0/1 |
| Relay lists | `%%Forward_recipients host#port%%`, `%%Forward_local_recipients ...%%`, `%%Forward_domain_recipients host#port;dom1;dom2%%` |
| Content | `%%Body%%` `%%Body_HTML%%` (optional max size), `%%Size%%` kB, `%%AttachmentNames%%` (CPU heavy), `%%MessageFile%%`, `%%Extension%%` `%%ExtensionNoSep%%` |
| Sender vCard | `%%vcard FN%%`, `%%vcard ADR:3%%`, `%%vcard TEL#TYPE~WORK%%`, `%%vcard ADR:4#TYPE~HOME%%`; user resolved from From, then envelope sender, then auth account, else empty |
| Time | `%%Date%%` `%%Time%%` `%%RFC822_Date [seconds]%%` `%%FormatDateTime yyyy-mm-dd hh:nn:ss%%` |
| Scan | `%%VirusName%%` `%%VirusDBDate%%` `%%SpamHits%%`=`%%SpamScore%%` `%%SpamReason%%` |
| System | `%%MailboxPath%%` `%%Mailbox%%` `%%Alias%%` `%%PhoneAlias%%` `%%InstallPath%%` `%%UniqueID%%` `%%Temp%%` |
| Functions | `%%StrReplace Var old new case%%`, `%%CharEscape Var \ @%%`, `%%Copy Header pos len%%`, `%%Delete Header pos len%%`, `%%Include file%%`, `%%Include_Base64 file%%`, `%%regex_current_recipient re##repl##onerror%%`, `%%sql_process_current_recipient re##repl##SQL with %s##dbconn##resultpattern##onerror%%`, `%%Exec command%%` |
Commands (auto responder and content filter message actions only): `$$SetSender x$$`, `$$SetRecipient$$`, `$$SetActualFrom$$`, `$$SetActualTo$$`, `$$SetSubject$$`, `$$SetReplyTo$$`, `$$SetMessageID$$`, `$$SetPartBoundary$$`, `$$SetContentType$$`, `$$SetHeader Name: v$$`, `$$Exec cmd$$` (not in auto responder). `%%Exec%%`, `$$Exec$$`, `%%Include%%` run programs/read files: a security-relevant surface when reviewing rules. Attachments via MIME boundaries work only in content filter "Send message"/"Reply with message".
### header.dat
Footer/header needs two files: `.txt` (plain) and `.htm` (HTML fragment, not a whole page); content is inserted verbatim.
### SmartAttach
`smartattach.dat` overrides built-in texts for the content filter and WebMail, all domains; line 1 `textheader;htmlheader`, line 2 `textfooter;htmlfooter`:
```
smartattachtextheader.dat;smartattachhtmlheader.html
smartattachtextfooter.dat;smartattachhtmlfooter.html
```
Copy all `smartattach*` files to the config dir and remove comment lines. Template tags: `<smartattach:expire>..</smartattach:expire>`, `<smartattach:noexpire>`, `<smartattach:template>` (per file: `%index% %count% %url% %file% %size%`), `<smartattach:zip count="2">`; `%expiredate% %expire%`. The two shipped footer files are empty (0 bytes).
### IM / XMPP (legacy protocol features; TeamChat is separate)
- roster.dat: auto-fill rosters; lines `[example.com]`, `[group@example.com]`, `user@example.org`, `[name];;Display Group`.
- imhosts.dat: server-to-server trust `domain;domain=host[:port][;SSL]`, e.g. `example.org=im.example.org;SSL`; both servers must list each other.
- imservices.dat: INI sections `[service.example.com]` (own DNS A record, **not** created as a mail domain) with `category=` (conference, gateway, proxy, service), `type=`, `browse=private|public`, `name=`, `ns=a;b`, `history=room path` (variables `yyyymmddhhnnss`, `{name}`, `{service}`), `access=file` (XEP-0016 privacy list, ascending `order`, deny before allow wins), `module=modules/x.dll`, `params=`, `formdata=`. Sample modules are Windows DLLs (email, SMS, service monitor gateways).
- imformdata.dat: XML form template for XMPP multi-user chat room configuration (`muc#owner_*` fields; default persistent=1, moderated=0, members-only=0, password=0).

## 8. Other
| File | Format |
|---|---|
| proxyfilter.dat | a line `0`/`1` sets default; `[0:\|1:][^regex]value`, value = URL, hostname, IP/mask/CIDR (source = proxy client), or `:port`. URL/host rules override IP/port rules. URLs must contain `:` |
| proxytunnelfilter.dat | same default/override logic with IP/mask/CIDR (samples also use a hostname) |
| tunnel.dat | `[listenip]:port[;cert],[destip]:port[;cert][,rules[,comment]]`; rules `n:value;` with 0 reject IP, 1 allow IP, 2 require client certificate[:certfile], 5 disable. `127.0.0.1:5001,192.0.2.10:25,1:192.*.*.*;0:*.*.*.*` |
| db.ini | `MagicQuotes` 0/1 (automatic for MySQL), `ODBCCursors` 0/1, `Cache` number (DB connection cache) |
| setup.ini | integrated antivirus, section `[Common]`: `NetAcc` -1 default, 0 no proxy, 1 IE settings, 2 HTTP, 3 SOCKS; `NetIP`, `NetPort`, `NetUser`, `NetPwd` (plain text accepted, encoded after first login) |
| daytimeservers.dat | `host[:port][;+n\|-n]`; defaults time.nist.gov, time-nw.nist.gov, time-a.timefreq.bldrdoc.gov |
| policy.txt | plain text banner shown when a client connects to SMTP |
| servertitle.dat | line 1 (required) default server title; then `ip=Title` per IP, `ip?greeting.host.example` overrides the greeting domain |
| topreplydelimitersuser.dat | `fullmatch=`, `startswith=`, `contains=`, `regex=` lines marking end of top reply; survives upgrades (`topreplydelimiters.dat` is overwritten) |
| sms.html | SMS HTTP gateway URL variables: `%number% %name% %data% (=%body%) %udh% %pid% %dcs% %binary% %reply% %sender% %sender_phonealias% %authenticated% %msgid% %user% %pass% %id% %maxmsgs% %parts% %ip% %condition%`; modifiers `;len ;hex ;b64 ;unicode ;entity ;isunicode ;isascii ;isbinary ;value`, e.g. `%udh;len;hex%`. Gateway sample: `http://server.example.com/sms/?user=XXX&pass=YYY&number=%number%&data=%data%` (listed third-party gateway URLs are legacy) |
| formalsyntax.dat | plain copy of RFC 2234 (ABNF), the notation used by these samples; no settings |
