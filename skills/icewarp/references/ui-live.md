# The three admin UIs as seen live (14.3.0.16, 2026-12-26, read-only)

Use this to settle doubts about old or new UI in `webadmin.md`. For every label see `webadmin-map.md` (WebAdmin) and `console-map.md` (Windows console).

## WebAdmin (`https://<host>/admin/`), full administrator
- Menu (three lines, top left): Dashboard, Users & domains, Spam queues, White labeling, Features, Content rules, Server settings, API Console. This settles the CONFLICT in the docs: all of them exist in the current UI.
- Plus menu: New user, New group, New mailing list, New resource, New static route, New domain.
- User menu (top right): Account settings, Support, WebClient, Logout, Night mode.
- Pages have addresses: `#menu=dashboard`, `#menu=management` (Users & domains), `#menu=domaindetail&domain=<d>`, `#menu=accountdetail&account=<user%40d>&type=0`, `#menu=content_rules`, `#menu=server_settings`.
- Dashboard: active users, storage, mail sent/received, Manage clients (licences), traffic chart (service, period, category), Service status with groups Mail, Web, Background (Minger, LDAP, SNMP), Communication, Collaboration, Security, Mobility. Each service has a menu with Statistics, Restart, Stop or Start. A red or yellow group only means that a service in it is stopped, which is normal for unused ones.
- Users & domains: Domain list, Guest accounts, Account Statistics.
- Domain page tabs: Accounts, Properties, SmartDiscover, Limits, Rules, Mobile Devices, White labeling, Features, Account Statistics. Properties holds unknown accounts handling, two-factor authentication, domain features, DNS validation and DKIM.
- User page tabs: Info, Card, Email, Limits, Rules, Mobile Devices. Info holds account type, account state, 2FA state and reset, memberships, shared folder permissions, features, password, aliases.
- Server settings tabs: Policies, Fulltext Search, SmartDiscover (public hostname and the URL of every service), Certificates, OAuth providers.
- Features: switches Contacts, Calendars, Files & Documents, Notes, Tasks, Quarantine, Marketplace, plus the choice between the new and the legacy Files and Notes apps.
- API Console: searchable list of all system properties with type, value and description, edited in place. Names are shown without the `c_` prefix and without the middle parts of some names. It shows database connection strings with the password: do not screenshot or share it, and do not click around in it, because a switch there changes a live setting.
- Pages with settings have a Save button at the top right; leaving the page without it changes nothing.

## WebClient (`/webmail/`)
- Left bar: app launcher, Email, Calendar, Contacts, Files, Tasks, Notes and further apps depending on features. Top right: chat, calendar, upload, account menu, Invite.
- Account menu: Out of office, Inbox forwarding, 2-Step authentication, theme, wallpaper, Options, Administrator Options (administrators only), Logout.
- Administrator Options tabs: Mail (General, Mail Compose, Groups, Signature), Chat, General (Global Options, Documents, Login Screen, Server, Restrictions, Integrations), Calendar, Domains (per-domain options: choose, Add, Edit domain options, Remove).
- Each option has a red and a green checkbox. Meaning in `webadmin.md`: red forces the value for domain administrators and users, green for users only.

## Windows Remote Console
- Connected through port 443 of the server (title bar `<ip>:443`), so 32000/32001 need not be open.
- Buttons at the bottom left switch between the Advanced and the Basic tree. Search above the tree finds panels by keyword.
- Changes are stored only by Apply. Apply can light up just from opening a panel; do not press it if you only looked, and answer No if the console asks to save.
- System > Services lists every service with status, log level, the module (process) that hosts it, running time, connections and memory. Restart All Modules is on the same page. Hosting: AV and AS in SMTP; POP3 and IMAP in POP3; WebClient, WebDAV, ActiveSync, SMS, FTP, SOCKS, LDAP, SNMP and Minger in Control; TeamChat and WebDocuments in GW; VoIP and Conferences in IM.
- Tabs seen: Storage = Accounts, Directories, Load Balancing, Fulltext Search. Mail > General = Delivery, Routing, Advanced (MDA queue, hop count, recipients limits, TLS delivery, dedupe, header/footer). Mail > Security = General (POP before SMTP, trusted IPs), DNS, DMARC, Intrusion Prevention, Advanced. Anti-Virus = General, Action, Extension Filters, External Filters, Advanced. Logging = General (retention days, rotation, syslog), Debug.
