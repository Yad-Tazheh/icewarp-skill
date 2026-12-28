# IceWarp: product, editions, requirements, sizing, HA, apps, releases

Contents: 1. What it is, and the component map | 2. Editions and licensing | 3. System requirements and sizing (self-hosted) | 4. High availability design (vendor example) | 5. Downloads and client apps | 6. Limits | 7. Releases and security | 8. Support | 9. Files in the shipped `doc` folder (14.3.0.16)

Snapshot of official web pages taken 2026-12-26. Base URL below: `W` = https://www.icewarp.com

## 1. What it is, and the component map
All-in-one mail and collaboration server (current line "Epos", 14.x). Sold self-hosted (on-premises), cloud, or hybrid. Vendor: IceWarp (formerly Merak Mail Server; company founded 2001, Prague).

| Area | Parts listed by vendor |
|---|---|
| Mail server | SMTP/ESMTP, IMAPv4 (push via IDLE), POP3, IMAP ACL and public folders, SASL, AD/LDAP, archiving, SmartAttach, IMAP/POP3 migration tool, list server, remote accounts, system/user/domain rules and filters, ETRN/ATRN, header/footer, IDN, multi-tenant, 2FA |
| GroupWare | CalDAV, CardDAV, GroupDAV, WebDAV, sharing and ACL, GAL (AD/LDAP compatible), iMIP scheduling, document locking and versioning |
| WebClient | Chrome 112+, Firefox 125+, Safari 16+, Opera 104+, Edge 112+ |
| TeamChat and Chat | stored in the GroupWare database (**SQLite not supported for TeamChat**), guests, XMPP bridge for legacy clients, API |
| Conferences | WebRTC audio/video/screen share, webinar mode, lobby, password, recording to server Files folder |
| Exchange ActiveSync | EAS 16.0 and 16.1, AutoDiscover, DirectPush, remote wipe, soft wipe, ABQ rules, device policies |
| SMS server | HTTP and modem gateways (USB/COM AT modems), Email-to-SMS, SMS-to-Email, HTTP API |
| FTP server | FTPS, IPv6, aliases, folder sync, OTP/S-KEY |
| Anti-spam | SpamAssassin engine, real-time pattern detection, DNSBL, SURBL, POP3/IMAP Intrusion Prevention, adaptive greylisting, DKIM, DMARC, SPF+SRS, charset filtering, black/white lists, Anti-Spam LIVE, IP reputation |
| Antivirus | internal engine, scans SMTP, IM, SOCKS, HTTP proxy, IMAP APPEND, GroupWare, FTP upload; reject/remove/clean; quarantine |
| System | SNMPv2c, UTF-8 storage, TLS with SNI, IPv4/IPv6, auth SHA1/MD5/Digest-MD5/CRAM-MD5/NTLM, Kerberos/GSSAPI SSO, Minger, API, RCP (SSL) remote administration, DB migration tool, DNS Tool, Domain Info, Server Diagnostics, automatic backup (settings, databases, mail), watchdog, logging (summary/debug/extended), syslog |
| Microservices (cloud-hosted helpers) | Dashboard, WebDocuments, Conferencing, Central API, Booking, modern Files and Notes UI, AI assistant |

Self-hosted installs can use vendor "Cloud Microservices" for conferencing and document editing while data stays on premises, so those features may depend on outbound connectivity to IceWarp.

APIs named by the vendor: Cloud API (central, calendars/files/contacts/tasks/mail); Mail API, Chat & Conferences API (both local on the server); Maintenance API (domains, accounts, server settings).

AI assistant = ChatGPT integration; needs the customer's own ChatGPT/OpenAI account.

[src: W/product/technical-specification/, W/product/api/, W/product/api-mail/, W/product/api-teamchat/, W/product/api-maintenance/, W/, W/product/epos/]

## 2. Editions and licensing

