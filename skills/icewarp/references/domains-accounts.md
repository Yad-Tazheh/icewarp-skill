# Domains & Accounts reference

Contents: 1. Global Settings | 2. Guest Accounts | 3. Limits | 4. Catalog account ("FTP via email") | 5. Domain tabs (first part) | 6. Directory sync (AD / LDAP): Domain > Directory Service | 7. Domains (Management) | 8. Executable account (run a program by e-mail) | 9. Groups | 10. Mailing lists | 11. List server (mail commands for list subscriptions) | 12. Notification account (e-mail to SMS/IM/gateway) | 13. Remote account (fetch external POP3/IMAP) | 14. Mass changes (Management) | 15. Static route (legacy-compat account type; prefer content filters or SMTP routing) | 16. Resources (rooms, equipment, cars) | 17. User accounts | 18. Policies (Domains & Accounts > Policies) | 19. RegEx (used in content filters) | Which switch turns on which limit (official diagram, docs only)

Menu: Administration Console > **Domains & Accounts**: Management, Global Settings, Policies, Guest Accounts (plus Limits, Simple RegEx chapters). Defaults: only where a line says so; otherwise the pages state none.
`.../D&A/` in sources = https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Domains & Accounts/
[src: .../D&A/Domains & Accounts.htm]

## 1. Global Settings
Options here affect all accounts/domains and gate which domain/account options are available. [src: .../D&A/Global Settings/Global Settings.htm]

### 1.1 Global Settings > Domains
| Option | Meaning |
|---|---|
| Use domain disk quota | Check quota on message receipt; data in `diskquot.dat` (Config dir, "Disk Quota" button) or Domain > Limits |
| Use domain limits | Enable domain limits |
| Use account limits | Enable domain-level limits for accounts |
| Use domain expiration | Enable expiry dates |
| Override global limits | Non-zero domain limits override global (e.g. max message size; global covers sent and received, domain level only sent unless `C_Mail_SMTP_Other_IncomingMessageLimits`=1) |
| Enable DKIM | Makes domain DKIM tab usable |
| Enable domain literals | Accept `user@[IP]` |
| Use domain hostname for outgoing connections | HELO with domain-level hostname instead of System > Services > SmartDiscover > SMTP |
| Use domain IP address for outgoing connections | Send from the IP set in Domain > Options |
| Warn domain administrator when domain size exceeds quota (%) | 0 = off |
| Warn users when account size exceeds (%) | 0 = off (second message when threshold reached) |
| User quota warning message repeat period (hours) | Minimum gap; 0 = never repeat; checked on new mail or midnight |
| Use soft disk quota | Over quota still receives, sending fails `501 5.7.1 <user>... Soft quota applied` |
| Disk Quota | `diskquot.dat`: lines `domain=limit` (KB per page example), `*=10000` default, **`*` line last**; e.g. `usa.net=5000` (5 MB), `*=10000` (10 MB) |
| Default Admin Rights | Default domain-admin rights; changes do **not** update existing admins (edit/replace each `domain.dat` under `IceWarp/mail`, or set rights and delete all `domain.dat` so they inherit). Template `domain.dat` is written in `IceWarp/config` |
| Admin Rights dialog extras | "Disable mailbox view" (admins can't read users' mail), "Spam queue" (admins manage quarantines); "Advance" edits `domain.dat` |
[src: .../D&A/Global Settings/Domains.htm]

