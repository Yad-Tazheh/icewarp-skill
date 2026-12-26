# F - Clients: Outlook Sync, Mobile app, FileSync, Desktop Client

Contents: 1. Outlook Sync (Outlook add-in, windows only) | 2. IceWarp Mobile (Android, iOS) | 3. FileSync (Windows, macOS, Linux) | 4. IceWarp Desktop Client (IWDC)

Base URL for sources: https://docs.icewarp.com/Content/ (paths below are relative).

## 1. Outlook Sync (Outlook add-in, windows only)

### What it is
- Binds an IceWarp account to an Outlook **POP3** account (stored in .pst, not .ost); syncs mail + calendar, contacts, notes, tasks, journal, files over an extended IMAP protocol. IMAP accounts in Outlook are not supported; one POP3 account can be bound per profile; it must be default. [src: OutlookSync/What_is_OutlookSync/Outlook_Sync_Profile.htm; Advanced_Setup proxy for SSO.htm]
- Local fake POP3 server on `127.0.0.1:5110` (default) that always answers "no new mail"; mail is never sent by Outlook Sync itself (Outlook sends via SMTP to the server). [src: OutlookSync/Advanced_Port_5110.htm]
- Never let the same profile also hold other account types (POP3/IMAP) pointing at the same address. [src: OutlookSync/What_is_OutlookSync/Outlook_Sync_Profile_Scenarios.htm]

### Requirements / licence
- Outlook 2016+; Windows 10/11, 32/64-bit (installer aborts below Windows 7 SP1). [src: OutlookSync/Installation_steps/Required_software.htm]
- Needs VSTO 4.0 runtime (bitness of Outlook) and Outlook 2010 Primary Interop Assemblies (for 2016+); auto-installed if the installer runs as admin. [src: .../Step3_Required_packages.htm]
- No separate activation: active server licence + properly configured server activates it. "Open license dialog" is disabled. [src: OutlookSync/Outlook_Settings/License and Updates.htm]

### Server side: ports and services
Check ports in System > Services > General (double-click a service).

| Port | Use |
|---|---|
| 143 / 993 | IMAP plain or STARTTLS / SSL (main sync) |
| 25 / 465 | SMTP plain / SSL (sending) |
| 110 / 995 | POP3 plain / SSL (only groupware-only profile) |
| 80 / 443 | WebDAV (event attachments), SmartDiscover (443 only), licence requests |
| 5229 | licence requests / complement services |

- WebDAV link comes from the server's "WebDAV & SmartAttach" setting; set it to HTTPS. Wrong WebDAV link = events with attachments do not sync. [src: OutlookSync/Installation_steps/Protocols_and_ports.htm; OutlookSync_Controls/Items Synchronization/Synchronization_delays.htm]
- SmartDiscover: always HTTPS; tries four addresses built from domain, MX and SRV records; SRV records must point to the secured port. Delivers ports, security and licence. If it fails the installer falls back to manual setup. [src: .../Step4_Automatic_configuration.htm]
- Proxies/antivirus may not recognise the IMAP extension and block it. [src: OutlookSync/Outlook_Settings/Login credentials.htm]
- Settings can be pushed to users per domain from Remote Console (pushed ones are greyed out for users). The option names are in the IceWarp Server "Outlook Sync" docs, not in these bundles. [src: OutlookSync/Advanced_Pushing_settings.htm]
- Update distribution: clients are offered `outlook-sync.exe` from the server's `Install` folder (Windows: `C:\Program Files (x86)\IceWarp\Install\outlook-sync.exe`); **restart the control service** after replacing it. Linux path not given. [src: OutlookSync/How_to_guides/How_to_set_automatic_updates.htm]
- Free/busy URL for Outlook (File > Options > Calendar > Free/Busy): `https://server.example.com/freebusy/?user@example.com`. [src: .../How_to_plan_meeting.htm]