### Cloud plans (published prices, USD per user)
| Plan | Month / annual-billing month | Mail / total storage per user | Adds |
|---|---|---|---|
| Core | 1.50 / 1.35 | 2 GB / 4 GB | mail, calendar, chat, files, notes, tasks, contacts, AV, AS, mobile app, ChatGPT |
| Essential | 2.50 / 2.25 | 50 GB / 1 TB | documents + co-editing, TeamChat, conferencing + recording, mobile sync (EAS) |
| Business | 4.50 / 4.05 | 200 GB / 1 TB | Booking, webinar mode |
Desktop Client is optional on Essential and Business. 30-day free trial (cloud instance or self-hosted trial license). Self-hosted prices are not in the page text.
[src: W/pricing/]

### On-premises license (EULA dated 2023-11-03)
- Subscription license, per 1 year or 1 month. Includes maintenance (upgrades, AS/AV definition updates, fixes, security patches).
- One license per operating system instance (each VM or physical machine running IceWarp Server).
- License key re-activates itself periodically against the IceWarp License Server, so **the server needs outbound access to it**; manual re-activation may be requested. Offline activation only after prior authorisation from sales.
- Monthly subscriptions report account count and enabled services at re-activation, and send usage data by e-mail.
- Non-payment: after 14 days notice, functionality can be suspended or terminated; 30-day grace period to restore.
- The software can contain code that disables it: license violation, repeated failure to re-activate, expiry.
- Desktop Office, Outlook Sync, FileSync, TeamChat Desktop, Notifier have their own EULAs.
- Activate online: WebAdmin > API Console > Online License > enter Order ID > Save. CLI: `tool set system C_OnlineLicense Your_Order_ID`
- Client apps: activation key is in WebClient > Options > Licenses tab (or sent by IT); paste into the app's License dialog.
[src: W/others/license-agreement/, W/support/server-activation/, W/support/client-activation/]

## 3. System requirements and sizing (self-hosted)

| Role | CPU | RAM | Disk | Notes |
|---|---|---|---|---|
| IceWarp server | 4 | 16 GB | 200 GB | SSD for OS, config, logs only; mail/file data is extra. At least 2 GB storage per user |
| Database server | 2 | 8 GB | 50 GB | MariaDB 10.5+ or MySQL 8.0+ |
| Yoda full-text search | 4 | 8 GB | about 20 % of stored data | VMware, Hyper-V, Docker |
- Table = the page's default figures; the tool offers 100 / 500 / 1000 / 5000 / 10000 / 25000 / 50000 users but only one set is in the page text (not documented: which tier these figures belong to; use the live calculator for yours).
- 1000 users and more: LDAP/directory service recommended; large tiers need multinode. No HA in these figures.
- OS per sizing tool: Windows Server 2016 or newer; Rocky Linux 8/9, Alma Linux 9, RHEL 9.
  The release notes decide: for 14.3.0.16 they list RHEL 8/9, Rocky 8/9, CentOS Stream 9 (no Alma). Downloads offer RHEL 8 and 9 packages. The readme.txt shipped with the build still says Windows 2012/2016/2019 and RedHat 6/7/8 (stale).
- Databases: MySQL/MariaDB recommended, MS SQL Server supported, SQLite limited (default). Vendor download page: **use MariaDB, not the default SQLite, in every production environment**.
[src: W/product/technical-specification/, W/downloads/download/, <console folder>\doc\readme.txt]

### Vendor's reference deployment sizes (from its installation service)
| Setup | Servers |
|---|---|
| Standard without Yoda (up to 200 users) | 2 |
| Standard with Yoda (up to 1000 users) | 3 |
| POC (100 users) | 3 |
| HA baseline (up to 5000 users) | 14 |
[src: W/pricing/services/]

## 4. High availability design (vendor example)
| Layer | Design |
|---|---|
| Entry | two load balancers, active/standby, floating VIP with health check/heartbeat (vendor appendix: keepalived + IPVS fwmarks, dual stack) |
| Application | two identical IceWarp nodes, active-active, health-checked; losing one halves capacity |
| Database | MySQL replication (primary/replica) or cluster (e.g. Percona XtraDB Cluster) behind one stable endpoint (appendix: Percona 8.0, orchestrator, ProxySQL pair with VIP) |
| Storage | NFS shared by both nodes for mail, documents, uploads; must itself be redundant (appendix: ZFS replication + keepalived NFS failover) |
| Sessions (optional) | Redis or KeyDB instead of session files on shared storage, replicated (appendix: 2-node KeyDB multi-master + VIP) |
Full procedure: support.icewarp.com article 12958387661073 (HA and Load Balancing Clustering Options).
14.3.0.16 fixed `teamchatapi/iwauthentication.getLogin` working only on the same node behind a load balancer.
[src: W/high-availability-setup/, W/downloads/download/]

