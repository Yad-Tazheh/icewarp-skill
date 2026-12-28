# F - Migration to IceWarp (Kerio, Exchange, Microsoft 365)

Base URL for sources: https://docs.icewarp.com/Content/ (paths below are relative).

## Common facts (all three migrators)
- Delta/incremental runs are supported; users keep working on the source during migration.
- Migrators create new passwords on the target (Exchange, M365): reset passwords afterwards. Not documented: what happens to passwords with Kerio; plan a reset there too.
- Cut-over order: migrate -> reset passwords -> compare data -> run again -> switch DNS -> final sync. [src: Exchange_Migrator/New_Post-Migration.htm; M365_Migrator/Post-migration.htm]

## Kerio Connect -> IceWarp (tool: KerioMigrator.exe)
- Get the tool from IceWarp support. Windows only, portable exe, **Run as administrator**; target IceWarp may be Windows or Linux, internal or external. [src: Kerio_Migrator/Introduction - Kerio Migrator - On premise.htm; Important information.htm]
- State file `kerio-journal.mig` (created on first run) holds whole configuration, access data and the record of migrated items. Deleting it or not putting it back = new blank migration that overwrites the target / duplicates data. Back up it plus `logs\` (in the migration folder, e.g. `C:\Migration`); put it back into the tool folder for incremental runs (may use changed scope/timeline). For a different user set, move old logs away and start a new instance. Summary = stats text file in Logs. [src: Kerio_Migrator/Important information.htm; Summary.htm]
- First start may show a system configuration alert (libraries need registry update): click **Configure & Restart**. [src: Kerio_Migrator/Initial Info.htm]
- Batch: max 700 users recommended. [src: Kerio_Migrator/Initial Info.htm]

| Screen | Setting | Value |
|---|---|---|
| Source Machine > Kerio Connect | Host | IP/hostname |
| " > Administration | Username / Password | Kerio admin (doc row text says "password" for both); Trust Certificate enabled; **Test Connection** |
| " > IMAP | Port | `443 or 993` (Use TLS enabled with 993). 443 is a web port, not an IMAP port; the registered ones are 143 without and 993 with TLS. Use 993 with TLS, and the page's Test connection button |
| " > IMAP | Master Authentication Password | Kerio Admin > Configuration > Other options > Master verification |
| Target Machine | Server Host | page says "Icewarp cloud address" (server address) |
| " | HTTP port | 443 + Use TLS |
| " | IMAP port | 143 or 993 (TLS with 993) |
| " | Admin account | must be a full administrator with all permissions; **Test** |

Selection: **Load All From Source**, then Add / Add All; repeat per domain (only the domain selected in the Domain list is active). Filter, Remove, Remove all. Migrates: Mailboxes, User Groups, Static Routes, Mails, Contacts, Calendars. Name collisions with existing target elements (also unsupported characters in names): remove the listed elements from the migration. [src: Kerio_Migrator/Selection.htm; Source Machine.htm; Target Machine.htm]

Review options: Migrate from / Migrate to (date range), Migrator Core Count (match the machine's CPU cores), Maximum Item Queue Length (100-200 recommended), Message Size Limit (MiB; larger messages are skipped; max 30 MB recommended). After **Start** no going back or changes; may take days; avoid **Abort**. [src: Kerio_Migrator/Review.htm; Migration.htm]

## Microsoft Exchange -> IceWarp (IceWarp Exchange Migration Tool)
- From IceWarp support. Windows workstation, no install; uses EWS plus Active Directory/LDAP. Target Windows or Linux. Keeps state in `exchange-journal.mig` and `Logs\` in its folder (e.g. `C:\Migration`). [src: Exchange_Migrator/New_Introduction.htm; New_The Migration.htm]
- Supported source versions: 2007 SP1, 2010, 2010 SP1, 2010 SP2, 2013, 2016, 2019. [src: Exchange_Migrator/New_The Migration.htm]
- Duration guide: <=50 users up to 1 day; 50-1000 up to 1 week; >1000 several weeks. Batches of up to 700. Source licence must stay valid. [src: Exchange_Migrator/New_Pre-Migration.htm]

### What is migrated
| Data | IceWarp empty dedicated | multitenant | from tool to Google / M365 / Exchange |
|---|---|---|---|
| Domains, accounts, email, contacts, calendars | yes | depends | yes |
| Passwords, aliases, groups, mailing lists, domain settings, quotas, filtering rules, OOO, signatures | yes | depends | no |
| Files/Documents | yes | depends | Google, M365 depends; Exchange no |

Not documented: the source each column assumes. The table is "All we can migrate" with targets as columns. Public folders are set to Disabled in the documented procedure. Not all Inbox rules may be supported. [src: Exchange_Migrator/New_Introduction.htm; New_The Migration.htm]

### Exchange preparation (PowerShell on Exchange, 2016 examples)
Relaxed throttling for the service account (parameters also relevant: EWSFindCountLimit, RCAMaxConcurrency, PowerShellMaxConcurrency, MessageRateLimit):
```
New-ThrottlingPolicy -Name "BulkAccessPolicy" -EWSMaxConcurrency 50 -EWSMaxBurst 5000 -EWSRechargeRate 100 -EWSCutoffBalance 10000 -EWSMaxSubscriptions 100
Set-Mailbox "ServiceAccountName" -ThrottlingPolicy "BulkAccessPolicy"
Get-Mailbox "ServiceAccountName" | fl ThrottlingPolicy
New-ManagementRoleAssignment -Name "ImpersonationAssignment" -Role "ApplicationImpersonation" -User "impersonation@example.com"
Get-ManagementRoleAssignment -Role "ApplicationImpersonation"
Remove-ManagementRoleAssignment "ImpersonationAssignment"
```
- Service account: `New-Mailbox -Name "ImpersonationService" -UserPrincipalName impersonation@example.com -Password (ConvertTo-SecureString -String '<password>' -AsPlainText -Force) -DisplayName "Impersonation Service Account"`. Restrict scope with `New-ManagementScope` if needed.
- Guidance: 10-20 parallel mailboxes, ~100 items per request, back off 30-60 s when throttled. Unlimited policy (all EWS* values `Unlimited`) only temporarily. Remove it after. [src: Exchange_Migrator/New_Pre-Migration.htm]

### Tool screens
1. Initial Info: if asked to register components (RCP Wrapper COM library) click **Configure & Restart**.
2. Logs: keep default folder; Log Level **High Priority**.
3. Source: Exchange host, version; checkboxes Trust certificate, Use TLS, Use standard path (leave checked). Impersonation account + password, **Impersonate with** (e.g. SMTP address), **Test**. "Copy settings to LDAP" if AD shares config. Directory: AD/LDAP host, username, password, Mail property; leave "Stored server hostname" empty and "Flags" unchanged; **Test LDAP**.
4. Target: Server host, HTTP port, IMAP port, Use TLS, Trust certificate; "Triggering caches population" unchecked; IceWarp admin account + **Test**. Public folders: Disabled.
5. Selection:
   - Users not yet on IceWarp: tick **Initial** (creates account/domain); **Toggle Initial On Visible Users** for all. Existing accounts are not recreated.
   - Users already on IceWarp: Load All From Source (reads AD; hours; only < 200 users) or a `.txt` with one email per line (several domains allowed).
   - With several domains only the first is selected; pick each in Domain list. Leave **Create empty** unchecked. **Save** keeps the page config.
   - Delta runs: users no longer active in AD vanish from the list and are not migrated again.
6. Review: Remote address prefix (hybrid only, skip); Migrate Deleted Items unchecked; Incl. Deleted GroupWare unchecked; Migrate from/to; **Merge migrated and existing accounts** (recommended when no Initial check / merging); Migration scope; Create Again Missing Folders; Migrate failed items once again (also after date range change); Migrate Inbox Rules. Limits: Migrator Core Unit, Message size limit (max 30 MB recommended), Maximum item queue length 100-200. **Start** is irreversible; hours; avoid **Abort**.
[src: Exchange_Migrator/New_The Migration.htm]

After: back up `exchange-journal.mig` + Logs (stats text file in Logs). Lost journal = duplicates on delta. Passwords are regenerated: enable password reset (Administrator Password Reset options), users use "Forgot Your Password". Then DNS switch and final sync. [src: Exchange_Migrator/New_Post-Migration.htm]

## Microsoft 365 -> IceWarp (M365 Migration Tool)
- Download: WebClient > Settings > Migrations > Office 365 Migration Tool (full Administrator only; otherwise ask support). [src: M365_Migrator/Migration.htm]
- Prerequisites: internet access; latest IceWarp; ports per IceWarp recommended network ports ("Dashboard microservice"); WebClient Dashboard working; enough disk; hardware sized. M365 licence must still be active. [src: M365_Migrator/Migration.htm; Pre-migration.htm]
- Migrates the **whole tenant**; no user selection. Creates missing domains/accounts (preferred: create nothing beforehand). Same user on both sides: merged; data already imported into IceWarp (e.g. .pst) may be duplicated. [src: M365_Migrator/Pre-migration.htm]

Entra ID app (entra.microsoft.com): Home > Entra ID > App registrations > New registration (Single tenant) -> copy Directory (tenant) ID, Application (client) ID; Certificates & secrets > New client secret (copy Value); API permissions > Microsoft Graph > **Application** permissions: `Calendars.Read, Contacts.Read, Domain.Read.All, Files.Read.All, Group.Read.All, Mail.Read, User.Read, User.Read.All` > Add > **Grant admin consent**. [src: M365_Migrator/Pre-migration.htm]

Run: Get Started -> enter Tenant ID, Client ID, secret -> Verify -> migration name -> "Check the validity of the entered data" (expect "The configuration data is valid") -> Start Migration. Avoid using accounts while they are being migrated.
- Closing the window (not **Done**) keeps progress for 1 month; reopening and Run again copies only new/changed data. **Done** discards it: the next run copies everything again.
- **Show report** gives a summary only; no detailed technical logs (ask support). [src: M365_Migrator/Migration.htm]

After: reset all passwords in WebAdmin, compare data, run again, switch DNS, final sync. Duration guide as for Exchange. [src: M365_Migrator/Post-migration.htm; Pre-migration.htm]

## Not covered by these sources
No migration pages in these bundles for Google Workspace, Zimbra, MDaemon, generic IMAP, or server-to-server IceWarp moves.
