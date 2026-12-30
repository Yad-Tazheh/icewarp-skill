# tool.sh / tool.exe (command line over the Server API)

Contents: Basics | Commands and objects | Options | Targets and wildcards | Filters | Remote | Recipes | Export / import | Batch | Variables seen only in KB / shipped-script commands (not in the API Variables pages) | Related binaries | Doc typos to not copy

Short src keys (all under `https://docs.icewarp.com/Content/IceWarp-Server/`): **[tool]** = `IceWarp Server API/Tool.exe/Tool.exe.htm`, **[full]** = `.../Tool.exe/Full List of Commands and Options.htm`, **[ex]** = `.../Tool.exe/Examples.htm`, **[filt]** = `.../Tool.exe/Using-Filters.htm`, **[rem]** = `.../Tool.exe/Accessing-a-Remote-Server.htm`, **[rel]** = `Related-Topics/Command Line Tool.htm`.

In every recipe `tool` and `sh tool.sh` stand for `sudo -u icewarp /opt/icewarp/tool.sh` on Linux: never run it as root. Where this page and `tool-sh.md` differ (remote syntax, filter quoting), trust `tool-sh.md`: it was read from the 14.3.0.16 program itself.

## Basics
- Location: InstallDirectory. Windows `tool.exe`, Linux `tool.sh` (e.g. `/opt/icewarp/tool.sh`, also run as `sh tool.sh ...`). [src: tool, Related-Topics/IceWarp ServerDatabases.htm]
- Administers domains, accounts, remote accounts and all system variables; names are API constants (see `properties.md`; master list `<InstallDir>/api/delphi/apiconst.pas`). [src: tool]
- Gotcha: large batches can cause temporary service unavailability (services restart for some changes). Run in low load. [src: tool]
- Gotcha: no multi-line values (e.g. autoresponder text). [src: tool]
- Works without the accounts DB login path: if the accounts DB is lost and console login is impossible (Linux, remote console only), create an admin with tool.sh. [src: Related-Topics/IceWarp ServerDatabases.htm]

```
tool [options] <command> <object> <params>
```

## Commands and objects
| Command (aliases) | Objects | Arguments |
|---|---|---|
| create / new / add | system, domain, account, remoteaccount, tables, backup | `<name> [var value ...]`; for tables: service, connectionstring; backup: filename |
| modify / set | system, domain, account, remoteaccount, storage | `<name> [var value ...]`; `storage 1` = convert accounts to database storage |
| delete | system, domain, account, remoteaccount, tables | `<name>` / service, connectionstring |
| display / get / list | system, domain, account, remoteaccount, service, userstatistics | `<name> var1 var2 ...` or mask (`*` = all properties and values); userstatistics: `fromdate todate filterstring` |
| check / validate | account | `passpolicy` |
| search | (string) | search the API for a string, e.g. `tool search domain` lists domain variables |
| upgrade | `<old version>` | upgrade server database to current version |
| export / import | domain, account, remoteaccount, backup | `<name> [var ...] filename` |
| file | `userstatistics from to filter outfile`, `batch file` | |

Command/object pairing is reconstructed from a merged-cell table; verify with `tool -h` on the server. [src: full, tool]

[full] writes assignments as `variable=value`; every example on [tool]/[ex]/[rel] and every KB command uses `variable value` (space). Use the space form. [src: full, ex]

## Options
| Option | Meaning |
|---|---|
| `-m` / `--template=name` | apply object template (e.g. `-m MyTemplate`) |
| `-r` / `--remote=info` | remote server: `user,password,server:port[,"ssl"]` |
| `-p` / `--path=dir` | path to the server directory |
| `-f` / `--filter=cond` | filter objects |
| `-q` / `--quiet` | quiet |
| `-h` / `--help` / `-?` | help |
| `-t` / `--tutorial` | short tutorial |
| `-v` / `--version` | version |

`-r -p -f -q` apply to all commands except search and upgrade. [src: full]