## 5. Downloads and client apps

### Server side
| Item | Version on 2026-12-26 | Note |
|---|---|---|
| Linux packages RHEL 9 / RHEL 8 | 14.3.0.16 (2026-12-22), 673 MB | new install and upgrade |
| Windows 64-bit package | 14.3.0.16 (2026-12-22), 850 MB | |
| VMware / Hyper-V image | 14.3.0.14 (2026-11-24), 3.5 GB | older than the packages: upgrade after deploy |
| Docker (IceWarp + Yoda, compose) | not stated | vendor describes it as for development and testing |
| Yoda VM images | not stated | if Yoda ran with Deep Castle, upgrade Yoda **before** IceWarp |
| Remote Management Console (Windows 64) | 14.3.0.16 | |
| Exchange and Kerio migration tools (Windows) | 14.3.0.11 | run on Windows, target Windows or Linux servers |
- Upgrading with more than 500 users: first add the WebClient database index (KB 4409548134161).
- Other migrations: Microsoft 365 and Google Workspace migrators run as cloud microservices; Axigen, Zimbra, MDaemon, others: vendor recommends third-party imapsync (mail only for generic IMAP).
- KB: ports 6808711405585; RHEL 9 install 40719167013777; Windows install 12795032593681; MariaDB on RHEL 9 40718557294097; Docker 12647046914833; DNS 40715602225169; backups 16578110038161 (all under support.icewarp.com/hc/en-us/articles/).
[src: W/downloads/download/, W/product/migration/]

