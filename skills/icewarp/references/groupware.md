# GroupWare, ActiveSync, SyncML, WebDAV/CalDAV, WebClient, WebDocuments, sharing

Contents: 1. Basics, database, ports | 2. GroupWare > General | 3. ActiveSync (EAS) | 4. SyncML, WebDAV, CalDAV, WebFolders, calendars | 5. Public folders, sharing, GAL | 6. SmartAttach (attachments become download links) | 7. Outlook Sync (windows only client) | 8. Calendar services (holidays) | 9. WebClient (GroupWare > WebClient) | 10. WebDocuments, TeamChat, not present | 11. Scheduling and resources

Parts of these pages are legacy (Outlook 2007/2010, XP, Windows Mobile, SyncML).

## 1. Basics, database, ports

- DBs: SQLite (default), MS SQL, MySQL, Oracle, Firebird. **MySQL recommended above 40 users.** Backup of the DB is separate (System Backup or DB tools).
- GroupWare module port 5229 (open only for external GroupWare API), push notification port 32002 (see system.md).
- Licensing: after trial/expiry items stay usable but sharing is disabled; IMAP folder sharing also needs a GroupWare license. WebDAV/WebFolders is free. Access mode is set per domain/user Policies (sharing only; own items always work).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Pre-requisites.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/About.htm]

## 2. GroupWare > General

| Setting | Meaning |
|---|---|
| DB settings | |
| Shared account prefix | default `~`; with `/` creates a tree (e.g. `Public Folders/Users/`); non-WebClient IMAP clients must type `~user@example.com` to subscribe; paths must not be parent/child of each other |
| Keep deleted items for (Days) | recoverable in WebClient "Recovery Items"; 0 = never expire |
| Notification Enabled / sender / from | mail when folder access is granted or removed |
| Synchronize all GAL folders now | |
| Start/Stop | GroupWare module |
| Backup Data / Restore Data | one account or domain to a file; restore errors if items already exist (e.g. in Trash) |
| Restore From DB | restore single user/group/domain from a backup DB |
| Delete Data; Rename Folders | per account/domain |

- Deleted-item API variables: `c_gw_keepdeleteditems` = on/off (on for new installs), `c_gw_keepdeleteditemsexpiration` = days (default 30; 0 = never expire).
- Emergency cleanup of Trash (backup first; leaves orphans): `SELECT Event.* FROM EventGroup, EventOwner, Event WHERE Own_Email='user@example.com' AND OWN_ID=GRPOWN_ID AND EVNGRP_ID=GRP_ID AND EvnFolder='@@trash@@'` (contacts: `ContactItem`, `ITMGRP_ID`, `itmFolder`); change SELECT to DELETE.
- Company name mass change: `UPDATE ContactItem SET ItmCompany='X' WHERE EXISTS (SELECT * FROM EventOwner WHERE ITMOWN_ID=OWN_ID AND OWN_Email LIKE '%@example.com') AND ItmFolder LIKE '@@mycard@@'`.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/General.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Miscellaneous.htm]

## 3. ActiveSync (EAS)

Setup checklist: valid ActiveSync client license (Help > Licenses; one per user, unlimited devices; over limit users get 7-day trial); Web service running; SyncML - Push "Active" and port free (only for DirectPush); do not change URL port/path; user/domain Policies access; AutoDiscover DNS record (A or SRV); SSL on 443 (without SSL passwords are plain text); CA-signed certificate. GAL lookup needs read on a GAL folder; to sync GAL to a device tick "Public folders" (ActiveSync Devices > Manage Device > Device Settings > Folders).

- URL: `https://mail.example.com/Microsoft-Server-ActiveSync` (path fixed; non-default ports "NOT recommended"). DB Settings for the EAS DB.
- SmartDiscover needs autodiscover or domain A record (see system.md).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/ActiveSync/ActiveSync - Main.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/ActiveSync/ActiveSync.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/SmartDiscover.htm]

### ABQ (allow / block / quarantine)
- Global Rule (default for unmatched; Quarantine suggested), New Devices Settings, rules (Active, Description, Characteristic: Operating System / Device Model / Device Type, Value, Action, own New Device Settings).
- Evaluation order: user rule > domain rule > server rule by OS > by Model > by Type > global rule. Values case-insensitive; matching tries successively shorter prefixes of the query value (`Android`, `androi`, ... `a`).
- Block: "access forbidden", hidden from WebClient. Quarantine: only default folders, client-to-server only, user mailed, hidden from WebClient. Block/Quarantine is not Hard/Soft Wipe.

