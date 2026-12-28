# F - Clients: Outlook Sync, Mobile app, FileSync, Desktop Client

Contents: 1. Outlook Sync (Outlook add-in, windows only) | 2. IceWarp Mobile (Android, iOS) | 3. FileSync (Windows, macOS, Linux) | 4. IceWarp Desktop Client (IWDC) | 5. Which connection for which program: IMAP, POP3, ActiveSync, Outlook Sync or Desktop Client

Base URL for sources: https://docs.icewarp.com/Content/ (paths below are relative).

## 1. Outlook Sync (Outlook add-in, windows only)

### What it is
- Binds an IceWarp account to an Outlook **POP3** account (stored in .pst, not .ost); syncs mail + calendar, contacts, notes, tasks, journal, files over an extended IMAP protocol. IMAP accounts in Outlook are not supported; one POP3 account can be bound per profile; it must be default. [src: OutlookSync/What_is_OutlookSync/Outlook_Sync_Profile.htm; Advanced_Setup proxy for SSO.htm]
- Local fake POP3 server on `127.0.0.1:5110` (default) that always answers "no new mail"; mail is never sent by Outlook Sync itself (Outlook sends via SMTP to the server). [src: OutlookSync/Advanced_Port_5110.htm]
- Never let the same profile also hold other account types (POP3/IMAP) pointing at the same address. [src: OutlookSync/What_is_OutlookSync/Outlook_Sync_Profile_Scenarios.htm]