### Client apps
| App | Platforms / requirements | Version / file |
|---|---|---|
| Desktop Client | Windows, macOS; Windows needs .NET Framework 3.5.1+; PGP | 14.3.0 `desktop-setup-14.3.0.msi` / `.pkg` |
| Desktop Office | bundled with Desktop Suite | - |
| Outlook Sync | Outlook 2016 and 2019 (listed, but support ended 2025-10-14), 2021, 2024, classic Microsoft 365 Outlook, 64-bit; **new Outlook not supported**; .NET 3.5.1+ | `outlook-sync-14.3.0.16.exe` / `.msi` |
| FileSync | Windows 8.1/10/11, macOS Catalina+ | 14.3.0 `IWFSSetup-x64-14.3.0.msi` |
| IceWarp Mobile | iOS, Android (mail on iOS; Android mail "early 2026") - mail needs server 14.3.0.2+ | app id com.icewarp.serviceshub |
| Authenticator (2FA) | iOS 9+, Android 5.1+ | - |
| IceChat | iOS, v13.0.2, 2021 (legacy) | - |
| TeamChat Mobile | v2.0, 2021, Android 6-10, iOS 11+ (legacy) | - |
Downloads under https://cdnfiles.icewarp.com/client/.
Outlook Sync: 2024 and classic Outlook for Microsoft 365 are supported (W/apps/outlook-sync/, W/download/apps/); the two pages that stop at 2021 are older.
Minimum versions supported by 14.3.0.16: Outlook Sync 14.1, Desktop Client 10.0, FileSync 14.1, mobile app 5.0, Authenticator 1.1.
[src: W/download/apps/, W/apps/*, W/downloads/download/]

## 6. Limits
| Item | Value |
|---|---|
| Conference / webinar participants | 500 / 5000 (tech spec). CONFLICT: home, pricing, comparison, mobile and Epos pages say up to 1000 attendees |
| Conference recordings | kept 30 days in call history |
| SmartAttach | large files become server links; optional password and expiry; free with all licenses |
| Cloud mail storage | 2 / 50 / 200 GB per user by plan |
[src: W/product/technical-specification/, W/, W/product/epos/, W/smartattach/]

## 7. Releases and security

### 14.3.0.16 (2026-12-16, includes 14.3.0.15; "Epos Update 3")
(2026-12-16 is the release-notes date; the download page shows 2026-12-22 for the packages.)
Upgrade impact: service restart yes (up to 15 min from 14.2.x), no config change, no DB migration, no breaking change, **rollback not supported**, take full backup first.

Security fixes (4):
- arbitrary server file read via TeamChat attachment paths (critical)
- unsafe logo file path in WebClient
- user signatures evaluated as templates/directives (now plain text)
- pre-auth SQL injection in TeamChat `files.invite.info` ticket owner field

Admin-relevant fixes (symptoms to recognise on older builds):
- `settings.cfg` left empty or corrupted when several services wrote it at once
- private DKIM key missing, external delivery failing
- Spamhaus ZEN error answers caused Intrusion Prevention to block legitimate IPs
- static routes failing with several e-mails in VALUE
- wrong ARC-Authentication-Results on gateway messages
- forwarding address built from To header instead of envelope recipient
- SRS used slave domain instead of master; with SRS on, sent mail was not archived and no Sent folder created
- crash when changing a POP3 account to IMAP & POP3; IMAP errors on read-only Archive mailbox
- full cluster domains shown when sharing a calendar
- EAS: deleting one occurrence re-sent the whole series
- WebClient 14.3.0.13: SQL error, missing column `evn_modified`
Changes: sharing disabled for IMAP/POP access; teamchatapi works behind an SSL proxy; SQLite migration handles local databases per account again; search in all archive folders; browser timezone detection.
[src: W/downloads/download/]

### Epos Update 3 features
Mail in the mobile app, Webinar mode with Q&A and polls, new Chat (threads, polls, external participants), Booking, multi-calendar side tab, better document search.
[src: W/whats-new/]

### CVE-2025-14500 (CVSS 9.8): unauthenticated remote code execution
Vendor tells admins of affected versions: full backup, update to a patched build (KB 39702252317713 "IceWarp Security Update"), restart the IceWarp service. Affected servers may redirect users to this advisory with Webmail suspended. Affected: 11.0.0 up to the builds before the fix. Fixed from 14.2.0.9, 14.1.0.19, 14.0.0.18 and 13.0.3.13 on (CVE-2025-14500) [src: https://support.icewarp.com/hc/en-us/articles/39702252317713]. Contact: vulnerability@icewarp.com.
[src: W/security-patch-needed/]

### Shipped release notes are old (legacy)
`doc\releasenotes.txt` in build 14.3.0.16 has entries only up to 2017-12 (legend `[+]` new, `[*]` improved, `[-]` fixed). Do not use it for 14.x changes.
[src: <console folder>\doc\releasenotes.txt]

## 8. Support
| Tier | Coverage | Response (Severity 1-2) |
|---|---|---|
| Standard (no SLA) | business hours (cloud: 24/7) | up to 72 h |
| Bronze | 8/5 CET or EST, 3 or 12 months | 5 h |
| Silver | 24/7 | 4 h |
| Gold (adds yearly health check, consulting, training) | 24/7 | 2 h |
| Platinum (adds twice-yearly checks and upgrades, SSL cert) | 24/7 | 1 h |
| Emergency (per incident, USD 400) | up to 2 h of engineer time | 2 h |
Severity 3-4: 48 h. Severity 1 = system down for all. Phone support only with a priority contract. Give Order ID, SLA ID or the onice.io domain. Upgrades cannot be performed by vendor on unsupported OS versions.
[src: W/support/sla-subscription/, W/support/get-help/, W/support/emergency-support/, W/support/cloud-support/, W/pricing/services/]

## 9. Files in the shipped `doc` folder (14.3.0.16)
| File | Size | Content |
|---|---|---|
| readme.txt | 1.7 KB | product blurb, stale OS list |
| license.txt | 16 KB | EULA 2023-11-03 |
| releasenotes.txt | 2.1 MB | change log, ends 2017 (legacy) |
| manual.chm | 20.9 MB | offline manual (see legacy-manual.md) |
| quickstart.pdf, webclientguide.pdf, whatsnew.pdf | 0.3 / 2.6 / 9.4 MB | PDF, not text; not reviewed |
[src: <console folder>\doc\]