## Targets and wildcards
- Account: `user@domain`, `*@domain.com` (all in domain), `*@*` (all accounts). Domain: `name` or `*`. Remote account create uses `@domain` as name. Quote wildcards in a shell (`"*@*"`). [src: ex, tool]
- System: `tool get system <var> [<var>...]`; no name argument. Output form `c_activesync_dbpass: <value>` (name, colon, space, value), easy to parse. [src: shell scripts quoted in the support.icewarp.com bundles `sources/md/kb-*`]
- `display` separates records with double line feeds; `export` gives CSV (comma) without them. [src: tool]
- A password containing a comma is quoted in export output; quotes are backslash-prefixed. [src: rel]

## Filters
`--filter="(<var> like ''pattern'') AND (<var> = ''value'')"` (SQL-like; values in doubled single quotes, AND/OR, grouping brackets, `<>`).
```
tool --filter="((U_Name like ''John%'') OR (U_Name like ''George%'')) AND (U_AccountDisabled <> ''0'')" get account *@example.com U_Name
```
- File-system account storage: any variable. Database storage: only variables that exist as DB fields.
- Only user variables; domain variables cannot be filtered. [src: filt]

## Remote
```
tool --remote="admin@example.com,PASSWORD,mail.example.com:32000" display domain "*" D_Description
```
- Append `,"ssl"` for SSL. Docs also write `-r=` and `-remote=`.
- Port: the docs disagree (options table 32001, examples 32000). Connections Manager says GUI uses port 80 by default from 10.x (Control/web port). Use the server's real Control port (14.3.0.16: 80/443, plus 32000/32001 as extra bindings). [src: rem, full, ex, Administration-Console/Remote Server Administration/Connections Manager.htm]
- **Trap (tested on 14.3.0.16):** when the `--remote` connection fails, `display` did not report an error: it printed the value of the **local** server with exit code 0. So a remote command with a wrong address or login may act on the machine you are sitting on (`set` not tested). Check first with a value that differs between the two servers. Same binary protocol as the Windows console, see `console.md`.
- Password on the command line is visible in process list and shell history (inference); prefer running tool.sh over SSH on the server.

## Recipes
| Task | Command |
|---|---|
| create domain | `tool create domain example.com d_description "Test"` |
| create user | `tool create account john@example.com u_name "John" u_password "PASS" u_accounttype 2` |
| mailing list (`u_type 1`) | `tool create account list@example.com u_type 1 m_owneraddress "admin@example.com"` |
| new admin (recovery) | `sh tool.sh create account iwadmin@example.com` then `sh tool.sh set account iwadmin@example.com u_password 'PASS' u_admin 1` (failure here usually = password policy) |
| set password | `tool set account john@example.com u_password 'NEWPASS'` |
| modify many | `tool modify account "*@example.com" u_accounttype 2` (0 POP3, 1 IMAP and POP3, 2 IMAP: check with `tool search u_accounttype`) |
| disable a service for all | `tool modify account "*@*" U_IM 0` |
| show fields | `tool display account john@example.com u_mailbox u_accounttype` |
| delete | `tool delete account "*@example.com"` then `tool delete domain "example.com"` |
| password-policy audit | `tool check account "*@*" passpolicy > outofpolicy.txt` |
| system read | `tool display system c_version c_configpath c_system_services_smtp_port` |
| system write | `tool modify system c_as_general_enable 1` |
| service stats | `tool display service smtp st_runningtime st_serverout st_server` |
| user statistics | `tool display userstatistics 2026/01/01 2026/01/31 "*"` ; `tool file userstatistics 2026/01/01 2026/01/31 example.com stats.txt` (dates yyyy/mm/dd; filter `*` `?`; no `@` = domain; relative file lands in InstallDirectory) |
| remote account | `tool create remoteaccount @example.com ra_server pop.example.net ra_username login` |
| upgrade DB | `tool upgrade 8.0.3` (legacy example) |

[src: tool, ex, Related-Topics/IceWarp ServerDatabases.htm, Administration-Console/Licenses.htm]

## Export / import
| Goal | Command |
|---|---|
| Account backup (base64 blob of properties) | `tool export account "*@*" u_backup > acc.csv` |
| Domain backup | `tool export domain "*" d_backup > dom.csv` |
| CSV of fields, first column = email | `tool export account "*@*" u_mailbox u_name > accounts.txt` (the official example also exports u_password: avoid it) |
| Domain list | `tool export domain "*" d_description d_postmaster` |
| Users + type + mailbox path | `tool.sh export account "*@*" u_type u_mailboxpath` (type 0 = user) |
| Import | `tool import account accounts.csv u_name u_password u_comment` |

