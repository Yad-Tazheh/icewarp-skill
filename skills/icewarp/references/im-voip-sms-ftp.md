# IM (XMPP), VoIP (SIP / Conferences), SMS, FTP

Contents: 0. Ports and common facts | 1. Instant Messaging (XMPP/Jabber) | 2. VoIP / SIP | 3. SMS service | 4. FTP service | 5. Quick checks (own suggestion, not from docs) | XMPP on 14.3: the xmppbridge service

`[src: .../x]` = docs page under `https://docs.icewarp.com/Content/` whose path ends in `x` (full URL in `sources\manifest.csv`, same area as the preceding full URL). "own note/advice" = not from the docs.

Service pages below mostly describe the **Administration Console** (Remote Console) nodes. Much of it is old material (ICQ/MSN/Skype gateways, Java 6/7) = `legacy`.

## 0. Ports and common facts

| Service | Plain | TLS | Other | API variables |
|---|---|---|---|---|
| IM (XMPP) | 5222/tcp (STARTTLS) | 5223 (direct TLS) | 5269/tcp server-to-server | `C_System_Services_IM_Port` (5222), `_IM_SSLPort` (5223), `_IM_AltPort` (5269) |
| SIP | 5060 tcp+udp | 5061 | RTP range UDP, port guide says `10000-10255`, configurable | `C_System_Services_SIP_Port`, `_SIP_SSLPort` |
| Conferences (WebRTC) | UDP 10000 from client to videobridge (optional, highly recommended) | server → `jwt.*.icewarp.com` 443 | | |
| FTP | 21 (or 20) + passive range | 990 | | `C_System_Services_FTP_Port` (21), `_FTP_SSLPort` (990), `C_FTPService_Active` |
| SOCKS (IM file transfer) | 1080 | | System > Services | |
| SMS | no own port: HTTP API on the web server `/sms/` | | COM port for GSM modem | |