### Requirements / licence
- Outlook 2016+ (plan for classic Outlook 2021, 2024 or Microsoft 365: support for 2016 and 2019 ended 2025-10-14, although the product page still lists them; the new Outlook is not supported [src: https://www.icewarp.com/download/apps/]); Windows 10/11, 32/64-bit (installer aborts below Windows 7 SP1). [src: OutlookSync/Installation_steps/Required_software.htm]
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
- Settings can be pushed to users per domain from Remote Console (pushed ones are greyed out for users). Where: GroupWare > Outlook Sync > Policies (server), or the domain's or user's Policies. Force settings = locked, Set as default = the user may change it; the list of settings is in `groupware.md`, section Outlook Sync. [src: OutlookSync/Advanced_Pushing_settings.htm]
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

- SSO: `outlook-sync-14.1.0.exe -sso`; `msiexec /i outlook-sync-14.1.0.msi SMARTDISCOVER=sso` (extension since server 12.1.1, GPO compatible). The doc prints long dashes (`– sso`, `–desdir`); type normal hyphens, a long dash is never a switch. [src: .../Required_software.htm; Step8_Finishing_the_installation.htm]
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

Some settings (folder-structure and priority intervals, Use Outlook Settings) can be locked by the server. Not documented: the log directory path; the button "Show logs directory" opens it.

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

### Outlook Sync: exact labels and what they really do
| Label | Meaning, trap |
|---|---|
| Regular profile / Groupware only profile | regular = mail and groupware; groupware only = calendar, contacts and so on, while Outlook fetches mail itself over POP3 |
| Folders for automatic synchronization | ticked folder = standard; right-click > Priority sync = priority (shown red); "Select folder and subfolders" because subfolders do not follow the parent |
| Synchronize Global Address Books automatically | with the standard interval, never faster than 60 minutes |
| Synchronize content of the selected folders immediately after local change is detected | upload at once, not at the next interval |
| Automatically revert changes in read only folders | silently undoes a user's edit in a read-only shared folder: "my change disappeared" |
| Sync email items for last N days | only items changed in that period are synced: a cause of "old mail is missing" |
| Folder synchronization threshold (messages in folder) | at or below: every mail is compared; above: only what Outlook reports, so some changes can be missed |
| Threshold for full download (MB) | works only in Custom mode; bigger mail comes as header until opened. "Synchronize files in full-threshold mode" cancels this limit |
| SMTP port (auxiliary local server); POP3 port (auxiliary local server); Start/Stop buttons | local ports on 127.0.0.1, needed for Single sign-on |
| Disable TNEF (requires Outlook restart) | stops winmail.dat; can leave read receipts stuck, see "pending" in Troubleshooting above |
| Show desktop notification; Hide notification after (seconds); Play sound when new message arrives; Select sound file; Default sound; Test sound | Appearance tab |
| Content of the read receipt | first set Outlook Options > Mail > Tracking to Never send a read receipt, then tick Handle read receipts here; Edit changes the text, Default restores it; Handling = Ask me before / Always send / Never send a response |
| Manual handling (turned off) | default for Address Book names: Outlook decides. A change here shows only after the next folder structure sync |
| Used mailbox quota (MB) | the guide says it shows FREE space, the label says used: compare with the server before you rely on it |
| Open license dialog button | disabled, no action needed; Check for updates button = check now |
| Clear logs; Delete after specified days | Clear empties only today's file; packages made with "Prepare logs from last two days" are never deleted automatically |

[src: OutlookSync/Outlook_Settings/*.htm; Installation_steps/Step4_Automatic_configuration.htm; OutlookSync_Controls/Items Synchronization/Items synchronization.htm]

### Outlook Sync: sharing, rules, updates
- Invitation to a shared folder: Subscribe folder (greyed out when a whole account was shared) or Subscribe account; Decline deletes the invitation; the window's X keeps it for later. Stop following: right-click > Remove Shared Folder / Remove Shared Account. Stop sharing: Folder Access Rights > select > Remove. [src: How_to_guides/How_to_share/*]
- Picker lists in Folder Access Rights: Suggested contacts (they share with you), Subscribed contacts (you accepted), Select From Address Book. The guide's text for "Write" is about creating new items: check single rights under Custom if editing or deleting matters.
- Rule dialog: conditions, actions, Exceptions; Match case, Whole word; order by Up/down arrows; a rule runs only when its checkbox is ticked. These are server rules, so they also work when Outlook is closed. Outlook's own rules are separate and are lost by Clean Mailbox unless exported.
- Forwarder without "Keep emails in mailbox" leaves no copy in the original mailbox. Responder: "Respond to messages sent to user's email address only" stops answers to lists and groups; "Respond only if between" sets the dates; "Respond again after (Days)" the pause per sender.
- Update dialog: Download, Dismiss (skips this version until you check by hand), Remind later; then Install closes Outlook. The Updates section is visible only for a per-user install or a Windows admin, so on "all users" machines roll out updates centrally. [src: How_to_guides/How_to_set_automatic_updates.htm]
- Notification center: Downloaded X/Y = waiting on the server, Uploaded X/Y = waiting to go up, Internal X/Y = already here, waiting for import into Outlook. Only Internal is moving slowly = the PC or the .pst is the bottleneck, not the server.

### Outlook Sync: first checks for a complaint
1. First start: wait until folder structure and priority folders are done; opening many folders at once causes sync errors.
2. Notification center > Current situation and Session log.
3. Login or connection error hidden? Untick "Do not show login errors" and "Do not show connection errors". After a password change the new one must be typed in by hand.
4. Ports open from the PC (143 or 993, 25 or 465, 443, 5229); no proxy or antivirus in the IMAP path.
5. One folder wrong: Resynchronize that folder. Everything wrong: Clean Mailbox, after exporting Outlook rules, and only after checking in WebClient that unsent changes are on the server.
6. Still wrong: Logs > Debug, repeat it, Prepare logs from last two days; set the level back.
- Turning off mail scanning in the desktop antivirus is the vendor's advice for slow sync. It removes one layer of protection: try the .pst folder exception first and make sure the server's antivirus works.

[src: OutlookSync_Controls/*; Outlook_Settings/Login credentials.htm; Logs.htm]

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
- Mail, calendar, contacts, tasks, notes, XMPP chat, conferences. For Windows and macOS: the download page has both installers; the doc's "IOS" is a misprint. Part of Desktop Suite (with Desktop Office; wizard also offers FileSync, TeamChat). Download icewarp.com/downloads/apps/. [src: Desktop_Client/IWDC Introduction.htm; Getting Started/Getting Started.htm; IceWarp Desktop Client Wizard/Welcome to IceWarp Desktop Client.htm]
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
| Advanced (logs) | choose items logged (database, rules, cloud storage, IMAP, SMTP ...) and folder; new log file at each start. Not documented: the default folder; the dialog shows it |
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

### Settings tabs, all of them (Menu > Settings)
| Tab | What is there |
|---|---|
| General > General | Minimize application to tray; Close application to tray; Run on system startup; Empty trash on exit; Delete spam on exit older than N days; which special folders show (Inboxes, Favorites, Search folders, Tag folders for Mail / Notes, Local folders); Show on startup; Operations Window (on send/receive, on error); Default Email Application > Make default |
| General > Language, Notifications | language changes at once; notifications per account: popup, sound, tray icon, or Use system notifications |
| General > Confirmations | which actions ask first; also the stored Move to Junk Action (Always ask / junk / junk + blacklist email / junk + blacklist domain) |
| General > Reminders | own window or system notification; on top of other windows; past events dismissed by default; default is No Reminder |
| General > Print, Spell-Checker, Shortcuts, Swipe | the spell checker is off by default; shortcuts can be changed; swipe works on touch screens only, not touch pads |
| Appearance | Layout (message panel bottom / right / off; sidebar expanded / minimized / hidden), Themes (Theme Editor, Import), Lists (fonts, row size, column width where the list turns two-line), Toolbars |
| Mail | Read, Send, Compose, Replies and Forwards, Templates and Signatures, QuickText, Privacy, Receipts, Attachments, Automatic Archiving, Translation, Conversations, Categories, Artificial Intelligence |
| Signing and Encryption | General, Account Policies (all accounts or one by one), Certificates and Keys, Key Lookup Services |
| Calendar | General (time grid, first day of week, work hours), Weather (city, unit) |
| Contacts | name order (`File new contacts as`), Update Contacts applies it to old ones |
| Tasks, Notes | task groups, date autofill, Invitations (Always Ask / Always Send / Never Send); note autosave every N minutes |
| Chat, Online Meetings, Widgets, Advanced | folder for received files; meeting providers; RSS or Web widgets; logs |

[src: Desktop_Client/Settings/*.htm; IceWarp Desktop Client Wizard/Welcome to IceWarp Desktop Client.htm]

### Mail
- Refresh menu: Operations, Send and Receive All, Receive All, Send all, or one account only. [src: Email/Send and Receive.htm]
- Message list looks wrong or mail seems missing: check Menu > View > Conversations (Show Conversations in All Views / in Message Details Only / Disable Conversations). In "all views" older mails sit inside the thread, not as own rows. [src: Email/Reading Email.htm; Wizard page]
- Category tabs (Primary, Promotions, Social, Other) only sort the Inbox view; the mail stays in Inbox. Dragging a mail to a tab also makes a rule; Shift = all mail of that contact, Alt (macOS: Control) = this mail only, no rule. Turn off: Settings > Mail > Categories. [src: Wizard page]
- Red folder number = new mail since the last sync, not all unread: `Show counter for recent messages instead of unread` (Settings > Mail > Read). [src: Wizard page]
- Send menu: Send as mass mail (one mail per recipient, can use variables), Send later. More button: Read receipt, Delivery receipt, Reply to address, Flag, Tags, Format (HTML / plain). [src: Email/How to - Email/How to create a new email.htm]
- That page explains the `Watch for reply` button with the text of the digital signature button. Do not rely on it.
- Rules: Menu > Rules. Pick Local Rules in the drop-down to see client-side ones. Context menu also has Create a Meeting from Message, Create Task from Message, Export list (CSV, HTML), Download Selected (offline copy with attachments).
- Editor toolbar and More button: Attachment, Important, Signature, QuickText, Paint Format, Font Style, lists, Align, Emoticons, Check Spelling, Remove Format, Undo / Redo, Outdent / Indent, Insert link / image / table / symbol, Left to right / right to left (text direction). Right-click the toolbar > Customize adds or removes buttons.
- Mark button: Flag, Mark as read / Mark as unread, Move to Junk (plus and blacklist email, or and blacklist domain), Move to archive, Junk / NotJunk.
- Menu > Check for Update looks for a new version; Menu > Backup starts a backup of the whole database.
- Distribution List: New > Distribution List; type its name as recipient. [src: Email/Distribution List.htm]
- Archived mail (User Archive) is skipped by search; drag it back to restore.

### Mail privacy and encryption
- External Images and Other Content: Block external content, with exceptions (safe senders, people in contacts, when tracking is / is not detected), or Display unsafe content in all messages (least safe). Manage Safe Senders edits the list. [src: Security/External Images and Other Content.htm]
- Tracked mail gets a target icon in the list and a quick filter. [src: Security/Email Tracking.htm]
- PGP: Settings > Signing and Encryption > Certificates and Keys > Create PGP Keypair or import; back up the private key (`.asc`); send the public key from the certificate details and compare the Fingerprint by phone. Message format: Menu > Message > Format of PGP. PGP/MIME covers text and attachments, Inline PGP plain text only. No valid key for a recipient = warning before sending. Signing alone does not encrypt. [src: Security/Email Encryption and Digital Signature.htm]

### Calendar and tasks
- Views: Day, Work week, Week, Upcoming, Month, Agenda. Agenda hides past events and lists a recurring event once. Events of several calendars show only when their boxes are ticked. [src: Calendar/Calendar Views.htm; Calendar/Using More Than One Calendar.htm]
- Double-click a free slot > Standard event or Online meeting. Fields: Show as (busy, free, tentative, out of office), Private event, Recurrence (No end date / End after X occurrences / End by), Tag, Reminder. Changing or deleting it notifies the attendees. [src: Calendar/Working with Events.htm]
- Scheduling: attendee = Required, Optional or Resource; Pick Previous / Pick Next jump to a slot free for all; needs the contact's Freebusy URL.
- Calendar Preferences (right-click empty space): Granularity (events snap to this grid), Show range (visible hours), Show week numbers (month view), color source with several calendars (Category then calendar / Calendar then category / Calendar only), default length and reminder. [src: Calendar/Calendar Preferences.htm]
- Calendar Properties: color, Default reminder time, Default meeting duration, Show reminders, Show in Agenda. Task folders have the same plus Show in Calendar tasks: look here when reminders or tasks do not appear. [src: Calendar/Calendar Properties.htm; Tasks/How to - Tasks/Displaying Tasks in Agenda.htm]
- Tasks tabs: All, Upcoming, Completed, On hold. Task fields: Status, Complete (%), Due, Recurrence, Assign to (sends an invitation), Private task. [src: Tasks/Creating and Editing Tasks.htm]

### Desktop Client chat: ignore messages, block or ban a user
- Messages of one person do not arrive: right-click > Privacy: Ignore User's Status Changes, Ignore Messages, Become Invisible for the User, Ignore Everything (Ban User); Ignore Nothing resets. [src: Chat/Chat Context menu.htm]

### Contacts, chat, sidebar
- Contacts views: People, Business Cards, List. Context menu: Send Contact, Communication History, Attachment history, Show as vCard, Export List. Pair a chat contact: open the card > Add Contact Information > IM, or drag the chat contact onto it. [src: Contacts/*]
- Chat account by hand: Menu > Accounts > Add account > Chat > XMPP/Jabber. A new colleague is not visible: Chat options > Authorization Requests. File Transfers shows sent and received files. [src: Chat/Working with Chat.htm; Chat/How to - Chat/Setting up an IM account.htm]
- Sidebar: Contact Details (History, Attachments, Include Entire Domain), Agenda, Invitations, Chat (can be undocked), Calendar. [src: Sidebar/*]
- Tags: Menu > Tags (color, shortcut, which item types). Search folder: search, then the arrow next to the search field > Create Search Folder. Toolbar: right-click > Customize; Set Defaults restores it. [src: Miscellaneous/Miscellaneous.htm; Calendar/How to - Calendar/*]

### Shortcuts (Windows; can be changed in Settings > General > Shortcuts)
| Keys | Action |
|---|---|
| F1; F5 | help; send and receive |
| Ctrl + N or Alt + N | new item of the open section |
| Ctrl + P; Ctrl + S | print; save as |
| Ctrl + X, Ctrl + C, Ctrl + V, Ctrl + A | cut, copy, paste, select all |
| Ctrl + Shift + F | find |
| Ctrl + Shift + V; Ctrl + Shift + C | move to folder; copy to folder |
| Delete or Ctrl + D; Shift + Delete | to Trash; delete for good |
| Ctrl + R; Ctrl + Shift + R | reply; reply all |
| Ctrl + F; Ctrl + Alt + F | forward; forward as attachment |
| Ctrl + Q; Ctrl + U | mark read; mark unread |
| Ctrl + J; Insert | to spam; follow up |
| Ctrl + <; Ctrl + > | previous; next message |
| Ctrl + B; Alt + R | choose contact; rules |
| Alt + S | Settings dialog; in the new message window: Send Mail |
| Alt + D | search for updates |
| Tab; Shift + Tab | next; previous section |
| Alt or Alt + M | main menu |
| Alt + F; Alt + E; Alt + V; Alt + T; Alt + H | menus: File; Edit; View; Options; Help |
| Calendar: Home; Page Up; Page Down | today; previous week; next week |
| Calendar: Alt + Y; Alt + W; Alt + O; Alt + M; Alt + G | day; week; work week; month; agenda |

The official page gives Alt + M twice: main menu, and month view inside the calendar. [src: Settings/Shortcuts.htm]

## 5. Which connection for which program: IMAP, POP3, ActiveSync, Outlook Sync or Desktop Client

| Protocol | Windows programs | macOS programs | Use |
|---|---|---|---|
| IMAP + SMTP | yes | yes | normal mail, same state on several devices (multi-device synchronization) |
| POP3 | yes | yes | download only; not for several devices |
| CalDAV, CardDAV | limited | yes, built in | calendar and contacts on Apple |
| Exchange ActiveSync (EAS) | no | no | phones and tablets only |
| Outlook Sync | yes | no | Outlook on Windows with everything |

| Feature | IMAP in Outlook | Outlook Sync | Desktop Client |
|---|---|---|---|
| Email | yes | yes | yes |
| Calendar, contacts | limited | yes | yes |
| Tasks | no | yes | yes |
| Notes | no | yes | not listed |
| Shared folders | limited | yes | not listed |
| Offline cache | limited | yes | not listed |
| TeamChat, document preview, conference integration | no | not listed | yes |

- By goal: basic email access = IMAP + SMTP; Outlook collaboration on Windows = Outlook Sync; macOS native integration = IMAP + CalDAV + CardDAV; everything in one program without Outlook = Desktop Client (needs no Outlook Sync and no manual ports, only address, password and, if SmartDiscover fails, the host name).
- Values for a program set up by hand: IMAP 993 SSL/TLS; SMTP 465 SSL/TLS or 587 STARTTLS, sign-in required, user name = the form your server accepts (full address in most setups).
- Outlook, IMAP: File > Add Account > address > Advanced Options > "Let me set up my account manually" > IMAP. Apple Mail: Mail > Add Account > Other Mail Account. Apple calendar and contacts: System Settings > Internet Accounts > Add Other Account > CalDAV Account, then again CardDAV Account.
- Fails to sign in: user name form, password, sign-in for sending switched on. Certificate warning: host name typed in the program must be on the certificate. No sync: IMAP running, port open, antivirus on the PC.
[src: https://support.icewarp.com/hc/en-us/articles/46410555968145-How-to-configure-IceWarp-email-accounts-on-Windows-and-macOS]