### Install and deploy
- Download: icewarp.com/downloads/apps/. `.exe` for normal installs (**not via GPO**); `.msi` for mass/GPO installs. MSI needs Outlook already installed, an admin account on the client, delegation allowed; **cannot run under SYSTEM**. [src: .../Required_software.htm]

`outlook-sync.exe` switches [src: OutlookSync/How_to_guides/Command_prompt_run.htm]:

| Switch | Effect |
|---|---|
| `--silent` | no UI, implies `--noprofile` |
| `--uninstall` | remove (use with `--silent`) |
| `--log` | installer log to file |
| `--noprofile` | no profile questions, no new profile |
| `--noprofman` | no Profile manager (only for permission problems; use with care) |
| `--desdir='<folder>'` | override install folder (wizard cannot) |

- SSO: `outlook-sync-14.1.0.exe -sso`; `msiexec /i outlook-sync-14.1.0.msi SMARTDISCOVER=sso` (extension since server 12.1.1, GPO compatible). CONFLICT: doc writes `– sso`, `–sso` (typographic dash) and `–desdir`, while other switches use `--`. [src: .../Required_software.htm; Step8_Finishing_the_installation.htm]
- Wizard: language > licence > current user (no admin, AppData) or all users (admin, Program Files) > SmartDiscover (email, password, profile name; "Groupware only profile", "Configure manually", "Create profile") > profile > incoming (username = full address or local part per server login mode; host without http://; IMAP 143 Unsecured/Start TLS/SSL 993; **Test settings required** before Next) > outgoing ("Use same as incoming") > POP3 (groupware only; 110/995; SSL or plain only). [src: OutlookSync/Installation_steps/Step1..Step7]
- First start: if "Initial Synchronization" appears, **Yes deletes all data in the .pst (irreversible)**; **No** keeps it and uploads to server. [src: .../Step9_Starting_Outlook.htm]
- Uninstall: rerun installer > Uninstall, or Programs and Features. [src: How_to_guides/Uninstallation.htm]
- Existing profile with POP3 as default: install with "Create profile" unchecked, then IceWarp Sync tab > **Bind Profile**, restart Outlook. IMAP-only profile: add a POP3 account, make it default, bind it. New profile later: Profile manager (closes Outlook). [src: OutlookSync_Controls/Binding Profile.htm; Profile_manager.htm; How_to_add_POP3_account.htm]

### SSO (GSSAPI) proxy mode
Outlook has no GSSAPI, so Outlook Sync proxies it.
1. Keytabs on the DC for SMTP and IMAP; enable SSO + GSSAPI on the server (KB 4417939204113).
2. Outlook Sync Settings > Login credentials: server hostname (A record), SMTP/IMAP ports, SSL/TLS.
3. Settings > Advanced > Auxiliary Local Server must be running (ports any free, <=65535, avoid 25/465/587/143/993/80/443); stop it before changing ports.
4. In Outlook add a POP3 account: user `Connector`, any non-empty password, incoming `127.0.0.1`, outgoing also 127.0.0.1 with the auxiliary ports, **no encryption** on this local hop, untick auto test.
5. Switch Outlook Sync "Authentication type" to **Single Sign-on**.
Without SSO: incoming stays 127.0.0.1, SMTP may go straight to IceWarp and the auxiliary server is stopped. [src: OutlookSync/Advanced_Setup proxy for SSO.htm]

### Settings (IceWarp Sync tab > Settings)
| Tab | Options (default/notes) |
|---|---|
| Login credentials | Email; Authentication type (user+password / SSO); Username; Password (not updated automatically after a password change); Remember password; Change password; Do not show login errors; Hostname; IMAP port 143 (Unsecured/Start TLS/SSL 993); SMTP port 25 or 465; Manage certificates; Do not show connection errors; Used mailbox quota |
| Synchronization | Folders for automatic sync; Synchronize email signature from WebClient; folder structure every N min (default 60, do not go lower); Use Outlook Settings; priority folders every N min (default 1); standard folders (default 60, **never below 60**); Synchronize immediately after local change; Synchronize GAL automatically (min 60); Do not show progress; Revert changes in read-only folders |
| Advanced | Conflict resolution (Server wins / Client wins); Folder sync threshold (above it only Outlook change reports are checked, mail may be missed; keep <= ~1024); full-download mode Custom (Threshold for full download MB) / Headers / Full; Apply threshold to existing; Synchronize files in full-threshold mode; Sync items for last N days; Pause between processing ms (**never 0**); Skip trash folder startup check; auxiliary SMTP/POP3 ports + Start/Stop; Disable TNEF (restart) |
| Appearance | Language; notifications; sound (.wav 1-1.5 s); Handle read receipts + mode (ask/always/never) + template variables `%TO% %SUBJECT% %SENT% %READ%`; Address Book names: Numbered structure (recommended) / Folder name only / Full folder path / Manual (default) |
| License and Updates | Expires on; Check for updates (only if installed per-user or user is admin); current version |
| Logs | level: "Startup and errors only" / "Debug"; Show logs directory (daily traffic logs); Prepare logs from last two days (for support); Clear logs; auto delete after N days |

[src: OutlookSync/Outlook_Settings/{Login credentials,Synchronization,Advanced,Appearance,License and Updates,Logs}.htm]

Some settings (folder-structure and priority intervals, Use Outlook Settings) can be locked by the server. UNCLEAR: log directory path is not given (use "Show logs directory").

### Sync behaviour
- At start: folder structure + priority folders (default Inbox, Contacts; 1 min). Standard (default Calendar, Files, Journal, Notes, Tasks; 60 min). Other folders sync only when opened. Subfolders do not inherit sync type. 100 items checked per folder per iteration. [src: OutlookSync_Controls/Items Synchronization/Items synchronization.htm]
- Never synced: Outbox. GAL syncs only hourly, not overridable. [src: same]
- Controls: Synchronize (content), Folder Sync (names/rights; expensive), Notification center (Current situation: Downloaded/Uploaded/Internal X/Y; Session log, max 200 events). [src: OutlookSync_Controls/Outlook_Sync_Controls.htm; Notification Center/*]
- Tools: server-side Rules, Forwarder (Keep emails in mailbox), Responder (Disabled / Always / Once / Again after N days; only direct messages; time window; No Responder For). Variables `%%Subject%%`, `%%From_Name%%`. All reflected in WebClient. [src: OutlookSync_Controls/Tools.htm]
- Sharing: right-click folder/account > Folder Access Rights; presets All (no Administer), Full (incl. Administer), Read, Write, None, Custom; Inherit / Cancel Inheritance; Everyone/Anonymous = public. [src: How_to_guides/How_to_share/*]
- SIP click-to-call: server sends REDIRECT to the user's SIP phone. [src: How_to_set_SIP_calls.htm]

### Troubleshooting
| Symptom | Fix |
|---|---|
| Slow/stuck sync | Desktop antivirus: turn off SMTP/IMAP/POP3 scanning, exclude .pst folder, disable Outlook AV plugin (incoming only) |
| Events with attachments not syncing | WebDAV link (check SmartDiscover) |
| Missing folders / cannot manage content | Maintenance > **Clean Mailbox** (empties .pst and resyncs; export Outlook rules first, IceWarp Sync rules are safe) |
| Missing mail in one folder | right-click folder > Resynchronize; check sync threshold |
| Messages "pending" forever, not in Outbox (TNEF read receipt) | untick Advanced > Disable TNEF; Outlook > Mail > Tracking "Never send a read receipt"; Appearance > Handle read receipts; restart, Send/Receive, then re-tick Disable TNEF |
| Recipients get winmail.dat | tick Disable TNEF, restart Outlook |
| Certificate warning | trusting it installs it in Windows; remove via Login credentials > Manage certificates |
| GAL/contacts not in autocomplete | contacts folder > Show in Address Book |

[src: OutlookSync_Controls/Items Synchronization/Synchronization_delays.htm; Maintenance.htm; How_to_guides/How_to_deal_with_pending_messages.htm; How_to_manage_connection_certificates.htm; How_to_add_contact_folder.htm]

Rules conditions/actions (same engine as server rules): conditions on headers (From/To/Subject/Cc/Reply-To/Date/custom `Header:a;b`/any), body, attachment, size, priority, spam flag/score, sender/recipient local-remote-exists-member, sender IP, rDNS, trusted IP, SMTP AUTH, time, All. String tests: list `;`, RegEx, starts/ends/equals, from file. Actions: stop processing, forward (`sms:<number>`, `xmpp:<jid>`), move/copy to folder (`%%Extension%%` with address `user:folder@example.com`), encrypt (needs `cert.pem` in mailbox folder), send message, edit header, set priority/flags. [src: OutlookSync/Advanced_Rules_Conditions.htm; Rules_Actions.htm]

## 2. IceWarp Mobile (Android, iOS)
- Features: Rooms (TeamChat), Conferences, Files & Documents, account settings. Not described as a mail client on these pages. [src: IceWarp_Mobile/IceWarp_Mobile.htm]
- Onboard: WebClient > avatar > Mobile App > Install IceWarp Mobile app (QR to store); then "Login using QR code" against the WebClient Quick Log-in window; or email + password. Several accounts allowed, merged lists. [src: IceWarp_Mobile/First steps.htm; Your settings/You.htm]
- No server ports, activation or client log locations are documented on these pages.
- Security: app PIN lock (4 digits), Settings > Security (iOS only). [src: Your settings/How to guides/How to set additional security.htm]
- iOS: IceWarp shows in the Files app (Browse; enable via Edit if missing). [src: Files/Files.htm]
- Conferences: guests join by link with nickname only, no registration; lobby approve/reject; moderator mute/kick/block audio/video; recording, password, polls, screen share. [src: Conferences/*]
- Rooms: private/public; inviting an address without an account triggers the guest account invitation process; only rooms you created/cloned can be renamed/deleted; archive/activate, clone, follow, leave. [src: Rooms/*]

## 3. FileSync (Windows, macOS, Linux)
- Syncs Files & Documents (WebClient / Desktop Client) with a local folder. Download: icewarp.com/apps/file-sync/. Install: licence > destination folder > Install. Sign in with account credentials. [src: FileSync/FIleSync.htm; How to Install FileSync.htm]
- Scope: All shared folders / Select folders / Only my folders > **Sync Now**. Preferences: folder tree, language, storage folder, virtual drive, folders to sync, notifications, run at startup. [src: FileSync/How to Synchronize FileSync.htm]
- Only the chosen storage folder is synced (a subfolder `IceWarp` is created); folder `IceWarp Desktop Client Attachments` appears after sending a SmartAttachment.
- **Changing the storage folder deletes the old one** and resyncs from scratch. [src: FileSync/How to change storage folder.htm]
- No server ports, silent install or log locations documented.

## 4. IceWarp Desktop Client (IWDC)

### Platform, packaging
- Mail, calendar, contacts, tasks, notes, XMPP chat, conferences. Doc says "IOS and Windows" (UNCLEAR: probably macOS; UI mentions macOS keys). Part of Desktop Suite (with Desktop Office; wizard also offers FileSync, TeamChat). Download icewarp.com/downloads/apps/. [src: Desktop_Client/IWDC Introduction.htm; Getting Started/Getting Started.htm; IceWarp Desktop Client Wizard/Welcome to IceWarp Desktop Client.htm]
- Install: run suite wizard > licence > choose components > folder > Configuration Wizard (email + password). No silent/MSI install, system requirements or server port list documented in these pages. [src: Getting Started.htm]

### Account setup
- Automatic: provider presets > AutoDiscover > heuristics; with IceWarp server only username/password (SmartDiscover pulls ports). Manual ("Other", 6 steps) if it fails. [src: Getting Started/Account setup.htm; Settings/How to_settings/How to add calendars and contacts manually.htm]
- If calendars/contacts do not appear: Menu > Accounts > Add account > CalDAV (or CardDAV), address `https://mail.example.com/webdav/user@example.com`, user = email. Shared/public calendar: add a CalDAV account with its URL. [src: same; Calendar/Calendar Sharing.htm]

### Licence / activation
- Paid licence reactivates automatically. Manual: key from WebClient > avatar > Options > Licenses, or WebAdmin > Users & Domains > domain > account > Info > Client Applications > Licenses (IceWarp Desktop Client) > **Enable Client License**; then IWDC Menu > Help > License > paste > Activate. [src: Settings/How to_settings/How to activate the license.htm]

### Settings (Menu > Settings) that matter for support
| Item | Detail |
|---|---|
| General > Synchronization | at startup; every N minutes |
| General > Storage | database, default `C:\Users\{username}\AppData\Roaming\IceWarp Desktop Client`; when moving, copy all data files yourself |
| General > Backup | folder, periodic backup + retention; Menu > Backup = manual |
| General > Password Protection | startup password |
| Advanced (logs) | choose items logged (database, rules, cloud storage, IMAP, SMTP ...) and folder; new log file at each start. Default folder not stated (UNCLEAR) |
| Menu > Operations | executed operations, errors, log: first place for send/receive errors |
| Mail > Privacy | external content: block / safe senders / contacts / depending on tracking / all unsafe; tracking: Always ask (default) / block / allow |
| Mail > Attachments | cloud storage providers; per-type default action (reset here) |
| Mail > Automatic Archiving | by age; "User Archive" folder, excluded from search by default |
| Mail > Artificial Intelligence | turn off AI buttons (provider ChatGPT; text is sent to the provider only on explicit user action) |
| Signing and Encryption | PGP format Autoselect / PGP-MIME / Inline; passphrase cache; certificates and keys; key lookup. S/MIME needs a CA certificate. Lost private key = encrypted mail unreadable (incl. own Sent copies) |
| Online Meetings | IceWarp is default provider |

[src: Desktop_Client/Settings/{General,Advanced,Mail,Signing and Encryption,Online Meetings}.htm; Security/*.htm; Email/Email.htm]

### SmartAttach
Needs FileSync signed in with the same account. IWDC: Menu > Settings > Mail > Attachments > Cloud Storage Providers > Add (auto-detected `IceWarp - <path>`, else Custom: provider IceWarp, storage folder, server host, credentials). Attach, right-click > **Upload to IceWarp**; recipient gets a link; files land in `IceWarp Desktop Client Attachments`. To force large attachments to SmartAttach automatically: server Content Filters rule (Administration Console). [src: Settings/How to_settings/How to send smart attach.htm]

### Other
- Folder sharing: folder > Properties > Access Control > Add user/group (Read/Write/Custom). [src: Getting Started/How to - Folders/How to give access to other accounts.htm]
- Junk: Move to Junk / + blacklist sender / + blacklist domain; undo under Menu > Rules > Local Rules > Blacklist. [src: Email/How to - Email/How to manage junk mail.htm]
- Import: Outlook, Outlook Express, The Bat!, Windows Live Mail, eml/ics/vcf/WAB, Google/Facebook contacts. Export: eml, vcf, ics, xml (lists also CSV/HTML). Possible client-side migration path. [src: Miscellaneous/Import.htm; Export.htm; Highlights.htm]
- Chat: XMPP only; transports depend on the server. [src: Chat/Chat.htm]
- Conferences: New > Online Meeting; join via link, opens in browser with name + email. [src: Conferences/*]
- Reminders fire only while the client runs. [src: Calendar/Event reminders.htm]
- End-user UI topics (calendar views, tasks, tags, sidebar, shortcuts) are not reproduced; see Desktop_Client/.