- **5223:** the Service Ports page says "port 5223 is obsolete and is not to be used"; the API reference and network ports guide still list 5223 as XMPPS. On 14.3.0.16 `xmppbridge.xml` has 5222 and 5269 but no 5223, so do not use 5223.
- **UNCLEAR (important):** the ports guide says client XMPP 5222/5223 (user PC rows) are "available up to version 14.2". Another table in the same guide lists XMPP with no version limit. RESOLVED on 14.3.0.16: the `im` daemon does not open these ports itself; they belong to the separate `xmppbridge` service (`:5222,:5269` in `xmppbridge/xmppbridge.xml`), which is installed but was disabled. Check `systemctl status xmppbridge` and `ss -lntp`; enabling it was not tried.
- **Access mode:** every service (IM, VoIP, SMS, FTP) is enabled/denied per **domain** and per **user** on the Policies tab (console: Domains and Accounts > Management > domain/user > Policies).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/System Node/Services/Service Ports.htm] [src: https://support.icewarp.com/hc/en-us/articles/6808711405585-Network-ports-guide-in-IceWarp] [src: IceWarp-Server API Variables, System-Services] [src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Instant Messaging/Access Mode - Policies.htm] [src: .../VoIP Service/Access Mode – Policies.htm]

---

## 1. Instant Messaging (XMPP/Jabber)

Console node: **Instant Messaging** (tabs General, Services, Trusted Hosts, Archive/History). Any XMPP client works (WebClient IM, Psi, Pidgin). User logs in with e-mail address + password.
[src: .../Instant Messaging/Instant Messaging.htm]

### 1.1 General
| Option | Effect |
|---|---|
| Enable anonymous server to server communication | federate with any server (their DNS A records must be right); assumes domain name = IM host |
| Enable new account registration | clients may self-create accounts (public IM); keep off on a company server (own advice) |
| Start / Stop | IM service |

[src: .../Instant Messaging/General.htm] [src: .../Instant Messaging/Multiple Server Communication.htm]

### 1.2 Trusted Hosts (when not anonymous)
Add/Edit/Delete/order/Edit File. Fields: `Domain` (allowed remote domain), `Host` (only if different and not DNS-resolvable). If host differs from domain the remote owner should publish SRV, e.g. `_xmpp-server._tcp.example.com. 86400 IN SRV 0 5 <port> im.example.com`.
**s2s SRV port: `_xmpp-server._tcp` = 5269**, the registered port (RFC 6120, 14.7), also in the self-hosted DNS KB and in `xmppbridge.xml` of 14.3.0.16. Wrong in the docs: `5060` on the Trusted Hosts page (SIP port) and 5222 in the cloud DNS KB (client port).
Client SRV: `_xmpp-client._tcp` = 5222.
[src: .../Instant Messaging/Trusted Hosts.htm] [src: https://support.icewarp.com/hc/en-us/articles/40715602225169] [src: https://support.icewarp.com/hc/en-us/articles/34467748017169] [src: .../Instant Messaging/DNS SRV Records Configuration.htm (just points to manual.chm "DNS Records Configuration")]

### 1.3 Services tab (conference rooms, gateways, proxy; not user accounts)
| Field | Values / notes |
|---|---|
| Service | host name, needs its own DNS A record; a gateway domain (`icq.example.com`) must **not** be an IceWarp domain |
| Category | `conference`, `gateway`, `proxy` |
| Type | Private (room created on demand), Public (permanent room), Service (events/monitoring), icq, aim, yahoo, msn, irc, myspace, gadu-gadu, xmpp, simple, sametime, silc, groupwise, bonjour, email, bytestreams |
| Namespace | gateways: `jabber:iq:register;jabber:iq:gateway`; conference: none; bytestreams: `http://jabber.org/protocol/bytestreams` |
| Module | `email.dll`, `service.dll`, `purple.dll` (Linux: `.so` / `libpurple.so`) in `<install_dir>/modules` |
| Parameters | libpurple `protocol=prpl-<net>` (aim, bonjour, facebook, gg, novell, icq, irc, msn, myspace, silc, simple, meanwhile, jabber, yahoo) |
| Browse | Public = listed in service discovery; Private = must know the name |
| Privacy | restrict with `IMServices.dat` (XEP-0016 privacy list, `<item type='jid' value='a@example.com' action='allow|deny' order='n'/>`), "Edit File" |

Group chat: needs a conference service; room created from the client; Psi group chat password not supported.
External networks (ICQ/AOL/MSN/Yahoo/Facebook via Purple Server) = `legacy`; Google Talk via `jabber` protocol (legacy).
[src: .../Instant Messaging/Services.htm] [src: .../Instant Messaging/Group Chat Modules.htm] [src: .../Instant Messaging/Purple IM Module.htm] [src: .../Instant Messaging/Psi Group Chat.htm]

### 1.4 Archive / History
| Option | Location |
|---|---|
| Enable message history | user mailbox `IceWarp/mail/<domain>/<user>/~im/history`, served over XMPP (multi-device) |
| Enable message archive | `<install_dir>/logs/im` |
| Delete message archives older than | days (0 = keep) |
| Open Message Archive Directory | button |
| Enable presence history logging | `<install_dir>/IceWarp/logs/im-presence/`; line format `[19:11] <user@example.com> (away) comment` |
| Delete presence history logs older than (Days) | 0 = keep |

[src: .../Instant Messaging/Archive - History.htm]

### 1.5 Shared roster
Domain > Policies > "Instant Messaging shared roster (Populate with all domain users)" > Save immediately. Creates `{install_dir}/config/{domain}/roster.dat`; one entry per line: `[group_or_domain]` or `[group_or_domain];;Name shown in roster`. Users need not authorise each other.
[src: .../Instant Messaging/Auto-populate IM Roster.htm]

### 1.6 File transfer behind NAT
1. System > Services: enable SOCKS; "SOCKS server IP" = public IP (or a hostname that resolves correctly from LAN and WAN).
2. IM > Services: `proxy.<domain>` , category bytestreams, type proxy, namespace above. The JID needs no DNS record.
3. Client: Data Transfer Proxy = that JID. SOCKS IP:port must be reachable from outside. After changing the IP restart **Control and IM**, then users re-login to WebClient.

[src: .../Instant Messaging/File Transfers between Clients.htm] [src: .../System Node/Services/Service Ports.htm]

### 1.7 Login problems / client setup
- AD-authenticated accounts: client must use plain auth (use TLS), or first log in once via a plain-text service (WebClient, Outlook) so the password syncs for challenge-response (repeat after each password change); or force PLAIN only: System > Advanced > Protocol, check `PLAIN` only.
- Psi: 5223 needs "Legacy SSL"; 5222 encryption Never / When available / Always. Pidgin: protocol XMPP, username + domain; unique Resource per device.

[src: .../Instant Messaging/Setting up a XMPP-Jabber Client (Psi).htm] [src: .../Instant Messaging/First Run of Psi.htm] [src: .../Instant Messaging/Pidgin First Run.htm] [src: .../Instant Messaging/Install and setup Pidgin.htm] [src: .../Instant Messaging/Installation-and-setting-pidgin-imclient/Gateway Setup.htm]

### 1.8 Extras
- Mail → IM: in rules/forwards only (not from SMTP clients) `xmpp:user@example.com` or `xmpp:user@example.com?online` (only if online). IM → mail: send to `user%example.com@<emailtransport node>`. To stop replies going back as IM set API var `C_IM_EmailTransportNode (NOT in 14.3.0.16)`. [src: .../Instant Messaging/Email via IM.htm]
- Monitor transport: register "Service Monitor Gateway"; JIDs `events%Calendar@monitor.<domain>`, `tasks%Tasks%Private@monitor.<domain>`, shared `events%john%example.com@monitor.<domain>`, stats `smtp@monitor.<domain>` (SMTP, POP3, IMAP, Control, FTP, GW, IM, SIP). [src: .../Instant Messaging/Monitoring via IM.htm]
- GroupWare items can be sent through WebClient IM. [src: .../Instant Messaging/Sending GroupWare Items via WebClient IM.htm]

---

## 2. VoIP / SIP

Console node: **VoIP** (General, Advanced, Dial Plan, Trunks, Extensions/Devices/Queues, IVR, Services, Text To Speech). Server is SIP registrar + proxy + redirect. The SIP domain must be a domain or domain alias on the server with a DNS A record.
Call routing priority: **1 Dial plan → 2 Trunks → 3 Location service (registered users) → 4 Extensions.**
[src: .../VoIP Service/VoIP Service.htm] [src: .../VoIP Service/General.htm] [src: .../VoIP Service/How a call gets through.htm]

### 2.1 General
| Option | Notes |
|---|---|
| Require authentication | off = anonymous SIP (toll-fraud risk, own note); "B" button edits bypass file (IP ranges, users, domains) |
| Local network | all local IPs, `;` separated |
| Local interface host | local IP of the SIP server |
| External interface host | page wording: "local IP address of any external interface (probably your router or firewall)" |
| Max number of simultaneous calls | extra calls rejected; ~8 kB/s per call |
| Log user calls to user mailbox | required for Redial |
| Log all calls to file | path; `yyyy mm dd` allowed, e.g. `<InstallDirectory>\SIPyyyymmdd\sip.log` |
| Record all calls to | MP3 path |

Wrong routing fields are "the biggest cause" of SIP problems. [src: .../VoIP Service/General.htm]

### 2.2 Advanced
| Option | Notes |
|---|---|
| Use Telephone/E164 Number Mapping (ENUM) | NAPTR lookup in `164.arpa`, then `e164.org`; higher priority than trunks |
| Use extended DNS lookup (NAPTR and SRV) | `_sip._udp/_tcp/_tls.<domain>` |
| Use RTP NAT Traversal proxy and streaming server | required behind NAT and for WebMeetings; streams = API var `c_system_services_sip_rtpmax`, concurrent calls = half of it; other settings: API vars containing `rtp` |
| Local RTP port range from / to | open them on firewall/router |
| Contact: registration expiration (Sec) | client re-register interval |
| Call Dialer Agent: Alias / Name | name shown when the server rings the caller's phone first |

SRV port: VoIP page examples use `5600` (udp/tcp) and `5601` (tls); service ports and DNS KB use 5060/5061. Use 5060/5061: `c_system_services_sip_port` and `_sslport` on 14.3.0.16; the 56xx numbers are misprints.
NAT: one proxy port per user talking outside the domain.
[src: .../VoIP Service/Advanced.htm] [src: .../VoIP Service/Working behind a firewall or router.htm] [src: .../VoIP Service/DNS SRV Records Config.htm] [src: https://support.icewarp.com/hc/en-us/articles/34467748017169]

### 2.3 Extensions, devices, queues
- **Devices** (phone logins separate from mail accounts): Name, Login, Password, User (link to extension), Caller ID (overrides phone), Location, IP (restrict login source), Note.
- **Extensions**: Number (`300`, `300 - 315`, `300;301`; unique), Name, Email, Location, Caller ID (overrides device), Call Forwarding.
- **Queues**: same plus Members (ring group).
[src: .../VoIP Service/Extensions/Extensions-Main.htm] [src: .../Extensions/Devices.htm] [src: .../Extensions/Extensions.htm] [src: .../Extensions/Queues.htm]

### 2.4 Dial Plan
Rule: Active, Description, Number match (`Equals | Matches (RegEx) | Starts with | Ends with | Contains`), Number (several `;` if not regex; domain optional), Strip number from target, Type, Target (`;` list: groups, VoIP groups, accounts, other rule numbers), Forward After (Sec) (also forwards immediately if none registered / all reject or busy), Forwarding To. Advanced: Trunk (`None | Call from trunk | Call not from trunk`), Time Filter, "Apply if URI not registered in the location service". Export Numbers To CSV.
Types: `Hunt Groups` (ring all), `Circular Hunting` (round robin), `Set Call Forwarding` (blank target deletes forwarding; non-existent target = away), `Redial Last Number`, `Call Pickup` (target `*` = everyone; empty = same VoIP group).
Gotchas: **order matters** (a number matched by a rule skips rules above it when referenced; put referenced rules below); rules beat local accounts; user-level forwarding is just a generated rule. Example codes: `*13<number>` set forwarding, `*88` cancel. Forwarding Time 0 = all at once; >0 = add targets progressively.
[src: .../VoIP Service/Dial Plan/Dial Plan.htm] [src: .../Dial Plan/Dial Plan Examples.htm]

### 2.5 Trunks (SIP gateways to PSTN)
Buttons Add/Edit/Delete/Save/Load. General: Active, Title, Domain, Proxy, Username, Password, Expiration (Sec) (re-register), Max. number of simultaneous calls, Contact header (e.g. `user@127.0.0.1`), Rewrite From header with, Rewrite To header (normally off), Rewrite Contact header, Do not REGISTER this trunk, Do not use NAT Traversal for this trunk.
Outgoing tab: regex rules + rewrite; **"Restrict to registered users"** (recommended: otherwise gateway is open to anyone who knows it); User list.
Incoming tab: users/numbers to ring; none = call ignored (not even rejected); several = ring all.
Skype gateway via SipToSis (`legacy`; `host_port=5080`, trunk server `127.0.0.1:5080`, rule `^(1)(.*)@(.*)$` → `$2@127.0.0.1:5080`).
[src: .../VoIP Service/Trunks/Trunks.htm] [src: .../Trunks/Skype Gateway.htm] [src: .../VoIP Service/SIP Gateway.htm] (Third-party SIP dialling page only points to WebClient admin guide: .../Dialling over 3rd Party SIP Server.htm)

### 2.6 Services (Java; `legacy` text says Java 6/7, bitness must match server)
Each needs credentials: preferably a **Device**, or a system account. Ports per service can be set in GUI or `<install_dir>/config/voicemail.xml` `<proxy>IP:port</proxy>` (default VoIP port 5060).
| Service | Fields |
|---|---|
| Voicemail | Active, Insert default values, Domain, Proxy, Username, Password, Audio (`;` list); Send Mail: Server, From, To, Subject, Attachment, Body (`%email%`). Reached only by forwarding (Dial Plan or user VoIP tab); message mailed as MP3. Put own audio in `voip/audio` |
| Echo | Active, Domain, Proxy, Username, Password, Audio, Bye, Echo without recording |
| WebMeetings | Active, SIP Number (default `conference@<primary domain>`), PSTN Number (informational; needs a trunk), audio prompts (.wav only). Needs Java, NAT Traversal on, **WebMeetings service** running (System > Services) |

`voicemail.xml` profile types `VOICEMAIL | ECHO | AA`; `maxcalltime` -1 unlimited, 0 stop after audio, N seconds; variables `%callee_email% %callee_alias% %callee_domain% %caller_email% %caller_alias% %caller_domain% %length% %time <fmt>%`.
[src: .../VoIP Service/Services/Services.htm] [src: .../Services/Voicemail.htm] [src: .../Services/Echo.htm] [src: .../Services/WebMeetings.htm] [src: .../IVR/IVR Examples.htm]

### 2.7 IVR and Text to Speech
- IVR: Active, unique Name, Domain, Proxy (default `127.0.0.1`), Username/Password (IVR account; `<proxy,username>` unique). Profiles > Sections > rules (`Default | DTMF | Timeout`, regex optional) > actions: Play audio file, Go to section ID, Forward call to, Record audio file (`%tempfile%`), Execute application (params e.g. `%DTMF $1%`; no output = error and retry; may return `<action>` XML), Copy file (`src;dst`), Delete file, Silence, Text to speech. Test / Export Graph (.gv).
- TTS: Output directory (absolute), Application (optional; default Windows TTS), e.g. `d:\icewarp\TSSpeech.exe /Wav /Hidden "%s" "%s"` (input text file, output file). Changing Windows engine = `windows only`.
[src: .../VoIP Service/IVR/IVR.htm] [src: .../VoIP Service/Text To Speech.htm]

### 2.8 Click-to-dial
Outlook Sync ("Dial via IceWarp Server") / WebClient ("Dial"): server rings your registered SIP client, then the target; the client app only initiates. Works with any SIP client. [src: .../VoIP Service/Use Dial via SIP.htm]

### 2.9 Conferences (WebRTC, current)
Apparently separate from the SIP WebMeetings above (own reading). Licence-gated: valid paid licence → `config/jitsicert.dat`; if missing at Control restart, JitsiAutoConfig calls `https://jwt-global.icewarp.com/api/configure` (and regional jwt hosts) using licence parameter `teamconferenceprovisioningservice`, and rechecks at random intervals. No dedicated log: check the maintenance log; black window → browser F12 console; check Autoconfig service and licence.
[src: https://support.icewarp.com/hc/en-us/articles/28279908826897-Troubleshooting-IceWarp-Conferences] [src: network ports guide]

---

## 3. SMS service

Console node: **SMS Service** (General, Incoming Messages, Outgoing Messages, Users). Bridges mail ↔ SMS through GSM modem or HTTP gateway; multiple gateways load-balance and fail over.
[src: .../SMS-Service/SMS Service.htm] [src: .../SMS-Service/Why Would I Want More Than One SMS Gateway.htm] [src: .../Why Do I Need SMS Service.htm]

### 3.1 Gateway (General tab > Add)
General tab also: "System account settings" (SMS account options), local HTTP gateway URL; list columns ID, Description, Type, Active.
| Field | Notes |
|---|---|
| Active | |
| ID | unique; used by rules and `?id=`; unspecified = load-balanced |
| Type | `GSM Modem` or `HTTP Request` |
| Device | GSM: COM port (type number, e.g. `COM16`, for virtual ports). HTTP: provider URL (templates: another IceWarp, Clickatell) |
| Template / Description | |
| PIN/Password | modem SIM PIN; for HTTP gateway = password of the incoming delivery script |
| E-mail From | rewrite From of received SMS: `sms:%s@example.com` (needed for Reply-To) or `%s` |
| SMS Center | only if not stored in modem; not for HTTP |

Hardware: any AT-command GSM modem (tested: Siemens ES75, Huawei E220/E1556, MTCBA-G-F2); phones often send only. Linux supported (serial library), read timeout 16 s, auto re-init after failures. Gateway log lines are prefixed with gateway ID.
[src: .../Reference/General.htm] [src: .../Reference/Reference.htm] [src: .../GSM-Service.htm] [src: .../What Hardware Will I Need.htm] [src: .../Technical Specifications.htm]

### 3.2 HTTP gateway
Tested: Clickatell, Routo. URL variables: `%number% %data% %udh% %binary% %pid% %dcs% %sender% %sender_phonealias% %parts% %condition%`; modifiers `;unicode ;isunicode ;isascii ;isbinary ;value= ;hex ;len ;b64 ;charset=`. `%number;interprefix=00%` replaces leading `+`. `%sender_phonealias%` = user's Phone # field.
Example: `http://<server>/sms/?number=%number%&data=%data%&udh=%udh%&binary=%binary%&pid=%pid%&dcs=%dcs%&sender=%sender%`
Client certificate: `<CLIENTCERT>/path/cert.pem</CLIENTCERT>` (PEM) in `<install_dir>/config/smsgateway.dat`, use HTTPS URL.
[src: .../HTTP-Gateway.htm] [src: .../HTTP-SMS-Service-Setup/HTTP SMS Service Setup.htm] [src: .../HTTP Gateway with Client Certificates.htm]

### 3.3 Sending
- HTTP API: `http://<domain>/sms/?number=+15551234567&data=hello[&user=&pass=]` + `maxmsgs, binary, udh, pid, dcs, sender, authenticated, reply, id, value`.
- `sms:` URI anywhere an address works (forwards, rules, watchdog, notification accounts): `sms:<number>?user=&pass=&maxmsgs=&id=…`; `@` inside a parameter → `%40`.
- `maxmsgs`: max 128 (12 recommended by SAR limit 2048 B); WebClient default 5; HTTP requests unlimited. **CONFLICT:** default for `sms:` is 1 (Available Parameters) vs 3 (protocol examples).
- `authenticated=1` skips authentication — never expose to untrusted callers (own note).
- WebClient: New > SMS. Outlook needs `"sms:+15551234567"@example.com`; without SMTP AUTH: `"sms:<n>?user=<u>&pass=<p>"@<domain>`; full-address logins use `%` for `@` and need "Convert characters % and / to @ in usernames" (Login Policy).
- Desktop-client helper: account `sms` in primary domain, Mailbox = NULL, Forward To = `sms:%%extensionnosep%%` (optionally `?maxmsgs=7`); then mail `sms:+15551234567@example.com`. Do **not** put user/pass in that forward = anyone could send unauthenticated. Mailing-list system accounts cannot send SMS; add members as `sms:<n>?user=&pass=@<domain>`.
[src: .../Sending-SMS-from-server/2306.htm] [src: .../Sending-SMS-from-server/2308.htm] [src: .../Available Parameters.htm] [src: .../HTTP Request/HTTP-Request.htm] [src: .../Sending-SMS-from-email-clients/Sending SMS from Email Clients.htm] [src: .../Outlook-and-Other-Desktop-Clients.htm] [src: .../Directly from WebClient.htm] [src: .../Directly from Outlook Contact Lists.htm]

### 3.4 Receiving
- Incoming tab: "Deliver according to #email# in received messages"; "Deliver to original sender of received reply message (keep a list of sent messages)" + "Keep the records for" (min/h/days) + conflict message when several links exist; content filters (order top-down, Export/Import XML). Messages with empty body go to trash.
- Reply-To needs all three: From rewrite `sms:%s@example.com` + both delivery options. Reply-To skips incoming filters; `#user@example.com#` in text routes directly (rules applied).
- Third-party push: provider posts to scripts in `<install_dir>/html/sms/` (examples, `deliver.html`) calling `IceWarpAPI->SMSIncoming("number=..&id=..&pass=..&data=..")`; gateway ID + password must match; needs a provider "MO" number; logged in API log (True/False).
- Two servers: A (no modem): HTTP gateway URL `https://serverB/sms/?number=%number%&data=%data%&udh=%udh%&binary=%binary%&pid=%pid%&dcs=%dcs%&sender=%sender%&msgid=%msgid%&user=U&pass=P`, set ID and PIN. B (modem): incoming rule "All messages" > Execute application type URL `https://serverA/sms/deliver.html?number=%%from%%&id=<gwid>&data=%%body%%&pass=<gwpin>`.
[src: .../Reference/Incoming Messages.htm] [src: .../Receiving SMS from Third Party Gateways.htm] [src: .../Sending-SMS-from-server/HTTP Request/HTTP Request - Delivery Script.htm] [src: .../Sending-SMS-from-server/Scenario Example.htm]

### 3.5 Outgoing rules, queue, NDR
- Destination header in filters is `number[@gatewayID]`. Route with Edit Message Header on `To:`: regex `^(?!.*@)(.*)$` → `$1@gatewayid`; prefix routing `^(\+1)(.*)` → `$1$2@usgw`; add `&sender=%sender_phonealias%` to rewrite caller ID (carrier must support). Then "Stop processing more rules".
- Gotcha: if **any** outgoing rule matches, the gateway named by sender's domain is expected; with no match the `@` part is ignored. A message pinned to a failing gateway stays queued.
- Archive all SMS: rule forwarding to an archive mailbox.
- NDR like SMTP (SMTP > Delivery > Warning); expiry default 7200 min (5 days), `tool modify system C_SMSService_ExpireMins <minutes>`.
- **CONFLICT:** Gateway dialog says IceWarp does not support SMS splitting (>150 chars is the provider's job); Technical Specifications says long messages are auto-split with SAR (Unicode 70 / 8-bit 140 / 7-bit 160).
- Charsets Unicode and GSM 03.38; if "Use MDA queue for internal message delivery" is on, forwarding to SMS/IM works too. SIP `MESSAGE` rule → SMS: `<METHOD>MESSAGE</METHOD><SMS>1</SMS><RESPONSE>200 OK</RESPONSE>`. XMPP → SMS: JID `<number>@sms.<domain>` (no `%`). PHP `API->SendSMS`, `SMSHTTP(..., BypassAuth)`. SyncML 1.2 push via SMS (`legacy`).
[src: .../Reference/Outgoing Messages.htm] [src: .../Technical Specifications.htm]

### 3.6 Users, authentication, limits
Order: SMTP AUTH / domain-user Policies → else list in SMS > Users → else system auth; then `sms.dat` is read; user not listed = denied. Authentication required by default.
`sms.dat` lookup: `mail/<domain>/<user>/sms.dat` → `config/<domain>/sms.dat` → `config/sms.dat` → defaults. SMS-only users: `config/smsusers.dat`. Stats for IceWarp users: `smsstat.dat`. Record: `user:password:gateway:description:maxsend:sent:lastsent:prevsent:expire:inactive`. API vars `D_SMSContent`, `U_SMSContent`.
SMS account fields: Active, User, Password (blank = no auth needed — avoid), Description, Gateway, Expire, Monthly message limit (0 = unlimited), sent this/previous month (editable to reset), Last sent.
[src: .../Reference/Users.htm]

### 3.7 ActiveSync / SyncML
EAS 14.0+ SMS sync. A phone can be the outbound gateway if: state Allowed; sends Provision/Settings with `EnableOutboundSMS=1`; syncs its Outbox (~15 min or Ping). One active AS gateway at a time; server mails "New SMS gateway is set" / "No SMS gateway is set". iOS, native Android, Windows Phone do not sync SMS (some Samsung do; 9Folders receive only).
[src: .../SMS-Service/SMS Synchronization.htm]

---

## 4. FTP service

Console node: **FTP Service** (General = sites; Synchronization). **Runs inside the Control service.** Several sites possible, one IP each. FTP and FTPS; client example FileZilla.
[src: .../FTP Service/FTP Service.htm] [src: .../Reference/General Tab/General Tab.htm] [src: .../Recommended Clients.htm]

### 4.1 Site dialog
| Tab | Fields |
|---|---|
| FTP Site | Site (URL), Description, Home directory (`$$homedir$$ $$username$$ $$groupname$$`, `$$domain$$ $$email$$` with system integration), IP Address (or All Available), Enable W3C logging, Logging file path (`yyyy mm dd` variables), Delete logs older than (Days) (0 = never) |
| Options | Maximum connected users; Maximum connections from single IP address (4xx when exceeded); **Passive port range from/to** (open on firewall); **Passive mode external IP address** (behind NAT); Passive mode local network; Require OTP authentication (S/KEY, RFC 2289); Welcome message |
| Access | IP ranges Grant/Block, ordered; `*` wildcard, `192-193.*.*.*` ranges, `;` list |
| Aliases | Alias (path relative to root) → Path (relative/absolute, variables allowed) |

### 4.2 Users and groups
- User types: `System` (maps to IceWarp account, uses its password), `Local` (own password), `Anonymous` (never give admin/write rights). Fields: Username, Name, Password, Account, Group, Home directory.
- One group per user. Group: Name, Description, Home directory, **System Integration** + **Restrict to** (domains/users, `;`; empty = **all** server users).
- User settings always override group settings. `$$groupname$$` = first group only. Home folder auto-created on first login (anonymous too).
- User/group options: download speed, upload speed, download amount, upload amount limits (0 = none), upload/download ratio.
- Path permissions: Relative path (trailing `/`; `/` = home; `*` = default for all other), Full (per-user alias), Inherit, Get, Access directory, List, Put, Rename, Append, Make directory, Delete, Remove directory, Maximum directory size (MB, 0 = none). Access without List = folder looks empty.

[src: .../FTP Service Dialog/FTP Site.htm] [src: .../Options.htm] [src: .../Access.htm] [src: .../Aliases.htm] [src: .../Users/User.htm] [src: .../Users/User Options.htm] [src: .../Users/User Permissions.htm] [src: .../Users/Users.htm] [src: .../Groups/Groups.htm] [src: .../Groups/Group.htm] [src: .../Groups/Group Options.htm] [src: .../Groups/Group Permissions.htm] [src: .../FTP Service Dialog/FTP Service Dialog.htm] [src: .../Reference/Reference.htm]
[src: .../FTP Hints/FTP Hints.htm] [src: .../Path Variables.htm] [src: .../Warning - User vs. Group.htm] [src: .../Tip - System Integration Group.htm] [src: .../Tip - Effective Usage of $$username$$ Path Variable.htm] [src: .../Tip - Aliases – Globally Inform Users of Particular Group.htm]

### 4.3 Synchronization (scheduled copy/mirror)
Item: Description, Group, Log File (.txt), Mode: `One-way simple` (never deletes) / `One-way clone` (**deletes extra files in destination**) / `Two-way` (deletions propagate); Recursive; Type `FTP` or `Directory` for source and destination, each with Server, Username, Password, Directory (`/`), Ignore List (regex, e.g. `\.db$`), File Check `<FilePath>=[<regex>]` (run only if marker exists); Schedule; Sync Now; Logs.
Trick: site home `$$homedir$$` lets an account reach its mail folder over FTP, so a sync task can back up mailboxes (gives FTP access to mail; own note: restrict it).
[src: .../Reference/Synchronization Tab.htm] [src: .../FTP Hints/Tip - Server Sync – Live Backup of Mail Folder.htm]

## 5. Quick checks (own suggestion, not from docs)
`ss -lntup | grep -E ':(21|990|5222|5223|5269|5060|5061|1080)\b'`, then compare with `C_System_Services_*_Port` values in the API Console.

## XMPP on 14.3: the xmppbridge service
- Unit `xmppbridge` ("XMPP bridge for IceWarp TeamChat and XMPP") runs `/opt/icewarp/xmppbridge/xmppbridge -config=/opt/icewarp/xmppbridge/xmppbridge.xml` as the IceWarp user and listens on 5222 and 5269. It restarts on failure after 120 s. (observed; it was installed but disabled)
- Check: `systemctl is-enabled xmppbridge; systemctl is-active xmppbridge; ss -lntp | grep -E ':(5222|5269)\b'`, `tool.sh get system c_system_services_uselocalxmppbridge`, `ls xmppbridge/`, then firewall and the domain/user access rights for IM.
- To turn it on, the ordinary way would be: review `xmppbridge.xml` against `xmppbridge.xml.example`, then `systemctl enable --now xmppbridge`, then open the ports. **Not tried**, and no official page describes it: test on a snapshot and ask IceWarp support about licensing.