- Import: the first CSV column is always the e-mail address and is not listed in the command; existing objects are overwritten without warning. [src: tool, ex]
- Only structure/properties move, not mail. Mail lives in `<InstallDir>/mail/<domain>/<user>`. GUI export writes `.exp` (`.mae` in 9.x, rename to `.exp`); a missing domain is created; use same server version on both sides. [src: Administration-Console/Import-Export Users from-to File.htm]
- `u_password` export is blocked if `C_Accounts_Policies_Pass_DenyExport (NOT in 14.3.0.16)`/password encryption applies (inference from the property description). [src: API Variables/Policies/2937.htm]

## Batch
`tool file batch cmds.txt` : one command per line **without** the word `tool`. [src: tool]

## Variables seen only in KB / shipped-script commands (not in the API Variables pages)
| Command (`/opt/icewarp/tool.sh ...`) | Purpose | Source bundle |
|---|---|---|
| `set account user@example.com u_directorycache_refreshnow 1` | refresh directory cache of one account after moving data | kb-epos-gen-1-2-...-01, others |
| `get system C_System_Services_Fulltext_Scanner_Status` | fulltext scanner state | kb-general-fulltext-search-01 |
| `set system C_ActiveSync_DBConnection 'mysql:host=H;port=P;dbname=D'` (+ `C_ActiveSync_DBUser`, `C_ActiveSync_DBPass`) | EAS database | kb-general-general-02 |
| `set system C_System_Storage_Accounts_StorageMode (NOT in 14.3.0.16) 2` + `c_system_storage_accounts_odbcconnstring 'db;user;pass;host:port;3;2'` | accounts in DB | kb bundles |
| `set system c_gw_connectionstring`, `c_as_challenge_connectionstring`, `c_accounts_global_accounts_directorycacheconnectionstring` (same `;`-format) | GroupWare / AntiSpam / dircache DBs | kb bundles |
| `set system c_av_misc_disableinternal 1` | disable internal AV | kb-general-security-and-policies-01 |
| `modify system c_onlinelicense <ORDER-ID>` | license by order id | kb bundles |
| `modify system c_as_spamupdateurl http://www.icewarp.com/update/spam.xml` | spam rule update URL | docs administration-nodes (Anti-Spam) |
| `set system c_system_adv_ext_sslcipherlist ECDH+AESGCM:DH+AESGCM:ECDH+AES256:DH+AES256:ECDH+AES128:DH+AES:RSA+AESGCM:RSA+AES:!aNULL:!MD5:!DSS` | TLS ciphers (V12 advice; legacy) | Related-Topics/Server Security.htm |
| `set account admin@example.com u_processwcindexing 1`, `u_fulltext_reindexaccount 'mail/inbox'` | reindex (seen only in a third-party repo script, `icewarp-ha-manager/lib/disaster_recovery.rb`; UNVERIFIED) | repo |

Confirm a name with `tool search <string>` before writing it.

## Related binaries
- `config.exe` (Windows console/remote console): `/dnstool`, `/sqlmanager`, `/bookmark=<server>`, `/ftpsync=<n>`, `/forceconnect=<QuickID>`. [src: IceWarp Server API/Config.exe.htm]
- `sendmail.exe` (windows only as documented): `sendmail.exe [-F name] [-f from] [-i] [-t] from@example.com to@example.com < msg`; `sendmail.exe < msg.imap` takes recipients from headers; message file must be in the sendmail directory; no auth/server option documented. [src: IceWarp Server API/Sendmail.exe.htm]
- Linux `./wizard.sh`: basic account, storage, license operations. [src: Administration-Console/WebAdmin.htm]

## Doc typos to not copy
`u_passwordu_comment`, `@*@`, `doe_com.cvs`, trailing `'` in filter example, `--f=`, `c_config_services_pop3_port (NOT in 14.3.0.16)` (table name is `C_System_Services_POP3_Port`). [src: tool, ex, filt]
