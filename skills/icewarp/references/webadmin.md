# WebAdmin, WebClient admin settings, admin roles

Contents: 1. What exists (3 admin surfaces + CLI) | 2. Admin roles and rights | 3. WebAdmin map | 4. WebClient settings (new admin overview) | 5. Administrator Options (classic WebClient dialog) and inheritance | 6. How-to flows | adminperm.dat example (from the KB article, docs only)

`[src: .../x]` = docs page under `https://docs.icewarp.com/Content/` whose path ends in `x` (full URL in `sources\manifest.csv`, same area as the preceding full URL). "own note/advice" = not from the docs.

## 1. What exists (3 admin surfaces + CLI)

| Surface | Where | Use |
|---|---|---|
| WebAdmin portal | browser, `<server-url>/admin` (`/admin/`) | domains, accounts, spam queues, API variables; "full server configuration" |
| WebClient settings / Administrator Options | inside WebClient, Settings icon (needs admin account) | everyday tasks, domain/server WebClient defaults, billing (cloud) |
| Remote Console (Administration GUI) | Windows GUI app, connects remotely; also runs in Wine on Linux | full management |
| CLI | `tool.sh` / `tool.exe` (API), `./wizard.sh` (Linux: accounts, storage, license) | scripting |

[src: https://docs.icewarp.com/Content/WebAdmin Topics/WebAdminNew/WebAdmin.htm] [src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Console/WebAdmin.htm]

### 1.1 URL and access
- `http://<IP or host>/admin/`; non-default port: `http://host:<ControlServicePort>/admin/`. Control service default port 80.
- Alternative (not mandatory) "admin console / control" ports: **32000 http, 32001 https**, TCP; used for WebClient/WebAdmin instead of 80/443. [src: https://support.icewarp.com/hc/en-us/articles/6808711405585-Network-ports-guide-in-IceWarp]
- Own vhost (e.g. `http://webadmin.example.com`): DNS record to server + website definition in console Web node with home directory `html\admin`. [src: .../Administration-Console/WebAdmin.htm]
- IP restriction of `/admin/`: Web service access rules (IP range with "Not" checkbox). [src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Web Service/Reference/General/Access.htm]
- Login needs Domain, Web (server) or System (Full) administrator rights. Menu content depends on role/permissions.
- 2-step auth: if enabled for the account, after password enter 6-digit code from the IceWarp Authenticator app. Can be enabled per whole domain: domain > Properties tab; users then activate it for WebClient and WebAdmin. [src: https://docs.icewarp.com/Content/WebAdmin Topics/Login Page/2 factor authentication.htm]
- Server Settings > Policies > "Require administration authentication to access the system settings" = asks admin credentials every time on entering WebAdmin. [src: https://docs.icewarp.com/Content/WebAdmin Topics/Server Settings/Policies.htm]

[src: https://docs.icewarp.com/Content/WebAdmin Topics/WebAdmin portal/WebAdmin portal.htm]

### 1.2 WebAdmin vs Remote Console (documented differences only)
- WebAdmin cannot execute programs; cannot stop the Web/Control service without disconnecting you; only basic charts/statistics; "some advanced setup options are not implemented". The older shipped manual also lists "cannot configure DB connections".
- License view: simplified structure (server/client categories) only in the Administration Console; WebAdmin and `tool` show licenses per module. [src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Console/Licenses.htm]
- Remote Console connects over the **Web Control port**: default 80 (before/excluding version 10.x default was 32000; legacy). Give `server:port` if not 80; "Use SSL Connection" checkbox; optional proxy. Connections main menu > Connections Manager (bookmarks, QuickID, Ctrl+Shift+QuickID). [src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Console/Remote Server Administration/Connections Manager.htm]
- Console F5 "Reload settings" picks up changes made by API/WebAdmin. [src: .../Administration-Console/Main Menu.htm]
- The "limitations" page is old: the same list is in the manual shipped with the server (V9-V12 texts). For the current WebAdmin trust `ui-live.md`, seen on 14.3.0.16.

[src: https://docs.icewarp.com/Content/IceWarp-Server/Administration-Console/WebAdmin.htm] [src: manual.chm/1023_1.htm]

## 2. Admin roles and rights

| Account type | Scope |
|---|---|
| User | own account only |
| Domain administrator | his/her domain and its users |
| Web administrator | the server and its domains |
| System administrator | all servers, domains, WebAdmin |

Set it: Users & Domains > domain > account > Info tab > Permissions & Rights > Account type.

Account state (same panel): `Enabled` | `Disabled (login)` (no login, mail accepted) | `Disabled (login, receive)` (no login, mail rejected) | `Spam trap`. [src: https://docs.icewarp.com/Content/WebAdmin Topics/WebAdmin portal/Accounts.htm]

Role limits:
- Only server administrators can rename a domain (Properties > Rename). [src: https://docs.icewarp.com/Content/WebAdmin Topics/Users and Domains/Domain List/Users & Domains.htm]
- Domain admins cannot bypass the password policy; server admins can. [src: .../Server Settings/Policies.htm]
- "Domain Admin Account Limit" (domain > Limits) = max accounts a domain admin may create.
- Domain admin's Administrator Options show only own domain's settings. [src: https://docs.icewarp.com/Content/Administrator_options/Administrator Options.htm]
- In Spam Queues, a user without rights over other accounts sees only own entries and may filter by Sender only.

### 2.1 Restricting admins: `adminperm.dat` (recommended method since 11.3)
- Locations: `IceWarp/mail/{domain_name}/{admin_account}/adminperm.dat` (per admin); KB also: `IceWarp/mail/{domain_name}/adminperm.dat` (whole domain); docs also: `IceWarp/config/adminperm.dat` (all domain admins on the server). Which one wins when several exist is not documented.
- Absent file = full admin has all rights everywhere; domain admin has all rights on own domain.
- XML, edited by hand by a full admin. New WebAdmin enforces it.
- `<domainspermissions>` > `<item>` > `<domainsset>` (items `<mask>` with `*`/`?`, `<negate>1</negate>` = exclude) + `<domainsadministrativepermissions>` (`<accountsrelatedpermissions>`, `<domainrelatedpermissions>`; items `<prop>` + `<perm>`).
- `<globalpermissions>` > `<item><prop>…<perm>` = server-wide properties (for full admins).
- `<perm>`: `0` no rights, `1` read only, `2` read+write.
- `<prop>` = API variable names from `<install_dir>\api\delphi\apiconst.pas`: `C_` global, `D_` domain, `U_`/`A_` account.
- Deny-all-then-allow: global item `<prop>V_AllOptions</prop><perm>0</perm>`; only listed props with 1/2 remain.
- Props used in KB examples: account `A_Name, A_AliasList, A_State, A_Quota, U_MaxBox, U_MaxBoxSize, U_MegabyteSendLimit, U_NumberSendLimit, U_MaxMessageSize, U_MailIn, U_MailOut`; domain `D_Description, D_DiskQuota, D_UserMailbox, D_UserMB, D_UserNumber, D_UserMsg`; global `C_Date, C_ConfigPath, C_InstallPath, C_System_Server_language, C_License`.
- Console GUI equivalent (older manual): account > Permissions > Rights > Advanced (allowed domains, account types, hidden options).

[src: https://support.icewarp.com/hc/en-us/articles/115001010048-Domain-Administration-Rights-adminperm-dat] [src: https://docs.icewarp.com/Content/IceWarp-Server/Related-Topics/Domain Admin Rights - adminperm.dat.htm] [src: manual.chm/1023_1.htm]

## 3. WebAdmin map

Top bar: ☰ menu, **+** (Plus menu), Search (keyword; results depend on rights/context), account menu (Account settings, WebClient, Night mode, Logout).

CONFLICT: the portal page lists only **Users & Domains, Spam Queues, API Console** in ☰; other WebAdmin pages describe **Dashboard** (Subscription, Manage Clients), **Server Settings** (Policies, Fulltext Search, Smart Discover, Certificates, OAuth Providers) and **Guest Accounts**. Docs don't say whether that is old vs new UI or role/edition dependent. RESOLVED on 14.3.0.16: a full administrator sees Dashboard, Users & domains, Spam queues, White labeling, Features, Content rules, Server settings and API Console (see `ui-live.md`).
[src: .../WebAdmin portal/WebAdmin portal.htm] [src: .../Server Settings/Server Settings.htm] [src: .../How to Guides/How to manage client licenses.htm]

Account settings (own admin account): tabs Info, Card, Email, Limits, Rules, Mobile Devices; Save.

### 3.1 Plus menu
| Item | Fields / result |
|---|---|
| New user | pick plan (Plan details), first name, last name (optional, default = alias), alias, password (auto-generated if empty per note); Save / Save and add another; opens user page |
| New user > Bulk create users | `.csv` columns `email,first-name,last-name,password` (e.g. `jdoe@example.com,John,Doe,<pw>`); empty password = generated; "Advanced settings" processes more columns |
| New group | name, alias; Save → group settings |
| New mailing list | alias, source type |
| New static route | description, alias (routing-only address, no mailbox) |
| New domain | domain name > Save; domain page opens and DNS validation runs |
| New resource | name, alias, type Room / Equipment / Car |

New domain and New resource have their own pages; the table of the Plus menu page leaves them out.
[src: .../WebAdmin portal/Plus menu.htm] [src: https://docs.icewarp.com/Content/WebAdmin Topics/Plus Menu/New User.htm] [src: .../Plus Menu/New Domain.htm] [src: .../Plus Menu/New Group.htm] [src: .../Plus Menu/New Resource.htm]

### 3.2 Users & Domains
Folders: **Domain List**, **Guest Accounts** (server-created accounts for guests, validated by email; contact/user details editable).
Domain list columns: Name, Type (filter: `Standard`, `Domain Alias`, `Backup Domain`, `Distributed Domain`, `ETRN/ATRN Queue`), Users, Description. ← arrow returns. **Delete button appears only when the domain has 0 users.**

Domain tabs:

| Tab | Content |
|---|---|
| Accounts | filter by record type (User, Mailing list, Static Route, Group, Resource), plan, service (Conference, ActiveSync, Desktop Client, Recording); Usage column = quota use; grouped by System/Web/Domain Administrator/User. Bulk "Select Action": disable services (ActiveSync, conferencing, recording), add to group, move to another domain, delete |
| Properties | general info, Rename, Permissions & Rights, domain size quotas, client applications, domain-wide 2FA; with subscription model set plan for all users of domain. Buttons (classic UI): **Features**, **Validation** (DNS records + service ports; Download = sample zone file), **DKIM** (wizard creating key pair) |
| SmartDiscover | Parent domain (inherit); Mail services (SMTP, POP3, IMAP, XMPP, SIP host + connection type); Web services (WebClient, WebAdmin, WebDAV, SmartAttach); MobileSync/ActiveSync; Collaboration (Free/Busy, Internet Calendar, TeamChat, SMS, conferencing); Client installation; Collaboration API URL; Conference URL. "Set All to New Hostname" changes only host part of URLs |
| Limits | Domain limits (max accounts, disk quota, daily send limit) **take precedence over** User limits (account size, max message size, sending limits); Domain expiration (date, notification, action) |
| Rules | Add rule > conditions (Basic / Headers / Advanced) + actions > title > Save |
| Mobile Devices | ActiveSync devices; filter by last sync / status; Allow, Block, Delete |
| White labeling | see 3.6 |
| Features | WebClient modules: Contacts, Calendars, Files & Documents, Notes, Tasks, Quarantine, Marketplace; Modern vs Legacy Files/Notes. Classic dialog: Features tab (Conferences, Recording, ActiveSync, Desktop Client) and System options tab (Email Archive, Cyren Anti-Spam, Anti-Virus, Quarantine, IM, Text Messaging, TeamChat, WebClient storage, WebDocuments) |
| Account Statistics | Range / From / To, domain Filter, Max items (non-zero limits), Group by domain; Download |

Statistics columns: Received Messages/Amount (delivered to mailbox); Sent Messages/Amount (submitted to IceWarp; 1 per recipient); Sent Out Messages/Amount (left the server, per recipient, local mail excluded); Last Sent; Last Received; Last Login; Files Count; Files Amount; Created (first login/first mail, may differ from GUI creation); Last IP; Mailbox Quota (%).
"Last IP" = the address the user logged in from last time; other languages of the 14.3.0.16 WebAdmin say "IP address of the previous login". The page's "last server" wording is wrong.
CONFLICT: plan names "IceWarp / IceWarp Desktop" (portal page) vs "Lite, Standard, Professional, Standard+" (Domain List page).

[src: .../WebAdmin portal/Users & Domains.htm] [src: .../Users and Domains/Users and Domains.htm] [src: .../Domain List/Domain List.htm] [src: .../Domain List/Users & Domains.htm] [src: .../Users and Domains/Account Statistics.htm] [src: .../Users and Domains/Guest Accounts.htm]

#### Account page
| Tab | Content |
|---|---|
| Info | name, avatar, type, plan; aliases, change password; Permissions & Rights (type, state); Change user plan (+ Plan details, then Save); List of memberships; Permissions (folder sharing); Features (per-account services); full-text index status (Email, Archive, GroupWare); Quotas (sent count, storage; "User limits" button); 2FA status; Client Applications |
| Card | name, position, birth date, phones, emails, work/home address, web, notes → shown in GAL and WebClient |
| Email | forwarding, responder, spam report/spam folder settings |
| Limits | mailbox size, sending limits, max message size, retention, expiration |
| Rules | user message rules |
| Mobile Devices | devices, sync status, allow/restrict |

[src: .../WebAdmin portal/Accounts.htm]

#### Group
- Info: name, description, aliases (Add alias).
- Security: "Only members can post new messages"; "Password protection" (sender puts `password subject` in Subject, separated by space; password not shown to recipients); "Max number of messages to sent out in 1 minute".
- TeamChat: enable chat rooms for the group.
- Group Sharing: "Create a public folder" + name + Permissions.
- Group Email Delivery: to all members individually, or "Deliver mail to shared folder" (members see a separate mailbox); individual delivery may cause tracking/duplicate issues. "Do not deliver to members with quota exceeded".
- Advanced: "Populate GAL with all members"; "Allow GAL export for other servers within distributed domain"; "Organize GAL into hierarchical address book".
- Limits tab: "Account disk quota" (KB/MB/GB). Members tab: Add Members; Select action > Remove.

[src: .../Domain List/Group settings.htm]

#### Resource
Info (alias, name, type Room/Equipment/Car, photo, sharing permissions), Members (who may book), Card, Rules. [src: .../Domain List/Resource Settings.htm]

MISSING from docs crawl: WebAdmin `Account.htm`, `Mailing List Settings.htm`, `Static Route Settings.htm` (linked from the Domain List page, not in manifest). For mailing list/static route options see the console docs "Domains & Accounts" bundles.

#### Mobile devices
☰ > Users & Domains > domain > Mobile Devices (domain), or > Accounts > account > Mobile Devices. Click device: Info tab (properties, block, **Remotely wipe**: Soft = only server data; Hard = factory reset incl. SD cards; irreversible) and Synchronization tab.
Client apps (domain or user level): Mobile Devices, Outlook Sync (installer + remote settings), Desktop Client (installer). User level adds **Licenses** (activation key to e-mail to the user).
[src: .../Domain List/Mobile Devices Set up.htm] [src: .../Domain List/Client Applications Management.htm]

### 3.3 Spam Queues
Left panel: Quarantine, Whitelist, Blacklist. Filters: sender, owner (recipient), domain > "Filter results". Actions (Select action): Quarantine: Deliver, Delete, Whitelist, Blacklist; Whitelist: Delete, Blacklist; Blacklist: Delete. Add to white/blacklist: Add > sender + owner address > Save.
[src: .../WebAdmin portal/Spam Queues.htm]

### 3.4 API Console
☰ > API Console > API Variables List. Search (name or description, Enter). Columns Name, Type (Boolean/Integer/String/Enumeration), Value, Description. Edit Value inline > Save; some need a service restart.
Groups: Accounts, Account Policies, Advanced, Anti-Spam, Anti-Virus, Collaboration, Conferences, Connection, Domains, FTP, General, Groupware, GUI, Instant Messaging, LDAP, Logging, Mail, Mobile Sync, Protocols, Proxy, SmartDiscover, SMS, SMTP/POP3/IMAP, Storage, System Tools, VoIP.
It is a browser and editor for properties: the 14.3.0.16 texts are Name, Type, Value, Description, Save, sorted by area. It does not run API calls, although the portal page calls it "Test API commands / review endpoints". Tip: KB says WebAdmin uses the same public API: capture its requests in browser dev tools to script them (authenticate differs).
[src: .../WebAdmin portal/API Console.htm] [src: .../WebAdmin portal/WebAdmin portal.htm] [src: https://support.icewarp.com/hc/en-us/articles/14185280747409-How-to-use-API-in-IceWarp]

### 3.5 Server Settings pages
**Policies > Login policy**
| Option | Effect |
|---|---|
| Block user login for accounts that exceed a number of failed login attempts | set count + time period of blocking |
| Login policy mode "Do not block but delay..." | 20 s delay instead of block |
| Require administration authentication to access the system settings | re-prompt on WebAdmin entry |
| Users login with their... | `Username` (username or e-mail) or `Email address` only |
| Convert % and / to @ in usernames | allow `@ % /` forms |
| Use account login IP restriction > Login Restriction | per-account source IP rules |
| Manage | Outlook Sync |

**Policies > Password policy**: Active (off = format fields disabled); password must not contain username/alias; encrypt passwords (`c_accounts_policies_pass_encrypt` is read-only in `tool.sh`, so change it here, not by script); Password format rules; expiration (days, notify before). Expired password → forced change at next WebAdmin/WebClient login.

**Fulltext Search** > "Configure Fulltext Search" wizard: (1) enable; (2) Yoda-scan local or remote + port (14.3.0.16 asks for a port when local and a URL when remote; a remote scanner needs at least read access to the mail storage under the same path, which is what the page means by `/mnt/data/mail/`); (3) Yoda index local/remote + database service URL; index ≈ 10-20 % of mail storage; (4) Mundi (document conversion) local/remote + URL; (5) Save. Components: Yoda-scan (extract text from IMAP files), Yoda (index DB), Mundi (attachments/files conversion).

**Certificates**: list; first = shipped Default certificate. Add: Add existing / Request IceWarp certificate / Request authority certificate (CSR) / Free Let's Encrypt (auto-renews; reissue manually if domains change). Reissue: IceWarp, authority, Let's Encrypt, self-signed. Since 11.4.

**Smart Discover**: server-wide hostnames/URLs given to clients after authentication; "Set All to New Domain Name".

**OAuth Providers**: Add > name, description, redirect URL, Auth type (`Standard`, `Mobile`, `Single Page`) > Save → **secret shown only once** > Continue → Client ID. Grants external apps API access.

[src: .../Server Settings/Policies.htm] [src: .../Server Settings/Fulltext Search.htm] [src: .../Server Settings/Certificates.htm] [src: .../Server Settings/Smart Discover.htm] [src: .../Server Settings/OAuth providers.htm] [src: .../Server Settings/Server Settings.htm]

### 3.6 White labeling (domain > White labeling tab)
Login background, login skin, logo, favicon, interface colors, server language, login options (language selection, username/password autofill), sign-up fields + verification method, social links, WebAdmin and WebClient skins, page title, banner ads, conferencing logo + redirect URL.
- WebClient Skin: Page title (browser tab); Skin style: `Banner` (extra HTML header field; needed to see the top banner), `Bigger`, `Bigger RTL` (right-to-left).
- Banner Ads (12.0.0+): "Static image" + image link, or Google AdSense customer ID > Save. Login page banner above the form; WebClient top banner + right banner (bottom of IM contact list). Login and WebClient may differ.
- Per-domain login logo/title needs a **hostname mapping in the domain settings** so WebClient picks the domain by hostname.
[src: .../White Labeling/WebClient Skin.htm] [src: .../White Labeling/Banner Ads.htm] [src: https://docs.icewarp.com/Content/Administrator_options/General/Login Screen.htm]

## 4. WebClient settings (new admin overview)
WebClient > Settings icon > Admin overview. Tiles (depend on rights): Manage WebClient, Domains, Users, Subscription, Manage billing, Invoices. (WebClient settings also in the avatar menu.)

- **Manage WebClient** defaults (domain or server level by rights): Mail (reading/preview, notifications, auto-delete spam/trash after period), Chat (input behaviour, emoticons/GIF, editor type), General (language, theme/layout, notifications, session/logout), Calendar (time zone, work hours/week, week numbering/start, event reminders/conferencing).
- **Domains**: Add new domain; list columns Domain name (marks default), Status (`OK`, `Validated`, `Changes pending`), Active users, Storage, Actions.
- **Users**: filters Type (User, Mailing list, Group, Resource, Static route), Plan, Services (Desktop Client, ActiveSync, Conference, Recording). Panels: Accounts, Properties, SmartDiscover, Limits, Rules, Mobile Devices, White labeling, Features, Account Statistics (same meaning as 3.2). User-level service permissions can override domain settings.
- **Subscription / Manage billing / Invoices** (subscription/cloud): invoices (Unpaid → "Pay now"), active users + user limits, billing cycle, card (Update credit card), billing details, license holder, Cancel subscription (active till period end).

[src: .../WebclientSettings/Admin Overview.htm] [src: .../WebclientSettings/WebClient settings.htm] [src: .../WebclientSettings/Domains.htm] [src: .../WebclientSettings/Users.htm] [src: .../WebclientSettings/Subscription.htm] [src: .../WebclientSettings/Billing.htm] [src: .../WebclientSettings/Invoices.htm]

Cloud-only WebAdmin items: Dashboard > Subscription / account menu > Subscription (plan, card, invoices, Cancel subscription; possible until the day of next payment); ☰ > Dashboard > Manage Subscription > Subscription Settings > Card Details > Update; 14-day trial banner > "Upgrade your plan"; ☰ > Dashboard > Manage Clients = client licenses (filter by Status, **Deactivate** to free a license for another user).
[src: .../Dashboard/Subscription.htm] [src: .../How to Guides/How to change credit card.htm] [src: .../How to Guides/How to upgrade from IceWarp Cloud trial to live.htm] [src: .../How to Guides/How to manage client licenses.htm]

## 5. Administrator Options (classic WebClient dialog) and inheritance

Requires system, web or domain administrator. Smaller option set than WebAdmin. Levels: **server (Administrator Options) → domain (Domains tab > Edit Domain Options) → user (Options)**. "Add" on the Domains tab only lists an existing server domain; it does not create one. Domain Options = same minus system-admin-only sections.
Not documented: the relation between this dialog and the new "WebClient settings" (section names differ: Mail/Instant Messaging/TeamChat/General/Calendar/Domains vs Mail/Chat/General/Calendar).

### 5.1 Inheritance rules
| Set | Meaning |
|---|---|
| not forced | value is a default; domain admin/user may change |
| **red** checkbox (server level) | forced on domain admins **and** users; greyed for them |
| **green** checkbox (server level) | forced on users; domain admin may change/uncheck it for own domain (then users may change) |
| green checkbox (domain level) | forced on that domain's users |
| left-hand column of checkboxes | applies the option to your own account; tick it too |

- Server admin editing a specific domain (Domains tab) overwrites domain admin's settings.
- **Gotcha:** settings tabs = groups in `<install_directory>/config/_webmail/<domain>/settings.xml`. Once a feature is set at domain level, later server-level changes do not override it. Exception, read in the 14.3.0.16 code (`storage.php`, `webmailiqprivate.php`, `webmailiqpublic.php`; not tested live): a **red** server lock (`domainadminaccess="view"`) replaces a value the *domain admin* stored earlier each time settings are read. It does not replace a value the *server admin* set for that one domain through the Domains tab (saved with `admin="true"`); change that value in the Domains tab. After locking, check one affected domain. To revert: delete the record(s) (docs: "not recommended") or delete that whole `settings.xml`.
- After changes: refresh the WebClient page.
- Forced default signature: users can select/use it but not change it; they may add their own extra signature (Options > Mail > Signature > Add). Not forced = shows as default and is editable. Variables: `%firstname% %surname% %company% %department% %email1% %phonehome%` (filled from the user card).

[src: https://docs.icewarp.com/Content/Administrator_options/Administrator Options.htm] [src: .../Forcing Options on Other Users/Forcing Options on Other Users.htm] [src: .../Administrator_options/Domain Options.htm] [src: .../Administrator_options/Domains.htm] [src: .../Administrator_options/Mail/Signature.htm]

### 5.2 Mail > General
| Option | Notes |
|---|---|
| Default Flag | colour |
| Forward messages | Inline / As attachment (.eml) |
| Enable sound notification; Notify about new emails in folders other than Inbox | |
| Mark emails as read when previewed | + delay |
| Check for new emails every (Minutes) | ~5 recommended; short = load |
| Save draft messages every (Minutes) | to Drafts |
| Delete Trash messages older then (Days) | use with next; Folder Mapping can change Trash folder |
| Move deleted messages to Trash folder | |
| Delete messages on Empty Folder action | permanent; overrides the previous |
| Delete meeting invitation after response | |
| Automatically add message recipients to Address Book | |
| Automatically display external inline images; Automatically preview attached images | external images = tracking risk (own note) |
| Group Subject prefixes; Auto-complete only primary email; Group contacts by email; Group emails by date | |
| Bounce back messages for failed recipients | without it, one bad local recipient blocks the whole send; sends as `<@127.0.0.1:recipient@example.com>` |
| Use Reply prefix (>) | listed on forcing page only |

**Gotchas:** "Bounce back…" + Mail service > General > Advanced > SMTP "Dedupe email messages" = duplicates; do not enable both. "Bounce back…" + user restriction "User can send mail to local domains only" = user cannot send at all from WebClient.
[src: .../Administrator_options/Mail/General.htm] [src: .../Administrator_options/Mail/Mail.htm]

### 5.3 Mail > Mail Compose
Save sent messages to Sent folder; Encrypt messages; Digitally sign messages; Enable message classification (Unclassified, Classified, Public, Red); Request read confirmation; Check for empty subject; Check for external recipients (highlight + banner); Check for missing attachments (word "attach"); Append My Details (vCard); Enable changing text direction; Enable WebClient Print & Forward control (disable Edit/Reply/Forward/Print on outgoing mail, in WebClient only); Remember last used signature; Add standard signature separator "--"; Signature at the top of the message; Automatically capitalize first letter of a sentence; Always show address lines From/Cc/Bcc; Use standard attachment (No = SmartAttach, Yes = files); Set expiration for smart attachments (days); Message format (Text/HTML); Response Message format (Auto/Text/HTML); Priority (High/Normal/Low); Spell checker (language); Text direction (HTML) LTR/RTL; Font; Size; Auto Bcc myself; Reply-To address; Send Button (Send now / Send with undo = 5 s); Ctrl+Enter action; Email send notification timeout (seconds) (recall window).
[src: .../Administrator_options/Mail/Mail compose.htm]

**Mail > Groups:** Add group e-mail address → members get it in the From list (group must exist). Add/Edit/Remove; refresh. [src: .../Administrator_options/Mail/Groups.htm]

### 5.4 Instant Messaging / TeamChat
- WebChat: Always online; Available statuses; Enable setting custom IM status text; Enable sound notifications; Auto open chat window; Auto subscribe new users; Accept messages only from users in your contact list; Sort users in your contact list by last name; Disable sending "User has left the conversation" message; Hide offline contacts.
- Chat Window: Send message with Enter; Chat on new line; Use emoticons; Press Esc in chat to (Do nothing / Minimize / Close conversation); Editor type (no description).
- TeamChat: Enable sound notifications; Use system notifications; Use emoticons; Editor type; Allow users to configure notification emails.
[src: .../IM/IM.htm] [src: .../IM/WebChat.htm] [src: .../IM/Chat Window.htm] [src: .../TeamChat/TeamChat.htm]

### 5.5 General
**Global Options** ([src: .../General/Global Options.htm] [src: .../General/General.htm])
Skin (incl. Banner/custom); Text Style (Auto/Retina/Normal); Theme (Light/Dark/Auto); Allow blurred background; Language; Confirmation on exit (Never/Always/Message Composed); Attempt to reopen windows on page refresh; Remember window positions (no description); Notification position; Desktop Notifications (Auto/Always/Never); **Logout URL**; **Logout after inactivity (min)**; Open PDF with built-in viewer; Delay item preview (ms); Show subfolders when filtering folders; Date format; Time format (12/24); Alternative Calendar (Gregorian, Jalaali, Hijri, Buddha); Always show full date format in datagrid (no description). Banners also need enabling in WebAdmin > White labeling.

**Documents:** Autosave notes and edited documents every (Minute); Attempt to open documents when possible with (WeDocuments / WeDocuments (read) / Office suite). [src: .../General/Documents.htm]

**Integrations:** Dropbox App Key; Google Maps API Key. [src: .../General/Integrations.htm]

**Login Screen** (14.1+ also holds Password Reset):
Enable Password Reset; Login logo (Reset to default); Login background; Login color; **Require 2-Step authentication**; Disable Language selection; Disable Sign Up (UI label spelled "Disable Sigh Up"); Disable "Keep me signed in"; Disable Account Selection; Disable support link; Disable Facebook / Twitter / Linked integration.
[src: .../General/Login Screen.htm]

**Password Reset** (pre-14.1 location): Enable password reset (sends password to the user's alternate e-mail); Message that comes with a password (subject + body). [src: .../General/Password Reset.htm]

**Server** ([src: .../General/Server Options.htm])
| Option | Notes |
|---|---|
| HTTP port / IMAP server / SMTP server / XMPP server | how WebClient reaches the server; change only for non-standard ports or when not bound to localhost |
| Allow SSO Login only | |
| Login with email address | full address required |
| Support national sorting of emails | alphabet from language file |
| Logging level | None, Summary, Debug, Extended (WebClient logs) |
| HTTP Secure Cookie | |
| Upload Limit (MB) | larger files not uploaded |

**Home Page:** Enable Application Download Banner; Enable Banner Frame; Banner URL (click target); Banner Height (px). [src: .../General/Home Page.htm]

**Restrictions** (toggles; "Disable X" removes it for users) [src: .../General/Restrictions.htm]

| Area | Exact labels |
|---|---|
| Account | Disable Licenses Tab; Disable My Details editing; Disable My Account editing; Disable Password Changes; Disable Other Accounts; Disable Aliases; Disable adding new aliases; Disable private certificates; Force users to enter contact information (mandatory fields selectable); Hide Sort String; Hide Alternate Email (used by password reset) |
| Mail | Disable Redirect; Disable HTML / plan switch in compose window; Disable Rules; Disable Folder Export; Disable Search Folders; Hide Forwarder Tab; Hide "Keep emails in mailbox" in Forwarder; Hide Autoresponder Tab; Hide Anti-Spam Tab; Disable Empty Folder for mail folders other than Spam and Trash |
| Files/sharing | Disable document integration (no preview, download only); Disable SmartAttach; Do not allow to enable autoversioning (hides History); Disable Attach from WebClient; Disable Dropbox; Disable Folder Sharing; Disable GroupWare Export; Hide sharing for Anonymous account; Hide sharing for groups & domains; Disable copying out contents of documents |
| Comms | Disable WebPhone (internal VoIP); Disable Call Forwarding; Disable External VoIP; Disable WebChat; Disable SMS; Disable IM contacts management |
| Other | Disable Google Maps; Exclude GAL from auto-complete; Disable Remote Wipe; Disable weather settings; Disable selected folder types (Contact, Journal, Task, Calendar, Note, Document, RSS, Quarantine); Disable Dashboard Modules (Apps); Marketplace (no description) |

"Disable Empty Folder… other than Spam and Trash": the label is right, the description is wrong. In the 14.3.0.16 WebClient code Spam and Trash can always be emptied; the option blocks it for all other folders.

### 5.6 Calendar
Main: Time zone; Day begins at; Day ends at; Week numbering; Week starts on current day; Week begins on; Work week starts on / ends on; Additional Calendar (Gregorian, Jalaali, Buddha, none).
Default Options: Appointment show as; Appointment/Contact/Note/File/Task sharing = Public | Private (matters only when shared).
Reminder: Apply default reminder to new appointments; Remind me (minutes).
[src: .../Calendar/Calendar.htm] [src: .../Calendar/Main.htm] [src: .../Calendar/Default Options and Reminder.htm]

## 6. How-to flows

**Shared group inbox, reply as group address:** create domain/users → Plus > New group (e.g. `sales@example.com`) → group Info: Create a public folder + name; delivery "Deliver mail to shared folder"; Save → Members > Add Members → Info > Permissions > Share next to Inbox > Add New User or Domain > set rights > Save > Done → each member in WebClient: avatar > Options > Mail > Aliases > Add delegated Alias > pick group address → optionally change the group's default Sent folder so members see each other's sends. [src: .../How to Guides/How to Email on behalf of.htm]

**Room booking:** create user (scheduler) → Plus > New resource (Room) → resource > Members > Add → create service account → resource > Permissions > Share next to Calendar > add service account, Read (Read+Write if the panel allows anonymous bookings). Panel/WebDAV: log on with the service account's full e-mail to `https://server.example.com/calendar/`. [src: .../How to Guides/How to use resource scheduling on planning devices.htm]

**Change user plan:** ☰ > Users & domains > domain > user > Change user plan > select > Save. [src: .../How to Guides/How to change user plan.htm] (index: .../How to Guides/WebAdmin - How to Guides.htm)

**Custom WebClient skin:** copy a skin folder into `<install_dir>\html\webmail\client\skins\<name>\`; add `name.dat` (display name, see Default skin); add entry to `skins\skins.xml`; rename `html\webmail\build.safe` → `build.php` and run it; select in Administrator Options > General > Skin. Built-ins: Default, bigger, biggerrtl. (Docs write `\` paths. Own note: rename `build.php` back afterwards.) [src: .../Administrator_options/How to guides/How to add your own skin.htm]

**Spell-check dictionary:** unzip an OpenOffice `.oxt`, copy `.aff` + `.dic` to `<InstallDirectory>\enchant\myspell`; edit `<InstallDirectory>\config\_webmail\spellchecker.xml`, add `<pt_BR>Portuguese</pt_BR>` inside `<spellchecker_languages><item>`; verify at WebClient Options > Mail > Mail Compose. [src: .../How to guides/How to install new dictionary .htm] (index: .../How to guides/How to guides.htm)

**Tooltip customisation (legacy WebAdmin):** `IceWarp\html\admin\xml\accounts\user.xml` add `tooltip`, `tooltipheight`, `tooltipwidth`; text in `IceWarp\html\admin\lang\<code>\alang.html`. [src: manual.chm/1023_1.htm]

## adminperm.dat example (from the KB article, docs only)
```xml
<domainspermissions>
  <item>
    <domainsset><item><mask>example.com</mask><negate>0</negate></item></domainsset>
    <domainsadministrativepermissions>
      <accountsrelatedpermissions>
        <item><prop>a_name</prop><perm>1</perm></item>          <!-- visible, not editable -->
        <item><prop>a_aliaslist</prop><perm>0</perm></item>     <!-- no rights -->
        <item><prop>a_state</prop><perm>2</perm></item>         <!-- editable -->
        <item><prop>u_maxboxsize</prop><perm>1</perm></item>
      </accountsrelatedpermissions>
      <domainrelatedpermissions>
        <item><prop>d_description</prop><perm>2</perm></item>
      </domainrelatedpermissions>
    </domainsadministrativepermissions>
  </item>
</domainspermissions>
```
The tag is `domainsset` (double s). The images on the docs page forget the slash in its closing tag; the KB article has it right. Not tested live: try the file on one test domain first.
[src: https://support.icewarp.com/hc/en-us/articles/115001010048]
