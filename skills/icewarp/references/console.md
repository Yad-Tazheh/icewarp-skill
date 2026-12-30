# Administration Console and Remote Console

Src base: `https://docs.icewarp.com/Content/IceWarp-Server/Administration-Console/`. Node tree from the shipped `xml\menu.xml` and menu captions from `xml\lang\en\data.xml` of a 14.3.0.16 Windows install (marked [shipped]); docs screenshots are older. Bracketed tab names come from a flat caption list; for the exact tab of an option trust `console-map.md`, which is made from the program's own forms.

## What it is
- Full-rights admins only; has advanced settings that WebAdmin lacks. IceWarp recommends WebAdmin for daily work. [src: What is Administration Console.htm]
- Windows GUI (`config.exe`). Remote Console is the same GUI; on Linux servers it is the GUI option (run remote from Windows, or under Wine). [src: Remote Server Administration.htm, WebAdmin.htm]
- WebAdmin limits vs console: cannot execute programs, cannot stop Web/Control without disconnecting, basic charts only, some advanced setup missing. [src: WebAdmin.htm]
- WebAdmin URL: `http://host[:ControlPort]/admin/`; optionally a web host with home dir `html\admin`. [src: WebAdmin.htm]

## Remote connection
- Get it: `<InstallDir>\install\remoteconfig.exe` installer (since 11.1.1), default path `ProgramFiles\IceWarp Remote Console <version>`; several versions can coexist; or unzip and run `config.exe`. [src: Remote Server Administration.htm]
- Console version **must equal** server version; its `config.exe` can offer to open a browser to download the right one from the server (11.1.1+). [src: same]
- Connect: main menu Connections > Connections Manager (bookmarks) or toolbar Connect. Title bar shows `description (server:ip) version`. [src: same]

| Remote Server dialog field | Notes |
|---|---|
| Description | label |
| Server | `host[:port]`. Connection goes over the Web Control port: 80 by default in 10.x+ (32000 before). Specify `:port` if not 80 |
| Administrator / Password | remote admin account |
| Quick ID | digits; Ctrl+Shift+ID connects; lowest ID used by toolbar Connect; used by `/forceconnect=ID` |
| Use SSL Connection | encrypt |
| Save password | avoid on shared PCs |
| Proxy tab | Use proxy server, Host, Port, Username/Password |

CONFLICT: port 80 here vs `C_System_Services_Control_Port` default 32000 / SSL 32001 in API variables, RPC page and API specs. RESOLVED: the console uses the Web Control ports. Seen live on 14.3.0.16 connected to `<ip>:443`, with 32000/32001 only as extra bindings. [src: Remote Server Administration/Connections Manager.htm, API Variables/System/System-Services/2942.htm]
- **What it speaks (tested on 14.3.0.16 with a local listener and a made-up login):** on 443 the console opens TLS, then exchanges binary frames, each starting with its own length in 4 bytes (little endian). There is no HTTP request and no readable XML, so it is **not** classic XML-RPC (`/rpc/`) and not a post to `/icewarpapi/` either; the frame contents are scrambled, so what is inside them is not known. The control service accepts this and normal web traffic on the same port. Consequences (inferred): closing 32000/32001 does not lock the console out while 443 is open, and an HTTP-only reverse proxy or WAF in front of 443 would break it.
- Traffic is compressed; SSL optional. [src: Remote Server Administration.htm]
- License dialog on a remote console: press the refresh button to count Used Seats (can be slow or time out). [src: Licenses.htm]