### 1.2 Global Settings > Advanced (LDAP user sync and console display)
| Option | Meaning |
|---|---|
| LDAP User Synchronization Active | Sync IceWarp users **to** an LDAP server (IceWarp's own LDAP service or e.g. OpenLDAP) |
| "B" | bypass |
| LDAP Host | `host` or `host:port` (default 389) |
| Base DN | default `dc=root`; `%domain_dc%` builds `dc=my,dc=example,dc=com` per domain; `%domain_dc%, dc=mailserver` nests under a container |
| User DN / Password | bind credentials |
| Synchronize All Users To LDAP Now | immediate full sync |
| Max number of accounts in a domain to display | console paging; big values slow |
| Database account display start position | 0 = from start; e.g. max 1000, position 1001 shows 1001-2000 |
| Domain list display mode | Domain / Domain + Description / Description + Domain (description modes can cause load with database account storage) |
| Account list display mode | Email / Alias / Name |
[src: .../D&A/Global Settings/Advanced.htm]

### 1.3 Domain Clusters (Global Settings)
One master + slave domains (all existing, **standard** type); Add/Edit/Delete; Main domain, Slave Domains (`;`). Behaviour:
- Aliases unique across the cluster; users log in/appear as `alias@master` (page: only alias + master domain authenticates, `alias@slave` is not authenticated. another bullet on the same page shows a WebClient login as `alias@slave`; not testable here, so tell users to log in as `alias@master`, which both bullets allow). WebClient uses the master address as sender.
- Unknown alias in master is looked up in slaves, else master settings; unknown alias at a slave domain: no search of other slaves, slave settings.
- Rules: true domain's rules; DKIM: **master** domain's; IP binding: real domain; domain admin rights: own real domain only (master admin cannot administer slaves).
- Domain-type change is disabled for cluster members.
[src: .../D&A/Global Settings/Domain Clusters.htm]

### 1.4 Templates
- Global Settings > Templates tab, or Domain > Templates tab (domain tab lacks the "Domain" type). Same name can exist globally and per domain (different templates); domain default overrides global one of same name.
- Dialog: Name, Type (account type), Default flag (auto-applied to new accounts of that type; only one default per type). Delete supports multi-select.
- Default templates also apply to accounts created via WebAdmin, API, Active Directory; API can name a template.
- **Not settable by template**: permissions, SMS, FTP settings, auto-responder content.
- Example: global default "mailbox" 20 MB, domain default "mailbox" 1 GB for one domain.
[src: .../Templates/Templates.htm, Creating Template.htm, Applying Templates to new accounts.htm, Template Scenario.htm (under .../D&A/Global Settings/)]

### 1.5 Welcome Message
`Use welcome messages for new accounts`. Grid per domain (Add/Edit; stored in a messages `.dat`, also reachable from Domain > Options): Enabled, Domain (`*` = default), Message = custom file or Language (IceWarp predefined). Custom path: `.html` (images in the same dir) or `.eml` (legacy compatibility). Empty grid = predefined template in server language.
[src: .../D&A/Global Settings/Welcome message.htm]

## 2. Guest Accounts
TeamChat guest users/groups (not WebClient users), join channels by invitation only. Tabs User and Card (card shows in GAL). Groups managed like domain groups.
[src: .../D&A/Guest Accounts/Guest Accounts.htm]

## 3. Limits
Levels: global (Global Settings > Domains; Mail > General > Delivery max size), domain (Management > domain > Limits), user (Management > domain > Users > user > Limits). The dependency diagram (checkbox "Use domain limits" enables further items) is an image not captured here. [src: .../D&A/Limits/Limits Explanation.htm]

**Max message size precedence**:
- Override global limits OFF: global limit applies to everyone.
- ON: first non-zero of user → domain → global. All zero = unlimited.
- Example (global 10 MB, override+domain+account limits on): user limit 50 MB in a 20 MB domain can send 40 MB; other users of that domain cannot; in a domain with 0/0, 40 MB hits the global 10 MB.
[src: .../D&A/Limits/Max Message Size.htm]

**Which limit is applied** (domain + user limits on): user limit always checked; "domain user limit" only when the user value is 0; **domain total limit always** (sum over all users, can reject even when the user is within limits). E.g. domain/day 500 MB, domain-user 20 MB: user with 100 MB may send 99 MB unless the 500 MB total is exceeded; user with 0 is capped at 20 MB.
[src: .../D&A/Limits/Which Limits are Applied.htm]

## 4. Catalog account ("FTP via email")
Domain account type; users send commands to fetch server files. Catalog tab: Alias, Description, Password (needed in every command), Command in Subject (default on; off = read body, allows several commands), Catalogs... (items: Name, Password (GET), Folder (full path), Allow subdirectories, Folder ZIP file + ZIP file name, Item, Filename).
Options tab: Get `GET [acct_pw] Catalog Item [cat_pw]`; Dir `DIR [acct_pw] Catalog` (no item password needed); SendTo `SENDTO [acct_pw] address` then GET (repeat GET per recipient; account password required for SENDTO); Originator = Blank / Sender / Owner. Several commands in the body need "Command in Subject" off (signatures ignored). Rules tab: standard Rules.
Security: exposes server file paths by email; use passwords.
[src: .../D&A/Management/Catalog/Catalog - Main.htm, Catalog.htm, Options.htm, Rules.htm]

## 5. Domain tabs (first part)
**Aliases** (domain aliases): Add/Edit/Delete; mail to `user@alias` delivered to `user@domain`. Aliases of a Standard domain can't have different rules (create a domain of type "Domain alias" instead). Possible mismatch between verified and delivered address: `c_system_services_smtp_rewrite_backup_recipients` (False = alias not rewritten; True = rewritten to domain name).
[src: .../D&A/Management/Domains/Aliases.htm]

**DKIM** (needs Global Settings > Domains > Enable DKIM): Active, Selector (**only one valid at a time**), Domain (blank = own domain), Private key / Generate private key, Selector Data / Retrieve selector data. Publish DNS TXT `{Selector}._domainkey.{domain}` with the selector data.
[src: .../D&A/Management/Domains/DKIM/DKIM.htm]

**Devices** (ActiveSync): Domain Policies; "New devices in this domain" = Use server rules (domain rules else GroupWare > ActiveSync > ActiveSync > Rules) / Allow / Block / Quarantine; filters; Manage/Allow/Block/Delete device (Delete does not stop re-sync; use Block); Rule for similar devices (ABQ).
[src: .../D&A/Management/Domains/Devices.htm]

## 6. Directory sync (AD / LDAP): Domain > Directory Service
One-way: directory > IceWarp (local edits of synced data are reverted; only the password can be written back). Every **5 minutes** by default: API `c_accounts_global_activedirectorysyncinterval`. "Synchronize users and groups with directory service" checkbox is offered only with Cisco Integration enabled and an external sync library in `{install_path}/externalsync` (as the page states). Local-only users in the domain are unaffected. User template applied to new synced accounts since 11.3.0.

### Settings
| Field | Notes |
|---|---|
| Server lookup type | Use hostname / DNS SRV / DNS SRV + SSL |
| Hostname | `ldaps://host[:port]` forces TLS (e.g. `ldaps://ad.example.com:636`, `ldaps://192.0.2.10`). With windows.dll + AD SSL use FQDN equal to cert CN. STARTTLS **not supported** (per page, up to 11.4.0.0) |
| Backup hostname | Pre-11.5.0: can break login (`u_authmodevalue` max 116 chars) |
| Username / Password | Read-only is enough to sync; password change needs write |
| Synchronize Now / Test connection | Test shows what the server returns (first debugging step) |
| DN | Search scope, complete DN, e.g. `cn=Users,dc=example,dc=com` |
| LDAP server type | Active Directory / Generic LDAP |
| Filter (users and groups) | Simple: objectClass name (`User`, `Group`, `inetOrgPerson`); complex: full LDAP filter in parentheses |
| Directory service domain is different / Domain | Extra domains `;`-separated. `ADDomain` (AD domain differs, mail matches); `ADDomain;mail-domain` (mail domain differs; also applied to otherMailbox, proxyAddresses); `;sub.example.com` (only mail domain differs); `*` = accept any mail domain and map to the IceWarp domain (11.4.0+ also rewrites groupware addresses) |
| AD login source | userprincipalname (user@domain) / samaccountname / DN; fills `u_authmodevalue` |
| Local username source, Basic | Primary alias of AD account (mail) / Login of AD account / CN |
| Local username source, Custom AD property | LDIF attribute; overrides Basic; = `USERNAMEFROMSPECIALFIELD` in syncad.dat |
| Add AD login to local alias | adds login to aliases |
| Kerberos/GSSAPI/SSO: Enabled, Service name `{vhost}@{AD_DOMAIN}`, Remote account matching (username / alias / AD connection string), keytabs | Keytabs in `config/_keytabs/` named `{principal}#{server}@{AD_DOMAIN}` (SMTP, IMAP, POP, XMPP, HTTP; made with ktpass). Separate vhost per IceWarp domain when AD domains differ |

Synced users get `u_authmode` = LDAP/AD automatically (authenticate against directory; change in user > Options).
[src: .../D&A/Management/Domains/Directory Service/Directory Service.htm, .../Sync Users with LDAP AD/Basic Scenario.htm, AD Domain is Different .htm, Email domain is Different.htm]

### syncad.dat (config/)
| Tag | Effect |
|---|---|
| `USERNAMEFROMADUSERNAME`=1 | full name from givenname+sn (both non-empty and vCard sync off) |
| `ALLDATADELETION` | 1 = delete mail/data when sync removes an account; **keep 0** (default shown 0): storage then needs manual purge |
| `VCARDMAP` | LDIF-to-groupware mapping. Before 11.3.0 lines must end CRLF, else users may be **deleted** |
| `GROUPSUPPORTREMOTEMEMBERS`=1 | groups may contain members whose mail domain doesn't match |
| `guidsource` | alternative unique-ID attribute (default objectGUID / entryUUID) |
| `WHENCHANGEDSOURCE` | change-detection attribute (default whenChanged / modifyTimestamp) |
| `CREATEGROUPSFOROUS`=1 | create groups per OU (for Hierarchical Address Book); aliases `ou=<name>_<id>` |
| `GROUPSFOROUSROOT` | only OUs under this one, e.g. `OU=Webmail,OU=Devel` (empty = all) |
| `GROUPSFOROUSROOTNAME` | name of root group (default root: Contacts) |

### Safety and behaviour
- **Set `c_system_adsyncmaxdeletethreshold` = 1** before upgrades or filter changes: if a sync would remove more than one account, none is removed.
- Changing/removing the filter, unchecking "Synchronize users/groups" (before 11.2.0), or "Users/Group from AD will not exist locally" (11.2.0+) can delete all accounts. Accounts no longer returned are deleted (mail kept unless ALLDATADELETION=1).
- User > **Options** tab checkbox **Exclude from Directory Service Synchronization** protects an account from sync deletion.
- Without objectGUID/entryUUID the e-mail is the identity: address change = delete + create; full data resync every cycle (groupware performance). Without whenChanged/modifyTimestamp: every account's vCard re-synced each time. Disable vCard sync: `tool set system c_system_adsyncdisablevcardsync 1` (scriptable to re-enable daily). RESOLVED on 14.3.0.16: the property text reads "If set, AD sync will not fill in user's Card", so 1 = no vCard sync. The Personal Data page says set `C_System_ADSyncDisableVCardSync` to **0** to sync only basic properties; that is wrong here. Use 1.
- Server-side edits of personal data stop further sync for that data; delete the user's line in `config/adsyncrec.dat` (GUID, timestamps; e.g. `user@example.com;<guid>;<ts>;<ts>`) to resync.
- Alias sources: `mail`, `otherMailbox`, `proxyAddresses` (plus login source if "Add AD login to local alias"). `SMTP:` values become aliases; other prefixes (e.g. `X509:`) ignored. Objects with empty mail can be accepted: filter `mail=*@*`. Removing a source removes the alias; manual aliases stay.
- Name/card of an existing local user is overwritten by an AD user with the same e-mail.
- Full name (U_Name): given+sur if DisplayNameFromADGivenName; else FN (`displayName`/`fn`, later one in LDIF wins); else `name`; else given/sn combination. Comma in givenName is truncated (default map, when N has < 4 semicolons).
- Disabled AD accounts are **not** disabled in IceWarp; filter them: `(&(objectCategory=person)(!userAccountControl:1.2.840.113556.1.4.803:=2))` (some Linux libs reject the matching rule).
- Multi-domain filters: `(&(objectClass=inetOrgPerson)(mail=*@example.com))`. The page's two-domain example ANDs the two mail clauses `(&(objectClass=Person)((mail=*@example.com)(mail=*@example.net)))`. That is not a valid LDAP filter (RFC 4515: every list needs its own operator, and one address cannot be in both domains). Correct: `(&(objectClass=Person)(|(mail=*@example.com)(mail=*@example.net)))`. A wrong filter can delete accounts: set `c_system_adsyncmaxdeletethreshold` to 1 first.
- Same object into several IceWarp domains: configure each domain.
- Paged sync 500 per page (fixed; needs windows.dll on Windows; not on RHEL5/CentOS5). Tested with 22,000 accounts.
- Passwords: IceWarp caches the plain password after first successful LDAP login (permanent; authentication still goes to LDAP). Hashed auth (CRAM-MD5 etc.; VoIP) fails until a plain login. Block export: `c_accounts_policies_pass_denyexport (NOT in 14.3.0.16)` = true.
- Password change from WebClient (avatar > Options > Accounts > Change Password): AD since 10.3.0, generic LDAP since 11.2.0; `userPassword` plain; AD requires `ldaps://` (636, or 3269).

### TLS and library
- Linux uses OpenLDAP (since 11.3 `C_Accounts_Global_LDAP_UseWindowsDLL` has no effect: Windows always uses Windows LDAP, Linux OpenLDAP). Legacy 32-bit Windows openldap.dll: 500 limit, broken charsets; `c_accounts_global_ldap_usewindowsdll`=true, restart Control.
- OpenLDAP client: add `TLS_REQCERT never` to `IceWarp/ldap/ldap.conf` (accepts untrusted certs: MITM risk), make it found via env `LDAPCONF` (or process working dir), restart all modules and reload console.
- Windows library: import AD/CA cert into **Computer** account Trusted Root store; cert CN must equal the configured Hostname.

### Troubleshooting
- Test connection; check DN, mail attribute domain vs IceWarp domain / Domain mapping. F5 in console after sync to see new users. Windows: `ldp.exe` or Wireshark.
- Reset: stop Control, move `adsyncrec.dat`, clear Directory Service tab, start Control.

### Embedded OpenLDAP server upgrade to 11.3+ (upgraded servers keep 2.2.29; new install has 2.4.38; LDAP server log goes to IceWarp log dir, unrotated)
Stop services; in `ldap` dir `slapcat.exe -l backup.ldif -f slapd.conf`; save ldif and modified `slapd.conf`; delete `ldap` subdir; rerun installer; restore ldif, merge slapd.conf, delete `ldap\` data dir; `slapadd.exe -l backup.ldif -f slapd.conf`; start LDAP. (Windows commands.)
[src: .../Directory Service/Sync Users with LDAP AD/ Sync Users with LDAP AD.htm, Best Practices.htm, Secure Connection.htm, Troubleshooting.htm, Personal Data Synchronization.htm, More Complex Scenarios.htm, Changin Password in WebClient.htm]

### vCard Map (`<VCARDMAP>` in config/syncad.dat, one per domain)
Lines `VersitItem:LDIFAttribute`, **CRLF line ends** (else users can be deleted). `${attr}` (case-insensitive); `${!attr}` skips the whole line if missing; `${a,b}` = one line per existing alternative; `${a|b}` = first existing only; `${manager[cn]}` extracts a DN part; `$$` = literal `$`; several alternative lists expand to all combinations. Parse error: logged in error log, defaults apply. Reset: delete the `<VCARDMAP>` element and save the domain again.
Examples: `URL:${!wwwhomepage}`, `FN:${!displayName|fn}`, `ADR;TYPE=WORK:;;${streetAddress,street};${location,l}`.
[src: .../Directory Service/Sync Users with LDAP AD/vCard Map Feature.htm]

## 7. Domains (Management)
Create: Accounts > Create new > Domain, right-click, or CTRL+D (templates selectable). One **primary domain** (Accounts > Set as primary domain): its admin is the server admin and gets system mail; users may be addressed without domain there, so avoid same usernames in different domains. Secondary domains need A + MX records. Missing domain = mail relayed outward. "Domain information" (bottom) opens the Information tab. Tip for migrations: a dummy primary domain collects "unknown user" errors.
[src: .../D&A/Management/Domains/Domains.htm]

### Domain tab
Name (rename keeps data only if **all services** incl. GroupWare and Antispam run; full-email Username values are not renamed. SQL fix after backup: `SELECT * FROM users WHERE u_mailbox LIKE '%example.com'`; `UPDATE Users SET U_MailBox = replace(U_MailBox,'@example.com','') WHERE U_Domain LIKE '%example.com';`), Default alias (admin aliases, `;` no spaces, no account needed), E-mail (postmaster recipient(s), may be remote; primary domain must have one; Epos: primary-domain admin = full admin, others domain admin), Enable 2-factor authentication (domain), 2-factor via SMS gateway (WebAdmin/WebClient login), Max allowed Cloud plan (cloud only).
[src: .../D&A/Management/Domains/Domain.htm]

### Information tab
DNS records and service ports summary (green ok, red missing). A remote console uses its own DNS and IP. Account count = user accounts only.
[src: .../D&A/Management/Domains/Information.htm]

### Limits tab (0 = unlimited in most fields; enable via Global Settings > Domains)
Domain: Domain admin account limit (user accounts a domain admin may add); Disk quota (over quota: **4xx temporary**, permanent with `c_mail_smtp_other_fullmailboxpermanenterror`; before 11.2 max 4095 GB); Send out data/day; Send out messages/day; Notify admin / Notify domain admins; Disable login to this domain. Domain totals are checked regardless of user limits.
Users: Account size; Max message size (incoming check for recipients: `C_Mail_SMTP_Other_IncomingMessageLimits`=1 rejects the whole message with 5xx; add 1/3 for Base64); Send out data/day and messages/day (each recipient counts; local mail excluded; anti-abuse, "hundreds"); Notify on send-out / account size. User-level non-zero values override domain user limits.
Groups: Account size, Max file size.
Expiration: Expires on (yyyy/mm/dd) (login disabled only), Notify before (days; falls back to primary-domain admin), **Delete domain when expired** (midnight; all data lost).
[src: .../D&A/Management/Domains/Limits.htm]

### Options tab: Type
| Type | Behaviour | Value field |
|---|---|---|
| Standard (default) | local mailboxes | disabled |
| Domain alias | forwards all mail to a **local** domain; don't create accounts (they are not forwarded) | target domain |
| Backup domain | accept and forward immediately, queue if target down (MX backup, gateway, phased migration: users created here are kept locally, others forwarded). No accounts needed for gateway; only quarantine for spam | host/IP (several `;`, tried in order; blank = MX) |
| Distributed domain | same domain on several servers; locates user by VRFY/RCPT; not found = 5xx; unreachable server = 4xx | IPs of the other servers, or blank if MX set up |
| ETRN/ATRN queue | holds mail for collection; one account with "ETRN/ATRN account" (User > Options); password needed in ATRN if set | collector IP if static, else blank |

Value syntax `host[:port];host[:port]`; patterns `[name]` (System > Advanced > Patterns); relay-style auth allowed; prefer host names. After a long outage of the first IP, the page warns IceWarp may not send to it again.
Verification (backup/distributed): Default = distributed uses VRFY (or RCPT, e.g. old Exchange), backup no verification; "Use Minger with password". Cache: `c_accounts_global_distributed_accounts_cache_enabled`, `..._cache_max` (0 = no limit), `..._cacheexpire` (s, default 3600). Antispam not applied to external recipients of distributed domains unless `C_AS_BypassDistributedDomain`=0. Alias rewrite: `c_system_services_smtp_rewrite_backup_recipients`. Bounce-back for failed recipients (WebClient Administrator Options > Mail > General) is a workaround.

### Options tab: Options
IP Address (bind; also used for authentication: wrong IP = nobody can log in; to **bind logins to the domain IP** set `C_Accounts_Policies_Login_DisableDomainIPLogin`=0 (affects username-only logins; ignored when logging in with the full address); outgoing bind needs "Use domain IP address for outgoing connections"); Hostname (HELO for this domain, needs "Use domain hostname..."; affects greylisting/SPF/IP checks); Folder (domain dir under System > Storage > Directories > Mail path; non-standard mailbox paths must be listed in `config/externaldirs.dat`); Header/Footer (needs global Active); **Refresh Directory Cache** (needed after copying files into mailboxes outside the console file manager).

### Unknown accounts
Action: **Reject mail** (recommended) / Forward to catch-all (E-mail, `;`; tick "Add X-Envelope-To" on the catch-all user) / Delete (sender not told). Send information to administrator (only with Reject/Delete).

### Antispam override
Override global thresholds: Quarantine score (needs Quarantine enabled), Spam score, Refuse score (details: Antispam > Reference > Action).
[src: .../D&A/Management/Domains/Options.htm]

### Policies, Rules, Templates tabs
Policies: enable/disable services for the domain (multi-select users for bulk edit); SMS and FTP account settings; "Instant Messaging shared roster (Populate with all domain users)" (**default on**; `config/<domain>/roster.dat`; group lines `[group_name]`, users without brackets); IM Roster editor; Outlook Sync policies (Force / Set as default). Activation Keys for Outlook Sync/Desktop Client must be ticked on both domain and user Policies. ActiveSync policy levels: global (GroupWare > ActiveSync > Devices), domain (Devices tab), user.
Domain templates apply only to new accounts in that domain.
[src: .../D&A/Management/Domains/Policies.htm, Rules.htm, Templates.htm; .../Management/Executable/Exectutable - Rules.htm]

## 8. Executable account (run a program by e-mail)
Fields: Alias, Description, Application (full path or URL; DOS/Win32/DLL, non-interactive), Type (Executable, StdCall, Cdecl, URL), Parameters (server variables `%%From%%`, `%%To%%`, `%%Subject%%`, `%%MessageFile%%`; list in `<InstallDirectory>/examples/variables.dat.html`), Password (must be in the Subject, stripped; wrong/missing = silently not run), Forward to. **Security: remote command execution surface; always password + restrictive rules.** Rules tab = standard.
[src: .../D&A/Management/Executable/Executable -Main.htm, Executable.htm]

## 9. Groups
Email to a group goes to all members (members may be users, mailing lists, groups); can hold shared calendar/contacts/mail and access to shared folders.
Group tab: Alias (`;` multiple; max 255 chars; `support; [pattern]` for more), Description (GAL display, else alias), Name (GAL); **Public folder**: Create a public folder, Folder Name (`Customers\Customer1` nests), Deliver mail to shared folder (members get nothing), Create TeamChat, Permissions (per member; account or individual folders).
GAL: Populate GAL with all members; Allow GAL export for distributed domain (remote GAL); Organize GAL into hierarchical address book; Add group as Distribution List (expandable) or Simple Email; Populate GAL from external source (AD/LDAP group without creating users).
External contacts: group with public folder + Populate GAL; grant Write on Contacts (GAL) to one member, import CSV via WebClient > Options > Import/Export; others need Read.
Event/task reminders: right-click group > API Console > set `gw.dailyagenda`, `gw.reminders` true.
Members tab: Add (Select Item; whole domain via Select Domain; list limited to 4000 users, else drag and drop or add via user > Groups), Delete, Text File (edit member file; Comment = syntax). `g_deliverexternally`=true makes member rules/whitelists apply to mail sent via the group. Exclude a user from GAL: `U_ExcludeFromGAL`.
[src: .../D&A/Management/Groups/Groups.htm, Group.htm, Members.htm]

### Group Message tab (mailing list Message tab is the same, plus "Set recipient To: header")
From: / Reply-To: header = No Change / Set to sender / Set to Value. "Add to Subject" prefix (not duplicated; creates Subject). Edit headers (server variables; long sets via `%%include <full path>%%`). Originator (SMTP MAIL FROM) = **Blank (default; some servers reject)** / Sender / Owner (bounces go there). Header/Footer files (full paths; HTML body content only).
[src: .../D&A/Management/Groups/Message.htm]

### Group Options tab
Only members can post; Password protection (password at start of Subject + space; removed for recipients); Max messages/minute (flow control); Do not deliver to members with quota exceeded; Refresh Directory Cache; Account size; Max file size; Settings... (template applied to all current members, e.g. switch POP3 to IMAP; re-apply for members added later); Apply Settings (for groups created afterwards). Rules tab = standard.
[src: .../D&A/Management/Groups/Options.htm, Rules.htm]

## 10. Mailing lists
Members: text file, ODBC database, or server accounts; may contain lists (avoid self-inclusion). Per-member variables.
**Mailing List tab:** Alias, Description, Owner (`;`), Source: Members from Text file (one address per line) / from ODBC (no Join/Leave/Vacation commands) / All current Domain Users / All System Users / All System Domain Administrators / All System Administrators; List file; SQL statements (or a file path holding them): first column email, second rights or blank, rest variables; for "Remove failed addresses" add a second statement after a line with `;`: `DELETE FROM t WHERE email='%s'`; Test SQL query; ODBC settings.
**Members tab:** Add/Edit/Delete/Text file (UTF-8 to import; Comment = syntax). Member: `"Name"<a@example.com>`; Access: Default / Receive / Post / Digest combinations (list rights override the group's own definition for a group member); Parameters `{{name}}`. SMS member: `<sms:<number>?user=<u>&pass=<p>>` (user/pass only if SMS server auth). `m_deliverexternally`=true makes members' rules/whitelists apply.
[src: .../D&A/Management/Mailing List/Mailing List (Main).htm, Mailing List.htm, Members.htm]
**Options tab:**
| Option | Meaning |
|---|---|
| Send to sender | poster gets a copy |
| Forward copy to owner | owner not a member still gets copies |
| Digest mailing list | enables digest subscription; sent at midnight |
| Relay local messages | local members via outgoing queue so AV/AS/rules run |
| Process mailing list variables | needed for `{{var}}`; variables list `<install_dir>/examples/variables.dat.html` |
| Personalized mailing list variable fields | per-member values |
| Update Date: header | stamp send time |
| Remove failed email addresses | permanent delivery error removes member (before the next delivery). **Does not work with "Deliver messages via relay server when direct delivery fails"**. DB lists need the DELETE SQL |
| Do not deliver to members with quota exceeded | |
| Max # messages/minute | flow control |
| Notify owner Join/Leave | (with list server) |
| Join & Leave files / Join message / Leave message | |
Soft-failure counter (DB lists): select `WHERE error<3`, raise `UPDATE mlist SET error=error+1 WHERE email='%s'`, clean up with a scheduled script.
[src: .../Mailing List/Options.htm]
**Security tab:** Only members can post (member also needs Post right; sender can be forged: use "Reject if originator's domain is local and not authorized" and "Reject if SMTP AUTH different from sender"); Password protection: Not protected / **Server Moderated** (unpassworded mail held, copy to owner, owner replies to release) / **Client Moderated** (returned to sender to resend with password); password at start of Subject or `X-Approved` header; Password; Allow subscribers (file of allowed addresses, one per line); Default rights (Receive/Post/Digest); Max message size; Max members count; **Deny EXPN** (answers "No such Mailing List").
Antispam/quarantine per list: up to 10.4.x only global (`c_as_mailinglist_antispam_disable`, `c_as_mailinglist_quarantine_disable`); 11.x per list API `m_as` (antispam), `m_cr` (quarantine).
[src: .../Mailing List/Security.htm, Message.htm, Rules.htm]

## 11. List server (mail commands for list subscriptions)
**List server tab:** Alias, Description, Owner(s), Source (all domain lists / lists from text file), List file (one address per line), Subscription confirmation (none / user confirmed / owner confirmed), Command in Subject (default on; off = body, multiple commands), Allowed Commands.
**Commands** (case-insensitive; `[ ]` optional): `JOIN|SUBSCRIBE|JOIN-DIGEST|SUBSCRIBE-DIGEST [pw] list, [email], [full name], [rights], [params a=b&c=d]` (rights 0 none,1 read,2 post,3 read+post default,4 digest,5 read+digest,6 post+digest,7 all); `LEAVE|UNSUBSCRIBE[-DIGEST] [pw] list, [mail]`; `LISTS [pw]`; `WHICH [pw] [mail]`; `REVIEW|RECIPIENTS [pw] list`; `HELP [pw]`; `BLACKLIST|BL` / `WHITELIST|WL [pw] email, [sender], ["remove"]`; `VACATION|NOVACATION [pw] list, [mail]`. Join/Leave/Vacation unavailable for database-sourced lists. Example: mail `ls1@example.com` with Subject `LISTS`.
**Lists tab:** Add/Delete/Text File (only when Source = text file). **Options:** Moderated list server (password for every command), Password, List server help `helpfile;confirmationfile`, Originator Blank/Sender/Owner, Suppress command responses. Rules tab = standard.
[src: .../D&A/Management/List Server/List Server - Main.htm, List Server.htm, Lists.htm, Options.htm, Example.htm, Rules.htm]

## 12. Notification account (e-mail to SMS/IM/gateway)
Alias, Description, Notify to (`;`; `sms:{number}`, `xmpp:{jid}`), Max message size (characters), Split to multiple messages (chunk count). Options: Insert into Subject (To, From, Subject, Date/Time, Body); Message dialog (From, Subject, Text or Message file; variables); Forward to (copy of original; audit); Originator Blank (**default**, may be rejected) / Sender / From (account owner). Needs a gateway or IceWarp SMS Server. Content filters can do the same.
[src: .../D&A/Management/Notification/Notification -Main.htm, Notification.htm, Notification Options.htm, Notification Rules.htm]

## 13. Remote account (fetch external POP3/IMAP)
"Forward to" (Remote Account tab) receives messages that can't be distributed.
**Domain POP tab:** Domain POP (catch-all remote mailbox, domain must exist; distribute by headers; set "Add X-Envelope" on the source account), Do not process Received: header (**recommended**), Stop parsing if Received yields a local address, Parse these headers, Real name address matching, If email (limit real-name matching to this address).
**Options tab:** Notify administrator on connect problems; Dedupe collected mail (per session; recommended for Domain POP); Leave messages on server (downloaded IDs in `<install_dir>/config/remote.cfg`; deleting it re-downloads **for all** remote accounts); Delete message if older than N days; Delete messages if more than N (**deletes all** messages); Forward extra copy to; Convert domain names (`what.com=here.com` per line); Email address routing (`a@x=b@y`, `domain=domain`, `domain=address`).
[src: .../D&A/Management/Remote Account/Remote Account - Main.htm, Domain POP.htm, Options.htm]

## 14. Mass changes (Management)
SHIFT/CTRL multi-select (changed setting highlighted yellow); temporary group with whole domains as members + template; `tool.exe`/`tool.sh`; move users between domains by cut/paste (slow for hundreds, no progress). Right-click middle panel = Accounts menu (add, set primary, import/export accounts).
[src: .../D&A/Management/Management.htm]

### Remote Account tab
Active, Name, Server (`host[:port][/folder]`; `/*` = all folders; default INBOX only), Server type POP3 / IMAP4 (**local Forward-to account must be IMAP4**; POP3 can overlap/duplicate: `c_system_pop3_locking`), Username, Password, APOP, TLS/SSL = **Detect (default, recommended; via CAPA)** / Direct / Disable, Forward to (fallback recipient; if a mailbox **path** e.g. `example.com/joe`, remote folder tree is recreated with **no filters/antispam**; original receive time only with IMAP), Schedule (also via template; 5-10 min interval can overlap: `tool modify system C_System_POP3_Locking 1` on an IceWarp source), Connect Now.
Without "Leave messages on server" mail is **deleted from the source** even with IMAP. Reset one user's downloaded index: delete `<install_dir>/config/<domain>/remote.<user>.<string>`.
[src: .../D&A/Management/Remote Account/Remote Account.htm, Rules.htm]

## 15. Static route (legacy-compat account type; prefer content filters or SMTP routing)
Alias, Description, Action + Value: Forward To Address / Forward To Domain (keeps alias) / Forward to Host (name/IP) / Deliver to This Domain (no other filtering) / Delete. "Forward" = use outgoing queue even if domain is local; "Forward to" = extra copy address. Dedupe warning: see mail-service.md (static route + catch-all + dedupe loses mail).
[src: .../D&A/Management/Static Route/Static Route - Main.htm, Static Route.htm, Rules.htm]

## 16. Resources (rooms, equipment, cars)
Alias, Name (globally unique or blank; shown in WebClient), Type Room/Equipment/Car, Temporarily unavailable, Allow conflicts (off = iMIP agent auto-rejects overlaps), Send notification to user (resource manager(s), `;`; grant rights manually), Permissions (default resource users get lookup/read/insert/post, even admins). Users tab: Add organizers (accounts, groups, domains), remove (the "Edit" button removes, per page), Text File. Card tab optional info. Rules tab = Mail Service rules. Details: GroupWare > Scheduling and Resource Management.
[src: .../D&A/Management/Resources/Resources.htm, Resource.htm, Users.htm, Card.htm, Rules.htm]

## 17. User accounts
Address `{user}@{domain}`. Templates apply.
[src: .../D&A/Management/User Accounts/User Accounts.htm]

### User tab
Alias (`;` several, max 255 chars, or `primary; [pattern]`), Phone # (SIP, `;`), **Username** (login name unless Policies use e-mail login; EAS always uses alias@domain; don't use full addresses), Name (From: header), Description, Password (":" button generates per password policy), Cloud plan, Permissions (folder access), Photo (AD `thumbnailPhoto`, JPEG), 2-factor authentication status (authenticator or SMS) with **Reset...** (disabled if not configured). Unblock button appears when login-blocked.
Permissions dialog: Add account/group (or type address; "Everyone"), Copy, Delete, presets None/Read/Write/Owner/All/Full/Custom, Inherit (root folder: no access; editing inherited rights breaks inheritance), Apply; "Auto subscribe" needed when sharing from the console (no confirmation mail is sent).
Rights. GroupWare: Items Read/Write/Modify/Delete; Folder Read/Write/Delete; Admin Administer. IMAP: Items Read/Insert/Write/Delete/Post/Keep Seen/Expunge; Folder Lookup/Create/Delete; Administer. TeamChat: Items Read/Write/Modify/Delete/Edit docs; Folder Read/Write/Rename/Delete; Admin Invite/Kick/Administer.
[src: .../User Accounts/User.htm]

### Card tab
Optional personal data, shown in GAL; up to three e-mail addresses, home/work addresses. Imported from LDAP/AD when synced; `C_System_ADSyncDisableVCardSync`: 0 = all data, 1 = only username and password (this page agrees: 1 disables).
[src: .../User Accounts/Card.htm]

### Mail tab
Patterns allowed in the first three.
| Option | Meaning |
|---|---|
| Forward to | copy to address(es) `;`, original also delivered locally; Sender becomes noreply; `sms:` / `xmpp:`; no header/footer added |
| Do not forward spam | |
| Copy incoming mail | address or directory; content filters apply if API `mailinusecf`=true; not logged |
| Copy outgoing mail | address or directory |
| Delete mail older than (Days) | Inbox only |
Responder Mode: Do Not Respond / Respond Always (loop risk) / Respond Once / Respond after a period (days; **max 63**); Respond only if between dates; only if To: contains own address; Message...; No Responder For... (addresses/domains per line). Backscatter: to avoid being blacklisted disable challenge/response and auto-replies, set bounces to Local senders only.
[src: .../User Accounts/Mail.htm]

### Options tab
Account: Alternate email (password recovery); Permissions Standard / Domain Administrator (Rights: account types, Spam queue) / **Administrator** (full); Authentication: **Standard (default)** (CRAM-MD5, MD5, DIGEST-MD5, PLAIN, LOGIN) / NT Domain (`Controller;user`, needs SE_TCB_NAME, windows) / LDAP-AD (`server;user@domain`, several with `|`) / **Any Password** (dangerous); Expire Password Now (needs Password Expiration Active).
Mailbox: Type POP3 (**no ActiveSync/Outlook Sync**) / IMAP / IMAP & POP3. Converting POP: run `pop_to_imap.html` first (else all unread), bulk `tool modify account *@* u_accounttype 1` (POP+IMAP). POP-only read state lives in the PDO DB. Mailbox path (default System > Storage > Directories or Domain > Options > Folder; network must be UNC, no drive letters), Remote Address (`;`; mail not stored), NULL (delete mail; forwards/responder still work), Refresh Directory Cache.
Antispam: Spam reports Disabled/Default/New Items/All Items; Spam folder Default/Do not use/Use; Spam administrator + extra Mailboxes (managed accounts need AS and spam folder).
Other: ETRN/ATRN account; Add X-Envelope-To (catch-all; reveals Bcc); User can send mail to local domains only (not with WebClient bounce-back-for-failed-recipients); **Exclude from Directory Service Synchronization**.
[src: .../User Accounts/Options.htm]

### Limits tab (user)
Account size (mail + groupware; checkbox on with 0 = unlimited and overrides domain-user; unchecked = inherit), Effective account size (license cap, not for on-prem/SaaS), Account size used (also Status > Volume), Max message size (`C_Mail_SMTP_Other_IncomingMessageLimits`=1 to check incoming; ~30% Base64 overhead), Send out data/day (local excluded; per recipient; min 1024 kB, rounded down to MB), Send out messages/day (per external recipient, = "Sent Out" statistics).
Expiration: State Enabled / Disabled (Login: receives) / Disabled (Login, Receive) / Disabled (Spam Trap: sender IP blocked by Intrusion Prevention); Expires if inactive (days); Expires on (yyyy/mm/dd); Notify before; **Delete account when expired**; Notification file.
[src: .../User Accounts/Limits.htm]

### Policies tab
Enable services per user (only those granted to the domain; also counted by licensing). POP3 accounts can't tick Desktop Client activation key. SyncML push, SMS account (Gateway, Expire, Monthly limit 0 = none; per user even if set on domain; counters this/previous month, Last sent), FTP (home dir blank or `&&homedir&&` = mail folder, `&&sitedir&&` = whole site with read/write/delete, or a path), Activation keys (ticked on domain + user = auto generate; unticking doesn't unregister), Outlook Sync policies.
[src: .../User Accounts/Policies.htm]

### Groups, Devices, VoIP, Rules tabs
Groups: Groups/Mailing Lists radio, Add/Edit/Delete; `U_ExcludeFromGAL`. Devices: user-level ActiveSync policy (global < domain < user levels). VoIP: No forwarding / Forward calls to (`;`, rung in order; external needs gateway) / Forward after (sec). Rules: incoming only.
[src: .../User Accounts/Groups.htm, Devices.htm, VoIP.htm, Rules.htm]

## 18. Policies (Domains & Accounts > Policies)
A wrong setting locks users out (e.g. switching to e-mail-address login).
[src: .../D&A/Policies/Policies.htm]

### Login Policy (applies to all protocols: SMTP, POP3, IMAP, HTTP...)
| Option | Meaning |
|---|---|
| Block user login after N failed attempts | screenshot example 5 |
| Block user login for (Min) | screenshot example 10 |
| Login policy mode | "Do not block but delay" (20 s) / "Block account" (correct password after the block unblocks; the **next** correct one logs in) / "Block account (strict)" (correct password does not unblock). Block creates `login.dat` in the mail folder; **Unblock** on User tab deletes it. Logged in Authentication log (enable in System > Logging) |
| Require administrator authentication to access system settings | console asks admin login; recover: `tool.exe`/`./tool.sh modify system c_gui_requireauth 0` |
| Users login with usernames / email addresses | usernames option also accepts e-mail; e-mail-only is faster with many accounts and allows same user names across domains |
| Convert % and / to @ | `user%example.com` |
| Use account login IP restrictions + Login Restriction... | per-account allowed IPs, all services; syntax in dialog comments |
[src: .../D&A/Policies/Login Policy.htm]

### Password Policy
Active; Password can not contain Username/Alias; Enable password encryption (new/modified accounts only; force via expiration or `tool modify account *@* U_SMTP 1`); Minimal length, numeric, non-alphanumeric, alpha, uppercase counts (0 = none required; the page's "alpha" row wrongly says "non alpha"); Expiration: Active, Password expires after (Days; 0 = never, but feature stays on for Expire Password Now), Notify before (Days), Disable access to all services when expired, Custom Notification Message File.
[src: .../D&A/Policies/Password Policy.htm]

### Two-factor authentication
Enable per domain (Domain tab: "Enable 2-factor authentication", optional "via SMS gateway" for WebAdmin/WebClient); per user status and Reset on User tab. No further settings in these pages. [src: .../Management/Domains/Domain.htm, .../User Accounts/User.htm]

## 19. RegEx (used in content filters)
`^ $` anchors; `* + ?`; `{n} {n,} {n,m}` (first number required); `( )`, `|`, `.`; `[ab] [a-d] [^...]`; escape `^.[$()|*+?{\` with `\` (inside `[ ]` literal; `]` first, `-` first/last).
[src: .../D&A/Simple RegEx Tutorial.htm]

## Which switch turns on which limit (official diagram, docs only)
Limits typed on a domain do nothing until the matching switch in Domains & Accounts > Global Settings > Domains > Limits is on:
| Global switch | Activates on the domain Limits tab |
|---|---|
| Use domain disk quota | Disk quota |
| Use domain limits | Send out data limit per day, Send out messages limit, Notify admin when reached |
| Use account limits | the Users block: account size, max message size, send out data and message limits, notify admin |
| Use domain expiration | Expires on, and through it Notify before expiration and Delete domain when expired |
| Override global limits | lets domain and user values win over Mail > General > Delivery > Max message size |
Max message size exists in three places: Mail > General > Delivery (server), domain > Limits (users), user > Limits.
[src: images on https://docs.icewarp.com/Content/IceWarp-Server/Administration-Nodes/Domains & Accounts/Limits/Limits Explanation.htm]