### Devices tab
Global Policies (all devices unless overridden per device), filters, Manage Device, Allow, Block, Delete (**does not stop the device coming back; use Block**), Rule for similar devices.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/ActiveSync/ABQ Management.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/ActiveSync/Devices.htm]

## 4. SyncML, WebDAV, CalDAV, WebFolders, calendars

- SyncML (legacy): Authentication Any (Basic or MD5) / Require Basic (plain) / Require MD5 (not possible with external auth such as AD). URL path `syncml` (renaming requires moving folder content).
- WebDAV module provides CalDAV, CardDAV, GroupDAV, Web Folders. URL path `webdav` on Control ports (80/443, 32000...; renaming requires moving content). **Must run with correct URL for SmartAttach and document editing.**

| Use | URL |
|---|---|
| WebFolders (files) | `http(s)://<server>/webdav/<email>` (only the Files folder is usable; macOS Finder: open `Files`) |
| Calendar publish (CalDAV) | `http://<server>/webdav/<email>/Calendar` |
| Free/Busy | `http://<server>/freebusy/?<email>` (busy/tentative/OOO = busy; merges all calendars except private events, ignoring permissions) |
| Internet calendar, authenticated (incl. private) | `webcal://<server>/calendar/` (source typo "calednar") |
| Internet calendar, anonymous public | `webcal://<server>/calendar/?<email>` (Everyone needs Read on Calendar; private events excluded) |

- Public URLs: any GW item/file > Share icon > Public URL; served over WebDAV with a ticket, **no authentication**.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/SyncML.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/WebDAV.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/WebFolders.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing with External Networks.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Public URLs for Groupware Items.htm]

## 5. Public folders, sharing, GAL

- A public folder can only be created by ticking "Create a public shared folder" on a group account (edit there; the Public Folders General list is backward compatibility). Public folder = both IMAP and GroupWare resources with the same permissions.
- Public Folder dialog: Folder name, Root IMAP Folder (empty = INBOX, `.` = whole account). Permissions tab: add accounts/everyone, Inherit (root: grants nothing); changing rights breaks inheritance. File folders: "Folder Synchronization" maps a real directory (+Recursive). User file folders: user > Permissions > Files > "Files Directory Mapping".
- Rights: Lookup, Read, Keep Seen Flag, Write, Insert, Post, Create, Delete, Expunge, Delete Mailbox, Administer. The most specific setting wins (user over domain). "Private" items are hidden from all sharees.
- Public folders appear automatically; shared accounts must be subscribed (`account\folder` for one folder).
- Group option also: Deliver mail to shared folder, Populate GAL with members, Organize GAL into HAB; per-group API `gw.dailyagenda`, `gw.reminders` = true for group reminders.
- GAL = any public contact folder flagged GAL (automatic from group members, or Permissions > "Set as Global Address List (GAL)"). Needs at least one GroupWare license; unlicensed users get autocomplete but no folder. READ is enough.
- Distributed-domain GAL: domain verification "Use Minger with password", Minger on all servers, a group per server part, add each other with "Add Remote Group", tick "Populate GAL with all members" and "Allow GAL export for other servers".
- LDAP tab (GAL -> LDAP): Active, LDAP Host (`ldaps://` switches to 636), Base DN, User DN, Password, sync now.
- Sending/receiving GW items as attachments respects quotas.
- WebClient users can export/import GW items as `<email>.xml` (no mail folders).

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/Public Folders/General.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/Public Folders/LDAP.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/Public Folders/Public Folders.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Access Rights.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Global Address List (GAL).htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Miscellaneous.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Scheduling and Resource Management.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Shared Items.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Sharing Concepts.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Sharing Examples.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/SmartAttach Customization.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/SmartAttach.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/SmartDiscover.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Time Zones.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/User Groups.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/WebFolders.htm]

## 6. SmartAttach (attachments become download links)