## Main menu [shipped + Main Menu.htm]
| Menu | Items |
|---|---|
| File | Open (text editor), Save settings, Reload settings (F5: picks up changes made via API/WebAdmin), File manager, SQL manager, DNS tool, API console (system variables only), Backup settings, Restore settings, Exit |
| Accounts | Create new (Domain, User, Group, Public Folder, Resource, Mailing List, List Server, Executable, Remote Account, Static Route, Notification, Catalog), Set as primary domain, API console (selected domain/account), Cut/Copy/Paste/Delete, Find (Ctrl+F), Import/Export (accounts from/to file, phone # to CSV, users from Windows), Display statistics, Display volume. Docs also list Display mailbox |
| Connections | Connections Manager, Connect, Disconnect, server list |
| Options | Use safe delete confirmation, Show splash screen, Add to systray on minimize, Automatically refresh current view (30 s: traffic, sessions, statistics, ActiveSync devices), Resolve addresses in current view, Do not check for new version |
| Help | Website, Purchase, Check for new version, What's new, Release notes, Help (F1), News, License, Request support, Export license, About |

Primary domain: defines system postmaster (admin/postmaster/abuse aliases); its admin gets license/system notices. [src: Main Menu.htm]

## Node tree, Advanced mode [shipped]
| Node | Subnodes (tabs from data.xml in brackets) |
|---|---|
| Domains & Accounts | Management; Global Settings (Domains, Templates, Domain Clusters, Advanced, Welcome Message); Policies (Login Policy, Password Policy); Guest Accounts |
| System | Services (General, SmartDiscover, Other); Connection (General, Advanced); Logging (General, Debug); Tools (System Backup, Service Watchdog, System Monitor, Tasks & Events, Remote Watchdog, SSL Tunnel, Server Migration, Database Migration, SQL Manager); Storage (Accounts, Directories, Load Balancing, Fulltext Search); Certificates; Advanced (Protocol, Patterns, Directory Cache, OAuth Providers) |
| Mail | General (Delivery, Routing, Advanced); Security (General, DNS, DMARC, Intrusion Prevention, Advanced); Rules (Content Filters, Rules, Auto Clean, External Filters); Archive; ETRN Download |
| VoIP | General; Dial Plan; Trunks; Extensions (Devices, Queues) |
| SMS / Web / FTP | Web has General, Proxy |
| GroupWare | General; Public Folders; WebClient (General, WebDocuments); ActiveSync (Devices); WebDAV; Outlook Sync; TeamChat Plugins (Plugins, Global/Group/Folder subscriptions) |
| Anti-Virus | |
| Anti-Spam | General; Action; Quarantine; SpamAssassin; Anti-Spam Live; Black & White List; Greylisting; Learning Rules; Miscellaneous |
| Status | Message Queue; Spam Queues; Traffic Charts; Logs; Statistics; Sessions; Account Statistics; Volume |

Basic mode (status bar toggle) shows only: Domains & Accounts, System, Mail, Instant Messaging, VoIP, SMS, Web, FTP, GroupWare, Anti-Virus, Anti-Spam (General, Action, SpamAssassin, Anti-Spam Live), Status (Message Queue, Spam Queues, Traffic Charts, Statistics, Account Statistics). Instant Messaging and LDAP are not separate nodes in the Advanced tree of `menu.xml` (tabs exist in data.xml: LDAP); in Advanced mode their services are under System > Services; use Node tree search for the rest. [shipped, Miscellaneous.htm]

## Console-only / console-specific functions
| Function | Where / notes | src |
|---|---|---|
| API console (all variables, edit) | File / Accounts menu, right-click domain or account. Filter box (empty + Enter = all), Export/Import values (only filtered rows are exported; .csv/.txt), right-click: Toggle, Modify, Copy Name/Value. Install-time/derived values are read-only | API Console.htm (WebAdmin also has an API console) |
| File manager | toolbar, Ctrl+Shift+F; `CD D:\` works; files on the server when remote (inference) | Toolbar.htm, Main Menu.htm |
| SQL manager | Ctrl+Shift+S (`config.exe /sqlmanager`) | Toolbar.htm |
| DNS tool | Ctrl+Shift+T (`/dnstool`) | Toolbar.htm |
| Text editor | File > Open | Main Menu.htm |
| Bookmarks / multi-instance | several `config.exe` at once to compare servers | Config.exe.htm |
| Node search, Find Accounts (name/alias/description, domain, account type; F5 resets) | | Miscellaneous.htm |
| Copy button on list dialogs (duplicate rules, hosts, tunnels) | | Miscellaneous.htm |
| Bulk edit via template | multi-select in Management, yellow background = bulk mode, Save | Licenses.htm |
| Export phone numbers | right-click domain > Export/Import > Export Phone # to CSV (Name, Email, Phone) | Import-Export Users from-to File.htm |
| Import users from Windows/AD | Accounts > Import/Export; passwords cannot be read, set by hand; AD users need AD auth mode | How to Import Users from Windows or AD Servers.htm |
| GUI language | status bar; files `<InstallDir>/xml/lang/<abbr>/` | Miscellaneous.htm |

## Backup / restore from console
- Config lives in `<InstallDir>/config/`, `spam/`, `calendar/`, `_webmail/config/` (users, domains, settings; default SQLite groupware/antispam DBs). External DBs are **not** included: back them up separately (System > Tools > System Backup > Database). Mail data is not included by default. [src: Configuration Backup and Restore.htm]
- File > Backup settings / Restore settings. Before restore rename `config/`. Restore writes to the original absolute paths; different paths can make it fail (check Error log; extract the zip manually with 7-Zip/WinRAR, not Windows built-in). Restoring on another machine changes the Reference ID: license invalid. [src: same]

## Account export/import (GUI)
Right-click domain > Import/Export > Export domain and account to file (`.exp`). Import adds accounts (keeps existing); domain name should match. Move all accounts to another domain by renaming the domain (GroupWare, Antispam etc. must be running); single accounts by cut/paste. [src: Import-Export Users from-to File.htm]

## License dialog (Help > License)
- Shows Reference ID (hardware fingerprint), Order ID, Status `OK` / `Evaluation` / `Reference ID Mismatch` (services stop after 7 days).
- Activate License > Online Activation (needs outbound port 80 to `licenseprocessor.icewarp.com`) or Enter License Offline (`license.xml`). 3 activations per license lifetime (migration only).
- Re-validation ~monthly by Control service; retries hourly; 2-7 day grace, then Emergency Mode (services run, settings read-only), 7 more days, then services stop each midnight.
- Extra add-on users run 14 days as trial, then lose access. Adjust: Management > select users > Policies > uncheck service, or `tool modify account *@* U_IM 0`.
- <50-user licenses: outgoing SMTP may be delayed ("Client session Traffic delay applied").
- Backup: Help > Export License; or include in config backup. `c_system_tools_excludelicense` = 1 leaves the licence **out** (property text on 14.3.0.16: "Do not include license to backup file"; value there 0). The Licenses page says the opposite. API: `c_license_xml` returns license data. [src: Licenses.htm, API Variables/System/System-Tools/2951.htm, API COM Object/3034.htm]

## Related GUI dialogs (shared across console pages)
- Database dialog: Primary Connection, Database Syntax (MySQL, SQLite, MS SQL, Oracle, Firebird, InterBase, Access), Driver (ODBC or native MySQL/SQLite/Firebird), Test Connection. Windows ODBC: System DSN; 32-bit server needs `SysWOW64\odbcad32.exe`; 64-bit server needs 32-bit libmysql in SysWOW64. DBs must be UTF8 (`C_System_MySQLDefaultCharset latin1` for old latin1 data); WebClient/GroupWare DBs case-insensitive. Listed version support is old (MySQL 5.5 era, legacy). [src: https://docs.icewarp.com/Content/IceWarp-Server/Related-Topics/Database Settings.htm]
- Schedule dialog: days of week or month (`7;14;28`), Once At hh:mm or Every N minutes/hours, Between, Disabled, Force dial. [src: .../Related-Topics/Schedule.htm]
- Bypass (B button): types All, Sender, Recipient, Local Sender, Trusted session, DNS A, IP/Pattern (`192.0.2.*`, CIDR), DNSWL, File. [src: .../Related-Topics/Bypassing Rules Filters.htm]