- Server side: Mail Service > Rules > Content Filters > Add, action SmartAttach: Account, Files Folder, Expiration (Days; 0 = never), Anonymous access (else login of that account), Header/Footer files. Applies in and out. WebDAV must be active with correct URL.
- WebClient side: Administrator Options > Mail > Mail Compose > "Use SmartAttach" size (domain/server forced or user choice). If both apply, files go to each user's Files folder (`<install>/mail/<domain>/<user>/~gw/attachments/`). Upload limit 2 GB via WebClient php.ini.
- Template override: `<install>/config/smartattach.dat` (line 1 `header;htmlheader`, line 2 `footer;htmlfooter`); samples in `<install>/examples/smartattach*` (remove comment lines). Variables `%url% %file% %index% %count% %expire% %size% %expiredate%` in `<smartattach:template>`; `<smartattach:expire>` block. Per-domain templates only via content filter, not in WebClient.
- "Hidden" mode: headers `X-IceWarp-SmartAttach`, block `<div class="smart-attach">`.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/SmartAttach.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/SmartAttach Customization.htm]

## 7. Outlook Sync (windows only client)
This official server page still names Outlook 2007/2010; that is outdated, see `clients.md` for supported versions.

Server tab "Policies": Force settings vs Set as default (users can change only defaults); Apply Higher Level Policies. Line security (Plain / Start TLS / SSL 993), auth (CRAM-MD5/Plain), IMAP port 143; folder sync threshold (don't go much above 1024 messages), full-download threshold MB (Custom/Headers/Full); sync intervals (priority default 1 min, GAL min 60); address book naming; update check; log level and retention.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/Outlook Sync.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Miscellaneous.htm]

## 8. Calendar services (holidays)

Internal public folder `calendarservicesuser` (set permissions). Add folder under `holidays/` with `info.dat` + `.ics`, run `tool upgrade 0`; imported on each upgrade.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Miscellaneous.htm]

## 9. WebClient (GroupWare > WebClient)

| Setting | Meaning |
|---|---|
| SMTP / IMAP / IM Server | blank = 127.0.0.1; a second host after `;` is failover (LB: `127.0.0.1;localhost2`, map localhost2 to the other node in hosts; non-default port only after 2nd host, `localhost2:587`). Services must be bound to whatever IP you enter |
| Use SMTP authentication | keep on (user limits counted); if off, web server IP must be an SMTP trusted IP |
| URL | used by SmartDiscover; selects vhost; no default ports; after changing Control ports clear and refresh |
| Allow SSO login only; Login with email address | the latter must match the server login policy |
| Database | SQLite default, MySQL recommended (5.0/5.5 listed, legacy), MS SQL via ODBC, Oracle; GroupWare and WebClient on same MySQL for collation |

- PHP PDO extensions: `php_pdo_mysql.dll` / `php_pdo_odbc.dll` enabled in php.ini (overwritten on upgrade: use `php.user.ini`); windows only DLL notes (`libmysql.dll`).
- Always migrate the WebClient DB rather than start empty; with POP3 accounts convert first (`<install>/html/admin/tools/pop_to_imap.html`).
- **Red bars / inaccessible account** (check `<install>/logs/phperror.log`): clear user cache - SQLite: rename `<install>/mail/<domain>/<user>/~webmail/cache.db` (source path `mail/user/~webmail/cache.db`); SQL: `DELETE FROM item WHERE folder_id IN (SELECT folder_id FROM folder WHERE account_id='user@example.com')`.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/WebClient/WebClient.htm]

## 10. WebDocuments, TeamChat, not present

- WebDocuments tab: Enabled, "WD server connection" (IP of the WD server), Test Connection, Info Page.
- TeamChat Plugins: forms exe, dll, host, url; subscriptions per room / group / all; global config per subscription; user config per permission entity (user, group, domain, everybody; closest wins).
- Conferencing: not covered in these bundles. Push: only DirectPush pointer (SyncML - Push) and Outlook server push.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/WebClient/WebDocuments.htm ; https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Reference/TeamChat Plugins.htm]

## 11. Scheduling and resources

Roles organizer / attendee / resource; status Pending, Accepted, Denied. Resource managers get Permissions on the resource; users with write can book in the resource calendar or add it as attendee (by its e-mail from any client). Rejections are mailed with the reason.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/GroupWare/Sharing Concepts/Scheduling and Resource Management.htm]
